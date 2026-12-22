# Собирает страницы товаров и языковые версии в dist/.
# Запуск: python3 src/pages.py  (из корня kanibadam-site)
import json, os, html
from urllib.parse import quote
import catalog

ROOT = os.path.join(os.path.dirname(__file__), '..', 'dist')
SITE = 'https://tajikfruit.com'
WA = '77070395167'
FONTS = '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Wix+Madefor+Display:wght@400;500;600&family=Wix+Madefor+Text:wght@400;500;600&display=swap">'

def wa(text):
    return f'https://wa.me/{WA}?text={quote(text)}'

# ---------- общие блоки (RU) ----------
PROCESS = [
    ('kat-sort.jpg', 'Сортировка', 'Вручную на конвейерной линии'),
    ('kat-wash.jpg', 'Обработка и мойка', 'На технологическом оборудовании'),
    ('kat-dry.jpg', 'Сушка', 'В сушильном комплексе завода'),
    ('kat-pack.jpg', 'Фасовка', 'Автоматическая линия с весовым дозатором'),
]
TERMS = [
    ('Партия', 'Оптимальная партия: полная фура, 22 т. Меньшие партии тоже принимаем, цена в этом случае зависит от объёма и логистики.'),
    ('Цены', 'Прайс в долларах США. По договорённости считаем в тенге или рублях.'),
    ('Доставка в Казахстан', 'CPT до согласованного пункта назначения в Казахстане или DAP до вашего склада, по Incoterms 2020. Стоимость доставки считаем отдельно для каждой партии.'),
    ('Оплата', '30% предоплаты после подписания контракта, 70% после получения товара. Отсрочку платежа, аккредитив, банковскую гарантию или инкассо обсуждаем отдельно.'),
    ('Срок годности', 'Не менее 12 месяцев. При оптимальных условиях хранения до 3 лет, точный срок зависит от товара.'),
    ('Фасовка сухофруктов', 'От 200 г до 5 кг. Курагу, урюк и компотные смеси фасуем по 200 г, 500 г, 1 кг и 5 кг. На каждой упаковке штрихкод.'),
    ('Под вашей маркой', 'Крупным дистрибьюторам упаковываем товар под их торговой маркой.'),
    ('Документы', 'Сертификаты качества и соответствия, экспортные и товаросопроводительные документы по требованиям страны назначения. Производство сертифицировано по HACCP и ISO 22000.'),
    ('Образцы', 'Даём на оценку.'),
    ('Дистрибьютор в Казахстане', 'Готовы назначить официального дистрибьютора. Эксклюзив на Казахстан обсуждаем: он зависит от объёмов закупок и плана продаж.'),
]
COMMON_FAQ = [
    ('Какая минимальная партия?', 'Оптимальная партия: полная фура, 22 т. Меньшие партии тоже принимаем, цена в этом случае зависит от объёма и логистики.'),
    ('В какой валюте прайс?', 'В долларах США. По договорённости считаем в тенге или рублях.'),
    ('Как доставляете в Казахстан?', 'На условиях CPT до согласованного пункта назначения в Казахстане или DAP до вашего склада, по Incoterms 2020. Стоимость доставки считаем отдельно для каждой партии.'),
    ('Как оплатить поставку?', 'Базовые условия: 30% предоплаты после подписания контракта и 70% после получения товара. Отсрочку платежа, аккредитив, банковскую гарантию или инкассо обсуждаем отдельно, с учётом объёмов.'),
    ('Какой срок годности?', 'Не менее 12 месяцев. При оптимальных условиях хранения товар сохраняет качество до 3 лет, точный срок зависит от вида продукции.'),
    ('Можно получить образцы?', 'Да. Даём образцы на оценку до контракта.'),
    ('Какие документы идут с партией?', 'Сертификаты качества и соответствия, экспортные и товаросопроводительные документы по требованиям страны назначения. Производство сертифицировано по HACCP и ISO 22000. Для продажи в Казахстане на этикетку добавляют текст на казахском языке.'),
    ('Можно стать официальным дистрибьютором в Казахстане?', 'Да. Готовы назначить официального дистрибьютора. Эксклюзив на Казахстан обсуждаем: он зависит от объёмов закупок и плана продаж.'),
    ('Куда вы уже отгружаете?', 'В Россию и Беларусь. Сейчас ищем дистрибьюторов в Казахстане и других странах Центральной Азии.'),
]

FRUIT_TEA = ['Клубника со сливками', 'Дикая вишня', 'Таёжный сбор', 'Гранат', 'Милый фрукт', 'Манго-маракуйя', 'Манговый рай', 'Сокровища шейха', 'Семь красавиц', 'Грёзы султана', 'Малина с мятой', 'Мохито', 'Утренний Самарканд', 'Айва с персиком', '1001 ночь', 'Фруктовая фантазия', 'Граф чай', 'Брызги шампанского']

