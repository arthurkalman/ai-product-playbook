#!/usr/bin/env python3
"""Maintain portable skill folders, build a ZIP or manage legacy offline installs."""
import argparse
import hashlib
from pathlib import Path
import shutil
import sys
import tempfile
import zipfile

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ("product-create", "product-rethink")
HOSTS = {"claude": ".claude", "codex": ".agents"}
STAMP = ".ai-product-playbook.sha256"


def shared_files():
    """Map skill-relative paths to the authoritative sources."""
    files = {Path("LICENSE"): ROOT / "LICENSE", Path("references/VERSION"): ROOT / "VERSION"}
    for key in ("methodology", "registry", "templates"):
        folder = ROOT / key
        for path in sorted(folder.rglob("*")):
            if path.is_symlink():
                raise ValueError(f"Unexpected source link at {path}")
            if path.is_file() and path.suffix in (".md", ".yaml"):
                files[Path("references") / path.relative_to(ROOT)] = path
    return files


def sync_resources(dest, check=False):
    files = shared_files()
    if dest.is_symlink() or any(p.is_symlink() for p in dest.rglob("*")):
        raise ValueError(f"Unexpected link in {dest}")
    for path in (dest / "references").rglob("*"):
        if path.is_file() and path.relative_to(dest) not in files:
            raise ValueError(f"Review obsolete generated file {path}")
    for rel, source in files.items():
        out = dest / rel
        if out.is_file() and out.read_bytes() == source.read_bytes():
            continue
        if check:
            raise ValueError(f"Stale or missing {out}. Run python3 scripts/install.py --sync")
        out.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source, out)


def bundle(name, dest):
    source = ROOT / "skills" / name
    dest.mkdir()
    for rel in ("SKILL.md", "agents/openai.yaml"):
        out = dest / rel
        out.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source / rel, out)
    sync_resources(dest)
    (dest / STAMP).write_text(digest(dest) + "\n", encoding="ascii")


def digest(folder):
    h = hashlib.sha256()
    for path in sorted(folder.rglob("*"), key=lambda p: p.relative_to(folder).as_posix()):
        if path.is_symlink():
            raise ValueError(f"Refusing a linked path at {path}")
        if path == folder / STAMP:
            continue
        rel = path.relative_to(folder).as_posix().encode()
        h.update(rel + b"\0")
        if path.is_dir():
            h.update(b"D")
        elif path.is_file():
            h.update(b"F" + hashlib.sha256(path.read_bytes()).digest())
        else:
            raise ValueError(f"Unexpected file type at {path}")
    return h.hexdigest()


def inspect(target):
    for path in (target.parent.parent, target.parent, target):
        if path.is_symlink():
            raise ValueError(f"Refusing a linked path at {path}")
        if path.exists() and not path.is_dir():
            raise ValueError(f"Expected a directory at {path}")
    if not target.exists():
        return None
    stamp = target / STAMP
    if stamp.is_symlink() or not stamp.is_file():
        raise ValueError(f"Unmanaged skill at {target}. Move it aside first.")
    actual = digest(target)
    if actual != stamp.read_text(encoding="ascii").strip():
        raise ValueError(f"Local changes in {target}. Back them up and reconcile first.")
    return actual


def apply(target, source, previous):
    target.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=target.parent, prefix=".playbook-") as tmp:
        new = Path(tmp) / "new"
        old = Path(tmp) / "old"
        if source:
            shutil.copytree(source, new)
        if inspect(target) != previous:
            raise ValueError(f"Changed during installation at {target}")
        if previous:
            target.rename(old)
        if source:
            try:
                new.rename(target)
            except OSError:
                if previous:
                    old.rename(target)
                raise


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--sync", action="store_true", help="Refresh checked-in skill resources")
    mode.add_argument("--project", type=Path, help="Existing product directory")
    mode.add_argument("--user", action="store_true", help="Install for this user")
    mode.add_argument("--zip", type=Path, help="Create a portable skills archive")
    parser.add_argument("--host", choices=[*HOSTS, "both"], default="both")
    parser.add_argument("--uninstall", action="store_true")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    if (args.zip or args.sync) and (args.uninstall or args.host != "both" or args.dry_run):
        parser.error("Use --zip or --sync on its own")
    if args.sync:
        for name in SKILLS:
            sync_resources(ROOT / "skills" / name)
        return
    with tempfile.TemporaryDirectory() as tmp:
        base = Path(tmp)
        if not args.uninstall:
            for name in SKILLS:
                bundle(name, base / name)
        if args.zip:
            args.zip.parent.mkdir(parents=True, exist_ok=True)
            with zipfile.ZipFile(args.zip, "x", zipfile.ZIP_DEFLATED) as out:
                for file in sorted(base.rglob("*")):
                    if file.is_file():
                        out.write(file, file.relative_to(base).as_posix())
            print("Created", args.zip)
            return
        root = Path.home() if args.user else args.project.expanduser().resolve()
        if not root.is_dir():
            parser.error(f"Missing project directory {root}")
        plan = []
        for host, parent in HOSTS.items():
            if args.host not in ("both", host):
                continue
            for name in SKILLS:
                target = root / parent / "skills" / name
                previous = inspect(target)
                source = None if args.uninstall else base / name
                if previous == (digest(source) if source else None):
                    print("Unchanged", target)
                    continue
                action = "Remove" if not source else ("Update" if previous else "Install")
                print("Would" if args.dry_run else "Plan", action, target)
                plan.append((target, source, previous))
        if not args.dry_run:
            for change in plan:
                apply(*change)
            print(f"Changed {len(plan)} skill directories.")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError) as exc:
        sys.exit(f"Installation stopped. {exc}")
