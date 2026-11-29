"""Одноразово: «Страны» v22 — 35 карточек, все страны мира в таблице и на карте, без групп,
новые данные (история выбросов, уголь, доступ к свету, леса) и глава «Леса».

Запуск: python3 -I tools/patches/v22-world.py tools/patches/make_strany.py
"""
import sys

gen = sys.argv[1]
s = open(gen, encoding='utf-8').read()


def rep(a, b, cnt=1):
    global s
    if s.count(a) != cnt:
        raise SystemExit('не найдено %d раз (%d): %s' % (cnt, s.count(a), a[:90]))
    s = s.replace(a, b)


def between(start, end, new):
    """Заменить текст от начала маркера start до начала маркера end."""
    global s
    i, j = s.find(start), s.find(end)
    if i < 0 or j < 0 or j < i or s.count(start) != 1:
        raise SystemExit('маркеры не найдены: %s … %s' % (start[:50], end[:50]))
    s = s[:i] + new + s[j:]


# ── данные: все страны мира ──
rep("""# ── данные (Global Carbon Budget 2026, Ember 2026, Global E-waste Monitor 2024) ──
DATA = json.load(open(os.path.join(ROOT, 'assets', 'strany-data.json'), encoding='utf-8'))""",
    """# ── данные по всем странам (Global Carbon Budget 2026, Ember 2026, Всемирный банк, ФАО, Global E-waste Monitor 2024) ──
DATA = json.load(open(os.path.join(ROOT, 'assets', 'world-data.json'), encoding='utf-8'))
NAMES = json.load(open(os.path.join(ROOT, 'assets', 'world-names.json'), encoding='utf-8'))
PRESETS = json.load(open(os.path.join(ROOT, 'assets', 'map-presets.json'), encoding='utf-8'))""")
rep("""def pct(v):
    return n(v, 2 if v < 0.1 else 1 if v < 10 else 0, '%')""",
    """def pct(v):
    if v == 0:
        return '0%'
    return n(v, 2 if v < 0.1 else 1 if v < 10 else 0, '%')


def sgn(v, suffix='%'):
    \"\"\"Изменение со знаком: +4,4% / −13,3% / 0%.\"\"\"
    if round(v, 1) == 0:
        return '0' + suffix
    return ('+' if v > 0 else '−') + n(abs(v), 1, suffix)""")

# ── новые источники ──
rep("""    'rus': ('https://unfccc.int/sites/default/files/resource/Strategy""", """    'gcbcum': ('https://ourworldindata.org/grapher/cumulative-co-emissions', 'Global Carbon Budget: выбросы с 1750 года', 'Global Carbon Budget: emissions since 1750', 'Global Carbon Budget: ემისიები 1750 წლიდან'),
    'coal': ('https://ourworldindata.org/grapher/share-electricity-coal', 'Ember 2026: доля угля в электричестве', 'Ember 2026: coal share of electricity', 'Ember 2026: ნახშირის წილი ელექტროენერგიაში'),
    'wb': ('https://ourworldindata.org/grapher/share-of-the-population-with-access-to-electricity', 'Всемирный банк: доступ к электричеству по странам', 'World Bank: electricity access by country', 'მსოფლიო ბანკი: ელექტროენერგიაზე წვდომა ქვეყნების მიხედვით'),
    'fao': ('https://ourworldindata.org/grapher/forest-area-km', 'ФАО ООН: площадь лесов (FRA 2025)', 'UN FAO: forest area (FRA 2025)', 'გაეროს FAO: ტყის ფართობი (FRA 2025)'),
    'deu_ksg': ('https://www.gesetze-im-internet.de/ksg/', 'Германия: закон о защите климата', 'Germany: Federal Climate Change Act', 'გერმანია: კლიმატის დაცვის კანონი'),
    'deu_kvbg': ('https://www.gesetze-im-internet.de/kvbg/', 'Германия: закон о выходе из угля', 'Germany: Coal Phase-out Act', 'გერმანია: ნახშირზე უარის თქმის კანონი'),
    'deu_lksg': ('https://www.gesetze-im-internet.de/lksg/', 'Германия: закон о цепочках поставок', 'Germany: Supply Chain Act', 'გერმანია: მიწოდების ჯაჭვის კანონი'),
    'fra_lec': ('https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000039355955', 'Франция: закон об энергии и климате 2019-1147', 'France: Energy and Climate Law 2019-1147', 'საფრანგეთი: ენერგიისა და კლიმატის კანონი 2019-1147'),
    'fra_vig': ('https://www.legifrance.gouv.fr/jorf/id/JORFTEXT000034290626', 'Франция: закон об обязанности бдительности 2017-399', 'France: Duty of Vigilance Law 2017-399', 'საფრანგეთი: სიფხიზლის ვალდებულების კანონი 2017-399'),
    'gbr_cca': ('https://www.legislation.gov.uk/uksi/2019/1056/made', 'Великобритания: цель 2050 года в законе о климате', 'UK: the 2050 target in the Climate Change Act', 'დიდი ბრიტანეთი: 2050 წლის მიზანი კლიმატის კანონში'),
    'gbr_msa': ('https://www.legislation.gov.uk/ukpga/2015/30/contents', 'Великобритания: закон о современном рабстве 2015', 'UK: Modern Slavery Act 2015', 'დიდი ბრიტანეთი: თანამედროვე მონობის კანონი 2015'),
    'jpn': ('https://www.japaneselawtranslation.go.jp/en/laws/view/4479/en', 'Япония: закон о мерах против глобального потепления', 'Japan: Act on Promotion of Global Warming Countermeasures', 'იაპონია: გლობალური დათბობის საწინააღმდეგო ზომების კანონი'),
    'kor': ('https://elaw.klri.re.kr/eng_service/lawView.do?hseq=68875&lang=ENG', 'Южная Корея: закон об углеродной нейтральности', 'South Korea: Carbon Neutrality Framework Act', 'სამხრეთ კორეა: ნახშირბადული ნეიტრალურობის კანონი'),
    'can_nz': ('https://laws-lois.justice.gc.ca/eng/acts/C-19.3/', 'Канада: закон о нулевых выбросах', 'Canada: Net-Zero Emissions Accountability Act', 'კანადა: ნულოვანი ემისიების კანონი'),
    'can_s211': ('https://laws-lois.justice.gc.ca/eng/acts/F-10.6/', 'Канада: закон о принудительном и детском труде в цепочках', 'Canada: Forced and Child Labour in Supply Chains Act', 'კანადა: იძულებითი და ბავშვთა შრომის კანონი ჯაჭვებში'),
    'aus_cca': ('https://www.legislation.gov.au/C2022A00037/latest/text', 'Австралия: закон об изменении климата 2022', 'Australia: Climate Change Act 2022', 'ავსტრალია: კლიმატის ცვლილების კანონი 2022'),
    'aus_msa': ('https://www.legislation.gov.au/C2018A00153/latest/text', 'Австралия: закон о современном рабстве 2018', 'Australia: Modern Slavery Act 2018', 'ავსტრალია: თანამედროვე მონობის კანონი 2018'),
    'mex': ('https://leap.unep.org/en/countries/mx/national-legislation/ley-general-de-cambio-climatico', 'Мексика: общий закон об изменении климата (ЮНЕП)', 'Mexico: General Law on Climate Change (UNEP)', 'მექსიკა: კლიმატის ცვლილების ზოგადი კანონი (UNEP)'),
    'zaf': ('https://www.gov.za/documents/acts/climate-change-act-22-2024-english-tshivenda-23-jul-2024', 'ЮАР: закон об изменении климата 22/2024', 'South Africa: Climate Change Act 22 of 2024', 'სამხრეთ აფრიკა: კლიმატის ცვლილების კანონი 22/2024'),
    'nga': ('https://leap.unep.org/en/countries/ng/national-legislation/climate-change-act-2021', 'Нигерия: закон об изменении климата 2021 (ЮНЕП)', 'Nigeria: Climate Change Act 2021 (UNEP)', 'ნიგერია: კლიმატის ცვლილების კანონი 2021 (UNEP)'),
    'sau': ('https://www.sgi.gov.sa/about-sgi/sgi-targets/reduce-carbon-emissions/', 'Саудовская Аравия: Зелёная инициатива', 'Saudi Arabia: Saudi Green Initiative', 'საუდის არაბეთი: „მწვანე ინიციატივა“'),
    'are': ('https://u.ae/en/about-the-uae/strategies-initiatives-and-awards/strategies-plans-and-visions/environment-and-energy/the-uae-net-zero-2050-strategy', 'ОАЭ: стратегия нулевых выбросов 2050', 'UAE: Net Zero 2050 Strategy', 'არაბთა საამიროები: ნულოვანი ემისიების სტრატეგია 2050'),
    'cop28': ('https://unfccc.int/cop28', 'РКИК ООН: COP28', 'UNFCCC: COP28', 'გაეროს კლიმატის კონვენცია: COP28'),
    'cop30': ('https://unfccc.int/cop30', 'РКИК ООН: COP30', 'UNFCCC: COP30', 'გაეროს კლიმატის კონვენცია: COP30'),
    'qat': ('https://unfccc.int/sites/default/files/NDC/2022-06/Qatar%20NDC.pdf', 'Катар: климатический вклад (РКИК ООН, 2021)', 'Qatar: NDC (UNFCCC, 2021)', 'კატარი: ეროვნული წვლილი (გაეროს კლიმატის კონვენცია, 2021)'),
    'kaz': ('https://unfccc.int/documents/641563', 'Казахстан: стратегия нейтральности до 2060 года (РКИК ООН)', 'Kazakhstan: carbon neutrality strategy to 2060 (UNFCCC)', 'ყაზახეთი: ნეიტრალურობის სტრატეგია 2060 წლამდე (გაეროს კლიმატის კონვენცია)'),
    'vnm': ('https://unfccc.int/sites/default/files/NDC/2022-11/Viet%20Nam_NDC_2022_Eng.pdf', 'Вьетнам: климатический вклад (РКИК ООН, 2022)', 'Viet Nam: NDC (UNFCCC, 2022)', 'ვიეტნამი: ეროვნული წვლილი (გაეროს კლიმატის კონვენცია, 2022)'),
    'irn_paris': ('https://treaties.un.org/Pages/ViewDetails.aspx?src=TREATY&mtdsg_no=XXVII-7-d&chapter=27&clang=_en', 'ООН: участники Парижского соглашения', 'UN: parties to the Paris Agreement', 'გაერო: პარიზის შეთანხმების მონაწილეები'),
    'rus': ('https://unfccc.int/sites/default/files/resource/Strategy""")

# ── названия и порядок карточек: без групп, по регионам ООН ──
between("# названия стран и групп", "out = []", """# названия стран (карточки) и регионы
C = {k.lower(): tuple(v) for k, v in NAMES.items()}
C['eu'] = ('Евросоюз', 'European Union', 'ევროკავშირი')
REG = {'Europe': ('Европа', 'Europe', 'ევროპა'), 'Asia': ('Азия', 'Asia', 'აზია'), 'Americas': ('Америка', 'Americas', 'ამერიკა'),
       'Africa': ('Африка', 'Africa', 'აფრიკა'), 'Oceania': ('Океания', 'Oceania', 'ოკეანეთი')}
ORDER = ['nor', 'swe', 'dnk', 'deu', 'fra', 'gbr', 'pol', 'eu', 'rus',
         'chn', 'ind', 'jpn', 'kor', 'idn', 'vnm', 'kaz', 'tur', 'geo', 'arm', 'aze', 'irn', 'sau', 'are', 'qat',
         'usa', 'can', 'mex', 'cri', 'bra', 'chl', 'cod', 'gha', 'nga', 'zaf', 'aus']
NC = len(ORDER)  # 35 карточек: 34 страны и Евросоюз
WORLD = sorted([k for k, v in DATA.items() if k not in ('_meta', 'EU') and v.get('reg') and k in NAMES and k.lower() not in ORDER],
               key=lambda k: NAMES[k][0])

""")

