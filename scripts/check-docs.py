from pathlib import Path
import re
import xml.etree.ElementTree as ET

root = Path(__file__).resolve().parents[1]
errors = []
for file in [*root.glob("*.md"), *(root / "docs").rglob("*.md")]:
    text = file.read_text(encoding="utf-8")
    for groups in re.findall(r'(?:href|src)="([^"\n]+)"|\]\(([^)\n]+)\)', text):
        target = next(value for value in groups if value).strip("<>")
        if target.startswith(("https://", "http://", "#", "mailto:")):
            continue
        if not (file.parent / target.split("#", 1)[0]).exists():
            errors.append(f"{file.relative_to(root)}: missing {target}")
for file in (root / "docs" / "badges").glob("*.svg"):
    ET.fromstring(file.read_text(encoding="utf-8"))
if errors:
    raise SystemExit("\n".join(errors))
print("Documentation links and SVG badges are valid.")
