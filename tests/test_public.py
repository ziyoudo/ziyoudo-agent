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

    def test_phase_one_paths_and_final_snapshot(self):
        original = """.gitignore
        AGENTS.md
        CONTRIBUTING.md
        LICENSE
        README.md
        README.zh-CN.md
        SECURITY.md
        docs/ARCHITECTURE.md
        docs/PROJECT_CHARTER.md
        docs/ROADMAP.md
        docs/governance/OPEN_SOURCE_BOUNDARY.md
        docs/governance/PROCESS.md
        docs/governance/ROLE_AND_PERMISSION_MODEL.md
        docs/progress/STATUS.md
        docs/progress/handoffs/ZA-INIT-001-handoff.md
        docs/progress/plans/ZA-BOOTSTRAP-001-plan.md
        docs/progress/plans/ZA-INIT-001-plan.md
        docs/research/EXTRACTION_INVENTORY.md
        scripts/check_public.py
        tests/test_public.py""".split()
        added = """templates/bootstrap/README.md.tmpl
        templates/bootstrap/AGENTS.md.tmpl
        templates/bootstrap/docs/STATUS.md.tmpl
        templates/bootstrap/docs/TASK.md.tmpl
        examples/library.json
        scripts/bootstrap.py
        tests/test_bootstrap.py""".split()
        product = ["docs/product/WORKSHEET.md", "examples/product-discovery.md"]
        mixed = subprocess.run([sys.executable, str(CHECK), "--complete"], cwd=self.root,
                               capture_output=True, text=True)
        self.assertEqual(mixed.returncode, 1)
        self.assertEqual(mixed.stderr.splitlines(), [
            "Missing Phase 0 files: " + ", ".join(sorted(set(original) - {
                "LICENSE", "README.md", "scripts/check_public.py"})),
            "Missing Phase 1 files: " + ", ".join(sorted(added)),
            "Missing Phase 2 files: " + ", ".join(product),
        ])
        for path in original:
            (self.root / path).parent.mkdir(parents=True, exist_ok=True)
            self.stage(path, "synthetic\n")
        self.check()
        self.check("--complete", error="Missing Phase 1")
        for path in added:
            (self.root / path).parent.mkdir(parents=True, exist_ok=True)
            self.stage(path, "synthetic\n")
            self.check()
            self.git("commit", "-qm", "add fixture")
        self.check("--complete", error="Missing Phase 2")
        self.check(self.base, "--complete", error="Missing Phase 2")
        for path in product:
            (self.root / path).parent.mkdir(parents=True, exist_ok=True)
            self.stage(path, "synthetic\n")
            self.check()
            self.git("commit", "-qm", "add product fixture")
        self.check("--complete")
        self.check(self.base, "--complete")
        self.check("--audit-history")
        for path in original + added + product:
            with self.subTest(missing=path):
                self.git("update-index", "--force-remove", "--", path)
                self.check("--complete", error="Missing")
                self.git("add", "--", path)
        self.git("update-index", "--force-remove", "--", added[0])
        self.git("commit", "-qm", "missing template")
        self.check(self.base)
        self.check(self.base, "--complete", error="Missing Phase 1")

    def test_phase_one_lookalikes_and_modes(self):
        oid = self.git("rev-parse", "HEAD:README.md").strip()
        for mode, name in [
            ("100644", "docs/product/worksheet.md"),
            ("100644", "examples/product-discovery.md.bak"),
            ("100755", "docs/product/WORKSHEET.md"),
            ("120000", "examples/product-discovery.md"),
            ("160000", "docs/product/WORKSHEET.md"),
            ("100644", "scripts/Bootstrap.py"),
            ("100644", "templates/bootstrap/README.md.tmpl.bak"),
            ("100644", "examples/extra.json"),
            ("100755", "scripts/bootstrap.py"),
            ("120000", "templates/bootstrap/docs/TASK.md.tmpl"),
            ("160000", "tests/test_bootstrap.py"),
        ]:
            with self.subTest(mode=mode, path=name):
                base = self.git("rev-parse", "HEAD").strip()
                obj = self.base if mode == "160000" else oid
                self.git("update-index", "--add", "--cacheinfo", mode, obj, name)
                self.check(error="Unexpected")
                self.git("commit", "-qm", "invalid fixture")
                self.git("update-index", "--force-remove", "--", name)
                self.git("commit", "-qm", "clean tip")
                self.check(base, error="Unexpected")
        subprocess.run(["git", "update-index", "--index-info"], cwd=self.root, check=True,
                       input=f"100644 {oid} 2\tscripts/bootstrap.py\n", text=True)
        self.check(error="Unexpected")

    def test_audit_side_history_and_multiple_findings(self):
        self.check("--audit-history")
        self.git("switch", "-qc", "side")
        self.stage("README.md", "password" + "=synthetic-value")
        self.stage("private-name", "ghp_" + "synthetic-value")
        self.git("update-index", "--force-remove", "LICENSE")
        env = dict(os.environ, GIT_AUTHOR_EMAIL="synthetic-value",
                   GIT_COMMITTER_EMAIL="synthetic-value" + "@example.invalid")
        subprocess.run(["git", "commit", "-qm", "ghp_" + "synthetic-value"],
                       cwd=self.root, env=env, check=True)
        bad = self.git("rev-parse", "HEAD").strip()
        self.git("commit", "--allow-empty", "-qm", "repeated bad tree")
        again = self.git("rev-parse", "HEAD").strip()
        self.git("rm", "-q", "private-name")
        self.stage("README.md", "clean")
        self.stage("LICENSE", "synthetic")
        self.git("commit", "-qm", "clean tip")
        self.git("switch", "-q", "--detach", self.base)
        r = subprocess.run([sys.executable, str(CHECK), "--audit-history"], cwd=self.root,
                           capture_output=True, text=True)
        self.assertEqual(r.returncode, 1)
        for kind in ("author email", "committer email", "credential", "assignment",
                     "Unexpected path", "Missing repository baseline"):
            self.assertTrue(any(bad in line and kind in line for line in r.stderr.splitlines()), kind)
        self.assertIn(again + " README.md", r.stderr)
        self.assertGreaterEqual(r.stderr.count("credential"), 3)
        for value in ("synthetic-value", "private-name", "PASS"):
            self.assertNotIn(value, r.stderr + r.stdout)

    def test_audit_includes_unrelated_roots(self):
        # No branch containing this second root is an ancestor of HEAD.
        self.git("switch", "--orphan", "other")
        self.stage("README.md", "synthetic")
        self.git("commit", "-qm", "second root")
        self.git("switch", "-q", "--detach", self.base)
        self.check("--audit-history", error="Missing repository baseline")

    def test_empty_baseline_cannot_select_index(self):
        self.check_both_modes("removed", "ghp_" + "synthetic-value", "credential")
        self.check()
        for options in ([], ["--complete"], ["--audit-history"]):
            self.check("", *options, error="full commit")

    def test_proposed_merge_object(self):
        self.stage("README.md", "first")
        self.git("commit", "-qm", "first")
        first = self.git("rev-parse", "HEAD").strip()
        self.stage("README.md", "second")
        self.git("commit", "-qm", "second")
        head = self.git("rev-parse", "HEAD").strip()
        tree = self.git("rev-parse", "HEAD^{tree}").strip()

        def merge(*parents, snapshot=tree, message="trial", **identity):
            args = ["git", "commit-tree", snapshot, "-m", message]
            for parent in parents:
                args += ["-p", parent]
            return subprocess.check_output(args, cwd=self.root, text=True,
                                           env=dict(os.environ, **identity)).strip()

        good = merge(self.base, head)

        def verify(oid, error=None):
            self.check(self.base, "--verify-merge", head, oid, error=error)

        verify(good)
        self.check(self.base, "--verify-merge", "", "", "--verify-merge", head, good,
                   error="one proposed merge")
        for bad in (merge(head, self.base), merge(self.base, first, head),
                    merge(self.base, head, snapshot=self.base + "^{tree}"), head):
            verify(bad, "Merge")
        self.check(first, "--verify-merge", head, good, error="Merge")
        self.check(self.base, "--verify-merge", first, good, error="Merge")
        verify(merge(self.base, head, GIT_AUTHOR_EMAIL="synthetic-value"), "author email")
        verify(merge(self.base, head, GIT_COMMITTER_EMAIL="synthetic-value"), "committer email")
        verify(merge(self.base, head, message="ghp_" + "synthetic-value"), "credential")
        across = merge(self.base, head, message="synthetic-value",
                       GIT_COMMITTER_NAME="password" + "=")
        verify(across, "assignment")
        self.git("update-ref", "refs/heads/across", across)
        self.check("--audit-history", error="assignment")
        outside = merge(snapshot=tree)
        self.check(self.base, "--verify-merge", outside, merge(self.base, outside),
                   error="ancestor")
        self.check(self.base, "--verify-merge", head, good[:10], error="full commit")
        self.check(self.base, "--verify-merge", head, tree, error="full commit")
        self.assertEqual(self.git("rev-parse", "HEAD").strip(), head)

    def test_binary_message_on_merge(self):
        self.git("commit", "--allow-empty", "-qm", "candidate")
        head = self.git("rev-parse", "HEAD").strip()
        header = self.git("cat-file", "commit", head).split("\n\n", 1)[0]
        header = header.replace("\nauthor ", f"\nparent {head}\nauthor ")
        raw = header.encode() + b"\n\nordinary\0password" + b"=synthetic-value\n"
        oid = subprocess.check_output(
            ["git", "hash-object", "--literally", "-w", "-t", "commit", "--stdin"],
            cwd=self.root, input=raw).decode().strip()
        self.git("update-ref", "refs/heads/trial", oid)
        self.check("--audit-history", error="binary content")
        self.check(self.base, "--verify-merge", head, oid, error="binary content")

    def test_proposed_merge_checks_intermediate_history(self):
        self.stage("README.md", "ghp_" + "synthetic-value")
        self.git("commit", "-qm", "unsafe")
        self.stage("README.md", "clean")
        self.git("commit", "-qm", "clean")
        head = self.git("rev-parse", "HEAD").strip()
        oid = self.git("commit-tree", "HEAD^{tree}", "-p", self.base, "-p", head,
                       "-m", "trial").strip()
        self.git("switch", "-q", "--detach", self.base)
        self.check(self.base, "--verify-merge", head, oid, error="credential")


if __name__ == "__main__":
    unittest.main()
