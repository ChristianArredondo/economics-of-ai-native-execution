"""Compare the local edition with its original import. Run with Python 3.10+."""
from pathlib import Path
import hashlib, json, re
root = Path(__file__).resolve().parents[1]
def read(name):
    return json.loads((root/name).read_text(encoding='utf8'))
docs = read('catalog.json')['documents']
manifest = read('import-sha256.json')
if [d['id'] for d in docs] != [f'{i:02}' for i in range(1,11)] + ['A']:
    raise SystemExit('Unexpected document order')
seen = {'field-guides/outcome-review.md'}
for doc in docs:
    path = root/doc['path']
    seen.add(doc['path'])
    body = path.read_text(encoding='utf8')
    images = re.findall(r'!\[.*?\]\((.*?)\)',body)
    if images != doc['figures'] or body.splitlines()[0].lstrip('# ') != doc['title']:
        raise SystemExit(f'Catalog mismatch {path}')
    for link in images:
        img = path.parent/link
        if img.read_bytes()[8:12] != b'WEBP':
            raise SystemExit(f'Unexpected image {img}')
        seen.add(str(img.relative_to(root)))
    cover = doc['cover']
    expected = 'brand/covers/plate-' + doc['id'].lower() + '.webp'
    if cover['path'] != expected or not cover['alt'] or (root/expected).read_bytes()[8:12] != b'WEBP':
        raise SystemExit(f'Invalid cover for {path}')
    seen.add(expected)
seen.update(str(f.relative_to(root)) for f in (root/'brand/kit').rglob('*') if f.is_file())
seen.add('brand/README.md')
if seen != set(manifest):
    raise SystemExit('Unreferenced or missing import entries')
for name,digest in manifest.items():
    if hashlib.sha256((root/name).read_bytes()).hexdigest() != digest:
        raise SystemExit(f'Changed since import: {name}')
print('Import verified:',len(docs),'documents,',sum(len(d['figures']) for d in docs),'figures, 11 covers, brand kit, 1 field guide')