PRODUCTS = [
  dict(slug='kuraga', show=dict(h='Как делаем курагу', p='Берём отборные абрикосы Согдийской области. Перебираем, обрабатываем и фасуем на заводе в Канибадаме.', cards=[('kat-sort.jpg','Отбор','Плоды отбирают вручную на конвейере'),('kat-wash.jpg','Обработка','Половинки абрикоса идут по технологической линии'),('g/kuraga-packs.jpg','В фасовке','Пакеты от 200 г до 5 кг, на каждом штрихкод')]),
    acc='курагу', menu='Курага', img='items/kuraga.webp', fig='cut',
    title='Курага оптом из Таджикистана от производителя',
    desc='Курага оптом с завода в Канибадаме: «Лимонка», «Хурмои», «Абрикос», сахарный сорт, PARVIZ в коробке. Фасовка от 200 г до 5 кг, HACCP и ISO 22000.',
    h1='Курага оптом из&nbsp;Таджикистана',
    lead='Курагу делаем из отборных абрикосов Согдийской области. Завод в Канибадаме работает с 1929 года.',
    sorts_h='Что поставляем', sorts=['«Лимонка»','«Хурмои»','«Абрикос»','Сахарный сорт','PARVIZ в коробке'],
    rows=[('Калибр','Несколько калибров. Какой именно и по какой цене, указываем в прайсе.'),
          ('Сушка','Сушим так, чтобы сохранить вкус, цвет и аромат абрикоса.'),
          ('Кому подходит','Торговым сетям, оптовым покупателям, HoReCa.')],
    aside='По ГОСТ курагой называют высушенные половинки абрикоса без косточки. Целый абрикос без косточки называется кайсой. Абрикос, высушенный целиком с косточкой, называется урюком. <a href="/uryuk/">Подробнее об урюке</a>. Чем отличаются сорта и когда новый урожай, читайте в <a href="/stati/kuraga-uryuk-sorta-sezon/">статье о кураге и урюке</a>.',
    faq=[('Какие сорта кураги вы поставляете?','«Лимонка», «Хурмои», «Абрикос», сахарный сорт и курагу PARVIZ в коробке.'),
         ('Сколько стоит курага оптом?','Цена зависит от сорта, калибра, фасовки и объёма, поэтому присылаем прайс под ваш запрос. Напишите в WhatsApp, какие сорта нужны и сколько тонн.'),
         ('Чем курага отличается от урюка?','Курагу делают из половинок абрикоса без косточки. Урюк сушат целиком, с косточкой.')],
    photo=('kat-uryuk-kuraga.jpg','Урюк и курага в фасовке Канибадама')),
  dict(slug='uryuk', show=None,
    acc='урюк', menu='Урюк', img='items/uryuk.webp', fig='cut',
    title='Урюк оптом из Таджикистана от производителя',
    desc='Урюк оптом с завода в Канибадаме: «Мирсанджали» с косточкой, «Бобои», «Мачалка». Фасовка от 200 г до 5 кг, штрихкод, HACCP и ISO 22000.',
    h1='Урюк оптом из&nbsp;Таджикистана',
    lead='Урюк — традиционный таджикский сухофрукт: абрикосы, высушенные с косточкой. У него насыщенный вкус и натуральная сладость. Сортируем и фасуем его на заводе в Канибадаме.',
    sorts_h='Сорта урюка', sorts=['«Мирсанджали» с косточкой','«Бобои»','«Мачалка»'],
    rows=[('Кому подходит','Торговым сетям, оптовым покупателям, HoReCa.'),
          ('Цена','Указываем в прайсе по сортам и фасовке.')],
    aside='Нужен абрикос без косточки? <a href="/kuraga/">Подробнее о кураге</a>. Сорта и сезон урожая: <a href="/stati/kuraga-uryuk-sorta-sezon/">статья о кураге и урюке</a>.',
    faq=[('Какие сорта урюка вы поставляете?','«Мирсанджали» с косточкой, «Бобои» и «Мачалка».'),
         ('Чем урюк отличается от кураги?','Урюк сушат целиком, с косточкой. Курагу делают из половинок абрикоса без косточки.'),
         ('Сколько стоит урюк оптом?','Присылаем прайс под ваш запрос: цена зависит от сорта, фасовки и объёма.')],
    photo=('kat-uryuk-kuraga.jpg','Урюк и курага в фасовке Канибадама')),
  dict(slug='chernosliv', show=dict(h='Где сушим и фасуем', p='Всё это делаем на заводе в Канибадаме. Для розницы фасуем от 200 г, для производств — до 5 кг.', cards=[('kat-dry.jpg','Сушка','В сушильном комплексе завода'),('kat-pack.jpg','Фасовка','Автоматическая линия с весовым дозатором')]),
    acc='чернослив', menu='Чернослив', img='items/prune.webp', fig='cut',
    title='Чернослив и сушёная слива оптом из Таджикистана',
    desc='Чернослив и сушёная слива оптом с завода в Канибадаме для розницы, кондитерских и пищевых производств. Фасовка от 200 г до 5 кг, HACCP и ISO 22000.',
    h1='Чернослив оптом из&nbsp;Таджикистана',
    lead='Сушёная слива и чернослив с завода в Канибадаме. Для розницы, кондитерских и пищевых производств.',
    sorts_h='Что поставляем', sorts=['Чернослив','Сушёная слива'], pack='Фасовка от 200 г до 5 кг.',
    rows=[('Кому подходит','Рознице, кондитерским производствам, пищевой промышленности.'),
          ('Цена','Указываем в прайсе по позиции, фасовке и объёму.')],
    aside='В одной поставке с черносливом можно взять <a href="/izyum/">чёрный изюм</a>, <a href="/kuraga/">курагу</a> и <a href="/uryuk/">урюк</a>.',
    faq=[('Для каких производств подходит чернослив?','Для кондитерских и пищевых производств, а также для розницы: фасуем от 200 г.'),
         ('Сколько стоит чернослив оптом?','Присылаем прайс под ваш запрос: цена зависит от фасовки и объёма.')],
    photo=('prune.jpg','Чернослив крупным планом')),
  dict(slug='izyum', show=None,
    acc='изюм', menu='Изюм', img='cat/izyum-wh.webp', fig='photo',
    title='Чёрный изюм оптом из Таджикистана',
    desc='Чёрный изюм оптом с завода в Канибадаме. Состав: 100% изюм. Пакеты по 200 г со штрихкодом, срок годности 12 месяцев. Доставка в Казахстан.',
    h1='Чёрный изюм оптом из&nbsp;Таджикистана',
    lead='Чёрный изюм с завода в Канибадаме, Согдийская область. Фасуем в пакеты по 200 г для магазинов и сетей, пакеты до 5 кг готовим под заказ.',
    items=[('Состав','На этикетке: 100% чёрный изюм.'),
           ('Фасовка','Пакеты по 200 г, на каждом штрихкод. В пакеты другого веса, до 5 кг, фасуем под заказ.'),
           ('Хранение','В сухом прохладном месте. Срок годности 12 месяцев, он указан на этикетке.')],
    rows=[('Кому подходит','Рознице, кондитерским производствам, пищевой промышленности.'),
          ('Подготовка','Перед едой изюм нужно помыть.'),
          ('Код ТН ВЭД','0806. Для ввоза партии в Казахстан нужен фитосанитарный сертификат.')],
    aside='Какие ещё бумаги понадобятся на границе, читайте в <a href="/stati/dokumenty-vvoz-kazakhstan/">статье о документах</a>. Вместе с изюмом можно взять <a href="/kuraga/">курагу</a>, <a href="/uryuk/">урюк</a> и <a href="/chernosliv/">чернослив</a>.',
    faq=[('Какой изюм вы поставляете?','Чёрный. Состав на этикетке: 100% чёрный изюм.'),
         ('Сколько стоит изюм оптом?','Цена зависит от объёма, фасовки и условий доставки. Напишите в WhatsApp, сколько изюма нужно и в какую страну, и мы пришлём прайс.'),
         ('Можно взять изюм вместе с курагой?','Да. В одну поставку можно собрать несколько товаров завода.')],
    photo=None),
  dict(slug='shipovnik', show=dict(h='Шиповник, барбарис и яблоки', p='Шиповник и барбарис фасуем в пакеты с этикеткой и штрихкодом, от 200 г до 5 кг.', cards=[('cat/shipovnik-1.webp','Шиповник','Целые плоды, пакет 200 г'),('g/barbaris-packs.jpg','Чёрный барбарис','Сушёный, пакет 1 кг'),('items/apple.webp','Сушёные яблоки','Ломтики, фасовка от 200 г до 5 кг')]),
    acc='шиповник, барбарис и яблоки', menu='Шиповник', img='cat/shipovnik-wh.webp', fig='photo',
    title='Шиповник, чёрный барбарис и сушёные яблоки оптом',
    desc='Шиповник, чёрный барбарис и сушёные яблоки оптом из Таджикистана для чая, приправ, компотов и смесей. Фасовка от 200 г до 5 кг.',
    h1='Шиповник, барбарис и сушёные яблоки оптом',
    lead='Ягоды и яблоки с завода в Канибадаме для чая, приправ, компотов и смесей. Фасовка каждой позиции от 200 г до 5 кг.',
    items=[('Шиповник','Крупные плоды, выраженный аромат, кисловатый вкус. Для чая, напитков и смесей.'),
           ('Чёрный барбарис','Кисло-сладкий вкус. Подходит для кулинарии и производства приправ.'),
           ('Сушёные яблоки','Натуральные ломтики для компотов, десертов и пищевых смесей.')],
    rows=[('Кому подходит','Торговым сетям, оптовым покупателям, производителям чая, приправ и смесей.')],
    aside='Из этих позиций собираем и <a href="/kompot/">смеси для компота</a>.',
    faq=[('Какая фасовка у шиповника, барбариса и яблок?','От 200 г до 5 кг. Вес пакетов указываем в прайсе.'),
         ('Для чего подходит чёрный барбарис?','Для кулинарии и производства приправ: у него кисло-сладкий вкус.')],
    photo=('kat-shipovnik.jpg','Шиповник и барбарис в фасовке Канибадама')),
  dict(slug='kompot', show=None,
    acc='компотные смеси', nav='Компот', menu='Компотные смеси', img='cat/kompot-wh.webp', fig='photo',
    title='Смесь для компота оптом из Таджикистана',
    desc='Смесь сухофруктов для компота оптом: состав и фасовку собираем под сеть или оптового покупателя. 200 г, 500 г, 1 кг, 5 кг.',
    h1='Смесь сухофруктов для&nbsp;компота оптом',
    lead='Подбираем сухофрукты и ягоды для компота и собираем смесь под задачу сети или оптового покупателя. Состав и фасовку согласуем с вами.',
    items=[('200 г','Мини-формат.'),('500 г','Для розницы.'),('1 кг','Семейный формат.'),('5 кг','Для HoReCa и опта.')],
    rows=[('Состав','Сухофрукты и ягоды. Подбираем под вашу рецептуру или полку.')],
    aside='Отдельно поставляем <a href="/kuraga/">курагу</a>, <a href="/chernosliv/">чернослив</a> и <a href="/shipovnik/">шиповник, барбарис и яблоки</a>.',
    faq=[('Можно заказать смесь по своему составу?','Да. Состав и фасовку подбираем под вашу задачу.'),
         ('Какая фасовка у компотной смеси?','200 г, 500 г, 1 кг и 5 кг.')],
    photo=None),
  dict(slug='chai', nav='Чай', menu='Чай NISSA TEA', acc='чай NISSA TEA', img='kat-tea-packs.webp', fig='cut',
    title='Чай NISSA TEA оптом из Таджикистана',
    desc='Чай NISSA TEA оптом: 77 наименований фруктового, зелёного, травяного чая и улуна. Поставщик: консервный завод в Канибадаме, Таджикистан.',
    h1='Чай NISSA TEA оптом',
    lead='Коллекция NISSA TEA: 77 наименований фруктового, зелёного, травяного чая и улуна. Фруктовый чай, зелёный чай и улун в каталоге идут в пачках по 150&nbsp;г.',
    body=dict(h='Чай NISSA TEA', p='В ассортименте 77 наименований: фруктовый, зелёный, травяной чай и улун. На этой странице 23 из них. Полный список и цены присылаем в прайсе.',
      tea=[('Фруктовый чай, 150&nbsp;г', FRUIT_TEA), ('Зелёный чай и улун, 150&nbsp;г', ['Жасмин','Молочный улун']), ('Травяной чай', ['Бессмертник, 60&nbsp;г','Чабрец, 80&nbsp;г','Липа, 50&nbsp;г'])]),
    show=dict(h='Пачки NISSA TEA', p='Семь вкусов фруктового чая, 150&nbsp;г.', tea=True, cards=[('g/tea-1.jpg','Клубника со сливками','150 г'),('g/tea-2.jpg','Дикая вишня','150 г'),('g/tea-3.jpg','Таёжный сбор','150 г'),('g/tea-4.jpg','Милый фрукт','150 г'),('g/tea-5.jpg','Манго-маракуйя','150 г'),('g/tea-6.jpg','Манговый рай','150 г'),('g/tea-7.jpg','Сокровища шейха','150 г')]),
    aside='Сухофрукты завода описаны на отдельных страницах: <a href="/kuraga/">курага</a>, <a href="/uryuk/">урюк</a> и <a href="/chernosliv/">чернослив</a>.',
    faq=[('Сколько наименований чая NISSA TEA?','77 наименований: фруктовый, зелёный, улун и травяной чай. Полный список присылаем с прайсом.'),
         ('Какая фасовка у чая?','Фруктовый чай, зелёный чай и улун: пачки по 150 г. Травяной чай: бессмертник 60 г, чабрец 80 г, липа 50 г.')],
    lite=True),
  dict(slug='specii', nav='Специи', menu='Специи', acc='специи серии «Эко»', img='g/specii-eko.webp', fig='cut wide',
    title='Молотые специи оптом из Таджикистана, серия «Эко»',
    desc='Молотые специи «Эко» оптом в дой-паке с zip-застёжкой: кориандр, чили, паприка, куркума и чёрный перец. Завод в Канибадаме, Таджикистан.',
    h1='Специи оптом из&nbsp;Таджикистана',
    lead='Молотые специи серии «Эко» в дой-паке с многоразовой zip-застёжкой. Их выпускает консервный завод в Канибадаме, в Согдийской области Таджикистана.',
    body=dict(h='Молотые специи серии «Эко»', p='Упаковка: дой-пак с многоразовой zip-застёжкой. Фасовку уточняем по запросу.',
      chips=['Кориандр','Чили','Паприка','Куркума','Чёрный перец'], sub='Ещё в серии «Эко»', chips2=['Зира','Маш']),
    show=None,
    aside='Сухофрукты завода описаны на отдельных страницах: <a href="/kuraga/">курага</a>, <a href="/uryuk/">урюк</a> и <a href="/chernosliv/">чернослив</a>.',
    faq=[('Какие специи вы поставляете?','Поставляем молотые специи серии «Эко»: кориандр, чили, паприку, куркуму и чёрный перец, все в дой-паке с многоразовой zip-застёжкой. В той же серии есть зира и маш.'),
         ('Какая упаковка у специй?','Дой-пак с многоразовой zip-застёжкой. Фасовку уточняем по запросу.')],
    lite=True),
  dict(slug='konservy', nav='Консервы', menu='Консервы', acc='консервы', img=None, fig='hlist',
    title='Консервы оптом из Таджикистана от завода в Канибадаме',
    desc='Консервы оптом от завода в Канибадаме (Таджикистан), работает с 1929 года: виноградные листья, абрикосовый сок, томаты, огурцы, аджика.',
    h1='Консервы оптом из&nbsp;Таджикистана',
    lead='Завод в Канибадаме работает с 25 августа 1929 года. Кроме сухофруктов, он выпускает консервы.',
    hero_list=['Виноградные листья консервированные','Абрикосовый сок натуральный','Томаты консервированные','Огурцы маринованные и консервированные','Аджика и овощные закуски'],
    body=dict(h='Спецификация', p='По запросу присылаем спецификацию с составом, фасовкой и сроком годности каждой позиции.'),
    show=None,
    aside='Сухофрукты завода описаны на отдельных страницах: <a href="/kuraga/">курага</a>, <a href="/uryuk/">урюк</a> и <a href="/chernosliv/">чернослив</a>.',
    faq=[('Какие консервы выпускает завод?','Завод выпускает виноградные листья, натуральный абрикосовый сок, томаты, маринованные и консервированные огурцы, аджику и овощные закуски.'),
         ('Где посмотреть состав и сроки годности?','Состав и срок годности каждой позиции есть в спецификации. Присылаем её по запросу.')],
    lite=True),
]

