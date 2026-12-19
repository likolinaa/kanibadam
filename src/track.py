"""Вставляет во все страницы dist учёт заявок и Vercel Web Analytics.

Учёт заявок: клик по ссылке WhatsApp (wa.me), почте (mailto:) или телефону (tel:)
уходит событием в GA (whatsapp_click, email_click, phone_click) и целью в Метрику 115136294
с тем же именем. Так видно, сколько людей не только зашли, но и написали.
Vercel Web Analytics: счётчик без куки, видит и тех, у кого GA и Метрика заблокированы.

Повторный запуск ничего не дублирует. Запуск после сборки страниц, перед bust.py:
  python3 src/track.py"""
import os

ROOT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'dist')
ANCHOR = "gtag('config','G-7915JS7EK1');</script>"
MARK = '<!-- track:leads -->'
SNIPPET = MARK + (
    '<script>document.addEventListener("click",function(e){'
    'var a=e.target.closest&&e.target.closest("a[href]");if(!a)return;'
    'var h=a.getAttribute("href")||"";'
    'var ev=h.indexOf("wa.me/")>-1?"whatsapp_click":h.indexOf("mailto:")===0?"email_click":h.indexOf("tel:")===0?"phone_click":"";'
    'if(!ev)return;'
    'if(window.gtag)gtag("event",ev,{link_url:h.slice(0,100)});'
    'if(window.ym)ym(115136294,"reachGoal",ev);'
    '},true);</script>'
    '<script defer src="/_vercel/insights/script.js"></script>'
)

done = skipped = 0
for dp, _, fs in os.walk(ROOT):
    for f in fs:
        if not f.endswith('.html'):
            continue
        p = os.path.join(dp, f)
        s = open(p, encoding='utf8').read()
        if MARK in s or ANCHOR not in s:
            skipped += 1
            continue
        open(p, 'w', encoding='utf8').write(s.replace(ANCHOR, ANCHOR + '\n' + SNIPPET, 1))
        done += 1
print('pages updated:', done, 'skipped:', skipped)
