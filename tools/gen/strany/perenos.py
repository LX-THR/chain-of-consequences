"""Глава «Чистота за счёт других (своё/привезённое за 2024 год, гонка выбросов)»."""
from .core import *  # noqa: F401,F403 — общие помощники, данные, out
from .widgets import *  # noqa: F401,F403

# ═════════ 5. ЧИСТОТА ЗА СЧЁТ ДРУГИХ ═════════
pairs = [(c, DATA[key(c)]['terr24'], DATA[key(c)].get('cons')) for c in ORDER]
pairs = [p for p in pairs if p[2] is not None]
pairs.sort(key=lambda p: -((p[2] - p[1]) / p[1]))
mx = max(max(p[1], p[2]) for p in pairs)
rows = ''
for c, tv, cv in pairs:
    d = round((cv - tv) / tv * 100)
    rows += ('<div class="db"><span class="db-n">%s%s</span><span class="db-t"><i class="db-a" style="--w:%.1f%%"></i><i class="db-b" style="--w:%.1f%%"></i></span>'
             '<b class="%s">%s%d%%</b></div>\n') % (F(c), t(*C[c]), tv / mx * 100, cv / mx * 100, 'up' if d > 0 else 'down', '+' if d > 0 else '−', abs(d))
body = chead(('Тема 4 · Перенос', 'Theme 4 · Offshoring', 'თემა 4 · გადატანა'),
             ('Чистота за счёт других', 'Clean at others’ expense', 'სისუფთავე სხვების ხარჯზე'),
             ('Обычно страна считает только выбросы на своей территории. Если добавить выбросы, которые ушли на производство купленных ею товаров, и вычесть то, что она сделала на экспорт, картина меняется.',
              'A country usually counts only the emissions on its own territory. Add the emissions that went into making the goods it buys, subtract what it made for export, and the picture changes.',
              'ჩვეულებრივ, ქვეყანა მხოლოდ თავის ტერიტორიაზე არსებულ ემისიებს ითვლის. თუ დავამატებთ ემისიებს, რომლებიც მის მიერ ნაყიდი საქონლის წარმოებას მოხმარდა, და გამოვაკლებთ ექსპორტისთვის დამზადებულს, სურათი იცვლება.'))
body += ('<div class="block"><div class="bh"><span class="tag t-show">Наглядно</span><h3>%s</h3><span class="muted small">%s</span></div>\n'
         '<div class="dblg"><span><i class="db-a"></i>%s</span><span><i class="db-b"></i>%s</span></div>\n<div class="dbars">\n%s</div>\n<p class="note">%s %s %s</p></div>\n') % (
    t('Своё и привезённое: т CO₂ на человека', 'Own and imported: t CO₂ per person', 'საკუთარი და შემოტანილი: ტ CO₂ ერთ ადამიანზე'),
    t('Справа — насколько след потребления больше или меньше выбросов внутри страны (2024)', 'On the right: how much the consumption footprint exceeds or falls short of domestic emissions (2024)', 'მარჯვნივ — რამდენად მეტი ან ნაკლებია მოხმარების კვალი ქვეყნის შიდა ემისიებზე (2024)'),
    t('Выбросы внутри страны', 'Emissions inside the country', 'ემისიები ქვეყნის შიგნით'), t('С учётом импорта и экспорта', 'Counting imports and exports', 'იმპორტისა და ექსპორტის გათვალისწინებით'), rows,
    t('Для ДР Конго следа потребления нет в данных. Только CO₂ от топлива и цемента. Источники:', 'DR Congo has no consumption footprint in the data. Fossil fuel and cement CO₂ only. Sources:', 'კდრ-ისთვის მოხმარების კვალი მონაცემებში არ არის. მხოლოდ საწვავისა და ცემენტის CO₂. წყაროები:'),
    src('gcb'), src('gcbc'))