def esc(s): return html.escape(s, quote=True)

CAT_H = {'kuraga':'Курага в фасовке завода','uryuk':'Урюк в фасовке завода','izyum':'Изюм в фасовке завода','shipovnik':'Шиповник в фасовке завода','kompot':'Компот из сухофруктов в фасовке завода'}

def head(lang, title, desc, url, alts=None, extra=''):
    alt = ''
    for l, u in (alts or []):
        alt += f'<link rel="alternate" hreflang="{l}" href="{u}">\n'
    og_loc = {'ru':'ru_RU','en':'en_US','zh':'zh_CN','kk':'kk_KZ'}[lang]
    return f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<script async src="https://www.googletagmanager.com/gtag/js?id=G-7915JS7EK1"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments)}}gtag('js',new Date());gtag('config','G-7915JS7EK1');</script>
<script>(function(m,e,t,r,i,k,a){{m[i]=m[i]||function(){{(m[i].a=m[i].a||[]).push(arguments)}};m[i].l=1*new Date();for(var j=0;j<document.scripts.length;j++){{if(document.scripts[j].src===r){{return;}}}}k=e.createElement(t),a=e.getElementsByTagName(t)[0],k.async=1,k.src=r,a.parentNode.insertBefore(k,a)}})(window,document,'script','https://mc.yandex.ru/metrika/tag.js?id=115136294','ym');ym(115136294,'init',{{ssr:true,webvisor:true,clickmap:true,ecommerce:"dataLayer",referrer:document.referrer,url:location.href,accurateTrackBounce:true,trackLinks:true}});</script>
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{url}">
{alt}<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<meta name="theme-color" content="#1A1A1A">
<meta property="og:type" content="website">
<meta property="og:locale" content="{og_loc}">
<meta property="og:site_name" content="Tajikfruit">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:image" content="{SITE}/img/og.jpg">
<meta name="twitter:card" content="summary_large_image">
{FONTS}
<link rel="stylesheet" href="/css/site.css">
{extra}</head>
<body>
'''

def topbar_ru(active=None):
    nav = ''.join(f'<a href="/{p["slug"]}/"{" aria-current=page" if p["slug"]==active else ""}>{p.get("nav", p["menu"])}</a>' for p in PRODUCTS)
    nav += f'<a class="jn" href="/stati/"{" aria-current=page" if active=="stati" else ""}>Журнал</a>'
    return f'''<header class="top">
  <a class="mark" href="/">Канибадам<small>Tajikfruit</small></a>
  <nav>{nav}</nav>
  <div class="right"><span class="lang"><a href="/kk/" hreflang="kk">ҚАЗ</a><a href="/en/" hreflang="en">EN</a><a href="/zh/" hreflang="zh">中文</a></span><a class="wa" href="https://wa.me/{WA}"><i></i>WhatsApp</a></div>
