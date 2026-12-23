"""Check names against a public Adport checkout without loading any of its code."""
import json
import re
import sys
from pathlib import Path

packages = Path(sys.argv[1]) / "packages"
catalog = json.loads((packages / "mcp/test/fixtures/connected-tool-catalog.json").read_text())
known = {item["name"] for item in catalog}
# These tools only appear on certain surfaces or have no rendered result.
for filename in ("core/src/tools/capabilities.ts", "core/src/tools/monitoring.ts",
                 "google/src/negative-keywords.ts", "linkedin/src/reporting.ts"):
    known.update(re.findall(r"(?:name: |write\()'([a-z_]+)'", (packages / filename).read_text()))

tools = set()
for page in Path("skills/ads-autopilot").rglob("*.md"):
    tools.update(re.findall(r"`(report|(?:google|meta|microsoft|linkedin|openai|tiktok|accounts|capabilities|audit|alerts?|scheduled)_[a-z0-9_]+)`", page.read_text()))
if len(tools) < 20 or tools - known:
    sys.exit(f"Check the {len(tools)} extracted tools. Unknown names: {sorted(tools - known)}")
print(f"Verified {len(tools)} tool names against Adport")