body += '<div class="grid2">\n'
body += fact(('Дания: 4,5 т дома и 8,0 т с покупками', 'Denmark: 4.5 t at home, 8.0 t with purchases', 'დანია: 4,5 ტ სახლში და 8,0 ტ შენაძენებით'),
             [('Покупки', 'Purchases', 'შენაძენები'), ('Заводы в Азии', 'Factories in Asia', 'ქარხნები აზიაში'), ('След +77%', 'Footprint +77%', 'კვალი +77%')],
             ('В 2024 году внутри Дании выбрасывалось 4,5 т CO₂ на человека, а с учётом товаров, сделанных для датчан за границей, — 8,0 т. Похожий разрыв у Коста-Рики (+62%), Швеции (+58%) и Евросоюза в целом (+35%).',
              'In 2024, emissions inside Denmark were 4.5 t of CO₂ per person; counting goods made abroad for Danes, they were 8.0 t. Costa Rica (+62%), Sweden (+58%) and the EU as a whole (+35%) show similar gaps.',
              '2024 წელს დანიის შიგნით ერთ ადამიანზე 4,5 ტ CO₂ გამოიყოფოდა, ხოლო საზღვარგარეთ დანიელებისთვის დამზადებული საქონლის გათვალისწინებით — 8,0 ტ. მსგავსი სხვაობაა კოსტა-რიკაში (+62%), შვედეთსა (+58%) და მთლიანად ევროკავშირში (+35%).'),
             ['gcb', 'gcbc'],
             ('Таблицы международной торговли, связанные с выбросами каждой отрасли.', 'International trade tables linked to the emissions of each industry.', 'საერთაშორისო ვაჭრობის ცხრილები, დაკავშირებული თითოეული დარგის ემისიებთან.'),
             ('Так считает Global Carbon Project; у отдельных стран погрешность доходит до 10–20%, но знак разрыва устойчив.', 'This is the Global Carbon Project method; for single countries the error can reach 10–20%, but the direction of the gap is stable.', 'ასე ითვლის Global Carbon Project; ცალკეულ ქვეყნებში ცდომილება 10–20%-ს აღწევს, მაგრამ სხვაობის მიმართულება მდგრადია.'))
body += fact(('Китай, Россия, Индия: выбросы ради чужих покупок', 'China, Russia, India: emissions for others’ shopping', 'ჩინეთი, რუსეთი, ინდოეთი: ემისიები სხვების შენაძენებისთვის'),
             [('Экспорт товаров', 'Goods exports', 'საქონლის ექსპორტი'), ('Выбросы у себя', 'Emissions at home', 'ემისიები სახლში'), ('Счёт — покупателю', 'Bill to the buyer', 'ანგარიში — მყიდველს')],
             ('У Китая след потребления на 12% меньше выбросов внутри страны, у России — на 18%, у Индии — на 16%. Часть их угля и газа сжигается ради товаров и сырья для других стран.',
              'China’s consumption footprint is 12% below its domestic emissions, Russia’s 18% and India’s 16%. Part of their coal and gas is burnt for goods and raw materials for other countries.',
              'ჩინეთის მოხმარების კვალი ქვეყნის შიდა ემისიებზე 12%-ით ნაკლებია, რუსეთის — 18%-ით, ინდოეთის — 16%-ით. მათი ნახშირისა და გაზის ნაწილი სხვა ქვეყნებისთვის საქონლისა და ნედლეულის გულისთვის იწვება.'),
             ['gcbc'],
             ('Тот же расчёт Global Carbon Project по торговым таблицам.', 'The same Global Carbon Project trade-table calculation.', 'Global Carbon Project-ის იგივე გაანგარიშება სავაჭრო ცხრილებით.'),
             ('Методика одна для всех стран, поэтому их можно сравнивать между собой.', 'The method is the same for all countries, so they can be compared.', 'მეთოდი ყველა ქვეყნისთვის ერთია, ამიტომ მათი ერთმანეთთან შედარება შეიძლება.'))