</header>
'''

def footer_ru():
    links = ''.join(f'<li><a href="/{p["slug"]}/">{p["menu"]}</a></li>' for p in PRODUCTS)
    return f'''<footer>
  <div class="grid">
    <h2>Канибадам</h2>
    <div><h3>Товары</h3><ul>{links}</ul></div>
    <div><h3>Производство</h3><p>ООО «Канибадам»<br>Таджикистан, Согдийская область, г. Канибадам, ул. Маданият, 15</p><p><a href="/stati/">Журнал о сухофруктах</a></p><p><a href="/kk/">Қазақша</a> · <a href="/en/">English</a> · <a href="/zh/">中文</a></p></div>
    <div><h3>Представитель в Казахстане</h3><p class="big"><a href="https://wa.me/{WA}">+7 707 039 5167</a><br><a href="mailto:info@artifact-cis.com">info@artifact-cis.com</a></p><p>Artifact Agency, Алматы</p></div>
  </div>
  <p class="fine">Tajikfruit: сухофрукты завода «Канибадам» для оптовых покупателей. Консервный завод в Канибадаме работает с 25 августа 1929 года. Производство сертифицировано по HACCP и ISO 22000.</p>
  <p class="fine">Фото цеха, сушки и товара в пакетах: ООО «Канибадам». Курага и чернослив без фона: Vecteezy. Урюк без фона: Miansari66, Wikimedia Commons, общественное достояние. Сушёные яблоки без фона: Tiia Monto, Wikimedia Commons, CC BY-SA 4.0. Чернослив крупным планом: Emőke Dénes, Wikimedia Commons, CC BY-SA 4.0.</p>
