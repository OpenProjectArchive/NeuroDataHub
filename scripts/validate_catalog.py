"""Validate catalog structure and references without downloading source data."""
import json
from pathlib import Path
from urllib.parse import urlsplit

root = Path(__file__).resolve().parents[1]
data = json.loads((root / 'catalog.json').read_text(encoding='utf-8'))

def require(condition, message):
    if not condition:
        raise ValueError(message)

def valid_url(value):
    require(isinstance(value, str), 'URL must be a string')
    parsed = urlsplit(value)
    require(parsed.scheme in ('http', 'https') and bool(parsed.netloc), f'Invalid source URL: {value}')

ids = set()
for section in ('datasets', 'benchmarks', 'models', 'repositories', 'usage'):
    require(isinstance(data.get(section), list), f'{section} must be an array')

for item in data['datasets']:
    for field in ('id', 'name', 'category', 'description', 'url', 'access', 'license', 'scale', 'status'):
        require(isinstance(item.get(field), str), f'Missing or invalid dataset field: {field}')
    require(bool(item['id']) and item['id'] not in ids, f'Duplicate or empty dataset ID: {item["id"]}')
    ids.add(item['id'])
    require(bool(item['name']), 'Dataset name is empty')
    require(isinstance(item.get('modalities'), list) and bool(item['modalities']), f'Missing modalities: {item["id"]}')
    require(all(isinstance(m, str) and m for m in item['modalities']), f'Invalid modality: {item["id"]}')
    valid_url(item['url'])

for section in ('benchmarks', 'models', 'repositories'):
    for item in data[section]:
        for field in ('name', 'modalities', 'description', 'url'):
            require(isinstance(item.get(field), str) and bool(item[field]), f'Invalid {section} field: {field}')
        valid_url(item['url'])

for record in data['usage']:
    require(record.get('dataset_id') in ids, 'Usage references an unknown dataset')
    require(isinstance(record.get('model'), str) and bool(record['model']), 'Usage is missing model')
    require(record.get('role') in ('Pre-training', 'Downstream'), 'Invalid model usage role')
    valid_url(record.get('source_url'))

print(f'Catalog valid: {len(ids)} datasets, {len(data["usage"])} model usage records')
