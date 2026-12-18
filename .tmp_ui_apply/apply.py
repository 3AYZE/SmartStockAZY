import json, pathlib, sys
root = pathlib.Path('.')
p = root / 'app.js'
text = p.read_text(encoding='utf-8')
edits = json.loads((root / '.tmp_ui_apply' / 'edits.json').read_text(encoding='utf-8'))
for old, new in edits:
    n = text.count(old)
    if n != 1:
        sys.exit(f'anchor count {n}: {old[:70]!r}')
    text = text.replace(old, new, 1)
p.write_text(text, encoding='utf-8')
print('app.js bytes', len(text.encode('utf-8')))