# ── 1. обзор ──
rep("W = DATA['WLD']", "W = DATA['_meta']['world']")
rep("""    (n(DATA['USA']['terr'], 1), ('т на жителя США — втрое больше среднего по миру', 'tonnes per US resident — three times the world average', 'ტონა აშშ-ის ერთ მცხოვრებზე — მსოფლიო საშუალოზე სამჯერ მეტი'), 'gcb'),""",
    """    ('39%', ('всего CO₂ с 1750 года выбросили США и Китай вместе', 'of all CO₂ since 1750 was emitted by the USA and China together', 'მთელი CO₂-ისა 1750 წლიდან აშშ-მა და ჩინეთმა ერთად გამოყო'), 'gcbcum'),""")
NEWLEAD = ('Одни страны чисты у себя дома, но покупают чужие выбросы вместе с товарами. Другие дают миру металлы для «зелёной» техники и остаются без света. Мы подробно разобрали 34 страны и Евросоюз, а цифры ещё по %d странам мира — на карте и в таблице. Только официальные данные, без рейтинга: выводы за вами.',
           'Some countries are clean at home but buy other people’s emissions along with their goods. Others supply the metals for “green” technology and are left in the dark. We looked closely at 34 countries and the EU, and the figures for %d more countries are on the map and in the table. Official data only, no ranking: the conclusions are yours.',
           'ზოგი ქვეყანა სახლში სუფთაა, მაგრამ საქონელთან ერთად სხვის ემისიებს ყიდულობს. ზოგი კი მსოფლიოს „მწვანე“ ტექნიკისთვის ლითონებს აწვდის და თავად სინათლის გარეშე რჩება. ჩვენ დაწვრილებით განვიხილეთ 34 ქვეყანა და ევროკავშირი, კიდევ %d ქვეყნის ციფრები კი რუკაზე და ცხრილშია. მხოლოდ ოფიციალური მონაცემები, რეიტინგის გარეშე: დასკვნები თქვენზეა.')
i = s.find("    t('Одни страны чисты у себя дома")
j = s.find("    st,\n", i)
s = s[:i] + "    t(*[x %% len(WORLD) for x in %r]),\n" % (NEWLEAD,) + s[j:]
rep("legend = ''.join('<span class=\"lg %s\"><i></i>%s</span>' % (g, t(*G[g])) for g in ('g1', 'g2', 'g3', 'g4'))",
    """MAPM = [('terr', ('Выбросы', 'Emissions', 'ემისიები')), ('cons', ('С импортом', 'With imports', 'იმპორტით')), ('cumsh', ('С 1750 года', 'Since 1750', '1750 წლიდან')),
        ('lowc', ('Чистое электричество', 'Clean electricity', 'სუფთა ელექტროენერგია')), ('coal', ('Уголь', 'Coal', 'ნახშირი')),
        ('acc', ('Доступ к свету', 'Access to power', 'წვდომა ელექტროენერგიაზე')), ('for', ('Леса', 'Forests', 'ტყეები')),
        ('ew', ('Электроотходы', 'E-waste', 'ელ. ნარჩენები')), ('coll', ('Сбор отходов', 'Waste collected', 'ნარჩენების შეგროვება'))]
ZOOM = [('world', ('Мир', 'World', 'მსოფლიო')), ('europe', ('Европа', 'Europe', 'ევროპა')), ('caucasus', ('Кавказ', 'Caucasus', 'კავკასია')),
        ('asia', ('Азия', 'Asia', 'აზია')), ('africa', ('Африка', 'Africa', 'აფრიკა')), ('americas', ('Америка', 'Americas', 'ამერიკა')),
        ('oceania', ('Океания', 'Oceania', 'ოკეანეთი'))]
mcon = ('<div class="mapctl"><div class="mapm" role="group" aria-label="%s">%s</div>\\n'
        '<div class="mapz" role="group" aria-label="%s">%s<button type="button" class="zb" data-zs="1.6" aria-label="%s">+</button><button type="button" class="zb" data-zs="0.625" aria-label="%s">−</button></div></div>\\n') % (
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
    t(*x)""")
rep("""    ('strany-karty', ('17 стран', '17 countries', '17 ქვეყანა'), ('Таблица сравнения и карточка каждой страны.', 'A comparison table and a card for every country.', 'შედარების ცხრილი და თითოეული ქვეყნის ბარათი.')),""",
    """    ('strany-lesa', ('Леса', 'Forests', 'ტყეები'), ('Где лес исчезает, где растёт и почему год отсчёта решает всё.', 'Where forest disappears, where it grows, and why the base year changes everything.', 'სად ქრება ტყე, სად იზრდება და რატომ წყვეტს ყველაფერს ათვლის წელი.')),
    ('strany-karty', ('Все страны', 'All countries', 'ყველა ქვეყანა'), ('Таблица по всем странам мира и 35 подробных карточек.', 'A table of every country in the world and 35 detailed cards.', 'ცხრილი მსოფლიოს ყველა ქვეყნით და 35 დაწვრილებითი ბარათი.')),""")
rep("t('Карта: 17 стран раздела', 'Map: the 17 countries in this section', 'რუკა: განყოფილების 17 ქვეყანა')",
    "t('Карта мира: страны раздела', 'World map: the countries in this section', 'მსოფლიო რუკა: განყოფილების ქვეყნები')")
rep("""for code, ru in re.findall(r'data-c="(\\w+)"><title>([^<]+)</title>', mapsvg):
    t(ru, C[code][1], C[code][2])""", """for code in re.findall(r'data-i="(\\w+)"', mapsvg):
    t(*NAMES[code])""")
rep("""    t('Карта', 'Map', 'რუკა'), t('Нажмите на страну, чтобы открыть её карточку', 'Tap a country to open its card', 'დააჭირეთ ქვეყანას, რომ მისი ბარათი გახსნათ'),""",
    """    t('Карта', 'Map', 'რუკა'), t('Нажмите на страну, чтобы увидеть её цифры', 'Tap a country to see its figures', 'დააჭირეთ ქვეყანას, რომ მისი ციფრები ნახოთ'),""")
rep("""        '<div class="mapbox">%s</div>\\n<p class="note">%s</p>\\n</div>\\n'""",
    """        '<div class="mapbox">%s<div class="mtip" hidden></div></div>\\n<div class="mpanel" aria-live="polite"><p class="muted small">%s</p></div>\\n<p class="note">%s</p>\\n</div>\\n'""")
rep("""    legend, mapsvg.strip(),
    t('Евросоюз показан целиком; Швеция и Дания выделены отдельно. Границы — Natural Earth, упрощённые.', 'The EU is shown as a whole; Sweden and Denmark are highlighted separately. Borders: Natural Earth, simplified.', 'ევროკავშირი მთლიანად არის ნაჩვენები; შვედეთი და დანია ცალკეა გამოყოფილი. საზღვრები: Natural Earth, გამარტივებული.'),""",
    """    legend, mapsvg.strip(), t('Нажмите на страну, чтобы увидеть её цифры', 'Tap a country to see its figures', 'დააჭირეთ ქვეყანას, რომ მისი ციფრები ნახოთ'),
    t('Проекция Equal Earth сохраняет площади: страны на карте в настоящем соотношении размеров, Африка не выглядит меньше Гренландии. Границы — Natural Earth 1:50 млн. Серым — нет данных. Приближать можно кнопками, щипком или колесом мыши с Ctrl.',
      'The Equal Earth projection preserves area: countries keep their true relative size, so Africa does not look smaller than Greenland. Borders: Natural Earth 1:50m. Grey means no data. Zoom with the buttons, a pinch, or Ctrl + mouse wheel.',
      'Equal Earth-ის პროექცია ფართობებს ინახავს: ქვეყნები რუკაზე ზომების ნამდვილ თანაფარდობაშია და აფრიკა გრენლანდიაზე პატარა არ ჩანს. საზღვრები — Natural Earth 1:50 მლნ. ნაცრისფერი — მონაცემები არ არის. მიახლოება შეიძლება ღილაკებით, თითებით ან Ctrl-ითა და მაუსის ბორბლით.'),""")
rep("""t('Главы по темам: в каждой все 17 стран', 'Chapters by theme, each covering all 17 countries', 'თავები თემების მიხედვით: თითოეულში 17-ვე ქვეყანა')""",
    """t('Главы по темам: в каждой — страны раздела', 'Chapters by theme, each covering the section’s countries', 'თავები თემების მიხედვით: თითოეულში — განყოფილების ქვეყნები')""")

# ── полосы: без групп; изменения со знаком ──
rep("for c, g in ORDER", "for c in ORDER", s.count("for c, g in ORDER"))
rep("""def key(code):
    return 'EU' if code == 'eu' else code.upper()""", """def key(code):
    return 'EU' if code == 'eu' else code.upper()


def fbars(items):
    \"\"\"Изменение (−/+) от центра: потери влево, рост вправо.\"\"\"
    mx = max(abs(v) for c, v in items if v is not None)
    rows = ''
    for code, v in items:
        w = max(0.6, abs(v) / mx * 50)
        rows += ('<div class="hb fb"><span class="hb-n">%s</span><span class="hb-t"><i class="%s" style="--w:%.1f%%"></i></span><b class="%s">%s</b></div>\\n') % (
            t(*C[code]), 'neg' if v < 0 else 'pos', w, 'down' if v < 0 else 'up', sgn(v))
    return '<div class="hbars fbars">\\n%s</div>\\n' % rows


def years(field, base):
    \"\"\"Подпись «для X, Y — 2024», если у части карточек данные за другой год.\"\"\"
    other = {}
    for c in ORDER:
        y = DATA[key(c)].get(field + '_y')
        if y and y != base:
            other.setdefault(y, []).append(c)
    return other""")
rep("""    t('2025 год; для ДР Конго, Ганы и Индонезии — 2024', '2025; for DR Congo, Ghana and Indonesia, 2024', '2025 წელი; კდრ-ის, განისა და ინდონეზიისთვის — 2024'),""",
    """    t('2025 год; для ДР Конго, Ганы, Индонезии, Саудовской Аравии и ОАЭ — 2024', '2025; for DR Congo, Ghana, Indonesia, Saudi Arabia and the UAE, 2024', '2025 წელი; კდრ-ის, განის, ინდონეზიის, საუდის არაბეთისა და არაბთა საამიროებისთვის — 2024'),""")

