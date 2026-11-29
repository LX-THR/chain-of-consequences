"""Глава «Обзор»: цифры, карта мира с управлением, путь раздела."""
from .core import *  # noqa: F401,F403 — общие помощники, данные, out
from .widgets import *  # noqa: F401,F403

# ═════════ 1. ОБЗОР ═════════
W = DATA['_meta']['world']
stats = [
    (n(W['terr'], 2), ('т CO₂ на человека в мире в 2025 году', 'tonnes of CO₂ per person worldwide in 2025', 'ტონა CO₂ ერთ ადამიანზე მსოფლიოში 2025 წელს'), 'gcb'),
    (n(DATA['DNK']['cons'], 1), ('т на датчанина с учётом импорта — на 77% больше, чем выбросы внутри Дании (2024)', 'tonnes per Dane counting imports — 77% more than the emissions inside Denmark (2024)', 'ტონა ერთ დანიელზე იმპორტის გათვალისწინებით — 77%-ით მეტი, ვიდრე დანიის შიგნით (2024)'), 'gcbc'),
    ('78%', ('жителей ДР Конго без электричества, хотя всё её электричество — от воды и солнца', 'of people in DR Congo lack electricity, though all of its power comes from water and sun', 'კდრ-ის მცხოვრებთა ელექტროენერგიის გარეშეა, თუმცა მთელი მისი ელექტროენერგია წყლიდან და მზიდანაა'), 'cod_el'),
    ('39%', ('всего CO₂ с 1750 года выбросили США и Китай вместе', 'of all CO₂ since 1750 was emitted by the USA and China together', 'მთელი CO₂-ისა 1750 წლიდან აშშ-მა და ჩინეთმა ერთად გამოყო'), 'gcbcum'),
    ('22,3%', ('электроотходов мира собрано и переработано официально', 'of the world’s e-waste is formally collected and recycled', 'მსოფლიოს ელექტრონული ნარჩენებისა ოფიციალურად შეგროვებული და გადამუშავებული'), 'gem'),
]
NUMS_EN['22,3%'] = '22.3%'
st = ''.join('<div class="stat"><b class="odo">%s</b><span>%s</span><a href="%s" target="_blank" rel="noopener noreferrer">%s</a></div>\n'
             % (v, t(*lab), html.escape(S[k][0]), t(*S[k][1:])) for v, lab, k in stats)
MAPM = [('terr', ('Выбросы', 'Emissions', 'ემისიები')), ('cons', ('С импортом', 'With imports', 'იმპორტით')), ('cumsh', ('С 1750 года', 'Since 1750', '1750 წლიდან')),
        ('lowc', ('Чистое электричество', 'Clean electricity', 'სუფთა ელექტროენერგია')), ('coal', ('Уголь', 'Coal', 'ნახშირი')),
        ('acc', ('Доступ к свету', 'Access to power', 'წვდომა ელექტროენერგიაზე')), ('for', ('Леса', 'Forests', 'ტყეები')),
        ('ew', ('Электроотходы', 'E-waste', 'ელ. ნარჩენები')), ('coll', ('Сбор отходов', 'Waste collected', 'ნარჩენების შეგროვება'))]
ZOOM = [('world', ('Мир', 'World', 'მსოფლიო')), ('europe', ('Европа', 'Europe', 'ევროპა')), ('caucasus', ('Кавказ', 'Caucasus', 'კავკასია')),
        ('asia', ('Азия', 'Asia', 'აზია')), ('africa', ('Африка', 'Africa', 'აფრიკა')), ('americas', ('Америка', 'Americas', 'ამერიკა')),
        ('oceania', ('Океания', 'Oceania', 'ოკეანეთი'))]
mcon = ('<div class="mapctl"><div class="mapm" role="group" aria-label="%s">%s</div>\n'
        '<div class="mapz" role="group" aria-label="%s">%s<button type="button" class="zb" data-zs="1.6" aria-label="%s">+</button><button type="button" class="zb" data-zs="0.625" aria-label="%s">−</button></div></div>\n') % (
    t('Что показать на карте', 'What to show on the map', 'რა ვაჩვენოთ რუკაზე'),
    ''.join('<button type="button" data-m="%s" aria-pressed="%s">%s</button>' % (m, 'true' if m == 'terr' else 'false', t(*lab)) for m, lab in MAPM),
    t('Приближение карты', 'Map zoom', 'რუკის მასშტაბი'),
    ''.join('<button type="button" data-z="%s" data-vb="%s">%s</button>' % (z, ' '.join(str(v) for v in PRESETS[z]), t(*lab)) for z, lab in ZOOM),
    t('Приблизить', 'Zoom in', 'მიახლოება'), t('Отдалить', 'Zoom out', 'დაშორება'))
