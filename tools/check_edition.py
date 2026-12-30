"""Check the current edition against the baseline import. Run with Python 3.10+.

import-sha256.json records the baseline edition and is never refreshed.
tools/check_import.py verifies that baseline only. This check verifies the
current edition: every imported file must match its baseline checksum after
the series rename recorded in edition.json is reversed, unless the file is
listed in edition.json "revised_since_import" (each listed revision should
have a CHANGELOG entry). Files listed in "removed_since_import" were deleted on
purpose and must stay absent. Files in "moved_since_import" (old path: new path)
must be absent at the old path and byte-for-byte unchanged at the new one.
"""
from pathlib import Path
import hashlib, json, sys
root = Path(__file__).resolve().parents[1]
edition = json.loads((root/'edition.json').read_text(encoding='utf8'))
manifest = json.loads((root/'import-sha256.json').read_text(encoding='utf8'))
new, old = edition['series_title'], edition['baseline_series_title']
renamed = tuple(edition['renamed_paths'])
revised = set(edition['revised_since_import'])
removed = set(edition.get('removed_since_import', []))
moved = edition.get('moved_since_import', {})
if not new.strip() or '\n' in new:
    sys.exit('series_title must be a single nonempty line')
problems = []
for name, digest in manifest.items():
    path = root/name
    if name in moved:
        if path.exists():
            problems.append(f'declared moved but still present: {name}')
        path = root/moved[name]
        if not path.is_file():
            problems.append(f'missing moved file: {moved[name]} (from {name})'); continue
        if hashlib.sha256(path.read_bytes()).hexdigest() != digest:
            problems.append(f'moved file changed: {moved[name]} (from {name})')
        continue
    if name in removed:
        if path.exists():
            problems.append(f'declared removed but still present: {name}')
        continue
    if not path.is_file():
        problems.append(f'missing: {name}'); continue
    data = path.read_bytes()
    if name.endswith('.md') and name.startswith(renamed):
        text = data.decode('utf8')
        if old in text and new != old:
            problems.append(f'old series title still present: {name}')
        data = text.replace(new, old).encode('utf8')
    if hashlib.sha256(data).hexdigest() != digest and name not in revised:
        problems.append(f'changed beyond the series rename: {name}')
for name in sorted(revised - set(manifest)):
    problems.append(f'revised_since_import lists unknown file: {name}')
for name in sorted(removed - set(manifest)):
    problems.append(f'removed_since_import lists unknown file: {name}')
for name in sorted(revised & removed):
    problems.append(f'listed as both revised and removed: {name}')
for name in sorted(set(moved) - set(manifest)):
    problems.append(f'moved_since_import lists unknown file: {name}')
for name in sorted(set(moved) & (revised | removed)):
    problems.append(f'listed as moved and also revised or removed: {name}')
if problems:
    sys.exit('\n'.join(problems))
print(f'Edition verified: {len(manifest) - len(removed)} imported files match the baseline '
      f'apart from the series title "{new}" ({len(revised)} declared revisions, '
      f'{len(moved)} declared moves, {len(removed)} declared removals)')