# ── 2. климат: уголь и доступ к свету ──
COAL_ACC = r'''body += '</div>\n'
coal = sorted(((c, DATA[key(c)].get('coal')) for c in ORDER if (DATA[key(c)].get('coal') or 0) >= 1), key=lambda x: -x[1])
body += ('<div class="block"><div class="bh"><span class="tag t-show">Наглядно</span><h3>%s</h3><span class="muted small">%s</span></div>\n%s<p class="note">%s %s</p></div>\n') % (
    t('Доля угля в электричестве, %', 'Coal share of electricity, %', 'ნახშირის წილი ელექტროენერგიაში, %'),
    t('Страны раздела, где уголь даёт больше 1%; 2025 год', 'Countries in the section where coal gives more than 1%; 2025', 'განყოფილების ქვეყნები, სადაც ნახშირი 1%-ზე მეტს იძლევა; 2025'),
    bars(coal, '%', 100, 'hb-coal'), t('В мире в среднем уголь даёт 33% электричества. Источник:', 'Worldwide, coal gives 33% of electricity on average. Source:', 'მსოფლიოში ნახშირი საშუალოდ ელექტროენერგიის 33%-ს იძლევა. წყარო:'), src('coal'))
body += '<div class="grid2">\n'
body += fact(('Уголь держится там, где его добывают', 'Coal holds on where it is mined', 'ნახშირი იქ რჩება, სადაც მას მოიპოვებენ'),
             [('Свой уголь', 'Domestic coal', 'საკუთარი ნახშირი'), ('Дешёвое электричество', 'Cheap power', 'იაფი ელექტროენერგია'), ('Высокие выбросы', 'High emissions', 'მაღალი ემისიები')],
             ('ЮАР получает из угля 81% электричества, Индия — 71%, Индонезия — 62%, Китай и Казахстан — по 54%, Польша — 50%, больше всех в Евросоюзе. В Великобритании уголь дал 0,1% электричества за 2025 год, во Франции — 0,3%.',
              'South Africa gets 81% of its electricity from coal, India 71%, Indonesia 62%, China and Kazakhstan 54% each, Poland 50%, the most in the EU. In the UK coal gave 0.1% of electricity in 2025, in France 0.3%.',
              'სამხრეთ აფრიკა ელექტროენერგიის 81%-ს ნახშირიდან იღებს, ინდოეთი — 71%-ს, ინდონეზია — 62%-ს, ჩინეთი და ყაზახეთი — 54%-ს, პოლონეთი — 50%-ს, ყველაზე მეტს ევროკავშირში. დიდ ბრიტანეთში ნახშირმა 2025 წელს ელექტროენერგიის 0,1% მისცა, საფრანგეთში — 0,3%.'),
             ['coal'],
             ('Выработка электричества по источникам из национальной статистики, сведённая Ember.', 'Electricity generation by source from national statistics, compiled by Ember.', 'ელექტროენერგიის გამომუშავება წყაროების მიხედვით ეროვნული სტატისტიკიდან, Ember-ის შეჯამებით.'),
             ('Те же данные, что и для чистого электричества: доли складываются в 100%.', 'The same data as for clean electricity: the shares add up to 100%.', 'იგივე მონაცემები, რაც სუფთა ელექტროენერგიისთვის: წილები ჯამში 100%-ს იძლევა.'))
body += fact(('Чисто, потому что темно', 'Clean because it is dark', 'სუფთაა, რადგან ბნელა'),
             [('Нет сетей', 'No grid', 'ქსელი არ არის'), ('Нет света', 'No power', 'სინათლე არ არის'), ('Низкие выбросы', 'Low emissions', 'დაბალი ემისიები')],
             ('В 15 странах мира электричество есть меньше чем у половины жителей: в Южном Судане — у 5%, в Чаде — у 13%, в ДР Конго — у 23%. В Нигерии свет есть у 63% жителей, в ЮАР — у 90%. В мире в целом — у 92%.',
              'In 15 countries fewer than half of the people have electricity: 5% in South Sudan, 13% in Chad, 23% in DR Congo. In Nigeria 63% have power, in South Africa 90%. Worldwide, 92%.',
              'მსოფლიოს 15 ქვეყანაში ელექტროენერგია მცხოვრებთა ნახევარზე ნაკლებს აქვს: სამხრეთ სუდანში — 5%-ს, ჩადში — 13%-ს, კდრ-ში — 23%-ს. ნიგერიაში ელექტროენერგია მცხოვრებთა 63%-ს აქვს, სამხრეთ აფრიკაში — 90%-ს. მსოფლიოში მთლიანად — 92%-ს.'),
             ['wb'],
             ('Переписи и обследования домохозяйств, сведённые Всемирным банком; данные за 2024 год.', 'Censuses and household surveys compiled by the World Bank; 2024 data.', 'აღწერები და შინამეურნეობების გამოკითხვები, შეჯამებული მსოფლიო ბანკის მიერ; 2024 წლის მონაცემები.'),
             ('Это официальный показатель целей устойчивого развития ООН (цель 7).', 'This is the official indicator for UN Sustainable Development Goal 7.', 'ეს გაეროს მდგრადი განვითარების მიზნების (მიზანი 7) ოფიციალური მაჩვენებელია.'))
body += '</div>\n'
out.append(section('strany-klimat','''
rep("body += '</div>\\n'\nout.append(section('strany-klimat',", COAL_ACC)

# ── 3. законы ──
rep("""tl = [
    ('2021', ('ЕС: проверка «конфликтных минералов»""", """tl = [
    ('2015', ('Великобритания: крупные компании обязаны ежегодно публиковать отчёт о мерах против рабства в цепочках поставок.', 'UK: large companies must publish an annual statement on steps against slavery in their supply chains.', 'დიდი ბრიტანეთი: მსხვილი კომპანიები ვალდებულნი არიან ყოველწლიურად გამოაქვეყნონ ანგარიში მიწოდების ჯაჭვებში მონობის წინააღმდეგ მიღებულ ზომებზე.')),
    ('2017', ('Франция: закон об «обязанности бдительности» — крупные компании составляют план проверки своих поставщиков.', 'France: the “duty of vigilance” law — large companies draw up a plan for checking their suppliers.', 'საფრანგეთი: „სიფხიზლის ვალდებულების“ კანონი — მსხვილი კომპანიები თავიანთი მომწოდებლების შემოწმების გეგმას ადგენენ.')),
    ('2019', ('Австралия: компании с выручкой от 100 млн австралийских долларов отчитываются о рисках рабства.', 'Australia: companies with revenue of A$100 million or more report on slavery risks.', 'ავსტრალია: 100 მლნ ავსტრალიურ დოლარზე მეტი შემოსავლის მქონე კომპანიები მონობის რისკებზე ანგარიშს აბარებენ.')),
    ('2021', ('ЕС: проверка «конфликтных минералов»""")
rep("""    ('2024', ('ЕС: директива о проверке цепочек поставок""", """    ('2023', ('Германия: закон о цепочках поставок обязал крупные компании искать нарушения у поставщиков.', 'Germany: the supply chain act made large companies look for abuses among their suppliers.', 'გერმანია: მიწოდების ჯაჭვის კანონმა მსხვილ კომპანიებს მომწოდებლებთან დარღვევების ძებნა დაავალა.')),
    ('2024', ('Канада: компании ежегодно отчитываются о рисках принудительного и детского труда.', 'Canada: companies report every year on forced and child labour risks.', 'კანადა: კომპანიები ყოველწლიურად აბარებენ ანგარიშს იძულებითი და ბავშვთა შრომის რისკებზე.')),
    ('2024', ('ЕС: директива о проверке цепочек поставок""")
rep("""             ('Из 17 стран законы, которые обязывают компании проверять поставщиков, есть только у Норвегии, США и Евросоюза. Остальные страны раздела действуют иначе: квотами, запретами на вывоз руды или климатическими законами.',
              'Of the 17 countries, only Norway, the USA and the EU have laws that make companies check their suppliers. The others act differently: with quotas, bans on exporting ore, or climate laws.',
              '17 ქვეყნიდან კანონები, რომლებიც კომპანიებს მომწოდებლების შემოწმებას ავალდებულებს, მხოლოდ ნორვეგიას, აშშ-სა და ევროკავშირს აქვს. დანარჩენები სხვაგვარად მოქმედებენ: კვოტებით, მადნის გატანის აკრძალვით ან კლიმატის კანონებით.'))""",
    """             ('Законы, которые обязывают компании проверять поставщиков, есть у Норвегии, Германии, Франции и Евросоюза; США запрещают ввоз товаров, сделанных принудительным трудом. Великобритания, Канада и Австралия требуют только публичных отчётов. Остальные страны раздела действуют иначе: квотами, запретами на вывоз руды или климатическими законами.',
              'Norway, Germany, France and the EU have laws that make companies check their suppliers; the USA bans imports made with forced labour. The UK, Canada and Australia only require public reports. The other countries in the section act differently: with quotas, bans on exporting ore, or climate laws.',
              'კანონები, რომლებიც კომპანიებს მომწოდებლების შემოწმებას ავალდებულებს, აქვს ნორვეგიას, გერმანიას, საფრანგეთსა და ევროკავშირს; აშშ იძულებითი შრომით დამზადებული საქონლის შემოტანას კრძალავს. დიდი ბრიტანეთი, კანადა და ავსტრალია მხოლოდ საჯარო ანგარიშებს მოითხოვს. განყოფილების დანარჩენი ქვეყნები სხვაგვარად მოქმედებენ: კვოტებით, მადნის გატანის აკრძალვით ან კლიმატის კანონებით.'))""")
rep("""src('cmr', 'uflpa', 'nor_tr', 'csddd', 'flr', 'batt', 'omni'))""", """src('gbr_msa', 'fra_vig', 'aus_msa', 'cmr', 'uflpa', 'nor_tr', 'deu_lksg', 'can_s211', 'csddd', 'flr', 'batt', 'omni'))""")
rep("""body += fact(('Климат в законе: Чили, Дания, Турция', 'Climate in law: Chile, Denmark, Türkiye', 'კლიმატი კანონში: ჩილე, დანია, თურქეთი'),""",
    """body += fact(('Климат в законе и в обещаниях', 'Climate in law and in pledges', 'კლიმატი კანონში და დაპირებებში'),""")
rep("""             ('Нулевые выбросы записаны в законе в Дании (к 2050 году, −70% к 2030-му), Чили (к 2050 году, закон 2022 года) и Турции (к 2053 году, закон 2025 года). У Китая, Индии, России, Индонезии и Ганы это пока обещания в стратегиях.',
              'Net zero is written into law in Denmark (by 2050, −70% by 2030), Chile (by 2050, 2022 law) and Türkiye (by 2053, 2025 law). For China, India, Russia, Indonesia and Ghana these are still pledges in strategies.',
              'ნულოვანი ემისიები კანონშია ჩაწერილი დანიაში (2050 წლისთვის, −70% 2030-ისთვის), ჩილეში (2050 წლისთვის, 2022 წლის კანონი) და თურქეთში (2053 წლისთვის, 2025 წლის კანონი). ჩინეთის, ინდოეთის, რუსეთის, ინდონეზიისა და განისთვის ეს ჯერ სტრატეგიებში ჩაწერილი დაპირებებია.'),
             ['dnk', 'chl', 'tur', 'ind', 'rus'],""",
    """             ('Нулевые выбросы записаны в законе в Германии и Швеции (к 2045 году), Дании, Франции, Великобритании, Японии, Южной Корее, Канаде, Австралии, Чили (к 2050-му), Турции (к 2053-му) и Нигерии (между 2050 и 2070 годами). У Китая, Индии, России, Индонезии, Саудовской Аравии, ОАЭ, Казахстана и Вьетнама это пока обещания в стратегиях.',
              'Net zero is written into law in Germany and Sweden (by 2045), Denmark, France, the UK, Japan, South Korea, Canada, Australia, Chile (by 2050), Türkiye (by 2053) and Nigeria (between 2050 and 2070). For China, India, Russia, Indonesia, Saudi Arabia, the UAE, Kazakhstan and Viet Nam these are still pledges in strategies.',
              'ნულოვანი ემისიები კანონშია ჩაწერილი გერმანიასა და შვედეთში (2045 წლისთვის), დანიაში, საფრანგეთში, დიდ ბრიტანეთში, იაპონიაში, სამხრეთ კორეაში, კანადაში, ავსტრალიაში, ჩილეში (2050-ისთვის), თურქეთში (2053-ისთვის) და ნიგერიაში (2050-დან 2070 წლამდე). ჩინეთის, ინდოეთის, რუსეთის, ინდონეზიის, საუდის არაბეთის, არაბთა საამიროების, ყაზახეთისა და ვიეტნამისთვის ეს ჯერ სტრატეგიებში ჩაწერილი დაპირებებია.'),
             ['deu_ksg', 'dnk', 'fra_lec', 'gbr_cca', 'jpn', 'kor', 'can_nz', 'aus_cca', 'chl', 'tur', 'nga', 'ind', 'rus', 'kaz'],""")

