# Главные страницы EN, ZH и KK собираются из русской главной dist/index.html:
# та же вёрстка, те же блоки, калькулятор партии и вопросы, только текст переведён.
# Запуск после build_catalog.py и до track.py:  python3 src/home_i18n.py
import json, os, re, sys, html
sys.path.insert(0, os.path.dirname(__file__))
import catalog
from pages import L, SITE

ROOT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'dist')
LANGS = ['en', 'zh', 'kk']

# Ссылки на страницы, которые есть только по-русски: в переводах оставляем текст без ссылки.
RU_ONLY = 'kuraga|uryuk|chernosliv|izyum|shipovnik|kompot|chai|specii|konservy'

# (русский, English, 中文, қазақша). Длинные строки заменяются раньше коротких.
T = [
 # шапка
 ('Ассортимент', 'Products', '产品', 'Тауарлар'),
 ('Как готовим', 'How we make it', '生产流程', 'Өндіріс'),
 ('>Условия<', '>Terms<', '>合作条件<', '>Шарттар<'),
 ('>Собрать партию<', '>Build your order<', '>组合订货<', '>Партия жинау<'),
 # первый экран
 ('<span>Сухофрукты</span><span>из Таджикистана</span>', '<span>Dried fruit</span><span>from Tajikistan</span>', '<span>塔吉克斯坦</span><span>干果</span>', '<span>Тәжікстаннан</span><span>кептірілген жемістер</span>'),
 ('Ищем дистрибьюторов в Центральной Азии. Консервный завод в Канибадаме работает с 1929 года. Берём плоды у проверенных фермеров Согдийской области.',
  'We are looking for distributors in Central Asia. The canning factory in Kanibadam has operated since 1929. We buy fruit from vetted farmers in the Sughd region.',
  '我们正在寻找中亚地区的经销商。卡尼巴达姆罐头厂自1929年起投产，原料来自索格德州经过筛选的农户。',
  'Орталық Азиядан дистрибьюторлар іздеп жүрміз. Канибадамдағы консерві зауыты 1929 жылдан бері жұмыс істейді. Жемісті Соғды облысының сенімді фермерлерінен аламыз.'),
 ('Собрать партию и запросить цены', 'Build an order and request prices', '组合订货并索取报价', 'Партия жинап, баға сұрау'),
 ('Написать в WhatsApp', 'Message us on WhatsApp', '通过 WhatsApp 联系', 'WhatsApp-қа жазу'),
 ('Сушёные яблоки', 'Dried apples', '苹果干', 'Кептірілген алма'),
 ('Чернослив', 'Prunes', '西梅干', 'Қара өрік'),
 ('Шиповник', 'Rose hips', '玫瑰果', 'Итмұрын'),
 ('Барбарис', 'Barberry', '小檗果', 'Бөріқарақат'),
 ('Курага', 'Dried apricots', '杏干', 'Курага'),
 ('Урюк', 'Uryuk', '带核杏干', 'Урюк'),
 # цифры
 ('<strong>С 1929 года</strong><span>консервный завод в Канибадаме</span>', '<strong>Since 1929</strong><span>canning factory in Kanibadam</span>', '<strong>始于1929年</strong><span>卡尼巴达姆罐头厂</span>', '<strong>1929 жылдан бері</strong><span>Канибадамдағы консерві зауыты</span>'),
 ('<strong>Россия и Беларусь</strong><span>куда уже отгружаем</span>', '<strong>Russia and Belarus</strong><span>where we already ship</span>', '<strong>俄罗斯和白俄罗斯</strong><span>目前出口市场</span>', '<strong>Ресей және Беларусь</strong><span>қазір тауар жөнелтетін елдер</span>'),
 ('<strong>Своя переработка</strong><span>сортировка, обработка, сушка и фасовка</span>', '<strong>In-house processing</strong><span>sorting, processing, drying and packing</span>', '<strong>自有加工</strong><span>分拣、加工、烘干和包装</span>', '<strong>Өз өндірісіміз</strong><span>сұрыптау, өңдеу, кептіру және қаптау</span>'),
 ('система безопасности пищевой продукции', 'food safety management system', '食品安全管理体系', 'тамақ өнімдерінің қауіпсіздік жүйесі'),
 # почему берут у нас
 ('Почему берут у нас', 'Why buyers choose us', '为什么选择我们', 'Неліктен бізден сатып алады'),
 ('Уже поставляем сухофрукты в Россию и Беларусь.', 'We already supply dried fruit to Russia and Belarus.', '我们已向俄罗斯和白俄罗斯供应干果。', 'Кептірілген жемістерді Ресей мен Беларуське жеткізіп келеміз.'),
 ('<h3>Расчёты</h3>', '<h3>Settlement</h3>', '<h3>结算</h3>', '<h3>Есеп айырысу</h3>'),
 ('Обычно 30% предоплаты и 70% после получения товара. Готовы к расчётам по аккредитиву и инкассо, а также под банковскую гарантию.',
  'Usually 30% prepayment and 70% after you receive the goods. We also work with letters of credit, documentary collection and bank guarantees.',
  '通常预付30%，收货后支付70%。也可采用信用证、跟单托收或银行保函结算。',
  'Әдетте 30% алдын ала төлем және тауарды алғаннан кейін 70%. Аккредитив пен инкассо арқылы, сондай-ақ банк кепілдігімен есеп айырысуға дайынбыз.'),
 ('<h3>Качество</h3>', '<h3>Quality</h3>', '<h3>品质</h3>', '<h3>Сапа</h3>'),
 ('Сортируем вручную на конвейере, сушим в своём комплексе, фасуем на автоматической линии. Работаем по HACCP и ISO 22000.',
  'We sort by hand on a conveyor, dry in our own drying facility and pack on an automatic line. We work to HACCP and ISO 22000.',
  '在输送线上人工分拣，在自有烘干车间烘干，在自动包装线上包装。按HACCP和ISO 22000体系生产。',
  'Конвейерде қолмен сұрыптаймыз, өз кешенімізде кептіреміз, автоматты желіде қаптаймыз. HACCP және ISO 22000 бойынша жұмыс істейміз.'),
 ('<h3>Сорта</h3>', '<h3>Varieties</h3>', '<h3>品种</h3>', '<h3>Сұрыптар</h3>'),
 ('В каталоге завода урюк «Мирсанджали», «Бобои» и «Мачалка», курага «Лимонка», «Хурмои» и сахарный сорт.',
  'The factory catalogue includes Mirsanjali, Boboi and Machalka uryuk, and Limonka, Khurmoi and a sugar-type variety of dried apricots.',
  '工厂产品目录包括Mirsanjali、Boboi和Machalka带核杏干，以及Limonka、Khurmoi和甜杏品种杏干。',
  'Зауыт каталогында «Мирсанджали», «Бобои» және «Мачалка» урюгі, «Лимонка», «Хурмои» және тәтті сұрып курагасы бар.'),
 # что отгружаем
 ('Что отгружаем', 'What we ship', '产品', 'Не жөнелтеміз'),
 ('Сухофрукты, ягоды и компотные смеси в фасовке от 200 г до 5 кг. Цены и калибр указываем в прайсе к каждой партии.',
  'Dried fruit, berries and compote mixes in packs from 200 g to 5 kg. Prices and calibre are given in the price list for each lot.',
  '干果、浆果和煮水干果混合装，包装规格200克至5公斤。价格和果径等级以每批货物的报价单为准。',
  'Кептірілген жемістер, жидектер және компот қоспалары, қаптамасы 200 г-нан 5 кг-ға дейін. Әр партияның бағасы мен калибрін баға тізімінде көрсетеміз.'),
 ('Курага, урюк, изюм, шиповник, компот, маш и лобия в фасовке завода в Канибадаме',
  'Dried apricots, uryuk, raisins, rose hips, compote mix, mung beans and black-eyed peas packed at the Kanibadam factory',
  '卡尼巴达姆工厂包装的杏干、带核杏干、葡萄干、玫瑰果、煮水干果、绿豆和眉豆',
  'Канибадам зауытында қапталған курага, урюк, мейіз, итмұрын, компот, маш және лобия'),
 ('Запросить цену', 'Request a price', '询价', 'Баға сұрау'),
 ('Урюк и курага', 'Uryuk and dried apricots', '带核杏干和杏干', 'Урюк және курага'),
 ('Урюк «Мирсанджали» с косточкой, «Бобои», «Мачалка». Курага: «Лимонка», «Хурмои», «Абрикос», сахарный сорт, а также PARVIZ в коробке.',
  'Uryuk with the pit: Mirsanjali, Boboi, Machalka. Dried apricots: Limonka, Khurmoi, Abrikos, a sugar-type variety, and PARVIZ in boxes.',
  '带核杏干：Mirsanjali、Boboi、Machalka。杏干：Limonka、Khurmoi、Abrikos、甜杏品种，以及盒装PARVIZ。',
  'Сүйегімен кептірілген урюк: «Мирсанджали», «Бобои», «Мачалка». Курага: «Лимонка», «Хурмои», «Абрикос», тәтті сұрып, сондай-ақ қорапқа салынған PARVIZ.'),
 ('Сушёный шиповник завода в Канибадаме', 'Dried rose hips from the Kanibadam factory', '卡尼巴达姆工厂的玫瑰果干', 'Канибадам зауытының кептірілген итмұрыны'),
 ('Шиповник, барбарис, яблоки', 'Rose hips, barberry, apples', '玫瑰果、小檗果、苹果干', 'Итмұрын, бөріқарақат, алма'),
 ('Шиповник для чая и напитков, чёрный барбарис для кулинарии и приправ, сушёные яблоки для компотов и десертов.',
  'Rose hips for teas and drinks, black barberry for cooking and seasonings, dried apples for compotes and desserts.',
  '玫瑰果用于花果茶和饮品，黑果小檗用于烹饪和调味，苹果干用于煮水饮品和甜点。',
  'Итмұрын шай мен сусындарға, қара бөріқарақат тағам мен дәмдеуіштерге, кептірілген алма компот пен десерттерге арналған.'),
 ('Чёрный изюм завода в Канибадаме', 'Black raisins from the Kanibadam factory', '卡尼巴达姆工厂的黑葡萄干', 'Канибадам зауытының қара мейізі'),
 ('>Изюм<', '>Raisins<', '>葡萄干<', '>Мейіз<'),
 ('Слива, чернослив, изюм', 'Dried plums, prunes, raisins', '李子干、西梅干、葡萄干', 'Алхоры, қара өрік, мейіз'),
 ('Для розницы, кондитерского производства и пищевой промышленности. Чёрный изюм фасуем в пакеты по 200 г.',
  'For retail, confectionery and the food industry. We pack black raisins in 200 g bags.',
  '适用于零售、糕点生产和食品工业。黑葡萄干为200克袋装。',
  'Бөлшек саудаға, кондитерлік өндіріске және тамақ өнеркәсібіне. Қара мейізді 200 г-дық пакеттерге қаптаймыз.'),
 ('Компот из сухофруктов завода в Канибадаме', 'Dried fruit compote mix from the Kanibadam factory', '卡尼巴达姆工厂的煮水干果', 'Канибадам зауытының кептірілген жеміс компоты'),
 ('Компотные смеси', 'Compote mixes', '煮水干果混合装', 'Компот қоспалары'),
 ('Состав подбираем под сеть или оптового покупателя. Фасовка: 200 г, 500 г, 1 кг, 5 кг.',
  'We tailor the mix to the retail chain or wholesale buyer. Packs: 200 g, 500 g, 1 kg, 5 kg.',
  '混合配比可按零售连锁或批发客户的需求调配。包装规格：200克、500克、1公斤、5公斤。',
  'Құрамын сауда желісіне немесе көтерме сатып алушыға қарай іріктейміз. Қаптама: 200 г, 500 г, 1 кг, 5 кг.'),
 ('Чай NISSA TEA, четыре вкуса', 'NISSA TEA, four flavours', 'NISSA TEA茶，四种口味', 'NISSA TEA шайы, төрт дәм'),
 ('Чай NISSA TEA', 'NISSA TEA', 'NISSA TEA 茶', 'NISSA TEA шайы'),
 ('77 наименований: фруктовый, зелёный, травяной чай и улун. Фруктовый чай в пачках по 150&nbsp;г.',
  '77 varieties: fruit, green and herbal tea and oolong. Fruit tea comes in 150&nbsp;g packs.',
  '共77个品种：水果茶、绿茶、花草茶和乌龙茶。水果茶为150克盒装。',
  '77 түрі: жеміс, жасыл, шөп шайы және улун. Жеміс шайы 150&nbsp;г-дық қаптамада.'),
 ('Молотые специи серии «Эко» в дой-паках', 'Eco ground spices in doypacks', 'Eco系列香料粉，自立袋包装', '«Эко» сериясының ұнтақталған дәмдеуіштері, дой-пак қаптамада'),
 ('Специи «Эко»', 'Eco spices', 'Eco系列香料', '«Эко» дәмдеуіштері'),
 ('Молотые кориандр, чили, паприка, куркума и чёрный перец. Упаковка: дой-пак с zip-застёжкой.',
  'Ground coriander, chili, paprika, turmeric and black pepper. Packed in zip-lock doypacks.',
  '香菜籽粉、辣椒粉、红椒粉、姜黄粉和黑胡椒粉。包装：带拉链自立袋。',
  'Ұнтақталған кориандр, чили, паприка, куркума және қара бұрыш. Қаптама: zip-құлпы бар дой-пак.'),
 ('Консервы', 'Canned goods', '罐头', 'Консервілер'),
 ('Виноградные листья консервированные', 'Canned vine leaves', '罐装葡萄叶', 'Консервіленген жүзім жапырағы'),
 ('Абрикосовый сок натуральный', 'Natural apricot juice', '天然杏汁', 'Табиғи өрік шырыны'),
 ('Томаты консервированные', 'Canned tomatoes', '番茄罐头', 'Консервіленген қызанақ'),
 ('Огурцы маринованные и консервированные', 'Pickled and canned cucumbers', '腌黄瓜和黄瓜罐头', 'Маринадталған және консервіленген қияр'),
 ('Аджика и овощные закуски', 'Adjika and vegetable appetizers', '阿吉卡辣酱和蔬菜小菜', 'Аджика және көкөніс тіскебасарлары'),
 # от плода до отгрузки
 ('От плода до&nbsp;отгрузки', 'From fruit to&nbsp;shipment', '从鲜果到发货', 'Жемістен жөнелтуге&nbsp;дейін'),
 ('Сортируем, обрабатываем, сушим и фасуем на своём производстве. Так контролируем качество каждой партии.',
  'We sort, process, dry and pack at our own plant. That is how we control the quality of every lot.',
  '分拣、加工、烘干和包装都在自有工厂完成，以此把控每批货物的质量。',
  'Сұрыптау, өңдеу, кептіру және қаптау өз өндірісімізде жүреді. Осылайша әр партияның сапасын бақылаймыз.'),
 ('Ручная сортировка сухофруктов на конвейерной линии', 'Hand sorting of dried fruit on a conveyor line', '在输送线上人工分拣干果', 'Конвейер желісінде кептірілген жемістерді қолмен сұрыптау'),
 ('Мойка абрикосов на линии', 'Washing apricots on the line', '杏子清洗线', 'Өрікті желіде жуу'),
 ('Фасовочная линия с весовым дозатором', 'Packing line with a weigh filler', '配称重计量装置的包装线', 'Салмақ мөлшерлегіші бар қаптау желісі'),
 ('>Сортировка<', '>Sorting<', '>分拣<', '>Сұрыптау<'),
 ('>Мойка<', '>Washing<', '>清洗<', '>Жуу<'),
 ('>Фасовка<', '>Packing<', '>包装<', '>Қаптау<'),
 ('Проверенные фермеры', 'Vetted farmers', '经过筛选的农户', 'Сенімді фермерлер'),
 ('Плоды берём у проверенных фермеров Согдийской области.', 'We buy fruit from vetted farmers in the Sughd region.', '原料采购自索格德州经过筛选的农户。', 'Жемісті Соғды облысының сенімді фермерлерінен аламыз.'),
 ('Вручную сортируем сырьё на конвейерной линии.', 'We sort the raw fruit by hand on a conveyor line.', '在输送线上人工分拣原料。', 'Шикізатты конвейер желісінде қолмен сұрыптаймыз.'),
 ('Обработка и мойка', 'Processing and washing', '加工和清洗', 'Өңдеу және жуу'),
 ('Моем плоды, обрабатываем их на оборудовании завода и проводим фумигацию.', 'We wash the fruit, process it on the factory equipment and fumigate it.', '清洗鲜果，用工厂设备加工并进行熏蒸处理。', 'Жемісті жуамыз, зауыт жабдығында өңдейміз және фумигация жүргіземіз.'),
 ('>Сушка<', '>Drying<', '>烘干<', '>Кептіру<'),
 ('Сушим в своём комплексе до влажности, нужной для хранения.', 'We dry the fruit in our own facility to the moisture level needed for storage.', '在自有烘干车间烘干至适合储存的含水率。', 'Өз кешенімізде сақтауға қажетті ылғалдылыққа дейін кептіреміз.'),
 ('Фасуем на автоматической линии с весовым дозатором, от 200 г до 5 кг. На каждой упаковке штрихкод. Крупным дистрибьюторам делаем товар под их маркой.',
  'We pack on an automatic line with a weigh filler, from 200 g to 5 kg. Every pack carries a barcode. For large distributors we pack under their own brand.',
  '在配称重计量装置的自动包装线上包装，规格200克至5公斤，每包都有条形码。可为大型经销商以其自有品牌包装。',
  'Салмақ мөлшерлегіші бар автоматты желіде 200 г-нан 5 кг-ға дейін қаптаймыз. Әр қаптамада штрихкод бар. Ірі дистрибьюторлар үшін тауарды олардың маркасымен шығарамыз.'),
 ('>Отгрузка<', '>Shipment<', '>发货<', '>Жөнелту<'),
 ('Грузим партию и передаём документы на неё.', 'We load the lot and hand over its documents.', '装运货物并移交随货单据。', 'Партияны тиеп, оның құжаттарын тапсырамыз.'),
 # Канибадам
 ('Канибадам, Согдийская область', 'Kanibadam, Sughd region', '索格德州卡尼巴达姆', 'Канибадам, Соғды облысы'),
 ('Город стоит на севере Таджикистана, в Ферганской долине. По-таджикски его называют Конибодом, что значит «город, богатый миндалём». Консервный завод здесь открыли 25 августа 1929 года. Сегодня мы отгружаем сухофрукты в Россию и Беларусь.',
  'The town lies in northern Tajikistan, in the Fergana Valley. In Tajik it is called Konibodom, which means “a town rich in almonds”. The canning factory opened here on 25 August 1929. Today we ship dried fruit to Russia and Belarus.',
  '卡尼巴达姆位于塔吉克斯坦北部的费尔干纳盆地，塔吉克语称Konibodom，意为“盛产巴旦木的城市”。罐头厂于1929年8月25日在此建成。如今我们向俄罗斯和白俄罗斯出口干果。',
  'Қала Тәжікстанның солтүстігінде, Ферғана аңғарында орналасқан. Тәжікше оны Конибодом деп атайды, бұл «бадамға бай қала» дегенді білдіреді. Консерві зауыты мұнда 1929 жылғы 25 тамызда ашылды. Қазір кептірілген жемістерді Ресей мен Беларуське жөнелтеміз.'),
 ('Сырьё берём у фермеров Согдийской области.', 'We buy raw fruit from farmers in the Sughd region.', '原料采购自索格德州的农户。', 'Шикізатты Соғды облысының фермерлерінен аламыз.'),
 ('Горное озеро в Фанских горах', 'A mountain lake in the Fann Mountains', '范恩山脉的高山湖泊', 'Фан тауларындағы тау көлі'),
 ('Фанские горы, Согдийская область', 'Fann Mountains, Sughd region', '索格德州范恩山脉', 'Фан таулары, Соғды облысы'),
 ('Сушильный комплекс завода', 'The factory drying facility', '工厂烘干车间', 'Зауыттың кептіру кешені'),
 # условия
 ('Условия для оптовых покупателей', 'Terms for wholesale buyers', '批发合作条件', 'Көтерме сатып алушыларға арналған шарттар'),
 ('Прайс и расчёт доставки пришлём под ваш запрос.', 'We send the price list and a freight quote on request.', '报价单和运费核算按需提供。', 'Баға тізімі мен жеткізу есебін сұрауыңыз бойынша жібереміз.'),
 ('<dt>Партия</dt>', '<dt>Lot size</dt>', '<dt>订货批量</dt>', '<dt>Партия</dt>'),
 ('Оптимальная партия: полная фура, 22 т. Меньшие партии тоже принимаем, цена в этом случае зависит от объёма и логистики.',
  'The optimal lot is a full truck, 22 t. We also accept smaller lots; the price then depends on volume and logistics.',
  '最佳批量为整车22吨。也接受小批量订单，价格视数量和物流而定。',
  'Ең тиімді партия: толық фура, 22 т. Кішірек партияларды да қабылдаймыз, бұл жағдайда баға көлем мен логистикаға байланысты.'),
 ('<dt>Цены</dt>', '<dt>Prices</dt>', '<dt>价格</dt>', '<dt>Бағалар</dt>'),
 ('Прайс в долларах США. По договорённости считаем в тенге или рублях.', 'The price list is in US dollars. Prices in tenge or roubles can be agreed.', '报价单以美元计价，也可商定以坚戈或卢布结算。', 'Баға тізімі АҚШ долларымен. Келісім бойынша теңгемен немесе рубльмен есептейміз.'),
 ('<dt>Доставка в Казахстан</dt>', '<dt>Delivery to Kazakhstan</dt>', '<dt>发往哈萨克斯坦</dt>', '<dt>Қазақстанға жеткізу</dt>'),
 ('На условиях CPT до согласованного пункта назначения в Казахстане или DAP до вашего склада, по Incoterms 2020. Стоимость доставки считаем отдельно для каждой партии.',
  'On CPT terms to an agreed destination in Kazakhstan or DAP to your warehouse, Incoterms 2020. We quote freight separately for each lot.',
  '按CPT运至哈萨克斯坦约定目的地，或按DAP送至买方仓库，依据《2020国际贸易术语解释通则》。运费按批次单独核算。',
  'Қазақстандағы келісілген межелі пунктке дейін CPT немесе сіздің қоймаңызға дейін DAP шарттарымен, Incoterms 2020 бойынша. Жеткізу құнын әр партияға бөлек есептейміз.'),
 ('CPT до согласованного пункта назначения в Казахстане или DAP до вашего склада, по Incoterms 2020. Стоимость доставки считаем отдельно для каждой партии.',
  'CPT to an agreed destination in Kazakhstan or DAP to your warehouse, Incoterms 2020. We quote freight separately for each lot.',
  '按CPT运至哈萨克斯坦约定目的地，或按DAP送至买方仓库，依据《2020国际贸易术语解释通则》。运费按批次单独核算。',
  'Қазақстандағы келісілген межелі пунктке дейін CPT немесе сіздің қоймаңызға дейін DAP, Incoterms 2020 бойынша. Жеткізу құнын әр партияға бөлек есептейміз.'),
 ('<dt>Оплата</dt>', '<dt>Payment</dt>', '<dt>付款</dt>', '<dt>Төлем</dt>'),
 ('30% предоплаты после подписания контракта, 70% после получения товара. Отсрочку платежа, аккредитив, банковскую гарантию или инкассо обсуждаем отдельно.',
  '30% prepayment after the contract is signed, 70% after you receive the goods. Deferred payment, a letter of credit, a bank guarantee or documentary collection can be discussed separately.',
  '签订合同后预付30%，收货后支付70%。延期付款、信用证、银行保函或跟单托收可另行协商。',
  'Келісімшартқа қол қойылғаннан кейін 30% алдын ала төлем, тауарды алғаннан кейін 70%. Төлемді кейінге қалдыру, аккредитив, банк кепілдігі немесе инкассо бөлек талқыланады.'),
 ('<dt>Срок годности</dt>', '<dt>Shelf life</dt>', '<dt>保质期</dt>', '<dt>Жарамдылық мерзімі</dt>'),
 ('Не менее 12 месяцев. При оптимальных условиях хранения до 3 лет, точный срок зависит от товара.',
  'At least 12 months. Up to 3 years under optimal storage conditions; the exact term depends on the product.',
  '不少于12个月。在最佳储存条件下可达3年，具体视产品而定。',
  'Кемінде 12 ай. Оңтайлы сақтау жағдайында 3 жылға дейін, нақты мерзім тауарға байланысты.'),
 ('<dt>Фасовка сухофруктов</dt>', '<dt>Dried fruit packs</dt>', '<dt>干果包装</dt>', '<dt>Кептірілген жемістердің қаптамасы</dt>'),
 ('От 200 г до 5 кг. Курагу, урюк и компотные смеси фасуем по 200 г, 500 г, 1 кг и 5 кг. На каждой упаковке штрихкод.',
  'From 200 g to 5 kg. We pack dried apricots, uryuk and compote mixes in 200 g, 500 g, 1 kg and 5 kg. Every pack carries a barcode.',
  '200克至5公斤。杏干、带核杏干和煮水干果混合装有200克、500克、1公斤和5公斤四种规格。每包都有条形码。',
  '200 г-нан 5 кг-ға дейін. Курага, урюк және компот қоспаларын 200 г, 500 г, 1 кг және 5 кг етіп қаптаймыз. Әр қаптамада штрихкод бар.'),
 ('<dt>Под вашей маркой</dt>', '<dt>Your brand</dt>', '<dt>贴牌</dt>', '<dt>Сіздің маркаңызбен</dt>'),
 ('Крупным дистрибьюторам упаковываем товар под их торговой маркой.', 'For large distributors we pack goods under their own trademark.', '可为大型经销商以其自有商标包装。', 'Ірі дистрибьюторлар үшін тауарды олардың сауда маркасымен қаптаймыз.'),
 ('<dt>Документы</dt>', '<dt>Documents</dt>', '<dt>文件</dt>', '<dt>Құжаттар</dt>'),
 ('Сертификаты качества и соответствия, экспортные и товаросопроводительные документы по требованиям страны назначения. Производство сертифицировано по HACCP и ISO 22000.',
  'Quality and conformity certificates, export and shipping documents as required by the destination country. Production is certified to HACCP and ISO 22000.',
  '质量证书和合格证明，以及符合目的国要求的出口和随货单据。工厂已通过HACCP和ISO 22000认证。',
  'Сапа және сәйкестік сертификаттары, межелі елдің талаптарына сай экспорттық және тауарға ілеспе құжаттар. Өндіріс HACCP және ISO 22000 бойынша сертификатталған.'),
 ('Для продажи в Казахстане на этикетку добавляют текст на казахском языке.', 'For sale in Kazakhstan, Kazakh-language text is added to the label.', '在哈萨克斯坦销售时，标签上需加注哈萨克语文字。', 'Қазақстанда сату үшін затбелгіге қазақ тіліндегі мәтін қосылады.'),
 ('<dt>Образцы</dt>', '<dt>Samples</dt>', '<dt>样品</dt>', '<dt>Үлгілер</dt>'),
 ('Даём на оценку.', 'Available for evaluation.', '可提供样品供评估。', 'Бағалау үшін береміз.'),
 ('<dt>Дистрибьютор в Казахстане</dt>', '<dt>Distributor in Kazakhstan</dt>', '<dt>哈萨克斯坦经销商</dt>', '<dt>Қазақстандағы дистрибьютор</dt>'),
 ('Готовы назначить официального дистрибьютора. Эксклюзив на Казахстан обсуждаем: он зависит от объёмов закупок и плана продаж.',
  'We are ready to appoint an official distributor. Exclusivity for Kazakhstan is open for discussion and depends on purchase volumes and the sales plan.',
  '我们愿意指定官方经销商。哈萨克斯坦独家经销权可以商谈，取决于采购量和销售计划。',
  'Ресми дистрибьютор тағайындауға дайынбыз. Қазақстандағы эксклюзивті құқықты талқылаймыз: ол сатып алу көлеміне және сату жоспарына байланысты.'),
 # пробная партия
 ('Соберите пробную партию', 'Build a trial lot', '组合试订单', 'Сынақ партиясын жинаңыз'),
 ('Задайте вес по каждой группе. Мы пришлём цены и условия на этот состав.', 'Set the weight for each group. We will send prices and terms for this mix.', '设置每类产品的重量，我们将按此组合发送价格和条件。', 'Әр топ бойынша салмақты белгілеңіз. Осы құрамға бағалар мен шарттарды жібереміз.'),
 ('<small>тонн</small>', '<small>tonnes</small>', '<small>吨</small>', '<small>тонна</small>'),
 ('Шкала показывает одну полную фуру, 22 тонны. Это ориентир, точную загрузку считаем по упаковке.',
  'The bar shows one full truck, 22 tonnes. This is a guide; we calculate the exact load from the packaging.',
  '刻度代表一整车，即22吨。仅供参考，实际装载量按包装计算。',
  'Шкала бір толық фураны, 22 тоннаны көрсетеді. Бұл бағдар ғана, нақты жүкті қаптамаға қарай есептейміз.'),
 ('"Больше одной фуры: около "+Math.ceil(t/22)+" машин по 22 тонны. Это ориентир, точную загрузку считаем по упаковке."',
  '"More than one truck: about "+Math.ceil(t/22)+" trucks of 22 tonnes. This is a guide; we calculate the exact load from the packaging."',
  '"超过一整车：约"+Math.ceil(t/22)+"辆22吨货车。仅供参考，实际装载量按包装计算。"',
  '"Бір фурадан көп: шамамен "+Math.ceil(t/22)+" көлік, әрқайсысы 22 тонна. Бұл бағдар ғана, нақты жүкті қаптамаға қарай есептейміз."'),
 ('Компания и город', 'Company and city', '公司和城市', 'Компания және қала'),
 ('Ваше имя', 'Your name', '您的姓名', 'Атыңыз'),
 ('Отправить состав в WhatsApp', 'Send this mix on WhatsApp', '通过 WhatsApp 发送组合', 'Құрамды WhatsApp-қа жіберу'),
 ('Откроется WhatsApp с готовым сообщением. Отвечает представитель в Казахстане.',
  'WhatsApp opens with a pre-filled message. Our representative in Kazakhstan replies in English and Russian.',
  '将打开WhatsApp并附上已填好的消息。我们在哈萨克斯坦的代表用英文或俄文回复。',
  'WhatsApp дайын хабарламамен ашылады. Қазақстандағы өкіл жауап береді.'),
 ('Слива и чернослив', 'Dried plums and prunes', '李子干和西梅干', 'Алхоры және қара өрік'),
 ('Шиповник и барбарис', 'Rose hips and barberry', '玫瑰果和小檗果', 'Итмұрын және бөріқарақат'),
 ('0 т</output>', '0 t</output>', '0 吨</output>', '0 т</output>'),
 ('fmt(v)+" т"', 'fmt(v)+" t"', 'fmt(v)+" 吨"', 'fmt(v)+" т"'),
 ('fmt(+r.value)+" т"', 'fmt(+r.value)+" t"', 'fmt(+r.value)+" 吨"', 'fmt(+r.value)+" т"'),
 ('"Добрый день. Интересуют сухофрукты из Таджикистана."', '"Good afternoon. We are interested in dried fruit from Tajikistan."', '"您好。我们对塔吉克斯坦干果感兴趣。"', '"Сәлеметсіз бе. Тәжікстаннан кептірілген жемістер қызықтырады."'),
 ('" Состав партии: "', '" Lot mix: "', '"货物组合："', '" Партия құрамы: "'),
 ('" Компания: "', '" Company: "', '"公司："', '" Компания: "'),
 ('" Меня зовут "', '" My name is "', '"我的名字是"', '" Менің атым "'),
 ('" Пришлите, пожалуйста, цены и условия."', '" Please send prices and terms."', '"请发送价格和条件。"', '" Бағалар мен шарттарды жіберуіңізді сұраймыз."'),
 # вопросы
 ('Вопросы покупателей', 'Buyer questions', '常见问题', 'Сатып алушылардың сұрақтары'),
 ('Коротко о заводе, товаре и условиях.', 'Short answers about the factory, products and terms.', '关于工厂、产品和合作条件的简要回答。', 'Зауыт, тауар және шарттар туралы қысқаша.'),
 ('Что это за завод?', 'What is this factory?', '这是一家什么样的工厂？', 'Бұл қандай зауыт?'),
 ('Консервный завод в Канибадаме, Согдийская область Таджикистана. Завод работает с 25 августа 1929 года, сейчас это ООО «Канибадам». Сортировку, обработку, сушку и фасовку сухофруктов делаем на своём производстве, сырьё берём у проверенных фермеров региона.',
  'A canning factory in Kanibadam, Sughd region, Tajikistan. It has operated since 25 August 1929 and is now Kanibadam LLC. We sort, process, dry and pack dried fruit at our own plant and buy raw fruit from vetted farmers in the region.',
  '位于塔吉克斯坦索格德州卡尼巴达姆市的罐头厂，1929年8月25日投产，现为Kanibadam有限责任公司。干果的分拣、加工、烘干和包装都在自有工厂完成，原料采购自当地经过筛选的农户。',
  'Тәжікстанның Соғды облысы, Канибадамдағы консерві зауыты. Зауыт 1929 жылғы 25 тамыздан бері жұмыс істейді, қазір бұл «Канибадам» ЖШС. Кептірілген жемістерді сұрыптау, өңдеу, кептіру және қаптау өз өндірісімізде жүреді, шикізатты өңірдің сенімді фермерлерінен аламыз.'),
 ('Что такое Tajikfruit?', 'What is Tajikfruit?', 'Tajikfruit是什么？', 'Tajikfruit деген не?'),
 ('Под этим названием сухофрукты завода «Канибадам» продаются оптом на нашем сайте и на торговых площадках. С покупателями работает представитель завода в Казахстане, Artifact Agency.',
  'Dried fruit from the Kanibadam factory is sold wholesale under this name on our website and on B2B marketplaces. Buyers deal with the factory\'s representative in Kazakhstan, Artifact Agency.',
  '卡尼巴达姆工厂的干果以Tajikfruit这一名称在本网站和各贸易平台上批发销售。采购事宜由工厂驻哈萨克斯坦代表Artifact Agency负责对接。',
  '«Канибадам» зауытының кептірілген жемістері біздің сайтта және сауда алаңдарында осы атаумен көтерме сатылады. Сатып алушылармен зауыттың Қазақстандағы өкілі Artifact Agency жұмыс істейді.'),
 ('Какие сухофрукты вы продаёте оптом?', 'Which dried fruit do you sell wholesale?', '批发哪些干果？', 'Қандай кептірілген жемістерді көтерме сатасыздар?'),
 ('Курагу, урюк, чернослив, сушёную сливу, чёрный изюм, шиповник, чёрный барбарис, сушёные яблоки и смеси для компота. Кроме сухофруктов поставляем консервы, специи и чай NISSA TEA.',
  'Dried apricots, uryuk, prunes, dried plums, black raisins, rose hips, black barberry, dried apples and compote mixes. Besides dried fruit we supply canned goods, spices and NISSA TEA.',
  '杏干、带核杏干、西梅干和李子干、黑葡萄干、玫瑰果、黑果小檗和苹果干，以及煮水干果混合装。除干果外，还供应罐头、香料和NISSA TEA茶。',
  'Курага, урюк, қара өрік пен кептірілген алхоры, қара мейіз, итмұрын, қара бөріқарақат пен кептірілген алма, компот қоспалары. Кептірілген жемістерден бөлек консервілер, дәмдеуіштер және NISSA TEA шайын жеткіземіз.'),
 ('Какая фасовка?', 'What pack sizes do you offer?', '有哪些包装规格？', 'Қаптамасы қандай?'),
 ('Какая минимальная партия?', 'What is the minimum lot?', '最小订货量是多少？', 'Ең аз партия қанша?'),
 ('В какой валюте прайс?', 'Which currency is the price list in?', '报价用什么货币？', 'Баға тізімі қай валютада?'),
 ('В долларах США. По договорённости считаем в тенге или рублях.', 'US dollars. Prices in tenge or roubles can be agreed.', '美元。也可商定以坚戈或卢布结算。', 'АҚШ долларымен. Келісім бойынша теңгемен немесе рубльмен есептейміз.'),
 ('Как доставляете в Казахстан?', 'How do you deliver to Kazakhstan?', '如何发货到哈萨克斯坦？', 'Қазақстанға қалай жеткізесіздер?'),
 ('Как оплатить поставку?', 'How do we pay for a shipment?', '如何付款？', 'Жеткізілімді қалай төлеуге болады?'),
 ('Базовые условия: 30% предоплаты после подписания контракта и 70% после получения товара. Отсрочку платежа, аккредитив, банковскую гарантию или инкассо обсуждаем отдельно, с учётом объёмов.',
  'Standard terms: 30% prepayment after the contract is signed and 70% after you receive the goods. Deferred payment, a letter of credit, a bank guarantee or documentary collection can be discussed separately, depending on volumes.',
  '基本条件：签订合同后预付30%，收货后支付70%。延期付款、信用证、银行保函或跟单托收可根据采购量另行协商。',
  'Негізгі шарттар: келісімшартқа қол қойылғаннан кейін 30% алдын ала төлем және тауарды алғаннан кейін 70%. Төлемді кейінге қалдыру, аккредитив, банк кепілдігі немесе инкассо көлемге қарай бөлек талқыланады.'),
 ('Какой срок годности?', 'What is the shelf life?', '保质期多长？', 'Жарамдылық мерзімі қанша?'),
 ('Не менее 12 месяцев. При оптимальных условиях хранения товар сохраняет качество до 3 лет, точный срок зависит от вида продукции.',
  'At least 12 months. Under optimal storage conditions the goods keep their quality for up to 3 years; the exact term depends on the product.',
  '不少于12个月。在最佳储存条件下可保持品质达3年，具体视产品而定。',
  'Кемінде 12 ай. Оңтайлы сақтау жағдайында тауар сапасын 3 жылға дейін сақтайды, нақты мерзім өнім түріне байланысты.'),
 ('Какие документы идут с партией?', 'Which documents come with a lot?', '每批货物附带哪些文件？', 'Партиямен бірге қандай құжаттар беріледі?'),
 ('Можно стать официальным дистрибьютором в Казахстане?', 'Can we become your official distributor in Kazakhstan?', '能否成为哈萨克斯坦官方经销商？', 'Қазақстанда ресми дистрибьюторларыңыз бола аламыз ба?'),
 ('<div class="a">Да. ', '<div class="a">Yes. ', '<div class="a">可以。', '<div class="a">Иә. '),
 ('Куда вы уже отгружаете?', 'Where do you ship now?', '目前出口到哪些国家？', 'Қазір қайда жөнелтесіздер?'),
 ('В Россию и Беларусь. Сейчас ищем дистрибьюторов в Казахстане и других странах Центральной Азии.',
  'To Russia and Belarus. We are now looking for distributors in Kazakhstan and other Central Asian countries.',
  '俄罗斯和白俄罗斯。我们正在寻找哈萨克斯坦及中亚其他国家的经销商。',
  'Ресей мен Беларуське. Қазір Қазақстаннан және Орталық Азияның басқа елдерінен дистрибьюторлар іздеп жүрміз.'),
 ('Как запросить прайс?', 'How do we get the price list?', '如何获取报价？', 'Баға тізімін қалай сұрауға болады?'),
 ('Напишите представителю в Казахстане в WhatsApp (+7 707 039 5167) или на info@artifact-cis.com. Укажите позиции, фасовку, объём и страну поставки.',
  'Message our representative in Kazakhstan on WhatsApp (+7 707 039 5167) or at info@artifact-cis.com. List the products, pack size, volume and destination country.',
  '请通过WhatsApp（+7 707 039 5167）或邮箱 info@artifact-cis.com 联系我们在哈萨克斯坦的代表，并注明产品、包装、数量和目的国。',
  'Қазақстандағы өкілге WhatsApp (+7 707 039 5167) арқылы немесе info@artifact-cis.com поштасына жазыңыз. Позицияларды, қаптаманы, көлемді және жеткізу елін көрсетіңіз.'),
 # нижняя панель и подвал
 ('>Запросить цены<', '>Request prices<', '>索取报价<', '>Баға сұрау<'),
 ('<h3>Товары</h3>', '<h3>Products</h3>', '<h3>产品</h3>', '<h3>Тауарлар</h3>'),
 ('>Специи<', '>Spices<', '>香料<', '>Дәмдеуіштер<'),
 ('<h3>Производство</h3>', '<h3>Factory</h3>', '<h3>工厂</h3>', '<h3>Өндіріс</h3>'),
 ('ООО «Канибадам»<br>Таджикистан, Согдийская область, г. Канибадам, ул. Маданият, 15',
  'Kanibadam LLC<br>15 Madaniyat St, Kanibadam, Sughd region, Tajikistan',
  'Kanibadam有限责任公司<br>塔吉克斯坦 索格德州 卡尼巴达姆市 Madaniyat街15号',
  '«Канибадам» ЖШС<br>Тәжікстан, Соғды облысы, Канибадам қ., Маданият к-сі, 15'),
 ('<h3>Представитель в Казахстане</h3>', '<h3>Representative in Kazakhstan</h3>', '<h3>哈萨克斯坦代表</h3>', '<h3>Қазақстандағы өкіл</h3>'),
 ('Artifact Agency, Алматы', 'Artifact Agency, Almaty', 'Artifact Agency（阿拉木图）', 'Artifact Agency, Алматы'),
 ('Источники фотографий', 'Photo credits', '图片来源', 'Фото дереккөздері'),
 ('Набросок сайта, подготовило Artifact Agency. Фото цеха, сушильного комплекса и товара в пакетах: ООО «Канибадам». Wikimedia Commons: Фанские горы, Prof. Mortel, CC BY 2.0; урюк без фона, Miansari66, общественное достояние; сушёные яблоки без фона, Tiia Monto, CC BY-SA 4.0. Шиповник в карусели: Pixabay. Vecteezy: курага и чернослив без фона. Снимки стоят на время наброска.',
  'Site draft prepared by Artifact Agency. Photos of the workshop, drying facility and packed goods: Kanibadam LLC. Wikimedia Commons: Fann Mountains, Prof. Mortel, CC BY 2.0; uryuk cutout, Miansari66, public domain; dried apple cutout, Tiia Monto, CC BY-SA 4.0. Rose hips in the carousel: Pixabay. Vecteezy: dried apricot and prune cutouts. These photos are placeholders for the draft.',
  '网站草稿由Artifact Agency制作。车间、烘干车间和袋装产品照片：Kanibadam有限责任公司。Wikimedia Commons：范恩山脉，Prof. Mortel，CC BY 2.0；带核杏干抠图，Miansari66，公有领域；苹果干抠图，Tiia Monto，CC BY-SA 4.0。轮播中的玫瑰果：Pixabay。Vecteezy：杏干和西梅干抠图。以上图片为草稿阶段临时使用。',
  'Сайт жобасын Artifact Agency дайындады. Цех, кептіру кешені және пакеттегі тауар суреттері: «Канибадам» ЖШС. Wikimedia Commons: Фан таулары, Prof. Mortel, CC BY 2.0; фонсыз урюк, Miansari66, қоғамдық игілік; фонсыз кептірілген алма, Tiia Monto, CC BY-SA 4.0. Каруселдегі итмұрын: Pixabay. Vecteezy: фонсыз курага мен қара өрік. Суреттер жоба кезеңіне уақытша қойылған.'),
 ('Канибадам', 'Kanibadam', 'Kanibadam', 'Канибадам'),
]
IDX = {'en': 1, 'zh': 2, 'kk': 3}
LOCALE = {'en': 'en_US', 'zh': 'zh_CN', 'kk': 'kk_KZ'}
SWITCH = [('ru', '/', 'RU', 'Русский'), ('kk', '/kk/', 'ҚАЗ', 'Қазақша'), ('en', '/en/', 'EN', 'English'), ('zh', '/zh/', '中文', '中文')]
ORG = {'@context': 'https://schema.org', '@type': 'Organization', 'name': 'Kanibadam LLC (ООО «Канибадам»)', 'alternateName': ['Tajikfruit', 'Kanibadam'], 'url': SITE + '/',
       'logo': SITE + '/img/og.jpg', 'description': 'Wholesale dried fruit from a cannery in Kanibadam, Tajikistan, in operation since 25 August 1929.',
       'address': {'@type': 'PostalAddress', 'streetAddress': '15 Madaniyat St', 'addressLocality': 'Kanibadam', 'addressRegion': 'Sughd', 'addressCountry': 'TJ'},
       'contactPoint': {'@type': 'ContactPoint', 'telephone': '+77070395167', 'email': 'info@artifact-cis.com', 'contactType': 'sales', 'availableLanguage': ['en', 'ru']}}