</footer>
'''

def faq_html(items):
    return '<div class="faq">' + ''.join(f'<details><summary>{q}</summary><div class="a">{a}</div></details>' for q, a in items) + '</div>'

def strip_tags(s):
    import re
    return re.sub(r'<[^>]+>', '', s).replace('&nbsp;', ' ')

def ld(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False) + '</script>\n'

LITE_SKIP = ('Срок годности', 'Фасовка сухофруктов', 'Под вашей маркой')

def more_pic(q):
    if q.get('img'):
        return f'<img src="/img/{q["img"]}" alt="" loading="lazy">'
    return f'<i class="ph" aria-hidden="true">{q["menu"][0]}</i>'

def hero_fig(p, alt):
    if p.get('hero_list'):
        return '<figure class="hlist"><ul>' + ''.join(f'<li>{x}</li>' for x in p['hero_list']) + '</ul></figure>'
    return f'<figure class="{p["fig"]}"><img src="/img/{p["img"]}" alt="{esc(alt)}" width="600" height="480"></figure>'

def body_html(b):
    o = f'<div class="head"><h2>{b["h"]}</h2><p>{b["p"]}</p></div>\n'
    if b.get('chips'):
        o += '<ul class="chips">' + ''.join(f'<li>{x}</li>' for x in b['chips']) + '</ul>\n'
    if b.get('chips2'):
        o += f'<p class="sub">{b["sub"]}</p><ul class="chips alt">' + ''.join(f'<li>{x}</li>' for x in b['chips2']) + '</ul>\n'
    if b.get('tea'):
        o += '<div class="tlist">' + ''.join(f'<div{" class=fr" if len(items) > 9 else ""}><h3>{h}</h3><ul>' + ''.join(f'<li>{x}</li>' for x in items) + '</ul></div>' for h, items in b['tea']) + '</div>\n'
    return o

def show_html(sh):
    n = len(sh['cards'])
    o = f'<section>\n<div class="head"><h2>{sh["h"]}</h2><p>{sh["p"]}</p></div>\n'
    cls = 'gal tea' if sh.get('tea') else ('gal one' if n == 1 else 'gal')
    o += f'<div class="{cls}" style="--n:{n}">'
    for f, t, c in sh['cards']:
        if f:
            o += f'<figure{" class=cut" if f.startswith("items/") else ""}><img src="/img/{f}" alt="{esc(t) if f.startswith("items/") else esc(t) + ", Канибадам"}" loading="lazy"><figcaption><b>{t}</b>{c}</figcaption></figure>'
        else:
            o += f'<figure class="txt"><div><b>{t}</b><p>{c}</p></div></figure>'
    return o + '</div>\n</section>\n'

def product_page(p):
    url = f'{SITE}/{p["slug"]}/'
    name_plain = strip_tags(p['h1'])
    faq = p['faq'] + ([q for q in COMMON_FAQ if q[0] != 'Какой срок годности?'] if p.get('lite') else COMMON_FAQ)
    schema = ld({'@context':'https://schema.org','@graph':[
        {'@type':'BreadcrumbList','itemListElement':[
            {'@type':'ListItem','position':1,'name':'Главная','item':SITE+'/'},
            {'@type':'ListItem','position':2,'name':name_plain,'item':url}]},
        {'@type':'FAQPage','mainEntity':[{'@type':'Question','name':q,'acceptedAnswer':{'@type':'Answer','text':strip_tags(a)}} for q,a in faq]},
        {'@type':'WebPage','name':p['title'],'url':url,'inLanguage':'ru','about':name_plain,
         'publisher':{'@type':'Organization','name':'ООО «Канибадам»','alternateName':'Tajikfruit','url':SITE+'/'}}]})
    o = head('ru', p['title'] + ' | Tajikfruit', p['desc'], url, extra=schema)
    o += topbar_ru(p['slug'])
    req = wa(f'Здравствуйте! Хотим купить {p["acc"]} оптом. Пришлите, пожалуйста, прайс.')
    alt = name_plain
    o += f'''<main>
<div class="phero">
  <div>
    <div class="crumbs"><a href="/">Главная</a> / {p["menu"]}</div>
    <h1>{p["h1"]}</h1>
    <p class="lead">{p["lead"]}</p>
    <div class="btns"><a class="btn" href="{req}" target="_blank" rel="noopener">Запросить прайс в WhatsApp</a><a class="btn ghost" href="/#batch">Собрать пробную партию</a></div>
  </div>
  {hero_fig(p, alt)}
</div>
'''
    # ассортимент
    o += '<section class="paper">\n'
    if p.get('body'):
        o += body_html(p['body'])
    elif p.get('sorts'):
        o += f'<div class="head"><h2>{p["sorts_h"]}</h2><p>{p.get("pack", "Фасовка 200 г, 500 г, 1 кг и 5 кг.")}</p></div>\n'
        o += '<ul class="chips">' + ''.join(f'<li>{s}</li>' for s in p['sorts']) + '</ul>\n'
        o += '<dl class="rows" style="margin-top:36px">' + ''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in p['rows']) + '</dl>\n'
    else:
        o += f'<div class="head"><h2>Что поставляем</h2><p>Цены и условия присылаем в прайсе к каждой партии.</p></div>\n'
        o += '<div class="items">' + ''.join(f'<article><h3>{a}</h3><p>{b}</p></article>' for a, b in p['items']) + '</div>\n'
        o += '<dl class="rows" style="margin-top:36px">' + ''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in p['rows']) + '</dl>\n'
    o += f'<p class="note">{p["aside"]}</p>\n</section>\n'
    cr = catalog.rows(p['slug'])
    if cr:
        o += f'<section class="catrows">\n<div class="head"><h2>{CAT_H[p["slug"]]}</h2><p>На снимках пакеты, которые завод отгружает сейчас. Пакеты другого веса, до 5 кг, фасуем под заказ.</p></div>\n{cr}</section>\n'
    if p.get('show'):
        o += show_html(p['show'])
    # условия
    o += '<section class="paper">\n<div class="head"><h2>Условия для оптовых покупателей</h2><p>Прайс, спецификации и условия доставки присылаем под ваш запрос.</p></div>\n'
    terms = [t for t in TERMS if t[0] not in LITE_SKIP] if p.get('lite') else TERMS
    o += '<dl class="rows">' + ''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in terms) + '</dl>\n</section>\n'
    # вопросы
    o += f'<section>\n<div class="head"><h2>Вопросы покупателей</h2><p>Не нашли ответа? Напишите в WhatsApp: ответит представитель в Казахстане.</p></div>\n{faq_html(faq)}\n</section>\n'
    # другие товары
    others = [q for q in PRODUCTS if q['slug'] != p['slug']]
    o += '<section class="paper">\n<div class="head"><h2>Другие товары</h2><p>Несколько категорий в одной поставке.</p></div>\n<div class="more">'
    o += ''.join(f'<a href="/{q["slug"]}/">{more_pic(q)}<span>{q["menu"]}<small>оптом из Таджикистана</small></span></a>' for q in others)
    o += '</div>\n</section>\n'
    o += f'''<section class="ask">
