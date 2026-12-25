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

catalog = home / "PROJECTS.md"
if "](PROJECTS.md)" not in text or not catalog.is_file():
    raise SystemExit("Link the project index from the profile")
index = catalog.read_text(encoding="utf-8")
project = re.compile(r"\]\(https://github\.com/cajacobs198-lang/([\w.-]+)\)")
featured = project.findall(text.split("## Selected projects", 1)[-1].split("\n## ", 1)[0])
if not featured or len(featured) != len(set(featured)):
    raise SystemExit("Check selected projects for missing or repeated links")
missing = set(featured) - set(project.findall(index))
if missing:
    raise SystemExit(f"Add selected projects to the index: {sorted(missing)}")
print(f"Verified {len(featured)} selected projects in the index")
