# Каталог фасованного товара завода: фото в /img/cat/, снимки 21.12.2026.
# Используют pages.py (страницы товаров и языковые версии) и build_catalog.py (главная).
import html

def esc(s): return html.escape(s, quote=True)

# kind: pack (в пакете), pile (россыпью), close (несколько штук крупно)
SKUS = [
 dict(id='kuraga-boboi', page='kuraga', lab='Зардолуи Бобои бе донак',
      imgs=[('kuraga-boboi-1.webp','pack'),('kuraga-boboi-2.webp','pile'),('kuraga-boboi-3.webp','close')],
      ru=('Курага «Бобои»','Без косточки · пакет 200 г'),
      en=('“Boboi” dried apricots','Pitted · 200 g bag'),
      zh=('“Boboi”去核杏干','去核 · 200克袋装'),
      kk=('Курага «Бобои»','Сүйексіз · 200 г қаптама')),
 dict(id='kuraga-natural', page='kuraga', lab='Зардолуи хушк бе донак',
      imgs=[('kuraga-natural-1.webp','pack'),('kuraga-natural-2.webp','pile')],
      ru=('Курага натуральная','Без косточки · пакет 200 г'),
      en=('Natural dried apricots','Pitted · 200 g bag'),
      zh=('天然去核杏干','去核 · 200克袋装'),
      kk=('Табиғи курага','Сүйексіз · 200 г қаптама')),
 dict(id='kuraga-khurmoi', page='kuraga', lab='Хурмои, зардолуи бе донак',
      imgs=[('kuraga-khurmoi-1.webp','pack'),('kuraga-khurmoi-2.webp','close')],
      ru=('Курага «Хурмои»','Без косточки · пакет 200 г'),
      en=('“Khurmoi” dried apricots','Pitted · 200 g bag'),
      zh=('“Khurmoi”去核杏干','去核 · 200克袋装'),
      kk=('Курага «Хурмои»','Сүйексіз · 200 г қаптама')),
 dict(id='uryuk-mirsanjali', page='uryuk', lab='Зардолуи хушк Мирсанчали',
      imgs=[('uryuk-mirsanjali-1.webp','pack'),('uryuk-mirsanjali-2.webp','pile'),('uryuk-mirsanjali-3.webp','pile')],
      ru=('Урюк «Мирсанджали»','С косточкой · пакет 200 г'),
      en=('“Mirsanjali” uryuk','Unpitted · 200 g bag'),
      zh=('“Mirsanjali”带核杏干','带核 · 200克袋装'),
      kk=('Урюк «Мирсанджали»','Сүйегімен · 200 г қаптама')),
 dict(id='uryuk-boboi', page='uryuk', lab='Зардолуи хушк Бобои',
      imgs=[('uryuk-boboi-1.webp','pack'),('uryuk-boboi-2.webp','pile'),('uryuk-boboi-3.webp','pile'),('uryuk-boboi-4.webp','close')],
      ru=('Урюк «Бобои»','С косточкой · пакет 200 г'),
      en=('“Boboi” uryuk','Unpitted · 200 g bag'),
      zh=('“Boboi”带核杏干','带核 · 200克袋装'),
      kk=('Урюк «Бобои»','Сүйегімен · 200 г қаптама')),
 dict(id='izyum', page='izyum', lab='Мавизи сиёҳ',
      imgs=[('izyum-1.webp','pack'),('izyum-2.webp','pile'),('izyum-3.webp','pile'),('izyum-4.webp','close')],
      ru=('Изюм чёрный','Пакет 200 г'),
      en=('Black raisins','200 g bag'),
      zh=('黑葡萄干','200克袋装'),
      kk=('Қара мейіз','200 г қаптама')),
 dict(id='shipovnik', page='shipovnik', lab='Шиповник',
      imgs=[('shipovnik-1.webp','pack'),('shipovnik-2.webp','pile')],
      ru=('Шиповник','Сушёный, целыми плодами · пакет 200 г'),
      en=('Rose hips','Dried whole · 200 g bag'),
      zh=('玫瑰果干','整果 · 200克袋装'),
      kk=('Итмұрын','Бүтіндей кептірілген · 200 г қаптама')),
 dict(id='kompot', page='kompot', lab='Компот из сухофруктов',
      imgs=[('kompot-1.webp','pack'),('kompot-2.webp','pile'),('kompot-3.webp','pile')],
      ru=('Компот из сухофруктов','Смесь · пакет 300 г'),
      en=('Dried fruit compote mix','Mixed dried fruit · 300 g bag'),
      zh=('什锦干果（煮水用）','混合装 · 300克袋装'),
      kk=('Компотқа арналған кептірілген жемістер','Қоспа · 300 г қаптама')),
 dict(id='mash', page=None, lab='Мош',
      imgs=[('mash-1.webp','pack')],
      ru=('Маш','Пакет 500 г'),
      en=('Mung beans','500 g bag'),
      zh=('绿豆','500克袋装'),
      kk=('Маш','500 г қаптама')),
 dict(id='lobiya', page=None, lab='Лубиёи чашмсиёҳ',
      imgs=[('lobiya-1.webp','pack')],
      ru=('Лобия','Фасоль «чёрный глаз» · пакет 500 г'),
      en=('Black-eyed peas (lobia)','500 g bag'),
      zh=('黑眼豆','500克袋装'),
      kk=('Лобия','500 г қаптама')),
]

Q = {'ru':('«','»'),'kk':('«','»'),'en':('“','”'),'zh':('“','”')}

