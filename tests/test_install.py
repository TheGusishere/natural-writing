"""Offline checks of the source installer, installed CLI and MCP tool."""

import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]


class Setup(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        scratch = tempfile.TemporaryDirectory()
        cls.addClassCleanup(scratch.cleanup)
        cls.base = Path(scratch.name).resolve()
        cls.kit = ROOT / "scripts"
        cls.paths = {}
        for host, folder in [("claude", ".claude"), ("copilot", ".github")]:
            project = cls.base / (host + " sample")
            project.mkdir()
            cls.install(host, project, "--apply")
            cls.paths[host] = project / folder / "skills/natural-writing"

    @classmethod
    def install(cls, host, project, *args, check=True):
        return subprocess.run(
            [
                sys.executable,
                "-B",
                "install_skill.py",
                "--host",
                host,
                "--project",
                str(project),
                *args,
            ],
            cwd=cls.kit,
            capture_output=True,
            text=True,
            check=check,
            timeout=10,
        )

    def test_installed_checker_accepts_an_exact_draft(self):
        for host, path in self.paths.items():
            with self.subTest(host=host):
                p = subprocess.run(
                    [sys.executable, "-B", "scripts/delivery.py"],
                    cwd=path,
                    input=json.dumps(
                        dict(
                            candidate="Gates open at six.\nKeep your pass.",
                            min_words=7,
                            max_words=7,
                            required=["at six."],
                            standalone=["Keep your pass."],
                        )
                    ),
                    capture_output=True,
                    text=True,
                    timeout=10,
                )
                self.assertEqual(p.returncode, 0, p.stderr)
                self.assertEqual(
                    json.loads(p.stdout),
                    dict(words=7, issues=[], semantic_review_required=True),
                )

    def test_documented_local_tool_handles_a_real_repair(self):
        for host, path in self.paths.items():
            with self.subTest(host=host):
                md = (path / "SKILL.md").read_text()
                self.assertIn("check_delivery", md)
                self.assertIn("scripts/delivery.py", md)
                request = dict(
                    candidate="Pasa hoy. Trae tu pase.", standalone=["Trae tu pase."]
                )
                messages = [
                    (
                        "initialize",
                        dict(
                            protocolVersion="2025-06-18",
                            capabilities={},
                            clientInfo=dict(name="offline", version="1"),
                        ),
                    ),
                    ("tools/list", {}),
                    ("tools/call", dict(name="check_delivery", arguments=request)),
                ]
                body = (
                    "\n".join(
                        json.dumps(dict(jsonrpc="2.0", id=i, method=m, params=a))
                        for i, (m, a) in enumerate(messages)
                    )
                    + "\n"
                )
                p = subprocess.run(
                    [sys.executable, "-B", "scripts/delivery_stdio.py"],
                    input=body,
                    cwd=path,
                    text=True,
                    capture_output=True,
                    timeout=10,
                )
                self.assertEqual(p.returncode, 0, p.stderr)
                init, listing, reply = map(json.loads, p.stdout.splitlines())
                self.assertEqual([x["id"] for x in (init, listing, reply)], [0, 1, 2])
                self.assertEqual(
                    [t["name"] for t in listing["result"]["tools"]], ["check_delivery"]
                )
                review = json.loads(reply["result"]["content"][0]["text"])
                self.assertEqual(review["preview"], "Pasa hoy.\nTrae tu pase.")
                self.assertTrue(review["issues"])
                self.assertEqual(review["remaining"], [])

    def check_copy(self, payload, expected):
        p = subprocess.run(
            [sys.executable, "-B", "scripts/delivery.py"],
            cwd=self.paths["copilot"],
            input=json.dumps(payload),
            capture_output=True,
            text=True,
            timeout=10,
        )
        self.assertEqual(p.returncode, expected, p.stderr)
        return json.loads(p.stdout)

    def test_quotation_includes_its_original_punctuation(self):
        result = self.check_copy(
            dict(candidate="“We can go,” I said.", required=["“We can go.”"]), 1
        )
        self.assertIn("restore exact phrase 1", result["issues"])
        self.assertNotIn("preview", result)
        self.check_copy(
            dict(candidate="I said, “We can go.”", required=["“We can go.”"]), 0
        )

    def test_preview_retains_unresolved_length_failure(self):
        row = self.check_copy(
            dict(
                candidate="Please wait. Boarding soon.",
                min_words=6,
                standalone=["Boarding soon."],
            ),
            1,
        )
        self.assertEqual(row["preview"], "Please wait.\nBoarding soon.")
        self.assertEqual(row["remaining"], ["add at least 2 words"])
        self.check_copy(
            dict(
                candidate="Please wait.\nBoarding soon.",
                min_words=6,
                standalone=["Boarding soon."],
            ),
            1,
        )

    def test_invalid_ranges_fail_closed_without_echoing_content(self):
        result = self.check_copy(
            dict(candidate="Sensitive example", min_words=9, max_words=2), 2
        )
        self.assertEqual(result, {"error": "Invalid constraint request"})

    def test_older_project_copy_is_preserved_on_conflict(self):
        project = self.base / "existing project"
        project.mkdir()
        installed = project / ".claude/skills/natural-writing"
        installed.mkdir(parents=True)
        marker = installed / "SKILL.md"
        marker.write_text("Local customizations")
        p = self.install("claude", project, "--apply", check=False)
        self.assertNotEqual(p.returncode, 0)
        self.assertEqual(marker.read_text(), "Local customizations")
        self.assertEqual(list(installed.iterdir()), [marker])


if __name__ == "__main__":
    unittest.main()
