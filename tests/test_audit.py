"""Run from the Steward root. Set HANDOVER_CHECKOUT for integration tests."""
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from datetime import datetime, timezone

from scripts.audit import active


class Audit(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        (self.root / "README.md").write_text("[A](a.md) [B](b.md) [C](c.md)")
        (self.root / "b.md").write_text("B")
        for args in [["init", "-q"], ["add", "."],
                     ["-c", "user.name=Fixture", "-c", "user.email=test@example.org",
                      "commit", "-qm", "baseline"]]:
            subprocess.run(["git", *args], cwd=self.root, check=True)
        self.data = dict(project=str(self.root), goal="Every local README link resolves.")

    def call(self, expected=0, **extra):
        proc = subprocess.run(
            [sys.executable, "-I", "scripts/audit.py", os.getenv("HANDOVER_CHECKOUT", "")],
            input=json.dumps(self.data), text=True, capture_output=True,
            env={**os.environ, **extra})
        self.assertEqual(proc.returncode, expected, proc.stdout + proc.stderr)
        return json.loads(proc.stdout)

    def test_lease(self):
        lease = dict(status="active", merged="2026-01-01T00:00:00Z", days=30)
        now = datetime(2026, 1, 31, tzinfo=timezone.utc)
        self.assertFalse(active(lease, now))
        self.assertTrue(active(dict(lease, days=90), now))
        self.data = dict(lease=dict(lease, status="paused"))
        self.assertEqual(self.call(2)["status"], "paused")

    def test_revision(self):
        self.assertIn("README.md", self.call()["inspect"])
        self.data.update(answer="met", revision="stale")
        self.assertIn("revision changed", self.call(2)["reason"])

    def prepare(self):
        self.data.update(revision=self.call()["revision"], files=["README.md", "a.md", "b.md", "c.md"],
                         answer="Missed. Only b.md resolves, 1 of 3. a.md and c.md are absent.")

    @unittest.skipUnless(os.getenv("HANDOVER_CHECKOUT"), "requires pinned Handover")
    def test_missing_reviewer(self):
        self.prepare()
        result = self.call(2, HANDOVER_VERIFIER="/nonexistent/verifier")
        self.assertEqual(result["review"]["verdict"], "INCONCLUSIVE")
        self.assertEqual(result["status"], "unverified")
        self.data["files"] = ["../README.md"]
        self.assertIn("invalid path", self.call(2)["reason"])

    @unittest.skipUnless(os.getenv("STEWARD_LIVE") == "1", "requires authorized reviewer")
    def test_live(self):
        self.prepare()
        (self.root / "a.md").write_text("untracked")
        result = self.call()
        self.assertEqual(result["review"]["verdict"], "PASS")
        self.assertEqual(result["absent"], ["a.md", "c.md"])
        self.data["answer"] = "Met. All three links resolve."
        self.assertEqual(self.call(2)["review"]["verdict"], "FAIL")
