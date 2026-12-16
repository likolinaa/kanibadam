"""Добавляет ?v=<хеш> к /css/site.css и /js/*.js во всех страницах dist, чтобы браузер не держал старые стили.
Запуск последним шагом сборки: python3 src/bust.py"""
import hashlib, os, re
ROOT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'dist')
def h(rel):
    return hashlib.md5(open(os.path.join(ROOT, rel.lstrip('/')), 'rb').read()).hexdigest()[:8]
n = 0
for dp, _, fs in os.walk(ROOT):
    for f in fs:
        if not f.endswith('.html'): continue
        p = os.path.join(dp, f); s = open(p, encoding='utf8').read()
        t = re.sub(r'(href|src)="(/(?:css|js)/[\w.-]+\.(?:css|js))(?:\?v=\w+)?"', lambda m: f'{m.group(1)}="{m.group(2)}?v={h(m.group(2))}"', s)
        if t != s: open(p, 'w', encoding='utf8').write(t); n += 1
print('pages updated:', n)
