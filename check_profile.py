"""Verify portfolio navigation without making network requests."""
import re
from pathlib import Path

home = Path(__file__).resolve().parent
text = (home / "README.md").read_text(encoding="utf-8")
links = re.findall(r"\]\((cases/[^)]+)\)", text)
pages = {str(p.relative_to(home)) for p in (home / "cases").glob("*.md")}
if not pages or set(links) != pages or len(links) != len(pages):
    raise SystemExit("Link each case study exactly once")
for name in links:
    body = (home / name).read_text(encoding="utf-8")
    if not body.startswith("# ") or body.count("```") % 2:
        raise SystemExit(f"Check heading or code fence in {name}")
print(f"Verified {len(links)} case studies")