# ── 4. отходы ──
rep("""body += fact(('Пять стран не знают, куда девается их электроника', 'Five countries do not know where their electronics go', 'ხუთმა ქვეყანამ არ იცის, სად მიდის მათი ელექტრონიკა'),""",
    """body += fact(('Половина мира не знает, куда девается его электроника', 'Half the world does not know where its electronics go', 'მსოფლიოს ნახევარმა არ იცის, სად მიდის მისი ელექტრონიკა'),""")
rep("""             ('ДР Конго, Гана, Индонезия, Грузия и Армения не публикуют данных о собранных электроотходах. Индия официально собирает 1,4%, Чили — 3%, Россия — 6%. Остальное, по оценке ООН, разбирают вручную, сжигают или выбрасывают.',
              'DR Congo, Ghana, Indonesia, Georgia and Armenia publish no data on collected e-waste. India formally collects 1.4%, Chile 3%, Russia 6%. The rest, the UN estimates, is dismantled by hand, burnt or dumped.',
              'კდრ, განა, ინდონეზია, საქართველო და სომხეთი შეგროვებულ ელექტრონულ ნარჩენებზე მონაცემებს არ აქვეყნებს. ინდოეთი ოფიციალურად 1,4%-ს აგროვებს, ჩილე — 3%-ს, რუსეთი — 6%-ს. დანარჩენს, გაეროს შეფასებით, ხელით შლიან, წვავენ ან ყრიან.'),""",
    """             ('Данные о собранных электроотходах есть только у 84 из 193 стран, закон об электроотходах — у 81. В разделе учёта нет у ДР Конго, Ганы, Нигерии, Индонезии, Вьетнама, Саудовской Аравии, Грузии и Армении. Индия официально собирает 1,4%, Бразилия и Чили — по 3%, Россия — 6%. Остальное, по оценке ООН, разбирают вручную, сжигают или выбрасывают.',
              'Only 84 of 193 countries have data on collected e-waste, and 81 have an e-waste law. In this section, DR Congo, Ghana, Nigeria, Indonesia, Viet Nam, Saudi Arabia, Georgia and Armenia keep no records. India formally collects 1.4%, Brazil and Chile 3% each, Russia 6%. The rest, the UN estimates, is dismantled by hand, burnt or dumped.',
              'შეგროვებულ ელექტრონულ ნარჩენებზე მონაცემები 193 ქვეყნიდან მხოლოდ 84-ს აქვს, ელექტრონული ნარჩენების კანონი კი — 81-ს. განყოფილებაში აღრიცხვა არ აქვს კდრ-ს, განას, ნიგერიას, ინდონეზიას, ვიეტნამს, საუდის არაბეთს, საქართველოსა და სომხეთს. ინდოეთი ოფიციალურად 1,4%-ს აგროვებს, ბრაზილია და ჩილე — 3%-ს, რუსეთი — 6%-ს. დანარჩენს, გაეროს შეფასებით, ხელით შლიან, წვავენ ან ყრიან.'),""")

# ── 5. перенос: выбросы за всю историю ──
HIST = r'''cumtop = sorted(((k, DATA[k]['cumsh']) for k in DATA if k not in ('_meta', 'EU') and DATA[k].get('cumsh') and DATA[k].get('reg')), key=lambda x: -x[1])[:12]
for k, v in cumtop:
    C.setdefault(k.lower(), tuple(NAMES[k]))
body += ('<div class="block"><div class="bh"><span class="tag t-show">Наглядно</span><h3>%s</h3><span class="muted small">%s</span></div>\n%s<p class="note">%s %s</p></div>\n') % (
    t('Выбросы за всю историю: доля мира, %', 'Emissions over all of history: share of the world, %', 'ემისიები მთელი ისტორიის მანძილზე: მსოფლიოს წილი, %'),
    t('12 стран с наибольшими выбросами CO₂ с 1750 по 2025 год', 'The 12 countries with the most CO₂ from 1750 to 2025', '12 ქვეყანა ყველაზე დიდი CO₂-ით 1750-დან 2025 წლამდე'),
    bars([(k.lower(), v) for k, v in cumtop], '%', 25), t('Евросоюз целиком — 16%. Только CO₂ от топлива и цемента. Источник:', 'The EU as a whole: 16%. Fossil fuel and cement CO₂ only. Source:', 'ევროკავშირი მთლიანად — 16%. მხოლოდ საწვავისა და ცემენტის CO₂. წყარო:'), src('gcbcum'))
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
out.append(section('strany-perenos','''
rep("""body += '</div>\\n'\nout.append(section('strany-perenos',""", "body += '</div>\\n'\n" + HIST)

# ── новая глава «Леса» (после «Чистоты за счёт других») ──
LESA = r'''
# ═════════ 5б. ЛЕСА ═════════
fr = sorted(((c, DATA[key(c)].get('for')) for c in ORDER if DATA[key(c)].get('for') is not None), key=lambda x: x[1])
body = chead(('Тема 5 · Леса', 'Theme 5 · Forests', 'თემა 5 · ტყეები'),
             ('Леса: где исчезают и где растут', 'Forests: where they vanish and where they grow', 'ტყეები: სად ქრება და სად იზრდება'),
             ('Площадь лесов по данным ФАО ООН и как она изменилась с 2000 по 2025 год. ФАО считает лесом и посаженные плантации, поэтому рост площади ещё не значит, что дикого леса стало больше.',
              'Forest area according to the UN FAO, and how it changed from 2000 to 2025. The FAO also counts planted plantations as forest, so a growing area does not mean there is more wild forest.',
              'ტყის ფართობი გაეროს FAO-ს მონაცემებით და როგორ შეიცვალა ის 2000-დან 2025 წლამდე. FAO ტყედ დარგულ პლანტაციებსაც თვლის, ამიტომ ფართობის ზრდა ჯერ არ ნიშნავს, რომ ველური ტყე მეტი გახდა.'))
body += ('<div class="block"><div class="bh"><span class="tag t-show">Наглядно</span><h3>%s</h3><span class="muted small">%s</span></div>\n'
         '<div class="dblg"><span><i class="fneg"></i>%s</span><span><i class="fpos"></i>%s</span></div>\n%s<p class="note">%s %s</p></div>\n') % (
    t('Изменение площади лесов с 2000 по 2025 год', 'Change in forest area, 2000 to 2025', 'ტყის ფართობის ცვლილება 2000-დან 2025 წლამდე'),
    t('В мире в целом: −2,3%', 'Worldwide: −2.3%', 'მსოფლიოში მთლიანად: −2,3%'),
    t('Лесов стало меньше', 'Less forest', 'ტყე შემცირდა'), t('Лесов стало больше', 'More forest', 'ტყე გაიზარდა'), fbars(fr),
    t('У Катара леса почти нет. Источник:', 'Qatar has almost no forest. Source:', 'კატარს ტყე თითქმის არ აქვს. წყარო:'), src('fao'))
body += '<div class="grid2">\n'
body += fact(('Бразилия: минус 75 млн гектаров', 'Brazil: minus 75 million hectares', 'ბრაზილია: მინუს 75 მლნ ჰექტარი'),
             [('Лес', 'Forest', 'ტყე'), ('Вырубка', 'Clearing', 'ჭრა'), ('−13% за 25 лет', '−13% in 25 years', '−13% 25 წელში')],
             ('С 2000 по 2025 год площадь лесов Бразилии сократилась с 561 до 486 млн гектаров — на 13%. Ни одна страна не потеряла больше. При этом в выбросы CO₂ на человека, которые показаны в разделе, вырубка не входит: там только топливо и цемент.',
              'From 2000 to 2025 Brazil’s forest area shrank from 561 to 486 million hectares, by 13%. No country lost more. Yet the per-person CO₂ figures in this section leave out deforestation: they cover only fuel and cement.',
              '2000-დან 2025 წლამდე ბრაზილიის ტყის ფართობი 561-დან 486 მლნ ჰექტარამდე შემცირდა — 13%-ით. არცერთ ქვეყანას მეტი არ დაუკარგავს. ამასთან, განყოფილებაში ნაჩვენებ CO₂-ის ერთ სულზე ემისიებში ტყის ჭრა არ შედის: იქ მხოლოდ საწვავი და ცემენტია.'),
             ['fao', 'gcb'],
             ('Национальные отчёты о лесах, которые страны подают в ФАО раз в пять лет.', 'National forest reports that countries submit to the FAO every five years.', 'ტყეების ეროვნული ანგარიშები, რომლებსაც ქვეყნები FAO-ს ყოველ ხუთ წელიწადში ერთხელ წარუდგენენ.'),
             ('Это официальная мировая оценка лесов; спутниковые данные дают похожий порядок потерь.', 'This is the official global forest assessment; satellite data show a similar scale of loss.', 'ეს ტყეების ოფიციალური მსოფლიო შეფასებაა; თანამგზავრული მონაცემები დანაკარგების მსგავს მასშტაბს აჩვენებს.'))
body += fact(('Африка теряет лес быстрее всех', 'Africa is losing forest fastest', 'აფრიკა ტყეს ყველაზე სწრაფად კარგავს'),
             [('Дрова и уголь', 'Firewood and charcoal', 'შეშა და ხის ნახშირი'), ('Поля', 'Fields', 'მინდვრები'), ('Меньше леса', 'Less forest', 'ნაკლები ტყე')],
             ('С 2000 года Нигерия потеряла 16% лесов, ДР Конго — 9,5%, или 14,6 млн гектаров. В десятке стран с самыми большими потерями в гектарах — Ангола, Танзания и Мозамбик. В мире в целом лесов стало меньше на 2,3%.',
              'Since 2000 Nigeria has lost 16% of its forest and DR Congo 9.5%, or 14.6 million hectares. Angola, Tanzania and Mozambique are among the ten countries with the largest losses in hectares. Worldwide, forest area fell by 2.3%.',
              '2000 წლიდან ნიგერიამ ტყეების 16% დაკარგა, კდრ-მა — 9,5%, ანუ 14,6 მლნ ჰექტარი. ჰექტარებში ყველაზე დიდი დანაკარგების მქონე ათეულშია ანგოლა, ტანზანია და მოზამბიკი. მსოფლიოში მთლიანად ტყე 2,3%-ით შემცირდა.'),
             ['fao'],
             ('Площадь лесов 2000 и 2025 годов из той же оценки ФАО.', 'Forest area in 2000 and 2025 from the same FAO assessment.', 'ტყის ფართობი 2000 და 2025 წლებში FAO-ს იმავე შეფასებიდან.'),
             ('Причины вырубки ФАО описывает отдельно; здесь только изменение площади.', 'The FAO describes the causes separately; here we show only the change in area.', 'ტყის ჭრის მიზეზებს FAO ცალკე აღწერს; აქ მხოლოდ ფართობის ცვლილებაა.'))
body += fact(('Китай и Вьетнам сажают', 'China and Viet Nam are planting', 'ჩინეთი და ვიეტნამი რგავენ'),
             [('Посадки', 'Planting', 'დარგვა'), ('Плантации', 'Plantations', 'პლანტაციები'), ('Площадь растёт', 'Area grows', 'ფართობი იზრდება')],
             ('С 2000 года площадь лесов Китая выросла на 28%, или на 50 млн гектаров, Вьетнама — на 26%. ФАО засчитывает и посаженные ряды деревьев, поэтому по этим цифрам нельзя понять, сколько осталось дикого леса.',
              'Since 2000 China’s forest area has grown by 28%, or 50 million hectares, and Viet Nam’s by 26%. The FAO also counts planted rows of trees, so these figures do not show how much wild forest remains.',
              '2000 წლიდან ჩინეთის ტყის ფართობი 28%-ით, ანუ 50 მლნ ჰექტარით გაიზარდა, ვიეტნამისა — 26%-ით. FAO დარგულ ხეების რიგებსაც ითვლის, ამიტომ ამ ციფრებით ვერ გავიგებთ, რამდენი ველური ტყე დარჩა.'),
             ['fao'],
             ('Те же национальные отчёты в ФАО.', 'The same national reports to the FAO.', 'იგივე ეროვნული ანგარიშები FAO-ში.'),
             ('Разбивку на дикий лес и плантации ФАО публикует отдельно, не для всех стран.', 'The FAO publishes the split into wild forest and plantations separately, and not for every country.', 'ველურ ტყედ და პლანტაციებად დაყოფას FAO ცალკე აქვეყნებს და არა ყველა ქვეყნისთვის.'))
body += fact(('Индонезия: всё решает год отсчёта', 'Indonesia: the base year decides everything', 'ინდონეზია: ყველაფერს ათვლის წელი წყვეტს'),
             [('1990–2000: −21%', '1990–2000: −21%', '1990–2000: −21%'), ('2000–2025: +4%', '2000–2025: +4%', '2000–2025: +4%'), ('Какой год взять?', 'Which year to pick?', 'რომელი წელი ავიღოთ?')],
             ('С 1990 по 2000 год Индонезия потеряла 21% лесов — 24 млн гектаров. С 2000 года площадь выросла на 4%. Начните отсчёт с 2000-го, и страна выглядит примером сохранения лесов. Смотрите, с какого года считают.',
              'From 1990 to 2000 Indonesia lost 21% of its forest, 24 million hectares. Since 2000 the area has grown by 4%. Start counting from 2000 and the country looks like a model of forest protection. Check which year the count starts from.',
              '1990-დან 2000 წლამდე ინდონეზიამ ტყეების 21% დაკარგა — 24 მლნ ჰექტარი. 2000 წლიდან ფართობი 4%-ით გაიზარდა. დაიწყეთ ათვლა 2000-დან და ქვეყანა ტყის დაცვის მაგალითად გამოიყურება. ყურადღება მიაქციეთ, რომელი წლიდან ითვლიან.'),
             ['fao'],
             ('Ряд ФАО за 1990, 2000 и 2025 годы.', 'The FAO series for 1990, 2000 and 2025.', 'FAO-ს მწკრივი 1990, 2000 და 2025 წლებისთვის.'),
             ('Мы сравниваем с 2000 годом, как и в таблице, но показываем и 1990-е, чтобы было видно, что скрывает выбор года.', 'We compare with 2000, as in the table, but show the 1990s too, to make clear what the choice of year hides.', 'ჩვენ 2000 წელს ვადარებთ, როგორც ცხრილში, მაგრამ 1990-იანებსაც ვაჩვენებთ, რომ ჩანდეს, რას მალავს წლის არჩევანი.'))
body += '</div>\n'
out.append(section('strany-lesa', ('Леса', 'Forests', 'ტყეები'), body))

# ═════════ 6. СТРАНЫ: ТАБЛИЦА И КАРТОЧКИ ═════════'''
rep("\n# ═════════ 6. СТРАНЫ: ТАБЛИЦА И КАРТОЧКИ ═════════", LESA)