body += fact(('Металлы для «зелёной» Европы', 'Metals for a “green” Europe', 'ლითონები „მწვანე“ ევროპისთვის'),
             [('Электромобиль в Европе', 'EV in Europe', 'ელექტრომობილი ევროპაში'), ('Батарея', 'Battery', 'ბატარეა'), ('Кобальт, литий, никель', 'Cobalt, lithium, nickel', 'კობალტი, ლითიუმი, ნიკელი'), ('Конго, Чили, Индонезия', 'Congo, Chile, Indonesia', 'კონგო, ჩილე, ინდონეზია')],
             ('Батареи электромобилей и телефонов требуют кобальта из ДР Конго, лития из Чили и никеля из Индонезии. Выбросы и вред от их добычи остаются в странах добычи, а в статистике «чистых» стран их нет.',
              'EV and phone batteries need cobalt from DR Congo, lithium from Chile and nickel from Indonesia. The emissions and harm from mining them stay in the mining countries and do not appear in the “clean” countries’ statistics.',
              'ელექტრომობილებისა და ტელეფონების ბატარეებს კობალტი კდრ-იდან, ლითიუმი ჩილედან და ნიკელი ინდონეზიიდან სჭირდება. მათი მოპოვების ემისიები და ზიანი მომპოვებელ ქვეყნებში რჩება და „სუფთა“ ქვეყნების სტატისტიკაში არ ჩანს.'),
             ['usgs_ni', 'cod_q', 'gcbc'],
             ('Данные о добыче по странам и правила учёта выбросов по территории.', 'Production data by country and territorial emission accounting rules.', 'მოპოვების მონაცემები ქვეყნების მიხედვით და ემისიების ტერიტორიული აღრიცხვის წესები.'),
             ('Подробно о шахтах — в разделе «Смартфон».', 'More on the mines in the Smartphone section.', 'მაღაროებზე დაწვრილებით — განყოფილებაში „სმარტფონი“.'))
body += '</div>\n'
cumtop = sorted(((k, DATA[k]['cumsh']) for k in DATA if k not in ('_meta', 'EU') and DATA[k].get('cumsh') and DATA[k].get('reg')), key=lambda x: -x[1])[:12]
for k, v in cumtop:
    C.setdefault(k.lower(), tuple(NAMES[k]))
body += ('<div class="block"><div class="bh"><span class="tag t-show">Наглядно</span><h3>%s</h3><span class="muted small">%s</span></div>\n%s<p class="note">%s %s</p></div>\n') % (
    t('Выбросы за всю историю: доля мира, %', 'Emissions over all of history: share of the world, %', 'ემისიები მთელი ისტორიის მანძილზე: მსოფლიოს წილი, %'),
    t('12 стран с наибольшими выбросами CO₂ с 1750 по 2025 год', 'The 12 countries with the most CO₂ from 1750 to 2025', '12 ქვეყანა ყველაზე დიდი CO₂-ით 1750-დან 2025 წლამდე'),
    bars([(k.lower(), v) for k, v in cumtop], '%', 25), t('Евросоюз целиком — 16%. Только CO₂ от топлива и цемента. Источник:', 'The EU as a whole: 16%. Fossil fuel and cement CO₂ only. Source:', 'ევროკავშირი მთლიანად — 16%. მხოლოდ საწვავისა და ცემენტის CO₂. წყარო:'), src('gcbcum'))
race = {'y0': RACE['years'][0], 'w': RACE['world'], 's': RACE['s']}
for k in RACE['s']:
    C.setdefault(k.lower(), tuple(NAMES[k]))
    t(*C[k.lower()])
