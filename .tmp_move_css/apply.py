from pathlib import Path
import sys

BLOCK = '/* v0.6.1 readability, empty-state and responsive fixes */\n.score-chip.risk.low{background:#17221a;color:#87db94}\n.score-chip.risk.mid{background:#2a2415;color:#e6c56f}\n.score-chip.risk.high{background:#2a1719;color:#f28b8b}\n.chip{background:#18222e;border:1px solid var(--line);color:#c7d5e3;border-radius:999px;padding:6px 11px;font-size:11px;font-weight:600;min-height:30px}\n.chip:hover,.chip:focus-visible{background:#20303f;border-color:#4b6880;color:#fff}\n.quick-chips{display:flex;flex-wrap:wrap;gap:7px;margin-top:12px}\n.empty-action{display:grid;justify-items:center;gap:6px;text-align:center}\n.empty-action b{font-size:13px;color:var(--text)}\n.empty-action p{margin:0;max-width:460px}\n.empty-action .primary{margin-top:6px}\n.warning-list ul{margin:6px 0 0;padding-left:18px;display:grid;gap:3px}\n.warning-list b{color:var(--text)}\n@media(max-width:1180px){\n  .hunter-table-wrap table{min-width:680px}\n  .hunter-table-wrap th:nth-child(3),.hunter-table-wrap td:nth-child(3),\n  .hunter-table-wrap th:nth-child(8),.hunter-table-wrap td:nth-child(8){display:none}\n  .hunter-table-wrap td,.hunter-table-wrap th{padding:10px 9px}\n  .hunter-table-wrap td .company{max-width:150px}\n  .hunter-table-wrap .action-cell{min-width:0}\n  .hunter-table-wrap .action-cell button{padding:6px 8px;font-size:10px}\n}\n'

root = Path('.')
html_path = root / 'index.html'
html = html_path.read_text(encoding='utf-8')
start = html.index('  <style id="ui-polish">\n')
end = html.index('  </style>\n', start) + len('  </style>\n')
html_path.write_text(html[:start] + html[end:], encoding='utf-8')

css_path = root / 'app.css'
css = css_path.read_text(encoding='utf-8')
if BLOCK in css:
    sys.exit('block already present in app.css')
if not css.endswith('\n'):
    css += '\n'
css_path.write_text(css + BLOCK, encoding='utf-8')
print('index.html bytes', html_path.stat().st_size, 'app.css bytes', css_path.stat().st_size)