# ── 6. таблица по всем странам и карточки ──
TABLE = r'''LAW = {  # нулевые выбросы: (ru, en, ka, сортировочный ключ)
    'nor': ('Да, 2050', 'Yes, 2050', 'დიახ, 2050', 1), 'swe': ('Да, 2045', 'Yes, 2045', 'დიახ, 2045', 1), 'dnk': ('Да, 2050', 'Yes, 2050', 'დიახ, 2050', 1),
    'eu': ('Да, 2050', 'Yes, 2050', 'დიახ, 2050', 1), 'chl': ('Да, 2050', 'Yes, 2050', 'დიახ, 2050', 1), 'tur': ('Да, 2053', 'Yes, 2053', 'დიახ, 2053', 1),
    'deu': ('Да, 2045', 'Yes, 2045', 'დიახ, 2045', 1), 'fra': ('Да, 2050', 'Yes, 2050', 'დიახ, 2050', 1), 'gbr': ('Да, 2050', 'Yes, 2050', 'დიახ, 2050', 1),
    'jpn': ('Да, 2050', 'Yes, 2050', 'დიახ, 2050', 1), 'kor': ('Да, 2050', 'Yes, 2050', 'დიახ, 2050', 1), 'can': ('Да, 2050', 'Yes, 2050', 'დიახ, 2050', 1),
    'aus': ('Да, 2050', 'Yes, 2050', 'დიახ, 2050', 1), 'nga': ('Да, 2050–2070', 'Yes, 2050–2070', 'დიახ, 2050–2070', 1),
    'pol': ('Через ЕС, 2050', 'Via the EU, 2050', 'ევროკავშირის გზით, 2050', 2),
    'cri': ('Обещание, 2050', 'Pledge, 2050', 'დაპირება, 2050', 2), 'chn': ('Обещание, 2060', 'Pledge, 2060', 'დაპირება, 2060', 2),
    'ind': ('Обещание, 2070', 'Pledge, 2070', 'დაპირება, 2070', 2), 'idn': ('Обещание, 2060', 'Pledge, 2060', 'დაპირება, 2060', 2),
    'gha': ('Обещание, 2060', 'Pledge, 2060', 'დაპირება, 2060', 2), 'rus': ('Обещание, 2060', 'Pledge, 2060', 'დაპირება, 2060', 2),
    'bra': ('Обещание, 2050', 'Pledge, 2050', 'დაპირება, 2050', 2), 'mex': ('Обещание, 2050', 'Pledge, 2050', 'დაპირება, 2050', 2),
    'zaf': ('Обещание, 2050', 'Pledge, 2050', 'დაპირება, 2050', 2), 'sau': ('Обещание, 2060', 'Pledge, 2060', 'დაპირება, 2060', 2),
    'are': ('Обещание, 2050', 'Pledge, 2050', 'დაპირება, 2050', 2), 'kaz': ('Обещание, 2060', 'Pledge, 2060', 'დაპირება, 2060', 2),
    'vnm': ('Обещание, 2050', 'Pledge, 2050', 'დაპირება, 2050', 2),
    'usa': ('Нет', 'No', 'არა', 3), 'cod': ('Нет', 'No', 'არა', 3), 'geo': ('Нет', 'No', 'არა', 3), 'arm': ('Нет', 'No', 'არა', 3), 'aze': ('Нет', 'No', 'არა', 3),
    'qat': ('Нет', 'No', 'არა', 3), 'irn': ('Нет', 'No', 'არა', 3),
}
CHAIN = {
    'nor': ('Да, 2022', 'Yes, 2022', 'დიახ, 2022', 1), 'usa': ('Да, 2021', 'Yes, 2021', 'დიახ, 2021', 1),
    'deu': ('Да, 2023', 'Yes, 2023', 'დიახ, 2023', 1), 'fra': ('Да, 2017', 'Yes, 2017', 'დიახ, 2017', 1),
    'gbr': ('Только отчёт, 2015', 'Reports only, 2015', 'მხოლოდ ანგარიში, 2015', 2), 'aus': ('Только отчёт, 2019', 'Reports only, 2019', 'მხოლოდ ანგარიში, 2019', 2),
    'can': ('Только отчёт, 2024', 'Reports only, 2024', 'მხოლოდ ანგარიში, 2024', 2),
    'eu': ('С 2029 года', 'From 2029', '2029 წლიდან', 2), 'swe': ('Через ЕС, с 2029', 'Via the EU, from 2029', 'ევროკავშირის გზით, 2029-დან', 2),
    'dnk': ('Через ЕС, с 2029', 'Via the EU, from 2029', 'ევროკავშირის გზით, 2029-დან', 2), 'pol': ('Через ЕС, с 2029', 'Via the EU, from 2029', 'ევროკავშირის გზით, 2029-დან', 2),
}
hdr = [('Страна', 'Country', 'ქვეყანა', 's', ''), ('Регион', 'Region', 'რეგიონი', 's', ''),
       ('Выбросы, т/чел.', 'Emissions, t/person', 'ემისიები, ტ/ად.', 'n', 'terr'), ('С импортом, т/чел.', 'With imports, t/person', 'იმპორტით, ტ/ად.', 'n', 'cons'),
       ('С 1750 года, % мира', 'Since 1750, % of world', '1750 წლიდან, მსოფლიოს %', 'n', 'cumsh'),
       ('Чистое электричество', 'Clean electricity', 'სუფთა ელექტროენერგია', 'n', 'lowc'), ('Уголь', 'Coal', 'ნახშირი', 'n', 'coal'),
       ('Доступ к свету', 'Access to power', 'წვდომა ელექტროენერგიაზე', 'n', 'acc'), ('Леса с 2000 года', 'Forests since 2000', 'ტყეები 2000 წლიდან', 'n', 'for'),
       ('Электроотходы, кг/чел.', 'E-waste, kg/person', 'ელ. ნარჩენები, კგ/ად.', 'n', 'ew'), ('Собрано', 'Collected', 'შეგროვებული', 'n', 'coll'),
       ('Нулевые выбросы в законе', 'Net zero in law', 'ნულოვანი ემისიები კანონში', 'n', ''), ('Закон о цепочках', 'Supply-chain law', 'ჯაჭვების კანონი', 'n', '')]
th = ''.join('<th scope="col" aria-sort="none"><button type="button" data-k="%d" data-t="%s"%s>%s</button></th>' % (
    i, h[3], (' data-m="%s"' % h[4]) if h[4] else '', t(*h[:3])) for i, h in enumerate(hdr))
NOD = t('нет данных', 'no data', 'მონაცემები არ არის')


def cell(m, v, dd=1, suf=''):
    if v is None:
        return '<td data-m="%s" data-v="-999">%s</td>' % (m, NOD)
    return '<td data-m="%s" data-v="%s">%s</td>' % (m, v, n(v, 2 if 0 < v < 0.1 else dd, suf))


def pcell(m, v):
    if v is None:
        return cell(m, None)
    return '<td data-m="%s" data-v="%s">%s</td>' % (m, v, pct(v))


def row(code, card):
    d = DATA[key(code)]
    reg = d.get('reg')
    if card:
        lw, chn = LAW[code], CHAIN.get(code, ('Нет', 'No', 'არა', 3))
        name = '<a href="#c-%s">%s</a>' % (code, t(*C[code]))
        laws = '<td data-v="%d">%s</td><td data-v="%d">%s</td>' % (lw[3], t(*lw[:3]), chn[3], t(*chn[:3]))
    else:
        name = t(*C[code])
        laws = '<td data-v="9">—</td><td data-v="9">—</td>'
    fv = d.get('for')
    fcell = ('<td data-m="for" data-v="%s">%s</td>' % (fv, sgn(fv))) if fv is not None else cell('for', None)
    return ('<tr data-i="%s" data-r="%s"%s%s><th scope="row" data-v="%s">%s</th><td data-v="%s">%s</td>%s%s%s%s%s%s%s%s%s%s</tr>\n') % (
        key(code), reg, '' if card else ' class="more" hidden', ' data-c="1"' if card else '',
        html.escape(C[code][0]), name, reg, t(*REG[reg]),
        cell('terr', d.get('terr')), cell('cons', d.get('cons')), pcell('cumsh', d.get('cumsh')),
        pcell('lowc', d.get('lowc')), pcell('coal', d.get('coal')), pcell('acc', d.get('acc')), fcell,
        cell('ew', d.get('ew')), pcell('coll', d.get('coll')), laws)


trs = ''.join(row(c, True) for c in ORDER) + ''.join(row(k.lower(), False) for k in WORLD)
filt = ''.join('<button type="button" data-r="%s" aria-pressed="%s">%s</button>' % (r, 'true' if r == 'all' else 'false', t(*lab))
               for r, lab in [('all', ('Все', 'All', 'ყველა'))] + list(REG.items()))
body = chead(('Все страны', 'All countries', 'ყველა ქვეყანა'), ('Сравнение и карточки', 'Comparison and cards', 'შედარება და ბარათები'),
             ('Сначала показаны 35 стран с подробными карточками; кнопка ниже открывает все страны мира. Нажмите на заголовок столбца, чтобы отсортировать. Название страны с карточкой открывает её ниже.',
              'The 35 countries with detailed cards come first; the button below opens every country in the world. Tap a column header to sort. The name of a country with a card opens it below.',
              'ჯერ ნაჩვენებია 35 ქვეყანა დაწვრილებითი ბარათებით; ქვემოთ ღილაკი მსოფლიოს ყველა ქვეყანას ხსნის. სვეტის სათაურზე დააჭირეთ დასალაგებლად. ბარათის მქონე ქვეყნის სახელი ქვემოთ მის ბარათს ხსნის.'))
body += ('<div class="cfilt" role="group" aria-label="%s">%s</div>\n'
         '<div class="ctools"><label class="csearch"><span>%s</span><input type="search" id="csearch" autocomplete="off" spellcheck="false"></label>'
         '<button type="button" class="call" id="call" aria-pressed="false" data-n="%d">%s</button></div>\n'
         '<div class="tscroll"><table class="ctbl" id="ctable">\n<thead><tr>%s</tr></thead>\n<tbody>\n%s</tbody></table></div>\n'
         '<p class="note cnone" hidden>%s</p>\n<p class="note">%s %s</p>\n') % (
    t('Фильтр по региону', 'Filter by region', 'ფილტრი რეგიონის მიხედვით'), filt,
    t('Поиск', 'Search', 'ძებნა'), NC + len(WORLD), t('Показать все страны', 'Show all countries', 'ყველა ქვეყნის ჩვენება'), th, trs,
    t('Ничего не найдено', 'Nothing found', 'ვერაფერი მოიძებნა'),
    t('Выбросы — 2025 год, с импортом — 2024, с 1750 года — по 2025, электричество — 2025 (часть стран 2022–2024), доступ к свету — 2024, леса — 2000–2025, отходы — 2022. Для ЕС отходы — по Европе. Законы — только для 35 подробных стран. Источники:',
      'Emissions 2025, with imports 2024, since 1750 up to 2025, electricity 2025 (some countries 2022–2024), access to power 2024, forests 2000–2025, waste 2022. For the EU, waste is for Europe. Laws only for the 35 detailed countries. Sources:',
      'ემისიები — 2025 წელი, იმპორტით — 2024, 1750 წლიდან — 2025-მდე, ელექტროენერგია — 2025 (ზოგი ქვეყანა 2022–2024), წვდომა ელექტროენერგიაზე — 2024, ტყეები — 2000–2025, ნარჩენები — 2022. ევროკავშირისთვის ნარჩენები — ევროპისთვის. კანონები — მხოლოდ 35 დაწვრილებითი ქვეყნისთვის. წყაროები:'),
    src('gcb', 'gcbc', 'gcbcum', 'ember', 'coal', 'wb', 'fao', 'gem'))

'''
i = s.find("LAW = {  # нулевые выбросы")
j = s.find("CARDS = {")
s = s[:i] + TABLE + s[j:]

