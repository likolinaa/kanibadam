"""Каталог фасованного товара: стили в site.css и блок на русской главной.
Запуск после pages.py: python3 src/build_catalog.py"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import catalog
ROOT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'dist')
A, B = '/*catalog*/', '/*/catalog*/'
EXTRA = '.catrows+section{padding-top:0}#catalog.after{padding-top:0}'

def put(s, a, b, body, anchor_before=None, at_end=False):
    blk = a + body + b
    if a in s:
        return re.sub(re.escape(a) + '.*?' + re.escape(b), lambda m: blk, s, flags=re.S)
    if at_end: return s.rstrip('\n') + '\n' + blk + '\n'
    assert s.count(anchor_before) == 1, anchor_before
    return s.replace(anchor_before, blk + anchor_before)

# 1. общие стили
p = os.path.join(ROOT, 'css', 'site.css'); s = open(p, encoding='utf8').read()
open(p, 'w', encoding='utf8').write(put(s, A, B, catalog.CSS + catalog.CSS_ROWS + EXTRA, at_end=True))

# 2. русская главная: стили в <style>, блок после «Что отгружаем»
p = os.path.join(ROOT, 'index.html'); s = open(p, encoding='utf8').read()
s = put(s, A, B, catalog.CSS + '#catalog{padding-top:0}', anchor_before='</style>')
s = put(s, '<!--catalog-->\n', '<!--/catalog-->\n', catalog.section('ru'), anchor_before='<div class="tick"')
open(p, 'w', encoding='utf8').write(s)
print('catalog ok')
