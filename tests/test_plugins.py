"""Offline checks for the two marketplaces and the shared skill."""

import json
from pathlib import Path
import re
import unittest


ROOT = Path(__file__).resolve().parents[1]


def read_json(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))


class PluginPackaging(unittest.TestCase):
    def test_marketplaces_resolve_to_the_same_skill(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        for host, folder in (("claude", ".claude-plugin"), ("codex", ".agents/plugins")):
            with self.subTest(host=host):
                market = read_json(f"{folder}/marketplace.json")
                entry, = market["plugins"]
                source = entry["source"]
                if host == "codex":
                    self.assertEqual(source["source"], "local")
                    source = source["path"]
                self.assertTrue(source.startswith("./"))
                base = (ROOT / source).resolve()
                self.assertEqual(base, ROOT)
                plugin = read_json(base / f".{host}-plugin/plugin.json")
                self.assertEqual(plugin["name"], entry["name"])
                selector = f"{entry['name']}@{market['name']}"
                action = "install" if host == "claude" else "add"
                self.assertIn(f"{host} plugin {action} {selector}", readme)
                skills = base / plugin.get("skills", "skills")
                skill, = skills.glob("*/SKILL.md")
                self.assertEqual(skill.resolve(), ROOT / "skills/natural-writing/SKILL.md")
                header = skill.read_text(encoding="utf-8").split("---", 2)[1]
                self.assertIn("name: natural-writing", header.splitlines())
                version = re.search(r'(?m)^  version: "([^"]+)"$', header)
                self.assertEqual(plugin["version"], version.group(1))

    def test_launcher_art_is_bundled(self):
        claude = read_json(".claude-plugin/plugin.json")
        interface = read_json(".codex-plugin/plugin.json")["interface"]
        for key in ("composerIcon", "logo"):
            self.assertEqual(interface[key], claude["icon"])
        icon = (ROOT / claude["icon"]).resolve()
        self.assertIn(ROOT, icon.parents)
        data = icon.read_bytes()
        self.assertTrue(data.startswith(b"\x89PNG\r\n\x1a\n"))
        width = int.from_bytes(data[16:20], "big")
        self.assertEqual(width, int.from_bytes(data[20:24], "big"))
        self.assertTrue(512 <= width <= 2048)
        self.assertLess(len(data), 2 * 1024 * 1024)