body += ('<div class="block ix race" data-r="%s"><div class="bh"><span class="tag t-ix">%s</span><h3>%s</h3><span class="muted small">%s</span></div>\n'
         '<div class="race-top"><b class="race-y" data-notr>2025</b><span class="race-w"></span></div>\n<div class="race-bars" aria-live="off"></div>\n'
         '<div class="race-ctl"><button type="button" class="race-play" aria-label="%s">▶</button><input type="range" class="race-r" min="1850" max="2025" value="2025" step="1" aria-label="%s"></div>\n'
         '<p class="note">%s %s</p></div>\n') % (
    jattr(race), t('Интерактив', 'Interactive', 'ინტერაქტივი'), t('Гонка выбросов: 1850 → 2025', 'The emissions race: 1850 → 2025', 'ემისიების რბოლა: 1850 → 2025'),
    t('Накопленные выбросы CO₂ с 1750 года, млрд т', 'Cumulative CO₂ emissions since 1750, billion t', 'დაგროვილი CO₂-ის ემისიები 1750 წლიდან, მლრდ ტ'),
    t('Запустить', 'Play', 'დაწყება'), t('Год', 'Year', 'წელი'),
    t('Нажмите ▶ или двигайте ползунок. Страны в нынешних границах. Только CO₂ от топлива и цемента. Источник:', 'Press ▶ or move the slider. Countries within today’s borders. Fossil fuel and cement CO₂ only. Source:', 'დააჭირეთ ▶-ს ან გადაადგილეთ სლაიდერი. ქვეყნები დღევანდელ საზღვრებში. მხოლოდ საწვავისა და ცემენტის CO₂. წყარო:'), src('gcbcum'))
for x in (('Весь мир: %v млрд т', 'The whole world: %v billion t', 'მთელი მსოფლიო: %v მლრდ ტ'), ('Пауза', 'Pause', 'პაუზა')):
    ival(*x)
body += '<div class="grid2">\n'
body += fact(('Долг, который копился 275 лет', 'A debt built up over 275 years', '275 წლის განმავლობაში დაგროვილი ვალი'),
             [('Уголь XIX века', '19th-century coal', 'XIX საუკუნის ნახშირი'), ('CO₂ в воздухе', 'CO₂ in the air', 'CO₂ ჰაერში'), ('Потепление сегодня', 'Warming today', 'დათბობა დღეს')],
             ('CO₂ остаётся в воздухе веками, поэтому потепление зависит от всех выбросов с начала промышленной эпохи. США дали 23% этой суммы, Китай — 16%, Германия и Великобритания вместе — 9%. Вся Индия — 3,7%, Нигерия — 0,3%.',
              'CO₂ stays in the air for centuries, so warming depends on all emissions since the industrial age began. The USA produced 23% of that total, China 16%, Germany and the UK together 9%. All of India: 3.7%, Nigeria 0.3%.',
              'CO₂ ჰაერში საუკუნეობით რჩება, ამიტომ დათბობა სამრეწველო ეპოქის დასაწყისიდან ყველა ემისიაზეა დამოკიდებული. აშშ-მა ამ ჯამის 23% გამოყო, ჩინეთმა — 16%, გერმანიამ და დიდმა ბრიტანეთმა ერთად — 9%. მთელმა ინდოეთმა — 3,7%, ნიგერიამ — 0,3%.'),
             ['gcbcum'],
             ('Сумма годовых выбросов каждой страны с 1750 по 2025 год.', 'The sum of each country’s annual emissions from 1750 to 2025.', 'თითოეული ქვეყნის წლიური ემისიების ჯამი 1750-დან 2025 წლამდე.'),
             ('Ранние годы оценены по истории добычи угля; погрешность выше, но порядок величин надёжен.', 'Early years are estimated from coal mining history; the error is larger, but the orders of magnitude are reliable.', 'ადრეული წლები ნახშირის მოპოვების ისტორიით არის შეფასებული; ცდომილება მეტია, მაგრამ სიდიდეების რიგი სანდოა.'))
body += '</div>\n'
out.append(section('strany-perenos', ('За счёт других', 'At others’ expense', 'სხვების ხარჯზე'), body))
