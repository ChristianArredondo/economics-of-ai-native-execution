"""Check that GLOSSARY.md quotes the essays accurately. Run with Python 3.10+.

Each source line in the glossary ("— [Essay …](essays/…md#anchor)") credits the
quotations and display equations above it, back to the previous source line.
Every link on a source line must point to an existing file and heading, and every
quoted line and equation must appear word for word inside one of the linked
sections. A link without an anchor stands for the whole essay.
"""
from pathlib import Path
import re, sys
root = Path(__file__).resolve().parents[1]
glossary = (root/'GLOSSARY.md').read_text(encoding='utf8')

def norm(text):
    return re.sub(r'\s+', ' ', text).strip()

def slug(heading):
    s = heading.strip().lower()
    s = re.sub(r'[^\w\- ]', '', s)
    return s.replace(' ', '-')

def sections(path):
    """Map each GitHub heading anchor in a file to the text of its section."""
    lines = path.read_text(encoding='utf8').splitlines()
    heads, seen, fence = [], {}, False
    for i, line in enumerate(lines):
        if line.startswith('```'):
            fence = not fence
        m = None if fence else re.match(r'(#{1,6}) (.+)', line)
        if m:
            base = slug(m[2]); n = seen.get(base, 0); seen[base] = n + 1
            heads.append((i, len(m[1]), base if n == 0 else f'{base}-{n}'))
    out = {}
    for k, (i, level, anchor) in enumerate(heads):
        end = next((j for j, lv, _ in heads[k+1:] if lv <= level), len(lines))
        out[anchor] = norm('\n'.join(lines[i:end]))
    return out, norm('\n'.join(lines))

problems, quotes, cache, checked = [], [], {}, 0
lines = glossary.splitlines()
i = 0
while i < len(lines):
    line = lines[i]
    if line.startswith('$$'):
        j = i + 1
        while j < len(lines) and not lines[j].startswith('$$'):
            j += 1
        quotes.append(('equation', norm(' '.join(lines[i+1:j])), i + 1))
        i = j + 1; continue
    if line.startswith('>'):
        text = re.sub(r'^-\s+', '', line[1:].strip())
        if text:
            quotes.append(('quote', norm(text), i + 1))
    elif line.startswith('— ') or line.startswith('## '):
        links = re.findall(r'\]\((essays/[^)#\s]+)(?:#([^)\s]+))?\)', line) if line.startswith('— ') else []
        if quotes and not links:
            problems.append(f'line {quotes[0][2]}: quotation has no source link below it')
        targets = []
        for path, anchor in links:
            if path not in cache:
                if not (root/path).is_file():
                    problems.append(f'line {i+1}: missing file {path}'); continue
                cache[path] = sections(root/path)
            heads, whole = cache[path]
            if anchor and anchor not in heads:
                problems.append(f'line {i+1}: no heading #{anchor} in {path}'); continue
            targets.append(heads[anchor] if anchor else whole)
        for kind, text, n in quotes if targets else []:
            checked += 1
            if not any(text in t for t in targets):
                problems.append(f'line {n}: {kind} not found in its linked section: {text[:80]}')
        quotes = []
    i += 1
if quotes:
    problems.append(f'line {quotes[0][2]}: quotation has no source link below it')
if problems:
    sys.exit('\n'.join(problems))
print(f'Glossary verified: {checked} quotations and equations match their linked sections')
