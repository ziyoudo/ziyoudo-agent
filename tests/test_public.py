"""Synthetic fixtures only. Each test uses its own disposable Git repository."""
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

CHECK = Path(__file__).resolve().parents[1] / "scripts" / "check_public.py"


class PublicCheckTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.git("init", "-q")
        self.git("config", "user.name", "Example")
        self.git("config", "user.email", "example@users.noreply.github.com")
        self.git("config", "commit.gpgsign", "false")
        for name in ("LICENSE", "README.md", "scripts/check_public.py"):
            self.stage(name, "synthetic\n")
        self.git("commit", "-qm", "base")
        self.base = self.git("rev-parse", "HEAD").strip()

    def git(self, *args):
        return subprocess.check_output(["git", *args], cwd=self.root, text=True)

    def stage(self, name, data):
        path = self.root / name
        path.parent.mkdir(exist_ok=True)
        path.write_text(data, encoding="utf-8")
        self.git("add", "--", name)

    def check(self, *args, error=None):
        result = subprocess.run([sys.executable, str(CHECK), *args], cwd=self.root,
                                capture_output=True, text=True)
        self.assertEqual(result.returncode, 0 if error is None else 1, result.stderr)
        if error:
            self.assertIn(error, result.stderr)
            self.assertNotIn("synthetic-value", result.stderr + result.stdout)

    def test_clean_and_incomplete(self):
        self.check()
        self.check("--complete", error="Missing Phase 0")

    def test_unlisted(self):
        self.stage("notes.db", "sample")
        self.check(error="Unexpected path")

    def test_staged_even_if_working_copy_clean(self):
        for sample, kind in [("ghp_" + "synthetic-value", "credential"),
                             ("password" + "=synthetic-value", "assignment"),
                             ("a" + "@example.org", "email"),
                             ("10." + "0.0.1", "private network"),
                             ("/" + "Users/example", "local path"),
                             ("a\0b", "binary")]:
            with self.subTest(kind=kind):
                self.stage("README.md", sample)
                (self.root / "README.md").write_text("clean")
                self.check(error=kind)

    def test_unlabeled_platform_credentials(self):
        for prefix in ("mpi_", "mpc_"):
            with self.subTest(prefix=prefix):
                self.stage("README.md", prefix + "synthetic-value")
                self.check(error="credential")

    def test_removed_from_tip(self):
        self.stage("README.md", "sk-" + "synthetic-value")
        self.git("commit", "-qm", "first")
        self.stage("README.md", "clean")
        self.git("commit", "-qm", "second")
        self.check(self.base, error="credential")

    def test_message(self):
        self.git("commit", "--allow-empty", "-qm", "token" + "=synthetic-value")
        self.check(self.base, error="assignment")


if __name__ == "__main__":
    unittest.main()
