from pathlib import Path
import json,re,xml.etree.ElementTree as ET
root=Path(__file__).resolve().parents[1]
version=json.loads((root/'package.json').read_text(encoding='utf-8'))['version']
catalog=json.loads((root/'docs/releases.json').read_text(encoding='utf-8'))
allowed={version,*[item['version'] for item in catalog['targets'].values()]}
errors=[]
for file in [*root.glob('*.md'),*(root/'docs').rglob('*.md')]:
 text=file.read_text(encoding='utf-8')
 if file.parent==root and file.name in ('README.md','README.fa.md'):
  for value in re.findall(r'/releases/download/v([^/]+)/',text):
   if value not in allowed:errors.append(str(file)+': undocumented release '+value)
 for groups in re.findall(r'(?:href|src)="([^"\n]+)"|\]\(([^)\n]+)\)',text):
  link=next(x for x in groups if x).strip('<>')
  if not link.startswith(('https://','http://','#','mailto:')) and not (file.parent/link.split('#',1)[0]).exists():errors.append(str(file)+': missing '+link)
for file in (root/'docs/badges').glob('*.svg'):
 ET.fromstring(file.read_text(encoding='utf-8'))
 for value in re.findall(r'v(\d+\.\d+\.\d+)',file.read_text(encoding='utf-8')):
  if value not in allowed:errors.append(str(file)+': undocumented badge version '+value)
if errors:raise SystemExit('\n'.join(errors))
print('Public download documentation is valid.')