<div class="head"><h2>Пришлём прайс на&nbsp;{p["acc"]}</h2><p>Напишите, какие позиции, фасовку и объём рассматриваете, и в какую страну нужна поставка.</p></div>
<div class="btns"><a class="btn" href="{req}" target="_blank" rel="noopener">Написать в WhatsApp</a><a class="btn ghost" href="mailto:info@artifact-cis.com?subject={quote(p["menu"]+" оптом")}">info@artifact-cis.com</a></div>
</section>
</main>
<div class="mbar"><a class="btn" href="{req}">Запросить прайс</a></div>
'''
    o += footer_ru() + '</body>\n</html>\n'
    d = os.path.join(ROOT, p['slug']); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'index.html'), 'w', encoding='utf8').write(o)
    return url

def old_split_page():
    # прежняя общая страница /konservy-chai/ разделена на три: оставляем указатель, без индексации
    url = f'{SITE}/konservy-chai/'
    o = head('ru', 'Консервы, специи и чай NISSA TEA | Канибадам', 'Консервы, специи и чай NISSA TEA теперь на отдельных страницах.', url, extra='<meta name="robots" content="noindex, follow">\n')
    o += topbar_ru()
    o += '<main>\n<section class="paper">\n<div class="head"><h2>Консервы, специи и чай теперь на отдельных страницах</h2><p>Выберите раздел.</p></div>\n<div class="more">'
    o += ''.join(f'<a href="/{q["slug"]}/">{more_pic(q)}<span>{q["menu"]}<small>оптом из Таджикистана</small></span></a>' for q in PRODUCTS if q['slug'] in ('chai', 'specii', 'konservy'))
    o += '</div>\n</section>\n</main>\n' + footer_ru() + '</body>\n</html>\n'
    d = os.path.join(ROOT, 'konservy-chai'); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'index.html'), 'w', encoding='utf8').write(o)
    return url

if __name__ == '__main__':
    for p in PRODUCTS:
        print(product_page(p))
    print(old_split_page())

# ---------- языковые версии ----------
L = {
 'en': dict(
  title='Wholesale Dried Apricots and Dried Fruit from Tajikistan | Tajikfruit',
  desc='Wholesale dried apricots, uryuk, prunes, rose hips, barberry and compote mixes from a factory in Kanibadam, Tajikistan, est. 1929. HACCP, ISO 22000.',
  mark='Kanibadam', marksub='dried fruit wholesale', crumbs='Kanibadam, Tajikistan',
  h1='Wholesale dried fruit from&nbsp;Tajikistan',
  lead='Kanibadam is a canning factory in the Sughd region of Tajikistan, in operation since 25 August 1929. We sort, process, dry and pack dried fruit at our own plant and buy fruit from vetted farmers in Sughd. We are looking for distributors and wholesale buyers.',
  cta='Request a price list on WhatsApp', cta2='Email us', watext='Hello! We are interested in buying dried fruit wholesale. Please send your price list.',
  facts=[('Since 1929','canning factory in Kanibadam'),('Russia, Belarus','current export markets'),('HACCP, ISO 22000','food safety certificates'),('200 g to 5 kg','pack sizes, barcode on every pack')],
  prod_h='What we ship', prod_p='Prices and calibres are quoted per lot in the price list.',
  prods=[('Dried apricots (kuraga, pitted)','Varieties: Limonka, Khurmoi, Abrikos, a sugar-type variety, and PARVIZ in boxed packs. Several calibres available.'),
         ('Uryuk','Whole apricots dried with the pit: Mirsanjali, Boboi, Machalka. A traditional dried fruit of Tajikistan.'),
         ('Prunes and dried plums','For retail, confectionery and the food industry.'),
         ('Rose hips, black barberry, dried apples','For teas, drinks, seasonings, compotes and mixes.'),
         ('Compote mixes','Dried fruit and berries for compote. The mix is agreed with the buyer. Pack sizes: 200 g, 500 g, 1 kg, 5 kg.'),
         ('Canned goods, spices, tea','Vine leaves, apricot juice, tomatoes, pickled cucumbers, adjika. Eco-line ground spices. NISSA TEA, 77 varieties.')],
  proc_h='How we make it', proc_p='Every step happens at the factory in Kanibadam.',
  proc=['Sorting','Hand sorting on a conveyor line','Processing and washing','On processing lines','Drying','In the factory\'s drying facility','Packing','Automatic packing line with a weigh filler'],
  terms_h='Terms for wholesale buyers', terms_p='Price list, specifications and a freight quote are sent on request.',
  terms=[('Order size','The optimal order is a full truck (22 t). Smaller lots are accepted; the price then depends on volume and logistics.'),('Prices and currency','Price list in USD. Settlement in KZT or RUB can be agreed.'),('Delivery to Kazakhstan','CPT to an agreed destination in Kazakhstan or DAP to your warehouse (Incoterms 2020). Freight is quoted separately for each lot.'),('Payment','30% prepayment after the contract is signed, 70% after you receive the goods. Deferred payment, L/C, bank guarantee or documentary collection can be discussed.'),('Shelf life','At least 12 months; up to 3 years under optimal storage conditions, depending on the product.'),('Packs','200 g, 500 g, 1 kg and 5 kg. A barcode on every pack.'),('Private label','We pack under the brand of large distributors.'),('Documents','HACCP, ISO 22000, quality and conformity certificates, export and shipping documents as required by the destination country.'),('Samples','Available for evaluation.'),('Distribution in Kazakhstan','We are ready to appoint an official distributor. Exclusivity for Kazakhstan can be discussed and depends on purchase volumes and the sales plan.')],
  faq_h='Buyer questions', faq_p='Short answers about the factory, products and terms.',
  faq=[('Who are you?','Kanibadam LLC is a canning factory in Kanibadam, Sughd region, Tajikistan, in operation since 25 August 1929. Sorting, processing, drying and packing are done at our own plant.'),
       ('What is the difference between kuraga (dried apricots) and uryuk?','Kuraga is dried apricot halves without the pit. Uryuk is the whole apricot dried with the pit.'),
       ('Which certificates and documents do you provide?','Quality and conformity certificates, export and shipping documents as required by the destination country. Production is certified to HACCP and ISO 22000.'),
       ('Can you pack under our brand?','Yes, for large distributors we pack under their trademark.'),
       ('What order size do you prefer?','The optimal order is a full truck, 22 t. Smaller lots are accepted; the price then depends on volume and logistics.'),
       ('What are the payment terms?','Standard terms: 30% prepayment after the contract is signed and 70% after you receive the goods. Deferred payment, L/C, bank guarantee or documentary collection can be discussed depending on volumes.'),
       ('Which Incoterms do you offer for Kazakhstan?','CPT to an agreed destination in Kazakhstan or DAP to your warehouse, Incoterms 2020. Freight is quoted separately for each lot. The price list is in USD; KZT or RUB can be agreed.'),
       ('What is the shelf life?','At least 12 months. Under optimal storage conditions the products keep their quality for up to 3 years, depending on the product.'),
       ('Can we become your official distributor in Kazakhstan?','Yes. We are ready to appoint an official distributor. Exclusivity can be discussed and depends on purchase volumes and the sales plan.'),
       ('Where do you ship now?','To Russia and Belarus. We are looking for distributors in Kazakhstan and other Central Asian countries.'),
       ('How can we get a price list?','Message our representative in Kazakhstan on WhatsApp +7 707 039 5167 or email info@artifact-cis.com. Tell us the products, pack size, volume and destination country.')],
  ask_h='Get the price list', ask_p='Tell us the products, pack size, volume and destination country. Our representative in Kazakhstan (Artifact Agency, Almaty) replies in English and Russian.',
  f_prod='Factory', f_addr='Kanibadam LLC<br>15 Madaniyat St, Kanibadam, Sughd region, Tajikistan', f_rep='Representative in Kazakhstan', f_ru='Русская версия', f_ag='Artifact Agency, Almaty',
  fine='Canning factory in Kanibadam since 25 August 1929. HACCP and ISO 22000 certified.',
  credits='Photo credits: factory, drying and packed goods, Kanibadam LLC. Dried apricot and prune cutouts, Vecteezy. Uryuk cutout, Miansari66, Wikimedia Commons, public domain.'),
 'zh': dict(
  title='塔吉克斯坦杏干、干果批发 | Tajikfruit 卡尼巴达姆工厂',
  desc='塔吉克斯坦卡尼巴达姆罐头厂，1929年投产，批发杏干、带核杏干（Uryuk）、西梅干、玫瑰果、黑果小檗、苹果干和混合干果，通过HACCP、ISO 22000认证。',
  mark='Kanibadam', marksub='塔吉克斯坦干果批发', crumbs='塔吉克斯坦 · 卡尼巴达姆',
  h1='塔吉克斯坦干果批发',
  lead='Kanibadam（卡尼巴达姆）罐头厂位于塔吉克斯坦索格德州，1929年8月25日投产。分拣、加工、烘干和包装都在自有工厂完成，原料向索格德州经过筛选的农户采购。我们正在寻找经销商和批发采购商。',
  cta='通过 WhatsApp 索取报价', cta2='发送邮件', watext='您好！我们想批发采购干果，请发送报价单。',
  facts=[('始于1929年','卡尼巴达姆罐头厂'),('俄罗斯、白俄罗斯','目前出口市场'),('HACCP、ISO 22000','食品安全认证'),('200克至5公斤','包装规格，每包有条形码')],
  prod_h='产品', prod_p='价格和规格以每批货物的报价单为准。',
  prods=[('杏干（去核）','品种：Limonka、Khurmoi、Abrikos、糖型品种，以及盒装PARVIZ。多种果径等级。'),
         ('带核杏干（Uryuk）','整颗带核干制的杏：Mirsanjali、Boboi、Machalka。塔吉克斯坦传统干果。'),
         ('西梅干和李子干','适用于零售、糕点生产和食品工业。'),
         ('玫瑰果、黑果小檗、苹果干','用于花果茶、饮品、调味料、煮水干果和混合干果。'),
         ('煮水干果混合装','煮水饮用的干果和浆果混合包。混合配比与客户商定，包装规格：200克、500克、1公斤、5公斤。'),
         ('罐头、香料、茶','葡萄叶、杏汁、番茄、腌黄瓜、阿吉卡辣酱。Eco系列香料粉。NISSA茶，共77个品种。')],
  proc_h='生产流程', proc_p='所有环节都在卡尼巴达姆工厂完成。',
  proc=['分拣','在输送线上人工分拣','加工和清洗','在加工设备上完成','烘干','在工厂自有烘干车间','包装','配称重灌装机的自动包装线'],
  terms_h='批发合作条件', terms_p='报价单、产品规格书和交货条件按需提供。',
  terms=[('订货批量','最佳订货批量为整车22吨。小批量订单也接受，价格将视数量和物流费用而定。'),('报价货币','报价单以美元计价，也可商定以坚戈或卢布结算。'),('交货条件','发往哈萨克斯坦可按CPT（运至哈萨克斯坦约定目的地）或DAP（买方仓库），依据《2020国际贸易术语解释通则》。运费按批次单独核算。'),('付款方式','签订合同后预付30%，收货后支付70%。延期付款、信用证、银行保函或跟单托收可另行协商。'),('保质期','不少于12个月；在最佳储存条件下可达3年，具体视产品而定。'),('包装','200克、500克、1公斤、5公斤，每包都有条形码。'),('贴牌','可为大型经销商以其自有品牌包装。'),('文件','HACCP、ISO 22000证书，质量证书和合格证明，以及符合目的国要求的出口和随货单据。'),('样品','可提供样品供评估。'),('经销合作','我们愿意在哈萨克斯坦指定官方经销商。独家经销权可以商谈，取决于采购量和销售计划。')],
  faq_h='常见问题', faq_p='关于工厂、产品和合作条件的简要回答。',
  faq=[('公司简介','Kanibadam有限责任公司（ООО «Канибадам»）是塔吉克斯坦索格德州卡尼巴达姆市的罐头厂，1929年8月25日投产。分拣、加工、烘干和包装都在自有工厂完成。'),
       ('杏干和带核杏干（Uryuk）有什么区别？','杏干（Kuraga）由去核的杏制成。Uryuk则是整颗带核干制的杏。'),
       ('工厂提供哪些认证和文件？','质量证书和合格证明，以及符合目的国要求的出口和随货单据。工厂已通过HACCP和ISO 22000认证。'),
       ('可以贴牌吗？','可以，我们可为大型经销商以其自有商标进行包装（贴牌）。'),
       ('建议的订货批量是多少？','最佳订货批量为整车22吨。小批量订单也接受，价格将视数量和物流费用而定。'),
       ('用什么货币报价？','报价单以美元计价，也可商定以坚戈或卢布结算。'),
       ('发往哈萨克斯坦的交货条件是什么？','按CPT运至哈萨克斯坦约定目的地，或按DAP送至买方仓库，依据《2020国际贸易术语解释通则》。运费按批次单独核算。'),
       ('能否成为哈萨克斯坦官方经销商？','可以。我们愿意在哈萨克斯坦指定官方经销商。独家经销权可以商谈，取决于采购量和销售计划。'),
       ('付款条件是什么？','基本条件：签订合同后预付30%，收货后支付70%。延期付款、信用证、银行保函或跟单托收可根据采购量另行协商。'),
       ('保质期多长？','不少于12个月。在最佳储存条件下可保持品质达3年，具体视产品而定。'),
       ('目前出口到哪些国家？','俄罗斯和白俄罗斯。我们正在寻找哈萨克斯坦及中亚其他国家的经销商。'),
       ('如何获取报价？','请通过WhatsApp +7 707 039 5167 或邮箱 info@artifact-cis.com 联系我们在哈萨克斯坦的代表，并说明产品、包装、数量和目的国。')],
  ask_h='索取报价单', ask_p='请告诉我们产品、包装规格、数量和目的国。我们在哈萨克斯坦的代表（Artifact Agency，阿拉木图）用英文和俄文回复。',
  f_prod='工厂', f_addr='Kanibadam有限责任公司<br>塔吉克斯坦 索格德州 卡尼巴达姆市 Madaniyat街15号', f_rep='哈萨克斯坦代表', f_ru='Русская версия', f_ag='Artifact Agency（阿拉木图）',
  fine='卡尼巴达姆罐头厂，1929年8月25日投产。HACCP、ISO 22000认证。',
  credits='图片来源：车间、烘干和包装产品照片由Kanibadam LLC提供；杏干和西梅干抠图来自Vecteezy；带核杏干抠图：Miansari66，Wikimedia Commons，公有领域。'),
}
PROD_IMG = ['items/kuraga.webp','items/uryuk.webp','items/prune.webp','cat/shipovnik-wh.webp','cat/kompot-wh.webp','kat-tea-packs.webp']
_kk = os.path.join(os.path.dirname(__file__), 'l_kk.json')
if os.path.exists(_kk): L['kk'] = json.load(open(_kk, encoding='utf8'))
ALTS = [('ru', SITE+'/'), ('kk', SITE+'/kk/'), ('en', SITE+'/en/'), ('zh', SITE+'/zh/'), ('x-default', SITE+'/')]

def lang_page(lang):
    t = L[lang]; url = f'{SITE}/{lang}/'
    schema = ld({'@context':'https://schema.org','@graph':[
        {'@type':'Organization','name':'Kanibadam LLC (ООО «Канибадам»)','url':SITE+'/','description':'Cannery in Kanibadam, Tajikistan. The plant has operated since 25 August 1929.',
         'address':{'@type':'PostalAddress','streetAddress':'15 Madaniyat St','addressLocality':'Kanibadam','addressRegion':'Sughd','addressCountry':'TJ'},
         'contactPoint':{'@type':'ContactPoint','telephone':'+77070395167','email':'info@artifact-cis.com','contactType':'sales','availableLanguage':['en','ru']}},
        {'@type':'FAQPage','inLanguage':lang,'mainEntity':[{'@type':'Question','name':q,'acceptedAnswer':{'@type':'Answer','text':a}} for q,a in t['faq']]}]})
    o = head(lang, t['title'], t['desc'], url, ALTS, extra=schema)
    cur = lambda l: ' aria-current="page"' if l == lang else ''
    o += f'''<header class="top">
  <a class="mark" href="/{lang}/">{t["mark"]}<small>{t["marksub"]}</small></a>
  <div class="right"><span class="lang"><a href="/" hreflang="ru">RU</a><a href="/kk/" hreflang="kk"{cur("kk")}>ҚАЗ</a><a href="/en/" hreflang="en"{cur("en")}>EN</a><a href="/zh/" hreflang="zh"{cur("zh")}>中文</a></span><a class="wa" href="https://wa.me/{WA}"><i></i>WhatsApp</a></div>
