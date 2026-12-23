import json
import re
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills/ads-autopilot"


class Package(unittest.TestCase):
    def test_manifests_and_links(self):
        plugin = json.loads((ROOT / ".claude-plugin/plugin.json").read_text())
        market = json.loads((ROOT / ".claude-plugin/marketplace.json").read_text())
        self.assertEqual(market["plugins"][0]["source"], "./")
        self.assertEqual(market["plugins"][0]["name"], plugin["name"])
        _, header, body = (SKILL / "SKILL.md").read_text().split("---\n", 2)
        self.assertIn("name: " + plugin["name"], header)
        self.assertIn('version: "' + plugin["version"] + '"', header)
        for key, limit in (("description", 1024), ("compatibility", 500)):
            self.assertLessEqual(len(re.search(rf"^{key}: (.+)$", header, re.M)[1]), limit)
        self.assertLess(len(body.splitlines()), 500)
        for file in (SKILL / "references").glob("*.md"):
            self.assertIn(f"(references/{file.name})", body)
        for file in [ROOT / "README.md", *SKILL.rglob("*.md")]:
            for link in re.findall(r"\]\(([^)]+)\)", file.read_text()):
                if not link.startswith("https://"):
                    self.assertTrue((file.parent / link.split("#")[0]).exists(), link)

    def test_readme_example(self):
        data = subprocess.check_output([
            sys.executable, SKILL / "scripts/search_terms.py", "examples/search-terms.csv",
            "--keywords", "examples/keywords.txt", "--campaign", "CRM"
        ], cwd=ROOT)
        first = json.loads(data)["review"][0]
        self.assertEqual((first["phrase"], first["cost"], first["blocks_keywords"]),
                         ("free", 222, ["free crm trial"]))
