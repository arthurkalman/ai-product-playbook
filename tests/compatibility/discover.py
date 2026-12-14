"""Install with npx, compare all files and probe native discovery without a model prompt."""
import argparse
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
from threading import Timer

ROOT = Path(__file__).resolve().parents[2]
NAMES = {"product-create", "product-rethink"}


def isolated_env(home):
    env = {key: os.environ[key] for key in ("PATH", "TMPDIR", "TEMP", "SystemRoot") if key in os.environ}
    env.update(HOME=str(home), USERPROFILE=str(home), CODEX_HOME=str(home / ".codex"),
               CLAUDE_CONFIG_DIR=str(home / ".claude"), DISABLE_AUTOUPDATER="1",
               CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC="1")
    return env


def probe(work, home, host, names):
    env = isolated_env(home)
    if host == "codex":
        command = ["codex", "app-server"]
        messages = [
            {"id": 1, "method": "initialize",
             "params": {"clientInfo": {"name": "playbook_test", "version": "1.0"}}},
            {"method": "initialized"},
            {"id": 2, "method": "skills/list", "params": {"cwds": [str(work)], "forceReload": True}},
        ]
    else:
        command = ["claude", "-p", "--input-format", "stream-json", "--output-format",
                   "stream-json", "--verbose", "--no-session-persistence", "--strict-mcp-config",
                   "--setting-sources", "project"]
        messages = [{"type": "control_request", "request_id": "test", "request": {"subtype": "initialize"}}]
    # Keep stdin open until the host answers. EOF can cancel pending RPCs.
    with subprocess.Popen(command, cwd=work, env=env, text=True,
                          stdin=subprocess.PIPE, stdout=subprocess.PIPE) as process:
        timeout = Timer(20, process.kill)
        timeout.start()
        try:
            for message in messages:
                process.stdin.write(json.dumps(message) + "\n")
            process.stdin.flush()
            check_response(host, process.stdout, names)
        finally:
            timeout.cancel()
            if process.poll() is None:
                process.terminate()
                try:
                    process.wait(3)
                except subprocess.TimeoutExpired:
                    process.kill()


def check_response(host, lines, names):
    for line in lines:
        data = json.loads(line)
        if host == "codex" and data.get("id") == 2:
            items = data["result"]["data"][0]["skills"]
        elif host == "claude" and data.get("type") == "control_response":
            items = data["response"]["response"]["commands"]
        else:
            continue
        observed = sorted(item["name"] for item in items if item["name"] in NAMES)
        if observed != sorted(names):
            sys.exit(f"{host} expected {sorted(names)}, got {observed}")
        print(f"{host} discovered {', '.join(observed)}", flush=True)
        return
    sys.exit(f"{host} returned no discovery response")


def verify_install(work, host, names):
    base = work / (".agents" if host == "codex" else ".claude") / "skills"
    for name in names:
        source = ROOT / "skills" / name
        installed = base / name
        for file in source.rglob("*"):
            if not file.is_file():
                continue
            actual = installed / file.relative_to(source)
            if not actual.resolve().is_relative_to(work) or actual.read_bytes() != file.read_bytes():
                sys.exit(f"Nonportable or different resource {actual}")


def run_case(source, hosts, names, copy=False):
    with tempfile.TemporaryDirectory() as temp:
        work = Path(temp).resolve() / "product"
        home = work.parent / "home"
        work.mkdir()
        (home / ".codex").mkdir(parents=True)
        (home / ".claude").mkdir()
        env = isolated_env(home)
        env.update(DISABLE_TELEMETRY="1", DO_NOT_TRACK="1")
        for key in ("npm_config_cache", "npm_config_offline"):
            if key in os.environ:
                env[key] = os.environ[key]
        command = ["npx", "--yes", "skills", "add", source, "--project", "--yes"]
        for host in hosts:
            command.extend(["--agent", "claude-code" if host == "claude" else host])
        if names != NAMES:
            command.extend(["--skill", *sorted(names)])
        if copy:
            command.append("--copy")
        subprocess.run(command, cwd=work, env=env, check=True, timeout=120)
        lock = json.loads((work / "skills-lock.json").read_text())
        if set(lock["skills"]) != names:
            sys.exit("Unexpected skills in project lockfile")
        for host in hosts:
            verify_install(work, host, names)
            probe(work, home, host, names)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--github", action="store_true", help="Test the published main branch")
    args = parser.parse_args()
    run_case("arthurkalman/ai-product-playbook" if args.github else str(ROOT),
             ("claude", "codex"), NAMES)
    if not args.github:
        run_case(str(ROOT), ("claude",), {"product-create"}, copy=True)
        run_case(str(ROOT), ("codex",), {"product-rethink"})
