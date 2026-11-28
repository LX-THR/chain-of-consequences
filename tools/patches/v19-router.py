"""Одноразово: роутер на несколько разделов + таблица стран (код берётся из файла)."""
import sys

app, block = sys.argv[1], sys.argv[2]
s = open(app, encoding='utf-8').read()
new = open(block, encoding='utf-8').read()
old_rt = """  try { $$('.view[data-section="phone"]').forEach(function (v) {"""
assert s.count(old_rt) == 1
s = s.replace(old_rt, """  try { $$('.view[data-section]:not([data-section="home"])').forEach(function (v) {""")
start = s.index('  /* ── маршруты ── */')
end = s.index("  window.addEventListener('hashchange'")
s = s[:start] + new + s[end:]
open(app, 'w', encoding='utf-8').write(s)
print('ok')
