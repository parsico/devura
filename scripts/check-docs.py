from pathlib import Path
import re
import json
import xml.etree.ElementTree as ET

root = Path(__file__).resolve().parents[1]
errors = []
version = json.loads((root / "package.json").read_text(encoding="utf-8"))["version"]
for file in [*root.glob("*.md"), *(root / "docs").rglob("*.md")]:
    text = file.read_text(encoding="utf-8")
    if file.name in ("README.md", "README.fa.md") and file.parent == root:
        for linked_version in re.findall(r'/releases/download/v([^/]+)/', text):
            if linked_version != version and not (linked_version == '4.0.3' and '-linux-' in text):
                errors.append(f"{file.name}: download version {linked_version} differs from {version}")
    for groups in re.findall(r'(?:href|src)="([^"\n]+)"|\]\(([^)\n]+)\)', text):
        target = next(value for value in groups if value).strip("<>")
        if target.startswith(("https://", "http://", "#", "mailto:")):
            continue
        if not (file.parent / target.split("#", 1)[0]).exists():
            errors.append(f"{file.relative_to(root)}: missing {target}")
for file in (root / "docs" / "badges").glob("*.svg"):
    text = file.read_text(encoding="utf-8")
    ET.fromstring(text)
    for badge_version in re.findall(r'v(\d+\.\d+\.\d+)', text):
        if badge_version != version and not (file.name.startswith('linux') and badge_version == '4.0.3'):
            errors.append(f"{file.name}: badge version {badge_version} differs from {version}")
if errors:
    raise SystemExit("\n".join(errors))
print("Documentation links and SVG badges are valid.")