legend = mcon + '<div class="maplg" aria-live="polite"></div>'
for x in (('нет данных', 'no data', 'მონაცემები არ არის'), ('Открыть карточку →', 'Open the card →', 'ბარათის გახსნა →'),
          ('Карточка Евросоюза →', 'The EU card →', 'ევროკავშირის ბარათი →'), ('Член Евросоюза', 'EU member', 'ევროკავშირის წევრი'),
          ('Нажмите на страну', 'Tap a country', 'დააჭირეთ ქვეყანას'), ('Найти страну', 'Find a country', 'ქვეყნის პოვნა'),
          ('т CO₂ на человека, 2025', 't CO₂ per person, 2025', 'ტ CO₂ ერთ ადამიანზე, 2025'), ('т CO₂ на человека с учётом импорта, 2024', 't CO₂ per person counting imports, 2024', 'ტ CO₂ ერთ ადამიანზე იმპორტით, 2024'),
          ('% всех выбросов CO₂ мира с 1750 года', '% of all the world’s CO₂ since 1750', 'მსოფლიოს მთელი CO₂-ის % 1750 წლიდან'),
          ('% электричества без угля, нефти и газа', '% of electricity without coal, oil and gas', 'ელექტროენერგიის % ნახშირის, ნავთობისა და გაზის გარეშე'),
          ('% электричества из угля', '% of electricity from coal', 'ელექტროენერგიის % ნახშირიდან'), ('% жителей с электричеством, 2024', '% of people with electricity, 2024', 'მცხოვრებთა % ელექტროენერგიით, 2024'),
          ('изменение площади лесов с 2000 года, %', 'change in forest area since 2000, %', 'ტყის ფართობის ცვლილება 2000 წლიდან, %'),
          ('кг электроотходов на человека, 2022', 'kg of e-waste per person, 2022', 'კგ ელექტრონული ნარჩენი ერთ ადამიანზე, 2022'),
          ('% электроотходов собрано официально, 2022', '% of e-waste formally collected, 2022', 'ელექტრონული ნარჩენების % ოფიციალურად შეგროვებული, 2022'),
          ('Показать все страны', 'Show all countries', 'ყველა ქვეყნის ჩვენება'), ('Только 35 подробных', 'Only the 35 detailed ones', 'მხოლოდ 35 დაწვრილებითი'),
          ('Ничего не найдено', 'Nothing found', 'ვერაფერი მოიძებნა')):
    t(*x)
steps = [
    ('strany-klimat', ('Климат и энергия', 'Climate and energy', 'კლიმატი და ენერგია'), ('Чистое электричество, налоги на углерод, нефть на экспорт.', 'Clean power, carbon taxes, oil for export.', 'სუფთა ელექტროენერგია, ნახშირბადის გადასახადები, ნავთობი ექსპორტზე.')),
    ('strany-zakony', ('Законы о цепочках', 'Supply-chain laws', 'მიწოდების ჯაჭვის კანონები'), ('Кто обязал компании проверять поставщиков и кто это отложил.', 'Who made companies check suppliers, and who postponed it.', 'ვინ დაავალდებულა კომპანიები მომწოდებლების შემოწმება და ვინ გადადო ეს.')),
    ('strany-othody', ('Отходы', 'Waste', 'ნარჩენები'), ('Сколько электроники выбрасывают и сколько собирают на самом деле.', 'How much electronics is thrown away and how much is really collected.', 'რამდენ ელექტრონიკას ყრიან და რამდენს აგროვებენ სინამდვილეში.')),
    ('strany-perenos', ('Чистота за счёт других', 'Clean at others’ expense', 'სისუფთავე სხვების ხარჯზე'), ('Выбросы внутри страны и выбросы в купленных ею товарах.', 'Emissions inside a country and emissions in the goods it buys.', 'ემისიები ქვეყნის შიგნით და ემისიები მის მიერ ნაყიდ საქონელში.')),
    ('strany-lesa', ('Леса', 'Forests', 'ტყეები'), ('Где лес исчезает, где растёт и почему год отсчёта решает всё.', 'Where forest disappears, where it grows, and why the base year changes everything.', 'სად ქრება ტყე, სად იზრდება და რატომ წყვეტს ყველაფერს ათვლის წელი.')),
    ('strany-karty', ('Все страны', 'All countries', 'ყველა ქვეყანა'), ('Таблица по всем странам мира и 35 подробных карточек.', 'A table of every country in the world and 35 detailed cards.', 'ცხრილი მსოფლიოს ყველა ქვეყნით და 35 დაწვრილებითი ბარათი.')),
]
stp = ''.join('<li><div><h3>%s</h3><p>%s</p></div><a href="#%s">%s</a></li>\n' % (t(*h), t(*p), vid, t('Глава →', 'Chapter →', 'თავი →')) for vid, h, p in steps)
mapsvg = open(os.path.join(ROOT, 'src', 'parts', 'map-strany.svg'), encoding='utf-8').read()
for code in re.findall(r'data-i="(\w+)"', mapsvg):
    t(*NAMES[code])