# новые карточки и правки старых
rep("""            ('14,5 т на человека — втрое больше среднего, а с импортом 15,8 т. 27 января 2026 года США вышли из Парижского соглашения.', '14.5 t per person, three times the average, and 15.8 t with imports. On 27 January 2026 the USA left the Paris Agreement.', '14,5 ტ ერთ ადამიანზე — საშუალოზე სამჯერ მეტი, იმპორტით კი 15,8 ტ. 2026 წლის 27 იანვარს აშშ პარიზის შეთანხმებიდან გავიდა.'), ['uflpa', 'paris']),""",
    """            ('Больше всех выбросов в истории: 23% всего CO₂ с 1750 года. 14,5 т на человека — втрое больше среднего, а с импортом 15,8 т. 27 января 2026 года США вышли из Парижского соглашения.', 'The most emissions in history: 23% of all CO₂ since 1750. 14.5 t per person, three times the average, and 15.8 t with imports. On 27 January 2026 the USA left the Paris Agreement.', 'ისტორიაში ყველაზე მეტი ემისია: მთელი CO₂-ის 23% 1750 წლიდან. 14,5 ტ ერთ ადამიანზე — საშუალოზე სამჯერ მეტი, იმპორტით კი 15,8 ტ. 2026 წლის 27 იანვარს აშშ პარიზის შეთანხმებიდან გავიდა.'), ['uflpa', 'paris', 'gcbcum']),""")