T = {
 'ru': dict(h='Каталог', p='Товар в фасовке завода. Цену по каждой позиции присылаем в прайсе.', lab='На пакете', kinds={'pack':'В пакете','pile':'Без пакета','close':'Крупно'}, alt='завод в Канибадаме'),
 'en': dict(h='Catalogue', p='Factory-packed products. We send prices for each item in our price list.', lab='On the bag', kinds={'pack':'In the bag','pile':'Out of the bag','close':'Close-up'}, alt='Kanibadam factory'),
 'zh': dict(h='产品目录', p='原厂包装产品。各产品价格以报价单为准。', lab='包装标签', kinds={'pack':'袋装','pile':'实物','close':'特写'}, alt='卡尼巴达姆工厂'),
 'kk': dict(h='Каталог', p='Зауыт қаптамасындағы тауар. Әр позицияның бағасын баға тізімінде жібереміз.', lab='Қаптамадағы жазу', kinds={'pack':'Қаптамада','pile':'Қаптамасыз','close':'Жақыннан түсірілген'}, alt='Канибадам зауыты'),
}

def grid(lang='ru', link=True, root='/'):
    """Сетка карточек для главной: фото пакета, при наведении товар без пакета."""
    t = T[lang]; o = '<div class="cat">'
    for s in SKUS:
        name, meta = s[lang]
        a, b = s['imgs'][0][0], (s['imgs'][1][0] if len(s['imgs']) > 1 else None)
        pics = f'<img src="{root}img/cat/{a}" alt="{esc(name)}, {meta.split(" · ")[-1]}, {t["alt"]}" loading="lazy" width="800" height="1000">'
        if b: pics += f'<img src="{root}img/cat/{b}" alt="" loading="lazy" width="800" height="1000">'
        href = f'{root}{s["page"]}/' if (link and s['page']) else None
        ph = f'<a class="ph" href="{href}">{pics}</a>' if href else f'<div class="ph">{pics}</div>'
        h3 = f'<a href="{href}">{name}</a>' if href else name
        o += f'<article class="sku">{ph}<h3>{h3}</h3><p>{meta}</p><p class="lab">{t["lab"]}: {Q[lang][0]}{s["lab"]}{Q[lang][1]}</p></article>'
    return o + '</div>\n'

def section(lang='ru', link=True, root='/', cls='', sid='catalog'):
    t = T[lang]
    c = f' class="{cls}"' if cls else ''
    return f'<section id="{sid}"{c}>\n<div class="head"><h2>{t["h"]}</h2><p>{t["p"]}</p></div>\n{grid(lang, link, root)}</section>\n'

def rows(page, lang='ru'):
    """Ряды для страницы товара: каждая позиция и все её снимки по порядку."""
    t = T[lang]; items = [s for s in SKUS if s['page'] == page]
    if not items: return ''
    o = '<div class="skus">'
    for s in items:
        name, meta = s[lang]
        o += f'<article class="sku-row"><div><h3>{name}</h3><p>{meta}</p><p class="lab">{t["lab"]}: {Q[lang][0]}{s["lab"]}{Q[lang][1]}</p></div><div class="tiles">'
        for f, k in s['imgs']:
            o += f'<figure><img src="/img/cat/{f}" alt="{esc(name)}, {t["kinds"][k].lower()}" loading="lazy" width="800" height="1000"><figcaption>{t["kinds"][k]}</figcaption></figure>'
        o += '</div></article>'
    return o + '</div>\n'

CSS = (
 '.cat{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:22px 14px}'
 '.sku{margin:0;min-width:0}'
 '.sku .ph{position:relative;display:block;aspect-ratio:4/5;border-radius:14px;overflow:hidden;background:#FAFAFA}'
 '.sku .ph img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;transition:opacity .45s ease,transform .9s cubic-bezier(.2,.7,.2,1)}'
 '.sku .ph img+img{opacity:0}.sku:hover .ph img+img{opacity:1}.sku:hover .ph img{transform:scale(1.03)}'
 '.sku h3{font:400 20px/1.15 var(--disp);letter-spacing:-.01em;margin-top:12px}.sku h3 a{text-decoration:none}.sku h3 a:hover{text-decoration:underline;text-underline-offset:4px}'
 '.sku p{font-size:14px;line-height:1.4;color:var(--ink2);margin-top:4px}.sku .lab{font-size:12.5px;opacity:.75}'
 '@media (max-width:1100px){.cat{grid-template-columns:repeat(3,minmax(0,1fr))}}'
 '@media (max-width:640px){.cat{grid-template-columns:repeat(2,minmax(0,1fr));gap:18px 10px}.sku h3{font-size:17px}}'
 '@media (prefers-reduced-motion:reduce){.sku .ph img{transition:none}}'
)
CSS_ROWS = (
 '.skus{display:grid;gap:clamp(26px,3vw,40px)}'
 '.sku-row{display:grid;grid-template-columns:minmax(0,3fr) minmax(0,9fr);gap:24px;align-items:start;border-top:1px solid var(--line);padding-top:24px}'
 '.sku-row h3{font-size:clamp(24px,2.2vw,32px)}.sku-row p{color:var(--ink2);font-size:15px;margin-top:8px}.sku-row .lab{font-size:13px;opacity:.8}'
 '.tiles{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px}.tiles figure{margin:0;min-width:0}'
 '.tiles img{width:100%;aspect-ratio:4/5;object-fit:cover;border-radius:14px;background:#FAFAFA}'
 '.tiles figcaption{font-size:13px;color:var(--ink2);margin-top:6px}'
 '@media (max-width:999px){.sku-row{grid-template-columns:1fr;gap:14px}.tiles{grid-template-columns:repeat(2,minmax(0,1fr))}}'
)