t('Карта мира: страны раздела', 'World map: the countries in this section', 'მსოფლიო რუკა: განყოფილების ქვეყნები')
body = ('<div class="manifest">\n<div class="label pr-sig"><svg class="pr-mark" role="img" aria-label="Pure Radical" focusable="false"><use href="#pr-mark"></use></svg><span>%s</span></div>\n'
        '<h1>%s<b>%s</b></h1>\n<p class="lead">%s</p>\n</div>\n<div class="stats">\n%s</div>\n'
        '<div class="block">\n<div class="bh"><h2>%s</h2><span class="muted small">%s</span></div>\n%s\n'
        '<div class="mapbox">%s<div class="mtip" hidden></div></div>\n<div class="mpanel" aria-live="polite"><p class="muted small">%s</p></div>\n<p class="note">%s</p>\n</div>\n'
        '<div class="block">\n<div class="bh"><h2>%s</h2><span class="muted small">%s</span></div>\n<ol class="steps">\n%s</ol>\n</div>\n') % (
    t('Раздел 2 · Страны · данные на 28.11.2026', 'Section 2 · Countries · data as of 28.11.2026', 'განყოფილება 2 · ქვეყნები · მონაცემები 28.11.2026-ის მდგომარეობით'),
    t('Что стоит за ', 'What lies behind ', 'რა დგას '), t('«чистой» страной', 'a “clean” country', '„სუფთა“ ქვეყნის მიღმა'),
    t(*[x % len(WORLD) for x in ('Одни страны чисты у себя дома, но покупают чужие выбросы вместе с товарами. Другие дают миру металлы для «зелёной» техники и остаются без света. Мы подробно разобрали 34 страны и Евросоюз, а цифры ещё по %d странам мира — на карте и в таблице. Только официальные данные, без рейтинга: выводы за вами.', 'Some countries are clean at home but buy other people’s emissions along with their goods. Others supply the metals for “green” technology and are left in the dark. We looked closely at 34 countries and the EU, and the figures for %d more countries are on the map and in the table. Official data only, no ranking: the conclusions are yours.', 'ზოგი ქვეყანა სახლში სუფთაა, მაგრამ საქონელთან ერთად სხვის ემისიებს ყიდულობს. ზოგი კი მსოფლიოს „მწვანე“ ტექნიკისთვის ლითონებს აწვდის და თავად სინათლის გარეშე რჩება. ჩვენ დაწვრილებით განვიხილეთ 34 ქვეყანა და ევროკავშირი, კიდევ %d ქვეყნის ციფრები კი რუკაზე და ცხრილშია. მხოლოდ ოფიციალური მონაცემები, რეიტინგის გარეშე: დასკვნები თქვენზეა.')]),
    st,
    t('Карта', 'Map', 'რუკა'), t('Нажмите на страну, чтобы увидеть её цифры', 'Tap a country to see its figures', 'დააჭირეთ ქვეყანას, რომ მისი ციფრები ნახოთ'),
    legend, mapsvg.strip(), t('Нажмите на страну, чтобы увидеть её цифры', 'Tap a country to see its figures', 'დააჭირეთ ქვეყანას, რომ მისი ციფრები ნახოთ'),
    t('Проекция Equal Earth сохраняет площади: страны на карте в настоящем соотношении размеров, Африка не выглядит меньше Гренландии. Границы — Natural Earth 1:50 млн. Серым — нет данных. Приближать можно кнопками, щипком или колесом мыши с Ctrl.',
      'The Equal Earth projection preserves area: countries keep their true relative size, so Africa does not look smaller than Greenland. Borders: Natural Earth 1:50m. Grey means no data. Zoom with the buttons, a pinch, or Ctrl + mouse wheel.',
      'Equal Earth-ის პროექცია ფართობებს ინახავს: ქვეყნები რუკაზე ზომების ნამდვილ თანაფარდობაშია და აფრიკა გრენლანდიაზე პატარა არ ჩანს. საზღვრები — Natural Earth 1:50 მლნ. ნაცრისფერი — მონაცემები არ არის. მიახლოება შეიძლება ღილაკებით, თითებით ან Ctrl-ითა და მაუსის ბორბლით.'),
    t('Путь раздела', 'How this section goes', 'განყოფილების გზა'), t('Главы по темам: в каждой — страны раздела', 'Chapters by theme, each covering the section’s countries', 'თავები თემების მიხედვით: თითოეულში — განყოფილების ქვეყნები'), stp)
out.append(section('strany', ('Обзор', 'Overview', 'მიმოხილვა'), body, hidden=False))
# данные для интерактивов, шаблон списка стран и значки — в первой главе (она всегда в DOM)
out[0] = out[0].replace('<div class="wrap">\n', '<div class="wrap">\n<div id="wdata" hidden data-j="%s"></div>\n<select id="csel-tpl" hidden aria-hidden="true" tabindex="-1">%s</select>\n%s\n' % (jattr(WDATA), OPTS, ICONS), 1)