rep("""            ('12,3 т на человека — больше всех в разделе после США. Собирают 6% электроотходов. Стратегия во многом опирается на поглощение CO₂ лесами.', '12.3 t per person, the most in the section after the USA. 6% of e-waste collected. The strategy relies heavily on forests absorbing CO₂.', '12,3 ტ ერთ ადამიანზე — განყოფილებაში ყველაზე მეტი აშშ-ის შემდეგ. ელექტრონული ნარჩენების 6% გროვდება. სტრატეგია დიდწილად ტყეების მიერ CO₂-ის შთანთქმას ეყრდნობა.'), ['rus', 'gem']),""",
    """            ('12,3 т на человека — в 2,6 раза больше среднего. 6,5% всех выбросов мира с 1750 года — третье место. Собирают 6% электроотходов. Стратегия во многом опирается на поглощение CO₂ лесами.', '12.3 t per person, 2.6 times the average. 6.5% of all the world’s emissions since 1750, third place. 6% of e-waste collected. The strategy relies heavily on forests absorbing CO₂.', '12,3 ტ ერთ ადამიანზე — საშუალოზე 2,6-ჯერ მეტი. მსოფლიოს ყველა ემისიის 6,5% 1750 წლიდან — მესამე ადგილი. ელექტრონული ნარჩენების 6% გროვდება. სტრატეგია დიდწილად ტყეების მიერ CO₂-ის შთანთქმას ეყრდნობა.'), ['rus', 'gem', 'gcbcum']),
    'deu': (('Закон о климате: нулевые выбросы к 2045 году, −65% к 2030-му. Угольные станции закроют не позже 2038 года. Закон о цепочках поставок с 2023 года.', 'Climate law: net zero by 2045, −65% by 2030. Coal plants must close by 2038 at the latest. A supply-chain law since 2023.', 'კლიმატის კანონი: ნულოვანი ემისიები 2045 წლისთვის, −65% 2030-ისთვის. ნახშირის სადგურები არაუგვიანეს 2038 წლისა დაიხურება. მიწოდების ჯაჭვის კანონი 2023 წლიდან.'),
            ('Уголь всё ещё даёт 21% электричества. 96 млрд т CO₂ с 1750 года — 5% всех выбросов мира, четвёртое место. С импортом след 8,9 т вместо 6,8 (2024).', 'Coal still supplies 21% of electricity. 96 billion t of CO₂ since 1750: 5% of all the world’s emissions, fourth place. With imports, the footprint is 8.9 t instead of 6.8 (2024).', 'ნახშირი ჯერ კიდევ ელექტროენერგიის 21%-ს იძლევა. 96 მლრდ ტ CO₂ 1750 წლიდან — მსოფლიოს ყველა ემისიის 5%, მეოთხე ადგილი. იმპორტით კვალი 8,9 ტ-ია 6,8-ის ნაცვლად (2024).'), ['deu_ksg', 'deu_kvbg', 'deu_lksg', 'gcbcum']),
    'fra': (('Нейтральность к 2050 году записана в законе 2019 года. 95% электричества без ископаемого топлива, в основном АЭС. С 2017 года крупные компании обязаны составлять план проверки поставщиков.', 'Neutrality by 2050 is in a 2019 law. 95% of electricity without fossil fuels, mostly nuclear. Since 2017 large companies must draw up a plan for checking their suppliers.', 'ნეიტრალურობა 2050 წლისთვის 2019 წლის კანონშია ჩაწერილი. ელექტროენერგიის 95% წიაღისეული საწვავის გარეშე, ძირითადად ატომური. 2017 წლიდან მსხვილი კომპანიები მომწოდებლების შემოწმების გეგმის შედგენას ვალდებულნი არიან.'),
            ('С учётом импорта след на 52% больше выбросов внутри страны. 2% всех выбросов мира с 1750 года. 22,4 кг электроотходов на человека.', 'Counting imports, the footprint is 52% above domestic emissions. 2% of all the world’s emissions since 1750. 22.4 kg of e-waste per person.', 'იმპორტის გათვალისწინებით კვალი შიდა ემისიებზე 52%-ით მეტია. მსოფლიოს ყველა ემისიის 2% 1750 წლიდან. 22,4 კგ ელექტრონული ნარჩენი ერთ ადამიანზე.'), ['fra_lec', 'fra_vig', 'gcbc']),
    'gbr': (('Нулевые выбросы к 2050 году записаны в закон (2019). Уголь — 0,1% электричества. С 2015 года крупные компании публикуют отчёт о рисках рабства в цепочках.', 'Net zero by 2050 is written into law (2019). Coal is 0.1% of electricity. Since 2015 large companies publish a statement on slavery risks in their supply chains.', 'ნულოვანი ემისიები 2050 წლისთვის კანონშია ჩაწერილი (2019). ნახშირი ელექტროენერგიის 0,1%-ია. 2015 წლიდან მსხვილი კომპანიები ჯაჭვებში მონობის რისკებზე ანგარიშს აქვეყნებენ.'),
            ('4,3% всех выбросов мира с 1750 года — пятое место. С учётом импорта след на 56% больше выбросов внутри страны. Собирают 30% электроотходов.', '4.3% of all the world’s emissions since 1750, fifth place. Counting imports, the footprint is 56% above domestic emissions. 30% of e-waste is collected.', 'მსოფლიოს ყველა ემისიის 4,3% 1750 წლიდან — მეხუთე ადგილი. იმპორტის გათვალისწინებით კვალი შიდა ემისიებზე 56%-ით მეტია. ელექტრონული ნარჩენების 30% გროვდება.'), ['gbr_cca', 'gbr_msa', 'gcbcum', 'gcbc']),
    'pol': (('Собирают 81% электроотходов — больше всех стран раздела.', '81% of e-waste is collected, the most of any country in the section.', 'ელექტრონული ნარჩენების 81% გროვდება — განყოფილების ყველა ქვეყანაზე მეტი.'),
            ('Половину электричества (50%) даёт уголь — больше, чем в любой другой стране ЕС. Своего закона о нулевых выбросах нет: цель 2050 года — общая для Евросоюза.', 'Coal supplies half of the electricity (50%), more than in any other EU country. No national net zero law: the 2050 target is the EU’s shared one.', 'ელექტროენერგიის ნახევარს (50%) ნახშირი იძლევა — ევროკავშირის ნებისმიერ სხვა ქვეყანაზე მეტს. ნულოვანი ემისიების საკუთარი კანონი არ არის: 2050 წლის მიზანი ევროკავშირისთვის საერთოა.'), ['gem', 'coal']),
    'jpn': (('Закон о мерах против глобального потепления: «обезуглероженное общество» к 2050 году (поправка 2021 года).', 'The global warming countermeasures law: a “decarbonised society” by 2050 (2021 amendment).', 'გლობალური დათბობის საწინააღმდეგო ზომების კანონი: „დეკარბონიზებული საზოგადოება“ 2050 წლისთვის (2021 წლის ცვლილება).'),
            ('Уголь — 32% электричества, чистые источники — 33%. 3,8% всех выбросов мира с 1750 года. Собирают 23% электроотходов.', 'Coal is 32% of electricity, clean sources 33%. 3.8% of all the world’s emissions since 1750. 23% of e-waste collected.', 'ნახშირი ელექტროენერგიის 32%-ია, სუფთა წყაროები — 33%. მსოფლიოს ყველა ემისიის 3,8% 1750 წლიდან. ელექტრონული ნარჩენების 23% გროვდება.'), ['jpn', 'coal', 'gem']),
    'kor': (('Закон 2021 года: углеродная нейтральность к 2050 году. Собирают 48% электроотходов.', 'A 2021 law: carbon neutrality by 2050. 48% of e-waste collected.', '2021 წლის კანონი: ნახშირბადული ნეიტრალურობა 2050 წლისთვის. ელექტრონული ნარჩენების 48% გროვდება.'),
            ('11,2 т на человека — больше, чем в Китае и Японии. Уголь — 31% электричества. С импортом след 13,4 т (2024).', '11.2 t per person, more than China or Japan. Coal is 31% of electricity. With imports, the footprint is 13.4 t (2024).', '11,2 ტ ერთ ადამიანზე — ჩინეთსა და იაპონიაზე მეტი. ნახშირი ელექტროენერგიის 31%-ია. იმპორტით კვალი 13,4 ტ-ია (2024).'), ['kor', 'gcb', 'gcbc']),
    'can': (('Закон 2021 года: нулевые выбросы к 2050 году. 77% электричества без ископаемого топлива. С 2024 года компании отчитываются о рисках принудительного и детского труда.', 'A 2021 law: net zero by 2050. 77% of electricity without fossil fuels. Since 2024 companies report on forced and child labour risks.', '2021 წლის კანონი: ნულოვანი ემისიები 2050 წლისთვის. ელექტროენერგიის 77% წიაღისეული საწვავის გარეშე. 2024 წლიდან კომპანიები იძულებითი და ბავშვთა შრომის რისკებზე ანგარიშს აბარებენ.'),
            ('13,6 т на человека — почти втрое больше среднего. 1,9% всех выбросов мира с 1750 года. Собирают 13% электроотходов.', '13.6 t per person, almost three times the average. 1.9% of all the world’s emissions since 1750. 13% of e-waste collected.', '13,6 ტ ერთ ადამიანზე — საშუალოზე თითქმის სამჯერ მეტი. მსოფლიოს ყველა ემისიის 1,9% 1750 წლიდან. ელექტრონული ნარჩენების 13% გროვდება.'), ['can_nz', 'can_s211', 'gcb']),
    'aus': (('Закон 2022 года: −43% к 2030 году (к уровню 2005-го) и нулевые выбросы к 2050-му. С 2019 года крупные компании отчитываются о рисках рабства в цепочках.', '2022 law: −43% by 2030 (on 2005) and net zero by 2050. Since 2019 large companies report on slavery risks in their supply chains.', '2022 წლის კანონი: −43% 2030-ისთვის (2005 წელთან შედარებით) და ნულოვანი ემისიები 2050-ისთვის. 2019 წლიდან მსხვილი კომპანიები ჯაჭვებში მონობის რისკებზე ანგარიშს აბარებენ.'),
            ('14,0 т на человека. Уголь — 43% электричества. 22,4 кг электроотходов на человека.', '14.0 t per person. Coal is 43% of electricity. 22.4 kg of e-waste per person.', '14,0 ტ ერთ ადამიანზე. ნახშირი ელექტროენერგიის 43%-ია. 22,4 კგ ელექტრონული ნარჩენი ერთ ადამიანზე.'), ['aus_cca', 'aus_msa', 'coal']),
    'bra': (('89% электричества без ископаемого топлива, в основном ГЭС. В 2025 году принимала климатическую конференцию ООН COP30 в Белене, в Амазонии.', '89% of electricity without fossil fuels, mostly hydro. In 2025 it hosted the UN climate conference COP30 in Belém, in the Amazon.', 'ელექტროენერგიის 89% წიაღისეული საწვავის გარეშე, ძირითადად ჰესები. 2025 წელს ამაზონიაში, ბელენში, გაეროს კლიმატის კონფერენციას COP30 მასპინძლობდა.'),
            ('С 2000 года лесов стало меньше на 13% — около 75 млн гектаров, больше, чем где-либо в мире. Вырубка в показанные здесь выбросы CO₂ не входит. Собирают 3% электроотходов.', 'Since 2000 its forest area has shrunk by 13%, about 75 million hectares, more than anywhere else in the world. Deforestation is not included in the CO₂ figures shown here. 3% of e-waste collected.', '2000 წლიდან ტყის ფართობი 13%-ით შემცირდა — დაახლოებით 75 მლნ ჰექტარით, მსოფლიოში ყველაზე მეტად. ტყის ჭრა აქ ნაჩვენებ CO₂-ის ემისიებში არ შედის. ელექტრონული ნარჩენების 3% გროვდება.'), ['fao', 'cop30', 'gem']),
    'mex': (('Общий закон об изменении климата действует с 2012 года; нулевые выбросы к 2050 году Мексика пока только обещает.', 'The General Law on Climate Change has been in force since 2012; net zero by 2050 is so far only a pledge.', 'კლიმატის ცვლილების ზოგადი კანონი 2012 წლიდან მოქმედებს; ნულოვან ემისიებს 2050 წლისთვის მექსიკა ჯერჯერობით მხოლოდ გვპირდება.'),
            ('Только 26% электричества без ископаемого топлива. Лесов с 2000 года стало меньше на 5%. Собирают 3,5% электроотходов.', 'Only 26% of electricity without fossil fuels. Forest area down 5% since 2000. 3.5% of e-waste collected.', 'ელექტროენერგიის მხოლოდ 26% წიაღისეული საწვავის გარეშე. ტყის ფართობი 2000 წლიდან 5%-ით შემცირდა. ელექტრონული ნარჩენების 3,5% გროვდება.'), ['mex', 'ember', 'fao']),
    'zaf': (('Закон об изменении климата действует с марта 2025 года (часть статей отложена).', 'The Climate Change Act has been in force since March 2025 (some sections were deferred).', 'კლიმატის ცვლილების კანონი 2025 წლის მარტიდან მოქმედებს (ზოგიერთი მუხლი გადაიდო).'),
            ('Уголь даёт 81% электричества — больше, чем в любой другой стране раздела. У 10% жителей нет электричества.', 'Coal supplies 81% of electricity, more than in any other country in the section. 10% of people have no electricity.', 'ნახშირი ელექტროენერგიის 81%-ს იძლევა — განყოფილების ნებისმიერ სხვა ქვეყანაზე მეტს. მცხოვრებთა 10%-ს ელექტროენერგია არ აქვს.'), ['zaf', 'coal', 'wb']),
    'nga': (('Закон о климате 2021 года: нулевые выбросы между 2050 и 2070 годами.', 'A 2021 climate law: net zero between 2050 and 2070.', '2021 წლის კლიმატის კანონი: ნულოვანი ემისიები 2050-დან 2070 წლამდე.'),
            ('У 37% жителей нет электричества. Лесов с 2000 года стало меньше на 16%. Учёта собранных электроотходов нет.', '37% of people have no electricity. Forest area down 16% since 2000. No record of collected e-waste.', 'მცხოვრებთა 37%-ს ელექტროენერგია არ აქვს. ტყის ფართობი 2000 წლიდან 16%-ით შემცირდა. შეგროვებული ელექტრონული ნარჩენების აღრიცხვა არ არის.'), ['nga', 'wb', 'fao']),
    'sau': (('Обещание нулевых выбросов к 2060 году («Зелёная инициатива», 2021).', 'A pledge of net zero by 2060 (Green Initiative, 2021).', 'ნულოვანი ემისიების დაპირება 2060 წლისთვის („მწვანე ინიციატივა“, 2021).'),
            ('18,5 т на человека — почти вчетверо больше среднего. Чистое электричество — 2% (2024). Нет ни учёта собранных электроотходов, ни закона о них.', '18.5 t per person, almost four times the average. Clean electricity: 2% (2024). No record of collected e-waste and no e-waste law.', '18,5 ტ ერთ ადამიანზე — საშუალოზე თითქმის ოთხჯერ მეტი. სუფთა ელექტროენერგია — 2% (2024). არც შეგროვებული ელექტრონული ნარჩენების აღრიცხვაა და არც მათი კანონი.'), ['sau', 'gcb', 'gem']),
    'are': (('Стратегия нулевых выбросов к 2050 году. В 2023 году принимали климатическую конференцию ООН COP28. Чистые источники дают 32% электричества (2024).', 'A strategy for net zero by 2050. In 2023 it hosted the UN climate conference COP28. Clean sources give 32% of electricity (2024).', 'ნულოვანი ემისიების სტრატეგია 2050 წლისთვის. 2023 წელს გაეროს კლიმატის კონფერენციას COP28 მასპინძლობდა. სუფთა წყაროები ელექტროენერგიის 32%-ს იძლევა (2024).'),
            ('20,7 т на человека, с импортом — 23,3 т (2024). Собирают 3% электроотходов.', '20.7 t per person, 23.3 t with imports (2024). 3% of e-waste collected.', '20,7 ტ ერთ ადამიანზე, იმპორტით — 23,3 ტ (2024). ელექტრონული ნარჩენების 3% გროვდება.'), ['are', 'cop28', 'gcbc']),
    'qat': (('Цель — −25% выбросов к 2030 году по сравнению с прогнозом «если ничего не делать» (2021).', 'Target: −25% emissions by 2030 compared with a “business as usual” projection (2021).', 'მიზანი — ემისიების −25% 2030 წლისთვის „თუ არაფერს ვიზამთ“ პროგნოზთან შედარებით (2021).'),
            ('31,5 т на человека — больше всех в мире, в 6,6 раза выше среднего. Сколько составляет сам прогноз, от которого считают −25%, документ не сообщает. Собирают 0,5% электроотходов.', '31.5 t per person, the most in the world and 6.6 times the average. The document does not say how large the projection behind the −25% is. 0.5% of e-waste collected.', '31,5 ტ ერთ ადამიანზე — მსოფლიოში ყველაზე მეტი, საშუალოზე 6,6-ჯერ მეტი. რამდენია თავად პროგნოზი, რომლისგანაც −25% ითვლება, დოკუმენტი არ ამბობს. ელექტრონული ნარჩენების 0,5% გროვდება.'), ['qat', 'gcb', 'gem']),
    'kaz': (('Стратегия 2023 года: углеродная нейтральность к 2060 году.', 'A 2023 strategy: carbon neutrality by 2060.', '2023 წლის სტრატეგია: ნახშირბადული ნეიტრალურობა 2060 წლისთვის.'),
            ('Уголь — 54% электричества. 14,9 т на человека — втрое больше среднего. След потребления на 23% меньше выбросов внутри страны: уголь, нефть и металлы уходят на экспорт.', 'Coal is 54% of electricity. 14.9 t per person, three times the average. The consumption footprint is 23% below domestic emissions: coal, oil and metals go abroad.', 'ნახშირი ელექტროენერგიის 54%-ია. 14,9 ტ ერთ ადამიანზე — საშუალოზე სამჯერ მეტი. მოხმარების კვალი შიდა ემისიებზე 23%-ით ნაკლებია: ნახშირი, ნავთობი და ლითონები ექსპორტზე მიდის.'), ['kaz', 'coal', 'gcbc']),
    'vnm': (('Цель нулевых выбросов к 2050 году; к 2030-му −15,8% от прогноза «если ничего не делать», с помощью других стран — −43,5%. Лесов с 2000 года стало больше на 26%.', 'A net zero target for 2050; by 2030, −15.8% from a “business as usual” projection, or −43.5% with help from other countries. Forest area up 26% since 2000.', 'ნულოვანი ემისიების მიზანი 2050 წლისთვის; 2030-ისთვის −15,8% „თუ არაფერს ვიზამთ“ პროგნოზიდან, სხვა ქვეყნების დახმარებით კი −43,5%. ტყის ფართობი 2000 წლიდან 26%-ით გაიზარდა.'),
            ('Уголь — 48% электричества. След потребления на 29% меньше выбросов внутри страны: заводы работают на экспорт. Учёта собранных электроотходов нет.', 'Coal is 48% of electricity. The consumption footprint is 29% below domestic emissions: factories work for export. No record of collected e-waste.', 'ნახშირი ელექტროენერგიის 48%-ია. მოხმარების კვალი შიდა ემისიებზე 29%-ით ნაკლებია: ქარხნები ექსპორტისთვის მუშაობს. შეგროვებული ელექტრონული ნარჩენების აღრიცხვა არ არის.'), ['vnm', 'coal', 'gcbc']),
    'irn': (('Электричество есть у всех жителей; угля почти нет — 0,2% электричества.', 'Everyone has electricity; almost no coal, 0.2% of electricity.', 'ელექტროენერგია ყველა მცხოვრებს აქვს; ნახშირი თითქმის არ არის — ელექტროენერგიის 0,2%.'),
            ('Чистые источники дают 6% электричества, остальное — газ и нефть. 9,3 т на человека — вдвое больше среднего. Парижское соглашение подписал в 2016 году, но так и не ратифицировал.', 'Clean sources give 6% of electricity; the rest is gas and oil. 9.3 t per person, twice the average. Signed the Paris Agreement in 2016 but never ratified it.', 'სუფთა წყაროები ელექტროენერგიის 6%-ს იძლევა, დანარჩენი გაზი და ნავთობია. 9,3 ტ ერთ ადამიანზე — საშუალოზე ორჯერ მეტი. პარიზის შეთანხმებას 2016 წელს მოაწერა ხელი, მაგრამ არ მოახდინა მისი რატიფიცირება.'), ['irn_paris', 'ember', 'gcb']),""")