</header>
<main>
<div class="phero">
  <div>
    <div class="crumbs">{t["crumbs"]}</div>
    <h1>{t["h1"]}</h1>
    <p class="lead">{t["lead"]}</p>
    <div class="btns"><a class="btn" href="{wa(t["watext"])}" target="_blank" rel="noopener">{t["cta"]}</a><a class="btn ghost" href="mailto:info@artifact-cis.com">{t["cta2"]}</a></div>
  </div>
  <figure class="cut"><img src="/img/items/kuraga.webp" alt="{esc(t["prods"][0][0])}" width="600" height="480"></figure>
</div>
<section class="paper">
<dl class="rows">''' + ''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in t['facts']) + '''</dl>
</section>
<section>
'''
    o += f'<div class="head"><h2>{t["prod_h"]}</h2><p>{t["prod_p"]}</p></div>\n<div class="items">'
    o += ''.join(f'<article><img src="/img/{im}" alt="" loading="lazy" style="height:110px;width:100%;object-fit:contain;margin-bottom:14px"><h3>{a}</h3><p>{b}</p></article>' for (a, b), im in zip(t['prods'], PROD_IMG))
    o += '</div>\n</section>\n'
    o += catalog.section(lang, link=False, cls='after')
    o += '<section class="paper">\n'
    o += f'<div class="head"><h2>{t["proc_h"]}</h2><p>{t["proc_p"]}</p></div>\n<div class="trio">'
    pr = t['proc']
    o += ''.join(f'<figure><img src="/img/{f}" alt="{pr[i*2]}" loading="lazy" width="610" height="458"><figcaption><b>{pr[i*2]}</b>{pr[i*2+1]}</figcaption></figure>' for i, (f, _, _) in enumerate(PROCESS))
    o += f'</div>\n</section>\n<section>\n<div class="head"><h2>{t["terms_h"]}</h2><p>{t["terms_p"]}</p></div>\n<dl class="rows">'
    o += ''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in t['terms'])
    o += f'</dl>\n</section>\n<section class="paper">\n<div class="head"><h2>{t["faq_h"]}</h2><p>{t["faq_p"]}</p></div>\n{faq_html(t["faq"])}\n</section>\n'
    o += f'''<section class="ask">
