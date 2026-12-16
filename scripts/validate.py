#!/usr/bin/env python3
"""Check the published card graph, portable references and registry without packages."""
from pathlib import Path
import re
import sys

from install import sync_resources

ROOT = Path(__file__).resolve().parents[1]
FIELDS = ("Objective", "Prerequisites", "Capabilities", "Request", "Prompt",
          "Deliverables", "Validation", "Transition")


def require(ok, message):
    if not ok:
        raise ValueError(message)


def read(path):
    return path.read_text(encoding="utf-8")


def validate(root=ROOT):
    method = root / "methodology"
    registry = root / "registry"
    capabilities = {}
    providers = set()
    for line in read(registry / "capabilities.yaml").splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        match = re.fullmatch(r"([a-z.-]+): \[([a-z0-9-]+(?:, [a-z0-9-]+)*)\]", line)
        require(match, f"Use the documented one-line YAML list form in {line}")
        key, names = match.groups()
        ids = names.split(", ")
        require(key not in capabilities and len(ids) == len(set(ids)), f"Duplicate in {line}")
        require(ids[-1] == "project", f"Missing fallback for {key}")
        for name in ids:
            require((registry / "tools" / (name + ".md")).is_file(), f"Unknown provider {name}")
        capabilities[key] = ids
        providers.update(ids)

    used = set()
    stages = {}
    for card in (method / "stages").glob("*/*.md"):
        body = read(card)
        require(card.stem not in stages and body.startswith("# " + card.stem + " "), card)
        stages[card.stem] = card
        for field in FIELDS:
            require(body.count(f"**{field}**") == 1, f"{card} needs {field}")
        line = next(s for s in body.splitlines() if s.startswith("**Capabilities**"))
        keys = re.findall(r"`([^`]+)`", line)
        require(keys and set(keys) <= capabilities.keys(), f"Unknown or missing capability in {card}")
        used.update(keys)
        require(f"**Request** — `{card.stem} " in body, f"Wrong command in {card}")
    require(used == capabilities.keys(), f"Unused capabilities {capabilities.keys() - used}")

    shared = [f"S{i}" for i in range(1, 10)]
    all_ids = set()
    for name, prefix, count in [("product-create", "C", 6), ("product-rethink", "R", 8)]:
        workflow = method / "workflows" / (name + ".md")
        expected = [prefix + str(i) for i in range(count)] + shared
        pairs = re.findall(r"\[([CRS]\d+)\]\(([^)]+)\)", read(workflow))
        require([i for i, path in pairs] == expected, f"Incomplete workflow {name}")
        for stage, path in pairs:
            require((workflow.parent / path).resolve() == stages.get(stage), f"Wrong target {stage}")
        all_ids.update(expected)
        skill = read(root / "skills" / name / "SKILL.md")
        sync_resources(root / "skills" / name, check=True)
        require(skill.startswith(f"---\nname: {name}\ndescription: "), f"Skill metadata {name}")
        require(f"methodology/workflows/{name}.md" in skill, f"Missing route {name}")
    require(all_ids == stages.keys(), "Unrouted card")
    for path in root.rglob("*.md"):
        if path.relative_to(root).parts[0] not in (
            "methodology", "registry", "templates", "docs", "examples", "tests",
            "README.md", "CONTRIBUTING.md", "CHANGELOG.md", "skills"
        ):
            continue
        body = read(path)
        if method in path.parents:
            for name in providers - {"project"} | {"codex", "claude", "stitch", "axe-core"}:
                require(not re.search(r"\b" + re.escape(name) + r"\b", body, re.I),
                        f"Provider {name} leaked into {path}")
        for target in re.findall(r"\[[^\]]+\]\(([^)\s]+)\)", body):
            if target.startswith(("https://", "http://", "#")):
                continue
            dest = (path.parent / target.split("#")[0]).resolve()
            require(dest.is_relative_to(root) and dest.exists(), f"Broken link {path} -> {target}")
    print(f"OK: {len(stages)} stages, {len(used)} capabilities, {len(providers)} providers, local links")


if __name__ == "__main__":
    try:
        validate()
    except (OSError, ValueError, StopIteration) as error:
        sys.exit(f"Validation failed. {error}")
