"""Synthetic fixtures only. Each test uses its own disposable Git repository."""
import os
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

    def test_credentials_in_index_and_intermediate_commit(self):
        value = "synthetic-value"
        for field, sample in [
            ("password", 'password' + '="two words ' + value + '"'),
            ("quoted key", '"client_secret"' + ": 'a b " + value + "'"),
            ("split", "token" + ":\n  " + value),
            ("block", "api_key" + ": |-\n  " + value),
            ("basic", "Authorization" + ": Basic " + value),
            ("proxy", '"Proxy-Authorization"' + ':\n  "Basic ' + value + '"'),
            ("bearer", "Authorization" + ": Bearer " + value),
        ]:
            base = self.git("rev-parse", "HEAD").strip()
            self.stage("README.md", sample)
            with self.subTest(field=field, mode="index"):
                self.check(error="value withheld")
            self.git("commit", "-qm", "fixture")
            self.stage("README.md", "clean")
            self.git("commit", "-qm", "remove fixture")
            with self.subTest(field=field, mode="history"):
                self.check(base, error="value withheld")

    def test_email_locations(self):
        allowed = "users.noreply.github.com"
        for domain in (allowed, allowed.upper(), allowed + ".example.org",
                       allowed + "-extra", allowed + "+extra", allowed + "x", "example.org"):
            address = "synthetic-value" + "@" + domain
            error = None if domain.lower() == allowed else "email"
            for location in ("file", "author", "committer", "message"):
                base = self.git("rev-parse", "HEAD").strip()
                options = []
                if location in ("author", "committer"):
                    options = ["-c", location + ".email=" + address]
                if location == "file":
                    self.stage("README.md", address)
                    with self.subTest(domain=domain, location="index"):
                        self.check(error=error)
                subject = address if location == "message" else "fixture"
                self.git(*options, "commit", "--allow-empty", "-qm", subject)
                self.stage("README.md", "clean")
                self.git("commit", "--allow-empty", "-qm", "clean tip")
                with self.subTest(domain=domain, location=location):
                    self.check(base, error=error)

    def test_normal_document_and_identity(self):
        self.stage("README.md", "Basic authentication and Bearer authentication are supported.\n"
                   "Use the Authorization header. Never store a password in Git.\n"
                   "The token field is optional. Contact example@users.noreply.github.com.\n")
        self.check()
        self.git("commit", "-qm", "Document authentication and API key handling")
        self.check(self.base)

    def check_both_modes(self, case, sample, error):
        base = self.git("rev-parse", "HEAD").strip()
        self.stage("README.md", sample)
        with self.subTest(case=case, mode="index"):
            self.check(error=error)
        self.git("commit", "-qm", "fixture")
        self.stage("README.md", "clean")
        self.git("commit", "-qm", "remove fixture")
        with self.subTest(case=case, mode="history"):
            self.check(base, error=error)

    def test_yaml_blank_lines(self):
        for case, sample in [
            ("blank", "token" + ":\n\n  synthetic-value"),
            ("indented", "  password" + ":  \n    \n\n    'two words synthetic-value'"),
            ("crlf", "api_key" + ":\r\n  \r\n    synthetic-value"),
            ("block", "secret" + ": >-\n\n  synthetic-value"),
            ("json", '{"token"' + ':\n\n  "synthetic-value"}'),
        ]:
            self.check_both_modes(case, sample, "assignment")
        self.check_both_modes("empty field", "token" + ":\n\nmode: preview\n", None)
        self.check_both_modes("guide", "The token field is optional.\n\nSet it locally.", None)

    def test_bearer_documentation_and_headers(self):
        self.check_both_modes("prose", "Bearer credentials are not stored in Git.", None)
        self.check_both_modes("guidance", "Bearer credentials must be protected.", None)
        self.check_both_modes("header", "Authorization" + ": Bearer " + "synthetic-value",
                              "authorization")
        self.check_both_modes("explicit", "Authorization" + ": Bearer " + "credentials",
                              "authorization")
        self.check_both_modes("ambiguous", "Bearer " + "synthetic-value", "authorization")

    def test_full_git_identity(self):
        domain = "users.noreply.github.com"
        for role in ("author", "committer"):
            for case, address in [
                ("empty", ""),
                ("no domain", "synthetic-value"),
                ("local", "synthetic-value" + "@localhost"),
                ("no user", "@" + domain),
                ("space", "synthetic-value user@" + domain),
                ("extra separator", "synthetic-value@@" + domain),
                ("suffix", "synthetic-value@" + domain + ".example.org"),
                ("legacy", "synthetic-value@" + domain),
                ("numeric", "123+synthetic-value@" + domain.upper()),
            ]:
                base = self.git("rev-parse", "HEAD").strip()
                # An empty config override falls back to user.email. The environment preserves it.
                env = dict(os.environ, **{f"GIT_{role.upper()}_EMAIL": address})
                subprocess.run(["git", "commit", "--allow-empty", "-qm", "fixture"],
                               cwd=self.root, env=env, check=True)
                field = "%ae" if role == "author" else "%ce"
                self.assertTrue(self.git("show", "-s", "--format=" + field).rstrip("\n") == address)
                self.git("commit", "--allow-empty", "-qm", "clean tip")
                with self.subTest(role=role, case=case):
                    error = None if case in ("legacy", "numeric") else role + " email"
                    self.check(base, error=error)


if __name__ == "__main__":
    unittest.main()
