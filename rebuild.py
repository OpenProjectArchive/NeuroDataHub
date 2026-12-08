import json
from pathlib import Path

root = Path(__file__).resolve().parent
data = json.loads((root / 'catalog.json').read_text(encoding='utf-8'))
payload = json.dumps(data, ensure_ascii=False).replace('</', '<\\/')
template = (root / 'template.html').read_text(encoding='utf-8')
if template.count('__CATALOG_JSON__') != 1:
    raise ValueError('Expected exactly one catalog placeholder')
(root / 'index.html').write_text(template.replace('__CATALOG_JSON__', payload), encoding='utf-8')
print('Rebuilt index.html')
