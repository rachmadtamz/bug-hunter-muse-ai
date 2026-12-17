#!/usr/bin/env python3
"""Tests for validate-pack.py and eval-pack.py, including
deliberate-failure cases on mutated copies of the pack."""
import pathlib
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent


def run(script, cwd):
    return subprocess.run([sys.executable, str(cwd / "scripts" / script)],
                          capture_output=True, text=True)


class PackCopy(unittest.TestCase):
    def setUp(self):
        self.tmp = pathlib.Path(tempfile.mkdtemp(prefix="hunter-pack-"))
        self.pack = self.tmp / "pack"
        shutil.copytree(ROOT, self.pack,
                        ignore=shutil.ignore_patterns(".git", "__pycache__"))

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def mutate(self, rel, old, new):
        p = self.pack / rel
        text = p.read_text(encoding="utf-8")
        assert old in text, f"{old!r} not in {rel}"
        p.write_text(text.replace(old, new, 1), encoding="utf-8")


class TestCleanPack(PackCopy):
    def test_validator_passes(self):
        r = run("validate-pack.py", self.pack)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertIn("skills: 9", r.stdout)

    def test_eval_passes(self):
        r = run("eval-pack.py", self.pack)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertIn("OK: all eval checks pass", r.stdout)

    def test_eval_json(self):
        r = subprocess.run(
            [sys.executable, str(self.pack / "scripts/eval-pack.py"), "--json"],
            capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertIn('"skill_count": 9', r.stdout)

    def test_eval_unknown_flag(self):
        r = subprocess.run(
            [sys.executable, str(self.pack / "scripts/eval-pack.py"), "--bogus"],
            capture_output=True, text=True)
        self.assertEqual(r.returncode, 2)


class TestDeliberateFailures(PackCopy):
    def test_bad_yaml_frontmatter_fails(self):
        self.mutate("skills/hunter-scope/SKILL.md",
                    "description: Authorization",
                    "description: Note: Authorization")
        r = run("validate-pack.py", self.pack)
        self.assertEqual(r.returncode, 1, r.stdout)

    def test_missing_skill_fails(self):
        shutil.rmtree(self.pack / "skills/hunter-fuzz")
        r = run("validate-pack.py", self.pack)
        self.assertEqual(r.returncode, 1, r.stdout)
        self.assertIn("skill set mismatch", r.stdout)

    def test_extra_frontmatter_key_fails(self):
        self.mutate("skills/hunter-recon/SKILL.md",
                    "name: hunter-recon",
                    "name: hunter-recon\nowner: someone")
        r = run("validate-pack.py", self.pack)
        self.assertEqual(r.returncode, 1, r.stdout)

    def test_secret_pattern_fails(self):
        p = self.pack / "skills/hunter-hunt/SKILL.md"
        p.write_text(p.read_text(encoding="utf-8") +
                     "\nkey: ghp_" + "A" * 24 + "\n", encoding="utf-8")
        r = run("validate-pack.py", self.pack)
        self.assertEqual(r.returncode, 1, r.stdout)

    def test_broken_link_fails(self):
        self.mutate("README.md", "[FAQ.md](FAQ.md)", "[FAQ.md](NOPE.md)")
        r = run("validate-pack.py", self.pack)
        self.assertEqual(r.returncode, 1, r.stdout)

    def test_placeholder_fails(self):
        p = self.pack / "FAQ.md"
        p.write_text(p.read_text(encoding="utf-8") + "\nTODO later\n",
                     encoding="utf-8")
        r = run("validate-pack.py", self.pack)
        self.assertEqual(r.returncode, 1, r.stdout)

    def test_missing_template_fails(self):
        (self.pack / "templates/report.md").unlink()
        r = run("validate-pack.py", self.pack)
        self.assertEqual(r.returncode, 1, r.stdout)

    def test_duplicate_trigger_fails_eval(self):
        self.mutate("skills/hunter-recon/SKILL.md",
                    '"recon"', '"bug hunter"')
        r = run("eval-pack.py", self.pack)
        self.assertEqual(r.returncode, 1, r.stdout)
        self.assertIn("claimed by", r.stdout)

    def test_version_mismatch_fails_eval(self):
        self.mutate("CHANGELOG.md", "## 0.1.0", "## 0.2.0")
        r = run("eval-pack.py", self.pack)
        self.assertEqual(r.returncode, 1, r.stdout)
        self.assertIn("version mismatch", r.stdout)


if __name__ == "__main__":
    unittest.main(verbosity=2)