<div class="head"><h2>{t["ask_h"]}</h2><p>{t["ask_p"]}</p></div>
<div class="btns"><a class="btn" href="{wa(t["watext"])}" target="_blank" rel="noopener">WhatsApp +7 707 039 5167</a><a class="btn ghost" href="mailto:info@artifact-cis.com">info@artifact-cis.com</a></div>
</section>
</main>
<div class="mbar"><a class="btn" href="{wa(t["watext"])}">{t["cta"]}</a></div>
<footer>
  <div class="grid">
    <h2>{t["mark"]}</h2>
    <div><h3>{t["f_prod"]}</h3><p>{t["f_addr"]}</p></div>
    <div><h3>{t["f_rep"]}</h3><p class="big"><a href="https://wa.me/{WA}">+7 707 039 5167</a><br><a href="mailto:info@artifact-cis.com">info@artifact-cis.com</a></p><p>{t["f_ag"]}</p></div>
    <div><h3>RU · ҚАЗ · EN · 中文</h3><p><a href="/">{t["f_ru"]}</a><br><a href="/kk/">Қазақша</a><br><a href="/en/">English</a><br><a href="/zh/">中文</a></p></div>
  </div>
  <p class="fine">{t["fine"]}</p>
  <p class="fine">{t["credits"]}</p>
</footer>
</body>
</html>
'''
    d = os.path.join(ROOT, lang); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'index.html'), 'w', encoding='utf8').write(o)
    return url

if __name__ == '__main__':
    # Главные EN, ZH, KK теперь собирает src/home_i18n.py из русской главной.
    # lang_page() оставлен как запасной вариант, здесь его не вызываем.
    pass