HERO_CSS = {
 'kk': '.hero h1{font-size:clamp(26px,6.4vw,104px)}@media (max-width:640px){.hero h1{font-size:7.4vw}.hero h1 span:first-child{font-size:11.6vw}}',
}

def sub1(s, old, new, lang):
    if old not in s:
        raise SystemExit(f'[{lang}] не нашлось: {old[:70]}')
    return s.replace(old, new)

def build(lang):
    s = open(os.path.join(ROOT, 'index.html'), encoding='utf8').read()
    t = L[lang]; url = f'{SITE}/{lang}/'
    # каталог фасовки на нужном языке
    s = re.sub(r'<!--catalog-->.*?<!--/catalog-->', lambda m: '<!--catalog-->\n' + catalog.section(lang, link=False) + '<!--/catalog-->', s, flags=re.S)
    # имя сайта Google читает только на главной домена
    s = re.sub(r'<script type="application/ld\+json">\{"@context":"https://schema.org","@type":"WebSite".*?</script>\n', '', s, count=1)
    # шапка документа
    s = sub1(s, '<html lang="ru"', f'<html lang="{lang}"', lang)
    s = re.sub(r'<title>.*?</title>', '<title>' + html.escape(t['title']) + '</title>', s, count=1)
    s = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{html.escape(t["desc"])}">', s, count=1)
    s = sub1(s, f'<link rel="canonical" href="{SITE}/">', f'<link rel="canonical" href="{url}">', lang)
    s = sub1(s, 'content="ru_RU"', f'content="{LOCALE[lang]}"', lang)
    s = sub1(s, f'<meta property="og:url" content="{SITE}/">', f'<meta property="og:url" content="{url}">', lang)
    s = re.sub(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{html.escape(t["title"])}">', s, count=1)
    s = re.sub(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{html.escape(t["desc"])}">', s, count=1)
    s = re.sub(r'<script type="application/ld\+json">\{"@context":"https://schema.org","@type":"Organization".*?</script>', '<!--org-->', s, count=1, flags=re.S)
    s = re.sub(r'<script type="application/ld\+json">\{"@context": "https://schema.org", "@type": "FAQPage".*?</script>\n?', '', s, count=1, flags=re.S)
    # ссылки: русские страницы товаров и журнал убираем, пути делаем от корня
    s = re.sub(r'<a href="(?:%s)/">(.*?)</a>' % RU_ONLY, r'\1', s)
    s = sub1(s, '    <a href="stati/">Журнал</a>\n', '', lang)
    s = sub1(s, '<p style="margin-top:14px"><a href="stati/">Журнал о сухофруктах</a></p>\n', '', lang)
    other = [x for x in SWITCH if x[0] != lang]
    s = sub1(s, '<span class="lang"><a href="kk/" hreflang="kk">ҚАЗ</a><a href="en/" hreflang="en">EN</a><a href="zh/" hreflang="zh">中文</a></span>',
             '<span class="lang">' + ''.join(f'<a href="{u}" hreflang="{l}">{a}</a>' for l, u, a, _ in other) + '</span>', lang)
    s = sub1(s, '<p><a href="kk/">Қазақша</a> · <a href="en/">English</a> · <a href="zh/">中文</a></p>',
             '<p style="margin-top:14px">' + ' · '.join(f'<a href="{u}">{n}</a>' for l, u, _, n in other) + '</p>', lang)
    s = s.replace('src="img/', 'src="/img/').replace('href="favicon.svg"', 'href="/favicon.svg"')
    # заголовок первого экрана: длина слов другая, подгоняем кегль
    s = sub1(s, '</style>', HERO_CSS.get(lang, '') + '</style>', lang)
    if lang == 'zh':
        s = sub1(s, 'G[i][0]+": "+fmt', 'G[i][0]+"："+fmt', lang)
        s = sub1(s, 'parts.join(", ")+"."', 'parts.join("，")+"。"', lang)
        s = sub1(s, '"+co+"."', '"+co+"。"', lang)
        s = sub1(s, '"+nm+"."', '"+nm+"。"', lang)
    if lang != 'kk':
        s = sub1(s, 'const fmt=v=>String(v).replace(".",",");', 'const fmt=v=>String(v);', lang)
    # текст
    k = IDX[lang]
    for row in sorted(T, key=lambda r: -len(r[0])):
        s = sub1(s, row[0], row[k], lang)
    s = sub1(s, '<!--org-->', '<script type="application/ld+json">' + json.dumps(ORG, ensure_ascii=False) + '</script>', lang)
    if lang == 'zh':
        s = re.sub(r'([。：；，]) (?=[\u4e00-\u9fffA-Za-z0-9])', r'\1', s)
    # вопросы в разметке для поисковиков, из переведённых ответов
    qa = re.findall(r'<details><summary>(.*?)</summary><div class="a">(.*?)</div></details>', s, flags=re.S)
    faq = {'@context': 'https://schema.org', '@type': 'FAQPage', 'inLanguage': lang, 'mainEntity': [
        {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': re.sub(r'<[^>]+>', '', a)}} for q, a in qa]}
    s = sub1(s, '</style>\n', '</style>\n<script type="application/ld+json">' + json.dumps(faq, ensure_ascii=False) + '</script>\n', lang)
    # проверки
    rel = re.findall(r'(?:href|src)="(?!https?:|/|#|mailto:|tel:)([^"]*)"', s)
    if rel: raise SystemExit(f'[{lang}] относительные ссылки: {rel}')
    if lang != 'kk':
        body = re.sub(r'<script.*?</script>|<style.*?</style>|<!--.*?-->|<p class="lab">.*?</p>', '', s, flags=re.S)
        js = ''.join(re.findall(r'<script>.*?</script>', s, flags=re.S))
        left = set(re.findall(r'[\u0400-\u04FF]+', body + js)) - {'ҚАЗ', 'Қазақша', 'Русский'}
        if left: raise SystemExit(f'[{lang}] остался русский текст: {sorted(left)[:30]}')
    d = os.path.join(ROOT, lang); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'index.html'), 'w', encoding='utf8').write(s)
    return url

if __name__ == '__main__':
    for lg in LANGS: print(build(lg))
