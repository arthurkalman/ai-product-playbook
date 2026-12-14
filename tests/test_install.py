import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
import zipfile

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "install.py"
NAMES = ("product-create", "product-rethink")


class InstallerTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name) / "sample product"
        self.root.mkdir()
        self.claude = self.root / ".claude" / "skills"
        self.codex = self.root / ".agents" / "skills"

    def invoke(self, *args, fail=False, script=SCRIPT, mode="project"):
        options = ["--project", self.root] if mode == "project" else []
        env = os.environ.copy()
        if mode == "user":
            env.update(HOME=str(self.root), USERPROFILE=str(self.root))
        result = subprocess.run([sys.executable, script, *options, *args], capture_output=True,
                                text=True, env=env)
        self.assertEqual(result.returncode == 0, not fail, result.stderr + result.stdout)
        return result.stdout

    def test_scoped_install_and_handoff(self):
        self.invoke("--dry-run")
        self.assertFalse(list(self.root.iterdir()))
        self.invoke("--host", "claude")
        self.assertFalse(self.codex.exists())
        state = self.root / ".product" / "STATE.md"
        state.parent.mkdir()
        state.write_text("current_stage: R5\n")
        self.invoke("--host", "codex")
        self.assertIn("Changed 0", self.invoke())
        for name in NAMES:
            for host in (self.claude, self.codex):
                refs = host / name / "references"
                self.assertEqual((refs / "methodology/workflows" / (name + ".md")).read_bytes(),
                                 (ROOT / "methodology/workflows" / (name + ".md")).read_bytes())
                for folder in ("methodology", "registry", "templates"):
                    for path in (ROOT / folder).rglob("*"):
                        if path.is_file() and path.suffix in {".yaml", ".md"}:
                            self.assertEqual((refs / path.relative_to(ROOT)).read_bytes(), path.read_bytes())
        self.invoke("--uninstall")
        self.assertEqual(state.read_text(), "current_stage: R5\n")
        for host in (self.claude, self.codex):
            self.assertFalse(list(host.iterdir()))

    def test_foreign_skill_blocks_all_writes(self):
        target = self.codex / NAMES[-1]
        target.mkdir(parents=True)
        other = target / "SKILL.md"
        other.write_text("mine")
        self.invoke(fail=True)
        self.assertFalse(self.claude.exists())
        self.assertEqual(other.read_text(), "mine")

    def test_edit_blocks_update_and_uninstall(self):
        self.invoke()
        target = self.codex / NAMES[-1] / "SKILL.md"
        target.write_text("edited")
        self.invoke(fail=True)
        self.invoke("--uninstall", fail=True)
        self.assertEqual(target.read_text(), "edited")
        self.assertTrue((self.claude / NAMES[0]).exists())

    def test_user_location(self):
        self.invoke("--user", "--host", "codex", mode="user")
        self.assertTrue((self.codex / NAMES[0] / "SKILL.md").exists())
        self.assertFalse(self.claude.exists())

    def test_upgrade(self):
        self.invoke()
        src = self.root / "source"
        for item in ["methodology", "templates", "skills", "registry", "scripts"]:
            shutil.copytree(ROOT / item, src / item)
        shutil.copyfile(ROOT / "LICENSE", src / "LICENSE")
        (src / "VERSION").write_text("9.9.9\n")
        self.invoke(script=src / "scripts/install.py")
        self.assertEqual((self.codex / NAMES[0] / "references/VERSION").read_text(), "9.9.9\n")

    def test_published_resources_can_be_rebuilt_and_checked(self):
        src = self.root / "source"
        for item in ["methodology", "templates", "skills", "registry", "scripts"]:
            shutil.copytree(ROOT / item, src / item)
        for item in ["LICENSE", "VERSION"]:
            shutil.copyfile(ROOT / item, src / item)
        validator = src / "scripts/validate.py"
        self.invoke(mode="check", script=validator)
        card = src / "methodology/stages/create/C0.md"
        card.write_bytes(card.read_bytes() + b"\nChanged in test.\n")
        self.invoke(mode="check", script=validator, fail=True)
        self.invoke("--sync", mode="sync", script=src / "scripts/install.py")
        self.invoke(mode="check", script=validator)
        for name in NAMES:
            copy = src / "skills" / name / "references" / card.relative_to(src)
            self.assertEqual(copy.read_bytes(), card.read_bytes())

    def test_zip_is_self_contained(self):
        archive = self.root / "skills.zip"
        self.invoke("--zip", archive, mode="zip")
        with zipfile.ZipFile(archive) as contents:
            self.assertIsNone(contents.testzip())
            contents.extractall(self.codex)
        self.assertIn("Changed 0", self.invoke("--host", "codex"))
        self.invoke("--zip", archive, mode="zip", fail=True)

    @unittest.skipIf(os.name == "nt", "Windows symlink access varies")
    def test_linked_path_rejected(self):
        (self.root / ".agents").symlink_to(self.root, target_is_directory=True)
        self.invoke(fail=True)
        self.assertFalse(self.claude.exists())
        self.assertFalse((self.root / "skills").exists())
