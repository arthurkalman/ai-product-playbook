"""Optional local CLI discovery probe. Does not submit a user prompt."""
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
from threading import Timer

ROOT = Path(__file__).resolve().parents[2]
NAMES = {"product-create", "product-rethink"}


def probe(work, home, host):
    env = {key: os.environ[key] for key in ("PATH", "TMPDIR", "TEMP", "SystemRoot") if key in os.environ}
    env.update(HOME=str(home), USERPROFILE=str(home), CODEX_HOME=str(home / ".codex"),
               CLAUDE_CONFIG_DIR=str(home / ".claude"), DISABLE_AUTOUPDATER="1",
               CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC="1")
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
            check_response(host, process.stdout)
        finally:
            timeout.cancel()
            if process.poll() is None:
                process.terminate()
                try:
                    process.wait(3)
                except subprocess.TimeoutExpired:
                    process.kill()


def check_response(host, lines):
    for line in lines:
        data = json.loads(line)
        if host == "codex" and data.get("id") == 2:
            items = data["result"]["data"][0]["skills"]
        elif host == "claude" and data.get("type") == "control_response":
            items = data["response"]["response"]["commands"]
        else:
            continue
        missing = NAMES - {item["name"] for item in items}
        if missing:
            sys.exit(f"{host} missing {missing}")
        print(f"{host} discovered both skills")
        return
    sys.exit(f"{host} returned no discovery response")


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as temp:
        work = Path(temp).resolve() / "product"
        home = work.parent / "home"
        work.mkdir()
        (home / ".codex").mkdir(parents=True)
        (home / ".claude").mkdir()
        subprocess.run([sys.executable, ROOT / "scripts/install.py", "--project", work], check=True)
        for host in ("codex", "claude"):
            probe(work, home, host)