rep("""cards = ''
for code, g in ORDER:
    good, back, keys = CARDS[code]
    cards += ('<article class="card ccard" id="c-%s"><div class="top"><span class="gtag %s">%s</span></div><h3>%s</h3>\\n'""",
    """cards = ''
for code in ORDER:
    good, back, keys = CARDS[code]
    reg = DATA[key(code)]['reg']
    cards += ('<article class="card ccard" id="c-%s"><div class="top"><span class="gtag">%s</span></div><h3>%s</h3>\\n'""")
rep("""        code, g, t(*G[g]), t(*C[code]), t('Что делает'""", """        code, t(*REG[reg]), t(*C[code]), t('Что делает'""")
rep("out.append(section('strany-karty', ('17 стран', '17 countries', '17 ქვეყანა'), body))",
    "out.append(section('strany-karty', ('Все страны', 'All countries', 'ყველა ქვეყანა'), body))")

# ── 7. проверка: ещё три источника ──
STUD_NEW = r"""    (('Всемирный банк: доступ к электричеству', 'World Bank: electricity access', 'მსოფლიო ბანკი: ელექტროენერგიაზე წვდომა'), ('Всемирный банк, отчёт по цели ООН № 7', 'World Bank, UN Goal 7 tracking report', 'მსოფლიო ბანკი, გაეროს მე-7 მიზნის ანგარიში'), 5,
     ('Переписи и обследования домохозяйств во всех странах, где они есть; для пропущенных лет — модель.', 'Censuses and household surveys wherever they exist; a model fills the missing years.', 'აღწერები და შინამეურნეობების გამოკითხვები ყველგან, სადაც ისინი არსებობს; გამოტოვებულ წლებს მოდელი ავსებს.'),
     ('Доля жителей, у которых дома есть электричество, по всем странам за 2024 год.', 'The share of people with electricity at home, for every country, 2024.', 'მცხოვრებთა წილი, ვისაც სახლში ელექტროენერგია აქვს, ყველა ქვეყნისთვის, 2024.'),
     ('Сравнили ДР Конго и Нигерию с прошлыми годами того же ряда: изменения плавные.', 'Compared DR Congo and Nigeria with earlier years of the same series: the changes are gradual.', 'კდრ და ნიგერია იმავე მწკრივის წინა წლებს შევადარეთ: ცვლილებები თანდათანობითია.'),
     ('«Есть электричество» не значит «есть всегда»: перебои и качество сети показатель не учитывает.', '“Has electricity” does not mean “always has it”: outages and grid quality are not counted.', '„აქვს ელექტროენერგია“ არ ნიშნავს „ყოველთვის აქვს“: შეფერხებებსა და ქსელის ხარისხს მაჩვენებელი არ ითვალისწინებს.'), 'wb'),
    (('ФАО: оценка лесов мира 2025', 'FAO: Global Forest Resources Assessment 2025', 'FAO: მსოფლიო ტყეების შეფასება 2025'), ('Продовольственная и сельскохозяйственная организация ООН', 'UN Food and Agriculture Organization', 'გაეროს სურსათისა და სოფლის მეურნეობის ორგანიზაცია'), 4,
     ('Национальные отчёты о лесах по единой форме, которые страны подают раз в пять лет.', 'National forest reports in one common format, submitted every five years.', 'ტყეების ეროვნული ანგარიშები ერთიანი ფორმით, რომლებიც ყოველ ხუთ წელიწადში ერთხელ წარედგინება.'),
     ('Площадь лесов по странам с 1990 по 2025 год.', 'Forest area by country from 1990 to 2025.', 'ტყის ფართობი ქვეყნების მიხედვით 1990-დან 2025 წლამდე.'),
     ('Сравнили ряд по Индонезии и Бразилии за 1990, 2000 и 2025 годы.', 'Checked the Indonesia and Brazil series for 1990, 2000 and 2025.', 'ინდონეზიისა და ბრაზილიის მწკრივი 1990, 2000 და 2025 წლებისთვის შევამოწმეთ.'),
     ('Плантации считаются лесом наравне с диким; цифры дают сами страны, и методы у них разные.', 'Plantations count as forest just like wild forest; the countries supply the numbers themselves, with different methods.', 'პლანტაციები ტყედ ითვლება ველური ტყის თანაბრად; ციფრებს თავად ქვეყნები იძლევიან და მეთოდები განსხვავებულია.'), 'fao'),
    (('Законы стран о климате и цепочках', 'National climate and supply-chain laws', 'ქვეყნების კანონები კლიმატსა და ჯაჭვებზე'), ('Официальные базы законов: Германия, Франция, Великобритания, Канада, Австралия, Япония', 'Official law databases: Germany, France, UK, Canada, Australia, Japan', 'კანონების ოფიციალური ბაზები: გერმანია, საფრანგეთი, დიდი ბრიტანეთი, კანადა, ავსტრალია, იაპონია'), 5,
     ('Читаем сам текст закона на правительственном сайте, а не пересказ.', 'We read the law itself on the government site, not a summary.', 'ვკითხულობთ თავად კანონის ტექსტს სამთავრობო საიტზე და არა მის გადმოცემას.'),
     ('Год цели по нулевым выбросам и обязанности компаний проверять поставщиков.', 'The net zero target year and companies’ duty to check suppliers.', 'ნულოვანი ემისიების მიზნის წელი და კომპანიების ვალდებულება, შეამოწმონ მომწოდებლები.'),
     ('Сверили цели 2045 и 2050 годов и даты вступления в силу по статьям законов.', 'Checked the 2045 and 2050 targets and the dates of entry into force against the articles of the laws.', '2045 და 2050 წლების მიზნები და ძალაში შესვლის თარიღები კანონების მუხლებით შევამოწმეთ.'),
     ('Закон не говорит, как он исполняется: для этого нужны отчёты и суды, их мы не разбирали.', 'A law does not show how it is enforced: that needs reports and court cases, which we did not review.', 'კანონი არ აჩვენებს, როგორ სრულდება: ამისთვის ანგარიშები და სასამართლოებია საჭირო, ისინი არ განგვიხილავს.'), 'deu_ksg'),
]
st = ''"""
rep("]\nst = ''", STUD_NEW)

# ── 8. вывод ──
rep("""('Законы о цепочках есть у трёх из 17, и ЕС в 2025–2026 годах свой отложил.', 'Three of the 17 have supply-chain laws, and the EU postponed its own in 2025–2026.', 'ჯაჭვების კანონი 17-დან სამს აქვს, ევროკავშირმა კი თავისი 2025–2026 წლებში გადადო.')""",
    """('Закон, обязывающий проверять поставщиков, есть лишь у Норвегии, Германии, Франции и ЕС, и ЕС в 2025–2026 годах свой отложил.', 'Only Norway, Germany, France and the EU have laws requiring supplier checks, and the EU postponed its own in 2025–2026.', 'მომწოდებლების შემოწმების სავალდებულო კანონი მხოლოდ ნორვეგიას, გერმანიას, საფრანგეთსა და ევროკავშირს აქვს, ევროკავშირმა კი თავისი 2025–2026 წლებში გადადო.')""")

# ── 9. источники ──
between("GROUPS = [", "gr = ''", """GROUPS = [
    ('src-eco', ('Климат и энергия', 'Climate and energy', 'კლიმატი და ენერგია'), ('Выбросы, электричество, налоги', 'Emissions, electricity, taxes', 'ემისიები, ელექტროენერგია, გადასახადები'), ['gcb', 'gcbc', 'gcbcum', 'ember', 'coal', 'wb', 'chn', 'swe_tax', 'cri', 'nor_ev', 'nor_oil', 'cod_el', 'arm', 'cop28', 'cop30']),
    ('src-people', ('Законы и цели', 'Laws and targets', 'კანონები და მიზნები'), ('Тексты законов и стратегий', 'Texts of laws and strategies', 'კანონებისა და სტრატეგიების ტექსტები'), ['csddd', 'omni', 'clim', 'batt', 'flr', 'cmr', 'uflpa', 'nor_tr', 'deu_ksg', 'deu_kvbg', 'deu_lksg', 'fra_lec', 'fra_vig', 'gbr_cca', 'gbr_msa', 'jpn', 'kor', 'can_nz', 'can_s211', 'aus_cca', 'aus_msa', 'mex', 'zaf', 'nga', 'paris', 'irn_paris', 'dnk', 'chl', 'tur', 'ind', 'rus', 'kaz', 'vnm', 'qat', 'sau', 'are']),
    ('src-mining', ('Сырьё и леса', 'Raw materials and forests', 'ნედლეული და ტყეები'), ('Кобальт, никель, экспорт, площадь лесов', 'Cobalt, nickel, exports, forest area', 'კობალტი, ნიკელი, ექსპორტი, ტყის ფართობი'), ['cod_q', 'idn_ban', 'usgs_ni', 'aze', 'cop29', 'fao']),
    ('src-future', ('Отходы', 'Waste', 'ნარჩენები'), ('Электроника и пластик', 'Electronics and plastic', 'ელექტრონიკა და პლასტმასა'), ['gem', 'ship', 'tur_pl', 'swe_waste', 'gha']),
]
""")

open(gen, 'w', encoding='utf-8').write(s)
print('готово')
