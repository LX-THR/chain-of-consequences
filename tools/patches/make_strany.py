"""Одноразово: раздел «Страны» (RU-разметка) + переводы EN/KA в словари.

Запуск: python3 -I tools/patches/make_strany.py
Пишет src/sections/strany.html и дополняет src/i18n/{en,ka,nums-en}.json.
Дальнейшие правки — прямо в strany.html и словарях (см. CLAUDE.md).
"""
import html
import json
import os
import re

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
EN, KA = {}, {}


def norm(s):
    return re.sub(r'\s+', ' ', s).strip()


def t(ru, en, ka):
    k = norm(ru)
    for d, v in ((EN, en), (KA, ka)):
        if k in d and d[k] != v:
            raise SystemExit('разные переводы для: ' + k)
        d[k] = v
    return html.escape(ru, quote=False)


def a(url, label_ru, label_en, label_ka):
    assert url.startswith('https://')
    return '<a href="%s" target="_blank" rel="noopener noreferrer">%s</a>' % (html.escape(url), t(label_ru, label_en, label_ka))


# ── данные (Global Carbon Budget 2026, Ember 2026, Global E-waste Monitor 2024) ──
DATA = json.load(open(os.path.join(ROOT, 'assets', 'strany-data.json'), encoding='utf-8'))


def num(v, d=1):
    if v is None:
        return None
    s = ('%.' + str(d) + 'f') % v
    return s.replace('.', ',')


NUMS_EN = {}


def pct(v):
    return n(v, 2 if v < 0.1 else 1 if v < 10 else 0, '%')


def n(v, d=1, suffix=''):
    s = num(v, d) + suffix
    if ',' in s:
        NUMS_EN[s] = s.replace(',', '.')
    return s


# ── источники ──
S = {
    'gcb': ('https://ourworldindata.org/grapher/co-emissions-per-capita', 'Global Carbon Budget 2026', 'Global Carbon Budget 2026', 'Global Carbon Budget 2026'),
    'gcbc': ('https://ourworldindata.org/grapher/consumption-co2-per-capita', 'Global Carbon Budget: след потребления', 'Global Carbon Budget: consumption-based', 'Global Carbon Budget: მოხმარების კვალი'),
    'ember': ('https://ourworldindata.org/grapher/share-electricity-low-carbon', 'Ember 2026: доля чистого электричества', 'Ember 2026: low-carbon electricity share', 'Ember 2026: სუფთა ელექტროენერგიის წილი'),
    'gem': ('https://ewastemonitor.info/wp-content/uploads/2024/03/GEM_2024_18-03_web_page_per_page_web.pdf', 'ООН: Global E-waste Monitor 2024', 'UN: Global E-waste Monitor 2024', 'გაერო: Global E-waste Monitor 2024'),
    'omni': ('https://eur-lex.europa.eu/eli/dir/2026/470/oj', 'Директива ЕС 2026/470 («Омнибус I»)', 'EU Directive 2026/470 (Omnibus I)', 'ევროკავშირის დირექტივა 2026/470 („ომნიბუსი I“)'),
    'csddd': ('https://eur-lex.europa.eu/eli/dir/2024/1760/oj', 'Директива ЕС 2024/1760 (CSDDD)', 'EU Directive 2024/1760 (CSDDD)', 'ევროკავშირის დირექტივა 2024/1760 (CSDDD)'),
    'clim': ('https://www.consilium.europa.eu/en/press/press-releases/2026/03/05/2040-climate-target-council-gives-final-green-light/', 'Совет ЕС: цель на 2040 год', 'Council of the EU: 2040 target', 'ევროკავშირის საბჭო: 2040 წლის მიზანი'),
    'batt': ('https://eur-lex.europa.eu/eli/reg/2025/1561/oj', 'Регламент ЕС 2025/1561 (батареи)', 'EU Regulation 2025/1561 (batteries)', 'ევროკავშირის რეგულაცია 2025/1561 (ბატარეები)'),
    'flr': ('https://eur-lex.europa.eu/eli/reg/2024/3015/oj', 'Регламент ЕС 2024/3015 (принудительный труд)', 'EU Regulation 2024/3015 (forced labour)', 'ევროკავშირის რეგულაცია 2024/3015 (იძულებითი შრომა)'),
    'cmr': ('https://eur-lex.europa.eu/eli/reg/2017/821/oj', 'Регламент ЕС 2017/821 (конфликтные минералы)', 'EU Regulation 2017/821 (conflict minerals)', 'ევროკავშირის რეგულაცია 2017/821 (კონფლიქტური მინერალები)'),
    'ship': ('https://environment.ec.europa.eu/topics/waste-and-recycling/waste-shipments/plastic-waste-shipments_en', 'Еврокомиссия: вывоз пластиковых отходов', 'European Commission: plastic waste shipments', 'ევროკომისია: პლასტმასის ნარჩენების გატანა'),
    'tur_pl': ('https://data.consilium.europa.eu/doc/document/ST-12685-2026-INIT/en/pdf', 'Совет ЕС, документ 12685/26', 'Council of the EU, document 12685/26', 'ევროკავშირის საბჭო, დოკუმენტი 12685/26'),
    'paris': ('https://treaties.un.org/doc/Publication/CN/2025/CN.71.2025-Eng.pdf', 'ООН: уведомление C.N.71.2025', 'UN: notification C.N.71.2025', 'გაერო: შეტყობინება C.N.71.2025'),
    'uflpa': ('https://www.cbp.gov/trade/forced-labor/UFLPA', 'Таможня США: закон UFLPA', 'US Customs: UFLPA', 'აშშ-ის საბაჟო: UFLPA'),
    'nor_tr': ('https://lovdata.no/dokument/NLE/lov/2021-06-18-99', 'Норвегия: закон о прозрачности', 'Norway: Transparency Act', 'ნორვეგია: გამჭვირვალობის კანონი'),
    'nor_oil': ('https://www.norskpetroleum.no/en/production-and-exports/exports-of-oil-and-gas/', 'Норвежский нефтяной директорат', 'Norwegian Offshore Directorate', 'ნორვეგიის ნავთობის დირექტორატი'),
    'nor_ev': ('https://alternative-fuels-observatory.ec.europa.eu/general-information/news/norway-hits-98-ev-share-europe-enters-2026-policy-era', 'Еврокомиссия: электромобили в Норвегии', 'European Commission: EVs in Norway', 'ევროკომისია: ელექტრომობილები ნორვეგიაში'),
    'swe_tax': ('https://government.se/carbontax', 'Правительство Швеции: налог на углерод', 'Government of Sweden: carbon tax', 'შვედეთის მთავრობა: ნახშირბადის გადასახადი'),
    'swe_waste': ('https://www.naturvardsverket.se/data-och-statistik/avfall/avfall-import-export/', 'Агентство охраны среды Швеции', 'Swedish Environmental Protection Agency', 'შვედეთის გარემოს დაცვის სააგენტო'),
    'cri': ('https://www.oecd.org/en/publications/oecd-environmental-performance-reviews-costa-rica-2023_ec94fd4e-en/full-report/component-8.html', 'ОЭСР: обзор Коста-Рики, 2023', 'OECD: Costa Rica review, 2023', 'ეკონომიკური თანამშრომლობის ორგანიზაცია: კოსტა-რიკის მიმოხილვა, 2023'),
    'dnk': ('https://leap.unep.org/en/countries/dk/national-legislation/climate-change-act', 'Дания: закон о климате', 'Denmark: Climate Act', 'დანია: კლიმატის კანონი'),
    'chn': ('https://english.www.gov.cn/archive/statistics/202602/12/content_WS698d93cbc6d00ca5f9a091bb.html', 'Правительство КНР: статистика энергетики 2025', 'PRC government: 2025 power statistics', 'ჩინეთის მთავრობა: ენერგეტიკის სტატისტიკა 2025'),
    'ind': ('https://unfccc.int/sites/default/files/resource/India_LTLEDS.pdf', 'Индия: долгосрочная стратегия (РКИК ООН)', 'India: long-term strategy (UNFCCC)', 'ინდოეთი: გრძელვადიანი სტრატეგია (გაეროს კლიმატის კონვენცია)'),
    'cod_q': ('https://www.iea.org/policies/29138-drc-arecoms-decision-no-0042025-cobalt-quota-system', 'МЭА: квоты ДРК на кобальт', 'IEA: DRC cobalt quotas', 'ენერგეტიკის საერთაშორისო სააგენტო: კობალტის კვოტები'),
    'cod_el': ('https://data360.worldbank.org/en/atlas/electricity-access/', 'Всемирный банк: доступ к электричеству', 'World Bank: electricity access', 'მსოფლიო ბანკი: ელექტროენერგიაზე წვდომა'),
    'chl': ('https://www.bcn.cl/leychile/navegar?idNorma=1177286', 'Чили: закон 21.455', 'Chile: Law 21.455', 'ჩილე: კანონი 21.455'),
    'idn_ban': ('https://www.iea.org/policies/16084-prohibition-of-the-export-of-nickel-ore', 'МЭА: запрет вывоза никелевой руды', 'IEA: nickel ore export ban', 'ენერგეტიკის საერთაშორისო სააგენტო: ნიკელის მადნის ექსპორტის აკრძალვა'),
    'usgs_ni': ('https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-nickel.pdf', 'Геологическая служба США: никель 2026', 'USGS: nickel 2026', 'აშშ-ის გეოლოგიური სამსახური: ნიკელი 2026'),
    'gha': ('https://www.iea.org/policies/25108-hazardous-and-electronic-waste-control-and-management-act-2016-act-917', 'Гана: закон 917 (2016)', 'Ghana: Act 917 (2016)', 'განა: კანონი 917 (2016)'),
    'geo': ('https://www.consilium.europa.eu/en/policies/enlargement/georgia/', 'Совет ЕС: Грузия', 'Council of the EU: Georgia', 'ევროკავშირის საბჭო: საქართველო'),
    'arm': ('https://pris.iaea.org/PRIs/PRIS_poster_2024.pdf', 'МАГАТЭ PRIS 2024', 'IAEA PRIS 2024', 'ატომური ენერგიის საერთაშორისო სააგენტო, PRIS 2024'),
    'aze': ('https://www.trade.gov/country-commercial-guides/azerbaijan-market-overview', 'Минторг США: обзор Азербайджана', 'US Commerce: Azerbaijan overview', 'აშშ-ის ვაჭრობის დეპარტამენტი: აზერბაიჯანის მიმოხილვა'),
    'cop29': ('https://unfccc.int/cop29', 'РКИК ООН: COP29', 'UNFCCC: COP29', 'გაეროს კლიმატის კონვენცია: COP29'),
    'tur': ('https://www.informea.org/en/content/legislation/climate-law-no-7552', 'Турция: закон о климате № 7552', 'Türkiye: Climate Law No. 7552', 'თურქეთი: კლიმატის კანონი № 7552'),
    'rus': ('https://unfccc.int/sites/default/files/resource/Strategy%20of%20Socio-Economic%20Development%20of%20the%20Russian%20Federation%20with%20Low%20GHG%20Emissions%20EN.pdf', 'Россия: стратегия до 2050 года (РКИК ООН)', 'Russia: strategy to 2050 (UNFCCC)', 'რუსეთი: სტრატეგია 2050 წლამდე (გაეროს კლიმატის კონვენცია)'),
}


def src(*keys):
    return ''.join(a(*S[k]) for k in keys)


def cite(keys, how, why):
    return ('<dl class="cite"><div><dt>Откуда</dt><dd>%s</dd></div>\n<div><dt>Как получено</dt><dd>%s</dd></div>\n'
            '<div><dt>Почему верим</dt><dd>%s</dd></div></dl>') % (src(*keys), t(*how), t(*why))


def fact(h3, chain, p, keys, how, why, ctx=None, tag='fact'):
    tg = {'fact': 'Факт', 'show': 'Наглядно'}[tag]
    ch = ''.join('<li%s>%s</li>' % (' class="end"' if i == len(chain) - 1 else '', t(*c)) for i, c in enumerate(chain))
    return ('<article class="card fact"><div class="top"><span class="tag t-%s">%s</span></div>\n<h3>%s</h3>\n'
            '<ul class="chain">%s</ul>\n<p>%s</p>\n%s%s\n</article>\n') % (
        tag, tg, t(*h3), ch, t(*p), ('<p class="ctx">%s</p>\n' % t(*ctx)) if ctx else '', cite(keys, how, why))


def chead(label, h2, p):
    return '<div class="chead"><div class="label">%s</div><h2>%s</h2><p>%s</p></div>\n' % (t(*label), t(*h2), t(*p))


def section(vid, title, body, hidden=True):
    return ('<!-- ═════════ СТРАНЫ: %s ═════════ -->\n<section class="view" id="%s" data-view="%s" data-section="countries" data-title="%s"%s>\n'
            '<div class="wrap">\n%s</div>\n</section>\n\n') % (vid, vid, vid, t(*title), ' hidden' if hidden else '', body)


# названия стран и групп
C = {
    'nor': ('Норвегия', 'Norway', 'ნორვეგია'), 'swe': ('Швеция', 'Sweden', 'შვედეთი'), 'cri': ('Коста-Рика', 'Costa Rica', 'კოსტა-რიკა'),
    'dnk': ('Дания', 'Denmark', 'დანია'), 'chn': ('Китай', 'China', 'ჩინეთი'), 'usa': ('США', 'USA', 'აშშ'), 'eu': ('Евросоюз', 'European Union', 'ევროკავშირი'),
    'ind': ('Индия', 'India', 'ინდოეთი'), 'cod': ('ДР Конго', 'DR Congo', 'კდრ'), 'chl': ('Чили', 'Chile', 'ჩილე'),
    'idn': ('Индонезия', 'Indonesia', 'ინდონეზია'), 'gha': ('Гана', 'Ghana', 'განა'), 'geo': ('Грузия', 'Georgia', 'საქართველო'),
    'arm': ('Армения', 'Armenia', 'სომხეთი'), 'aze': ('Азербайджан', 'Azerbaijan', 'აზერბაიჯანი'), 'tur': ('Турция', 'Türkiye', 'თურქეთი'), 'rus': ('Россия', 'Russia', 'რუსეთი'),
}
G = {'g1': ('«Отличники»', '“Top students”', '„ფრიადოსნები“'), 'g2': ('Крупные игроки', 'Big players', 'დიდი მოთამაშეები'),
     'g3': ('Страны сырья', 'Raw-material countries', 'ნედლეულის ქვეყნები'), 'g4': ('Грузия и соседи', 'Georgia and neighbours', 'საქართველო და მეზობლები')}
ORDER = [('nor', 'g1'), ('swe', 'g1'), ('cri', 'g1'), ('dnk', 'g1'), ('chn', 'g2'), ('usa', 'g2'), ('eu', 'g2'), ('ind', 'g2'),
         ('cod', 'g3'), ('chl', 'g3'), ('idn', 'g3'), ('gha', 'g3'), ('geo', 'g4'), ('arm', 'g4'), ('aze', 'g4'), ('tur', 'g4'), ('rus', 'g4')]

out = []

# ═════════ 1. ОБЗОР ═════════
W = DATA['WLD']
stats = [
    (n(W['terr'], 2), ('т CO₂ на человека в мире в 2025 году', 'tonnes of CO₂ per person worldwide in 2025', 'ტონა CO₂ ერთ ადამიანზე მსოფლიოში 2025 წელს'), 'gcb'),
    (n(DATA['DNK']['cons'], 1), ('т на датчанина с учётом импорта — на 77% больше, чем выбросы внутри Дании (2024)', 'tonnes per Dane counting imports — 77% more than the emissions inside Denmark (2024)', 'ტონა ერთ დანიელზე იმპორტის გათვალისწინებით — 77%-ით მეტი, ვიდრე დანიის შიგნით (2024)'), 'gcbc'),
    ('80%', ('жителей ДР Конго без электричества, хотя всё её электричество от ГЭС', 'of people in DR Congo lack electricity, though all of its power is hydro', 'კდრ-ის მცხოვრებთა ელექტროენერგიის გარეშეა, თუმცა მთელი მისი ელექტროენერგია ჰესებიდანაა'), 'cod_el'),
    (n(DATA['USA']['terr'], 1), ('т на жителя США — втрое больше среднего по миру', 'tonnes per US resident — three times the world average', 'ტონა აშშ-ის ერთ მცხოვრებზე — მსოფლიო საშუალოზე სამჯერ მეტი'), 'gcb'),
    ('22,3%', ('электроотходов мира собрано и переработано официально', 'of the world’s e-waste is formally collected and recycled', 'მსოფლიოს ელექტრონული ნარჩენებისა ოფიციალურად შეგროვებული და გადამუშავებული'), 'gem'),
]
NUMS_EN['22,3%'] = '22.3%'
st = ''.join('<div class="stat"><b class="odo">%s</b><span>%s</span><a href="%s" target="_blank" rel="noopener noreferrer">%s</a></div>\n'
             % (v, t(*lab), html.escape(S[k][0]), t(*S[k][1:])) for v, lab, k in stats)
legend = ''.join('<span class="lg %s"><i></i>%s</span>' % (g, t(*G[g])) for g in ('g1', 'g2', 'g3', 'g4'))
steps = [
    ('strany-klimat', ('Климат и энергия', 'Climate and energy', 'კლიმატი და ენერგია'), ('Чистое электричество, налоги на углерод, нефть на экспорт.', 'Clean power, carbon taxes, oil for export.', 'სუფთა ელექტროენერგია, ნახშირბადის გადასახადები, ნავთობი ექსპორტზე.')),
    ('strany-zakony', ('Законы о цепочках', 'Supply-chain laws', 'მიწოდების ჯაჭვის კანონები'), ('Кто обязал компании проверять поставщиков и кто это отложил.', 'Who made companies check suppliers, and who postponed it.', 'ვინ დაავალდებულა კომპანიები მომწოდებლების შემოწმება და ვინ გადადო ეს.')),
    ('strany-othody', ('Отходы', 'Waste', 'ნარჩენები'), ('Сколько электроники выбрасывают и сколько собирают на самом деле.', 'How much electronics is thrown away and how much is really collected.', 'რამდენ ელექტრონიკას ყრიან და რამდენს აგროვებენ სინამდვილეში.')),
    ('strany-perenos', ('Чистота за счёт других', 'Clean at others’ expense', 'სისუფთავე სხვების ხარჯზე'), ('Выбросы внутри страны и выбросы в купленных ею товарах.', 'Emissions inside a country and emissions in the goods it buys.', 'ემისიები ქვეყნის შიგნით და ემისიები მის მიერ ნაყიდ საქონელში.')),
    ('strany-karty', ('17 стран', '17 countries', '17 ქვეყანა'), ('Таблица сравнения и карточка каждой страны.', 'A comparison table and a card for every country.', 'შედარების ცხრილი და თითოეული ქვეყნის ბარათი.')),
]
stp = ''.join('<li><div><h3>%s</h3><p>%s</p></div><a href="#%s">%s</a></li>\n' % (t(*h), t(*p), vid, t('Глава →', 'Chapter →', 'თავი →')) for vid, h, p in steps)
mapsvg = open(os.path.join(ROOT, 'src', 'parts', 'map-strany.svg'), encoding='utf-8').read()
for code, ru in re.findall(r'data-c="(\w+)"><title>([^<]+)</title>', mapsvg):
    t(ru, C[code][1], C[code][2])
t('Карта: 17 стран раздела', 'Map: the 17 countries in this section', 'რუკა: განყოფილების 17 ქვეყანა')
body = ('<div class="manifest">\n<div class="label pr-sig"><svg class="pr-mark" role="img" aria-label="Pure Radical" focusable="false"><use href="#pr-mark"></use></svg><span>%s</span></div>\n'
        '<h1>%s<b>%s</b></h1>\n<p class="lead">%s</p>\n</div>\n<div class="stats">\n%s</div>\n'
        '<div class="block">\n<div class="bh"><h2>%s</h2><span class="muted small">%s</span></div>\n<div class="maplg">%s</div>\n'
        '<div class="mapbox">%s</div>\n<p class="note">%s</p>\n</div>\n'
        '<div class="block">\n<div class="bh"><h2>%s</h2><span class="muted small">%s</span></div>\n<ol class="steps">\n%s</ol>\n</div>\n') % (
    t('Раздел 2 · Страны · данные на 28.11.2026', 'Section 2 · Countries · data as of 28.11.2026', 'განყოფილება 2 · ქვეყნები · მონაცემები 28.11.2026-ის მდგომარეობით'),
    t('Что стоит за ', 'What lies behind ', 'რა დგას '), t('«чистой» страной', 'a “clean” country', '„სუფთა“ ქვეყნის მიღმა'),
    t('Одни страны чисты у себя дома, но покупают чужие выбросы вместе с товарами. Другие дают миру металлы для «зелёной» техники и остаются без света. Мы сравнили 17 стран по официальным данным, без рейтинга: выводы за вами.',
      'Some countries are clean at home but buy other people’s emissions along with their goods. Others supply the metals for “green” technology and are left in the dark. We compared 17 countries on official data, without a ranking: the conclusions are yours.',
      'ზოგი ქვეყანა სახლში სუფთაა, მაგრამ საქონელთან ერთად სხვის ემისიებს ყიდულობს. ზოგი კი მსოფლიოს „მწვანე“ ტექნიკისთვის ლითონებს აწვდის და თავად სინათლის გარეშე რჩება. ჩვენ 17 ქვეყანა ოფიციალური მონაცემებით შევადარეთ, რეიტინგის გარეშე: დასკვნები თქვენზეა.'),
    st,
    t('Карта', 'Map', 'რუკა'), t('Нажмите на страну, чтобы открыть её карточку', 'Tap a country to open its card', 'დააჭირეთ ქვეყანას, რომ მისი ბარათი გახსნათ'),
    legend, mapsvg.strip(),
    t('Евросоюз показан целиком; Швеция и Дания выделены отдельно. Границы — Natural Earth, упрощённые.', 'The EU is shown as a whole; Sweden and Denmark are highlighted separately. Borders: Natural Earth, simplified.', 'ევროკავშირი მთლიანად არის ნაჩვენები; შვედეთი და დანია ცალკეა გამოყოფილი. საზღვრები: Natural Earth, გამარტივებული.'),
    t('Путь раздела', 'How this section goes', 'განყოფილების გზა'), t('Главы по темам: в каждой все 17 стран', 'Chapters by theme, each covering all 17 countries', 'თავები თემების მიხედვით: თითოეულში 17-ვე ქვეყანა'), stp)
out.append(section('strany', ('Обзор', 'Overview', 'მიმოხილვა'), body, hidden=False))


# ═════════ полосы ═════════
def bars(items, unit, maxv, cls=''):
    rows = ''
    for code, v in items:
        if v is None:
            rows += '<div class="hb"><span class="hb-n">%s</span><span class="hb-t"></span><b class="hb-na">%s</b></div>\n' % (t(*C[code]), t('нет данных', 'no data', 'მონაცემები არ არის'))
        else:
            w = max(0.6, min(100, v / maxv * 100))
            rows += '<div class="hb"><span class="hb-n">%s</span><span class="hb-t"><i style="--w:%.1f%%"></i></span><b>%s</b></div>\n' % (t(*C[code]), w, pct(v) if unit == '%' else n(v, 1, unit))
    return '<div class="hbars %s">\n%s</div>\n' % (cls, rows)


def key(code):
    return 'EU' if code == 'eu' else code.upper()


# ═════════ 2. КЛИМАТ И ЭНЕРГИЯ ═════════
low = sorted(((c, DATA[key(c)].get('lowc')) for c, g in ORDER), key=lambda x: -(x[1] or 0))
body = chead(('Тема 1 · Климат и энергия', 'Theme 1 · Climate and energy', 'თემა 1 · კლიმატი და ენერგია'),
             ('Чистое электричество — ещё не чистая страна', 'Clean electricity is not yet a clean country', 'სუფთა ელექტროენერგია ჯერ კიდევ არ ნიშნავს სუფთა ქვეყანას'),
             ('Доля электричества без угля, нефти и газа (возобновляемые источники и атом) почти ничего не говорит о том, что страна добывает, вывозит и сжигает в остальной экономике.',
              'The share of electricity made without coal, oil and gas (renewables and nuclear) says almost nothing about what a country extracts, exports and burns in the rest of its economy.',
              'ნახშირის, ნავთობისა და გაზის გარეშე (განახლებადი წყაროები და ატომი) წარმოებული ელექტროენერგიის წილი თითქმის არაფერს ამბობს იმაზე, თუ რას მოიპოვებს, აექსპორტებს და წვავს ქვეყანა ეკონომიკის დანარჩენ ნაწილში.'))
body += ('<div class="block"><div class="bh"><span class="tag t-show">Наглядно</span><h3>%s</h3><span class="muted small">%s</span></div>\n%s<p class="note">%s %s</p></div>\n') % (
    t('Доля чистого электричества, %', 'Share of clean electricity, %', 'სუფთა ელექტროენერგიის წილი, %'),
    t('2025 год; для ДР Конго, Ганы и Индонезии — 2024', '2025; for DR Congo, Ghana and Indonesia, 2024', '2025 წელი; კდრ-ის, განისა და ინდონეზიისთვის — 2024'),
    bars(low, '%', 100), t('Источник:', 'Source:', 'წყარო:'), src('ember'))
body += '<div class="grid2">\n'
body += fact(('Норвегия: электромобили дома, нефть на экспорт', 'Norway: EVs at home, oil for export', 'ნორვეგია: ელექტრომობილები სახლში, ნავთობი ექსპორტზე'),
             [('Нефть и газ', 'Oil and gas', 'ნავთობი და გაზი'), ('Экспорт в Европу', 'Exports to Europe', 'ექსპორტი ევროპაში'), ('Выбросы не в счёт Норвегии', 'Emissions not counted for Norway', 'ემისიები ნორვეგიის ანგარიშზე არ იწერება')],
             ('В 2025 году 96% новых легковых машин в Норвегии были электрическими, 99% электричества — без ископаемого топлива. При этом нефть и газ дали около 57% стоимости всего экспорта товаров страны.',
              'In 2025, 96% of new passenger cars in Norway were electric, and 99% of its electricity came without fossil fuels. Yet oil and gas made up about 57% of the value of all the country’s goods exports.',
              '2025 წელს ნორვეგიაში ახალი მსუბუქი ავტომობილების 96% ელექტრული იყო, ელექტროენერგიის 99% კი — წიაღისეული საწვავის გარეშე. ამავდროულად, ნავთობმა და გაზმა ქვეყნის მთელი სასაქონლო ექსპორტის ღირებულების დაახლოებით 57% შეადგინა.'),
             ['nor_ev', 'nor_oil', 'ember'],
             ('Регистрации новых машин, официальная статистика экспорта, данные энергосистемы.', 'New car registrations, official export statistics, grid data.', 'ახალი ავტომობილების რეგისტრაცია, ექსპორტის ოფიციალური სტატისტიკა, ენერგოსისტემის მონაცემები.'),
             ('Цифры экспорта публикует государственный директорат; по правилам ООН выбросы от сожжённого топлива считаются там, где его сожгли.', 'Export figures come from the state directorate; under UN rules, emissions from burnt fuel count where it is burnt.', 'ექსპორტის ციფრებს სახელმწიფო დირექტორატი აქვეყნებს; გაეროს წესებით, დამწვარი საწვავის ემისიები იქ ითვლება, სადაც ის დაწვეს.'))
body += fact(('Китай: рекорд по солнцу и 8,8 т на человека', 'China: a solar record and 8.8 t per person', 'ჩინეთი: მზის რეკორდი და 8,8 ტ ერთ ადამიანზე'),
             [('315 ГВт солнца', '315 GW of solar', '315 გვტ მზის ენერგია'), ('Уголь остаётся', 'Coal stays', 'ნახშირი რჩება'), ('Выбросы выше среднего', 'Emissions above average', 'ემისიები საშუალოზე მაღალია')],
             ('За 2025 год Китай построил 315 ГВт солнечных станций. Но без ископаемого топлива пока делается лишь 42% его электричества, а выбросы на человека — 8,8 т, почти вдвое больше среднего по миру.',
              'In 2025 China built 315 GW of solar power. But only 42% of its electricity is made without fossil fuels so far, and emissions per person are 8.8 t, almost twice the world average.',
              '2025 წელს ჩინეთმა 315 გვტ მზის სადგურები ააშენა. მაგრამ მისი ელექტროენერგიის მხოლოდ 42% იწარმოება წიაღისეული საწვავის გარეშე, ხოლო ემისიები ერთ ადამიანზე 8,8 ტ-ია, მსოფლიო საშუალოზე თითქმის ორჯერ მეტი.'),
             ['chn', 'ember', 'gcb'],
             ('Годовая статистика Национального управления энергетики, данные энергосистемы и бюджета углерода.', 'Annual statistics of the National Energy Administration, grid data and the carbon budget.', 'ენერგეტიკის ეროვნული ადმინისტრაციის წლიური სტატისტიკა, ენერგოსისტემისა და ნახშირბადის ბიუჯეტის მონაცემები.'),
             ('Официальная статистика КНР совпадает с отраслевыми подсчётами; поздние уточнения дают 315–317 ГВт.', 'Official PRC statistics match industry counts; later revisions give 315–317 GW.', 'ჩინეთის ოფიციალური სტატისტიკა დარგობრივ დათვლებს ემთხვევა; გვიანდელი დაზუსტებები 315–317 გვტ-ს იძლევა.'))
body += fact(('ДР Конго: всё электричество чистое, но его нет', 'DR Congo: all its power is clean, but there is none', 'კდრ: მთელი ელექტროენერგია სუფთაა, მაგრამ ის არ არის'),
             [('ГЭС', 'Hydro', 'ჰესი'), ('Сети нет', 'No grid', 'ქსელი არ არის'), ('80% без света', '80% without power', '80% სინათლის გარეშე')],
             ('Почти всё электричество ДР Конго дают гидростанции, а выбросы — 0,04 т на человека. При этом около 80% жителей не подключены к электричеству, в сёлах — почти никто.',
              'Almost all of DR Congo’s electricity comes from hydropower, and emissions are 0.04 t per person. Yet about 80% of people are not connected to electricity, and in rural areas almost nobody is.',
              'კდრ-ის თითქმის მთელ ელექტროენერგიას ჰიდროსადგურები იძლევა, ემისიები კი 0,04 ტ-ია ერთ ადამიანზე. ამავდროულად, მცხოვრებთა დაახლოებით 80% ელექტროენერგიაზე მიერთებული არ არის, სოფლებში კი — თითქმის არავინ.'),
             ['cod_el', 'ember', 'gcb'],
             ('Обследования домохозяйств и данные энергосистемы.', 'Household surveys and grid data.', 'შინამეურნეობების გამოკითხვები და ენერგოსისტემის მონაცემები.'),
             ('Оценку доступа к электричеству ведёт Всемирный банк по единой для всех стран методике.', 'The World Bank estimates electricity access with one method for all countries.', 'ელექტროენერგიაზე წვდომას მსოფლიო ბანკი ყველა ქვეყნისთვის ერთიანი მეთოდით აფასებს.'),
             ctx=('«Чистая» строчка в таблице может означать бедность, а не заботу о природе.', 'A “clean” line in a table can mean poverty rather than care for nature.', '„სუფთა“ სტრიქონი ცხრილში შეიძლება სიღარიბეს ნიშნავდეს და არა ბუნებაზე ზრუნვას.'))
body += fact(('Швеция: налог на углерод с 1991 года', 'Sweden: a carbon tax since 1991', 'შვედეთი: ნახშირბადის გადასახადი 1991 წლიდან'),
             [('Налог на CO₂', 'CO₂ tax', 'CO₂-ის გადასახადი'), ('Дорогое топливо', 'Costly fuel', 'ძვირი საწვავი'), ('Выбросы ниже', 'Lower emissions', 'ნაკლები ემისიები')],
             ('Налог ввели в 1991 году на уровне 250 крон за тонну CO₂. В 2026 году он 1 520 крон (около 138 евро) — один из самых высоких в мире. Выбросы внутри страны — 3,7 т на человека.',
              'The tax was introduced in 1991 at 250 kronor per tonne of CO₂. In 2026 it is 1,520 kronor (about €138), one of the highest in the world. Emissions inside the country are 3.7 t per person.',
              'გადასახადი 1991 წელს შემოიღეს, CO₂-ის ტონაზე 250 კრონის ოდენობით. 2026 წელს ის 1 520 კრონია (დაახლოებით 138 ევრო) — ერთ-ერთი ყველაზე მაღალი მსოფლიოში. ქვეყნის შიგნით ემისიები 3,7 ტ-ია ერთ ადამიანზე.'),
             ['swe_tax', 'gcb'],
             ('Ставки из официальных материалов правительства Швеции.', 'Rates from official Swedish government material.', 'განაკვეთები შვედეთის მთავრობის ოფიციალური მასალებიდან.'),
             ('Ставку устанавливает закон; данные о выбросах — из независимого бюджета углерода.', 'The rate is set by law; emission data come from the independent carbon budget.', 'განაკვეთს კანონი ადგენს; ემისიების მონაცემები დამოუკიდებელი ნახშირბადის ბიუჯეტიდანაა.'))
body += fact(('Коста-Рика: леса вернулись с 21% до 59%', 'Costa Rica: forests back from 21% to 59%', 'კოსტა-რიკა: ტყეები 21%-დან 59%-მდე დაბრუნდა'),
             [('Налог на топливо', 'Fuel tax', 'საწვავის გადასახადი'), ('Плата за лес', 'Paying for forest', 'ტყისთვის გადახდა'), ('Леса растут', 'Forests grow', 'ტყეები იზრდება')],
             ('В 1987 году леса покрывали 21% страны, сейчас — 59%. Владельцам земли платят за сохранение леса из сбора с топлива. Почти всё электричество — из воды, ветра и вулканического тепла.',
              'In 1987 forests covered 21% of the country; now they cover 59%. Landowners are paid to keep forest, funded by a fuel levy. Almost all electricity comes from water, wind and volcanic heat.',
              '1987 წელს ტყეები ქვეყნის 21%-ს ფარავდა, ახლა — 59%-ს. მიწის მესაკუთრეებს ტყის შენარჩუნებისთვის საწვავის მოსაკრებლიდან უხდიან. თითქმის მთელი ელექტროენერგია წყლიდან, ქარიდან და ვულკანური სითბოდან მოდის.'),
             ['cri', 'ember'],
             ('Национальная лесная инвентаризация, обобщённая в обзоре ОЭСР.', 'The national forest inventory, summarised in an OECD review.', 'ტყის ეროვნული ინვენტარიზაცია, შეჯამებული ეკონომიკური თანამშრომლობის ორგანიზაციის მიმოხილვაში.'),
             ('Обзор ОЭСР проверяет данные страны по единой методике для всех членов.', 'The OECD review checks national data with one method for all members.', 'ეკონომიკური თანამშრომლობის ორგანიზაციის მიმოხილვა ქვეყნის მონაცემებს ყველა წევრისთვის ერთიანი მეთოდით ამოწმებს.'))
body += '</div>\n'
out.append(section('strany-klimat', ('Климат', 'Climate', 'კლიმატი'), body))

# ═════════ 3. ЗАКОНЫ ═════════
tl = [
    ('2021', ('ЕС: проверка «конфликтных минералов» — олова, тантала, вольфрама и золота — для импортёров.', 'EU: “conflict minerals” checks for importers of tin, tantalum, tungsten and gold.', 'ევროკავშირი: „კონფლიქტური მინერალების“ — კალის, ტანტალის, ვოლფრამისა და ოქროს — შემოწმება იმპორტიორებისთვის.')),
    ('2021', ('США: ввоз товаров из Синьцзяна запрещён, пока компания не докажет, что их сделали без принудительного труда.', 'USA: goods from Xinjiang are banned unless the company proves they were made without forced labour.', 'აშშ: სინძიანიდან საქონლის შემოტანა აკრძალულია, სანამ კომპანია არ დაამტკიცებს, რომ ისინი იძულებითი შრომის გარეშეა დამზადებული.')),
    ('2022', ('Норвегия: закон о прозрачности обязал крупные компании проверять поставщиков и отвечать на вопросы граждан.', 'Norway: the Transparency Act made large companies check suppliers and answer citizens’ questions.', 'ნორვეგია: გამჭვირვალობის კანონმა მსხვილ კომპანიებს მომწოდებლების შემოწმება და მოქალაქეების კითხვებზე პასუხი დაავალა.')),
    ('2024', ('ЕС: директива о проверке цепочек поставок и регламент против принудительного труда (вступит в силу в декабре 2027 года).', 'EU: the supply-chain due diligence directive and the forced labour regulation (applies from December 2027).', 'ევროკავშირი: მიწოდების ჯაჭვის შემოწმების დირექტივა და რეგულაცია იძულებითი შრომის წინააღმდეგ (ძალაში შევა 2027 წლის დეკემბერში).')),
    ('2025', ('ЕС: проверку цепочек для батарей перенесли с 2025 на август 2027 года.', 'EU: supply-chain checks for batteries moved from 2025 to August 2027.', 'ევროკავშირი: ბატარეების ჯაჭვის შემოწმება 2025-დან 2027 წლის აგვისტოში გადაიტანეს.')),
    ('2026', ('ЕС: «Омнибус I» сузил директиву о цепочках и отложил её до июля 2029 года.', 'EU: “Omnibus I” narrowed the supply-chain directive and delayed it to July 2029.', 'ევროკავშირი: „ომნიბუს I“-მა ჯაჭვების დირექტივა შეავიწროვა და 2029 წლის ივლისამდე გადადო.')),
]
body = chead(('Тема 2 · Законы', 'Theme 2 · Laws', 'თემა 2 · კანონები'),
             ('Законы о цепочках: приняли, потом отложили', 'Supply-chain laws: passed, then postponed', 'ჯაჭვების კანონები: მიიღეს, შემდეგ გადადეს'),
             ('Из 17 стран законы, которые обязывают компании проверять поставщиков, есть только у Норвегии, США и Евросоюза. Остальные страны раздела действуют иначе: квотами, запретами на вывоз руды или климатическими законами.',
              'Of the 17 countries, only Norway, the USA and the EU have laws that make companies check their suppliers. The others act differently: with quotas, bans on exporting ore, or climate laws.',
              '17 ქვეყნიდან კანონები, რომლებიც კომპანიებს მომწოდებლების შემოწმებას ავალდებულებს, მხოლოდ ნორვეგიას, აშშ-სა და ევროკავშირს აქვს. დანარჩენები სხვაგვარად მოქმედებენ: კვოტებით, მადნის გატანის აკრძალვით ან კლიმატის კანონებით.'))
body += '<ol class="tl">\n' + ''.join('<li><span class="k">%s</span><p>%s</p></li>\n' % (y, t(*p)) for y, p in tl) + '</ol>\n'
body += '<p class="note">%s %s</p>\n' % (t('Тексты законов:', 'Legal texts:', 'კანონების ტექსტები:'), src('cmr', 'uflpa', 'nor_tr', 'csddd', 'flr', 'batt', 'omni'))
body += '<div class="grid2">\n'
body += fact(('ЕС смягчил свой главный закон о цепочках', 'The EU softened its main supply-chain law', 'ევროკავშირმა ჯაჭვების მთავარი კანონი შეარბილა'),
             [('Директива 2024', '2024 directive', '2024 წლის დირექტივა'), ('«Омнибус I»', '“Omnibus I”', '„ომნიბუს I“'), ('Меньше компаний, позже', 'Fewer companies, later', 'ნაკლები კომპანია, უფრო გვიან')],
             ('Директиву 2024 года, которая обязывала крупные компании искать нарушения прав людей и вред природе у поставщиков, в феврале 2026 года переписали: круг компаний сузили, ответственность и штрафы ослабили, а применять её начнут только с июля 2029 года.',
              'The 2024 directive, which made large companies look for human-rights abuses and environmental harm among their suppliers, was rewritten in February 2026: fewer companies are covered, liability and fines were weakened, and it will only apply from July 2029.',
              '2024 წლის დირექტივა, რომელიც მსხვილ კომპანიებს მომწოდებლებთან ადამიანის უფლებების დარღვევებისა და ბუნებისთვის ზიანის ძებნას ავალდებულებდა, 2026 წლის თებერვალში გადაწერეს: კომპანიების წრე შეავიწროვეს, პასუხისმგებლობა და ჯარიმები შეასუსტეს, ხოლო გამოყენებას მხოლოდ 2029 წლის ივლისიდან დაიწყებენ.'),
             ['csddd', 'omni'],
             ('Сравнение текстов директивы 2024/1760 и поправки 2026/470 в официальном журнале ЕС.', 'Comparing the texts of Directive 2024/1760 and amendment 2026/470 in the EU Official Journal.', 'დირექტივა 2024/1760-ისა და ცვლილება 2026/470-ის ტექსტების შედარება ევროკავშირის ოფიციალურ ჟურნალში.'),
             ('Это сами законы, а не пересказ.', 'These are the laws themselves, not a summary.', 'ეს თავად კანონებია და არა მათი გადმოცემა.'))
body += fact(('ДР Конго: сначала запрет, потом квоты на кобальт', 'DR Congo: first a ban, then cobalt quotas', 'კდრ: ჯერ აკრძალვა, შემდეგ კობალტის კვოტები'),
             [('Избыток кобальта', 'Cobalt glut', 'კობალტის სიჭარბე'), ('Запрет вывоза', 'Export ban', 'გატანის აკრძალვა'), ('Квоты до 2027', 'Quotas to 2027', 'კვოტები 2027-მდე')],
             ('В феврале 2025 года регулятор ДР Конго остановил вывоз кобальта, а с 16 октября 2025 года ввёл квоты: на 2026 год — 87 000 т. Это попытка удержать цену и заработать на сырье больше, а не проверка условий труда.',
              'In February 2025, DR Congo’s regulator halted cobalt exports, and from 16 October 2025 it introduced quotas: 87,000 t for 2026. It is an attempt to hold up the price and earn more from the raw material, not a check on working conditions.',
              '2025 წლის თებერვალში კდრ-ის მარეგულირებელმა კობალტის გატანა შეაჩერა, 2025 წლის 16 ოქტომბრიდან კი კვოტები შემოიღო: 2026 წლისთვის — 87 000 ტ. ეს ფასის შენარჩუნებისა და ნედლეულზე მეტი შემოსავლის მცდელობაა და არა შრომის პირობების შემოწმება.'),
             ['cod_q'],
             ('Решения регулятора ARECOMS, собранные в базе политик МЭА.', 'Decisions of the regulator ARECOMS, collected in the IEA policy database.', 'მარეგულირებელ ARECOMS-ის გადაწყვეტილებები, თავმოყრილი ენერგეტიკის საერთაშორისო სააგენტოს პოლიტიკის ბაზაში.'),
             ('МЭА приводит номера и даты решений; сами решения публикует правительство ДРК.', 'The IEA lists decision numbers and dates; the DRC government publishes the decisions.', 'სააგენტო გადაწყვეტილებების ნომრებსა და თარიღებს მიუთითებს; თავად გადაწყვეტილებებს კდრ-ის მთავრობა აქვეყნებს.'))
body += fact(('Индонезия запретила вывоз никелевой руды', 'Indonesia banned nickel ore exports', 'ინდონეზიამ ნიკელის მადნის გატანა აკრძალა'),
             [('Руда', 'Ore', 'მადანი'), ('Свои заводы', 'Domestic smelters', 'საკუთარი ქარხნები'), ('Никель для батарей', 'Nickel for batteries', 'ნიკელი ბატარეებისთვის')],
             ('С января 2020 года никелевую руду нельзя вывозить: её обязаны перерабатывать в стране. Индонезия добывает больше половины мирового никеля, который идёт в том числе в батареи электромобилей.',
              'Since January 2020, nickel ore may not be exported: it has to be processed in the country. Indonesia mines more than half of the world’s nickel, part of which goes into electric-car batteries.',
              '2020 წლის იანვრიდან ნიკელის მადნის გატანა აკრძალულია: ის ქვეყანაში უნდა გადამუშავდეს. ინდონეზია მსოფლიო ნიკელის ნახევარზე მეტს მოიპოვებს, რომლის ნაწილი ელექტრომობილების ბატარეებში მიდის.'),
             ['idn_ban', 'usgs_ni'],
             ('Закон о горной добыче и данные Геологической службы США о добыче по странам.', 'The mining law and US Geological Survey production data by country.', 'სამთო მოპოვების კანონი და აშშ-ის გეოლოგიური სამსახურის მონაცემები მოპოვებაზე ქვეყნების მიხედვით.'),
             ('Геологическая служба США — главный открытый справочник по добыче металлов.', 'The US Geological Survey is the main open reference on metal production.', 'აშშ-ის გეოლოგიური სამსახური ლითონების მოპოვების მთავარი ღია ცნობარია.'))
body += fact(('Климат в законе: Чили, Дания, Турция', 'Climate in law: Chile, Denmark, Türkiye', 'კლიმატი კანონში: ჩილე, დანია, თურქეთი'),
             [('Обещание', 'Pledge', 'დაპირება'), ('Закон', 'Law', 'კანონი'), ('Обязанность', 'Obligation', 'ვალდებულება')],
             ('Нулевые выбросы записаны в законе в Дании (к 2050 году, −70% к 2030-му), Чили (к 2050 году, закон 2022 года) и Турции (к 2053 году, закон 2025 года). У Китая, Индии, России, Индонезии и Ганы это пока обещания в стратегиях.',
              'Net zero is written into law in Denmark (by 2050, −70% by 2030), Chile (by 2050, 2022 law) and Türkiye (by 2053, 2025 law). For China, India, Russia, Indonesia and Ghana these are still pledges in strategies.',
              'ნულოვანი ემისიები კანონშია ჩაწერილი დანიაში (2050 წლისთვის, −70% 2030-ისთვის), ჩილეში (2050 წლისთვის, 2022 წლის კანონი) და თურქეთში (2053 წლისთვის, 2025 წლის კანონი). ჩინეთის, ინდოეთის, რუსეთის, ინდონეზიისა და განისთვის ეს ჯერ სტრატეგიებში ჩაწერილი დაპირებებია.'),
             ['dnk', 'chl', 'tur', 'ind', 'rus'],
             ('Тексты законов и стратегий, поданных в ООН.', 'The texts of laws and of strategies filed with the UN.', 'კანონებისა და გაეროში წარდგენილი სტრატეგიების ტექსტები.'),
             ('Закон можно оспорить в суде, обещание — нет. Поэтому мы их разделяем.', 'A law can be enforced in court; a pledge cannot. That is why we keep them apart.', 'კანონის სასამართლოში დაცვა შეიძლება, დაპირებისა — არა. ამიტომ მათ ვმიჯნავთ.'))
body += '</div>\n'
out.append(section('strany-zakony', ('Законы', 'Laws', 'კანონები'), body))

# ═════════ 4. ОТХОДЫ ═════════
ew = sorted(((c, DATA[key(c)].get('ew')) for c, g in ORDER), key=lambda x: -(x[1] or 0))
co = sorted(((c, DATA[key(c)].get('coll')) for c, g in ORDER), key=lambda x: -(x[1] if x[1] is not None else -1))
body = chead(('Тема 3 · Отходы', 'Theme 3 · Waste', 'თემა 3 · ნარჩენები'),
             ('Больше всего выбрасывают те, кто лучше всех собирает', 'Those who throw away most also collect best', 'ყველაზე მეტს ისინი ყრიან, ვინც ყველაზე კარგად აგროვებს'),
             ('Электроотходы — старые телефоны, техника, кабели. Данные ООН за 2022 год: сколько килограммов приходится на человека и какую долю официально собрали и переработали.',
              'E-waste means old phones, appliances and cables. UN data for 2022: how many kilograms per person, and what share was formally collected and recycled.',
              'ელექტრონული ნარჩენები — ძველი ტელეფონები, ტექნიკა, კაბელები. გაეროს მონაცემები 2022 წლისთვის: რამდენი კილოგრამი მოდის ერთ ადამიანზე და რა წილი შეაგროვეს და გადაამუშავეს ოფიციალურად.'))
body += '<div class="grid2 hb2">\n'
body += '<div class="block"><div class="bh"><span class="tag t-show">Наглядно</span><h3>%s</h3></div>\n%s</div>\n' % (t('Электроотходы, кг на человека', 'E-waste, kg per person', 'ელექტრონული ნარჩენები, კგ ერთ ადამიანზე'), bars(ew, '', 30))
body += '<div class="block"><div class="bh"><span class="tag t-show">Наглядно</span><h3>%s</h3></div>\n%s</div>\n' % (t('Собрано официально, %', 'Formally collected, %', 'ოფიციალურად შეგროვებული, %'), bars(co, '%', 100, 'hb-green'))
body += '</div>\n<p class="note"><span>%s</span> %s %s</p>\n' % (
    t('Для Евросоюза — данные по Европе в целом. «Нет данных» значит, что страна не ведёт официального учёта сбора.', 'For the EU, figures are for Europe as a whole. “No data” means the country keeps no official record of collection.', 'ევროკავშირისთვის — მონაცემები მთლიანად ევროპისთვის. „მონაცემები არ არის“ ნიშნავს, რომ ქვეყანა შეგროვების ოფიციალურ აღრიცხვას არ აწარმოებს.'),
    t('Источник:', 'Source:', 'წყარო:'), src('gem'))
body += '<div class="grid2">\n'
body += fact(('Пять стран не знают, куда девается их электроника', 'Five countries do not know where their electronics go', 'ხუთმა ქვეყანამ არ იცის, სად მიდის მათი ელექტრონიკა'),
             [('Старая техника', 'Old devices', 'ძველი ტექნიკა'), ('Учёта нет', 'No records', 'აღრიცხვა არ არის'), ('Сжигание и свалки', 'Burning and dumps', 'წვა და ნაგავსაყრელები')],
             ('ДР Конго, Гана, Индонезия, Грузия и Армения не публикуют данных о собранных электроотходах. Индия официально собирает 1,4%, Чили — 3%, Россия — 6%. Остальное, по оценке ООН, разбирают вручную, сжигают или выбрасывают.',
              'DR Congo, Ghana, Indonesia, Georgia and Armenia publish no data on collected e-waste. India formally collects 1.4%, Chile 3%, Russia 6%. The rest, the UN estimates, is dismantled by hand, burnt or dumped.',
              'კდრ, განა, ინდონეზია, საქართველო და სომხეთი შეგროვებულ ელექტრონულ ნარჩენებზე მონაცემებს არ აქვეყნებს. ინდოეთი ოფიციალურად 1,4%-ს აგროვებს, ჩილე — 3%-ს, რუსეთი — 6%-ს. დანარჩენს, გაეროს შეფასებით, ხელით შლიან, წვავენ ან ყრიან.'),
             ['gem'],
             ('Национальная статистика, анкеты ООН и ОЭСР, сведённые в таблицу стран.', 'National statistics and UN and OECD questionnaires, compiled into a country table.', 'ეროვნული სტატისტიკა, გაეროსა და ეკონომიკური თანამშრომლობის ორგანიზაციის კითხვარები, შეჯამებული ქვეყნების ცხრილში.'),
             ('Это главный мировой отчёт по электроотходам; где данных нет, он прямо это пишет.', 'This is the main global e-waste report; where there is no data, it says so plainly.', 'ეს ელექტრონულ ნარჩენებზე მთავარი მსოფლიო ანგარიშია; სადაც მონაცემები არ არის, ის ამას პირდაპირ წერს.'))
body += fact(('Пластик ЕС едет в Турцию', 'EU plastic goes to Türkiye', 'ევროკავშირის პლასტმასა თურქეთში მიდის'),
             [('Пластиковые отходы ЕС', 'EU plastic waste', 'ევროკავშირის პლასტმასის ნარჩენები'), ('Вывоз', 'Export', 'გატანა'), ('36% — в Турцию', '36% to Türkiye', '36% — თურქეთში')],
             ('В 2025 году Турция приняла 510 000 т пластиковых отходов из ЕС — 36% всего вывоза. С 21 ноября 2026 года ЕС запретил вывоз пластиковых отходов в страны вне ОЭСР; Турция входит в ОЭСР, поэтому запрет её не касается.',
              'In 2025 Türkiye took 510,000 t of plastic waste from the EU, 36% of all exports. From 21 November 2026 the EU banned plastic waste exports to non-OECD countries; Türkiye is in the OECD, so the ban does not apply to it.',
              '2025 წელს თურქეთმა ევროკავშირიდან 510 000 ტ პლასტმასის ნარჩენი მიიღო — მთელი გატანის 36%. 2026 წლის 21 ნოემბრიდან ევროკავშირმა პლასტმასის ნარჩენების გატანა ეკონომიკური თანამშრომლობის ორგანიზაციის არაწევრ ქვეყნებში აკრძალა; თურქეთი ამ ორგანიზაციის წევრია, ამიტომ აკრძალვა მას არ ეხება.'),
             ['tur_pl', 'ship'],
             ('Документ Совета ЕС и страница Еврокомиссии о регламенте 2024/1157.', 'A Council of the EU document and the European Commission page on Regulation 2024/1157.', 'ევროკავშირის საბჭოს დოკუმენტი და ევროკომისიის გვერდი რეგულაცია 2024/1157-ზე.'),
             ('Оба источника — официальные документы ЕС.', 'Both are official EU documents.', 'ორივე ევროკავშირის ოფიციალური დოკუმენტია.'))
body += fact(('Швеция ввозит мусор', 'Sweden imports rubbish', 'შვედეთი ნაგავს შემოაქვს'),
             [('Чужой мусор', 'Others’ waste', 'სხვისი ნაგავი'), ('Сжигание', 'Incineration', 'წვა'), ('Тепло для городов', 'Heat for cities', 'სითბო ქალაქებისთვის')],
             ('В 2024 году Швеция ввезла более 3,7 млн т отходов, о которых нужно уведомлять власти. Часть их сжигают на теплоэлектростанциях, отапливая города.',
              'In 2024 Sweden imported over 3.7 million t of waste that must be notified to the authorities. Part of it is burnt in combined heat and power plants to heat cities.',
              '2024 წელს შვედეთმა 3,7 მლნ ტ-ზე მეტი ნარჩენი შემოიტანა, რომელზეც ხელისუფლებას უნდა ეცნობოს. მის ნაწილს თბოელექტროსადგურებში წვავენ და ქალაქებს ათბობენ.'),
             ['swe_waste'],
             ('Учёт трансграничных перевозок отходов Агентства охраны среды Швеции.', 'The Swedish Environmental Protection Agency’s record of cross-border waste shipments.', 'შვედეთის გარემოს დაცვის სააგენტოს მიერ ნარჩენების ტრანსსასაზღვრო გადაზიდვების აღრიცხვა.'),
             ('Это государственная статистика; разбивку по видам обработки агентство публикует отдельно.', 'This is state statistics; the agency publishes the breakdown by treatment separately.', 'ეს სახელმწიფო სტატისტიკაა; დამუშავების სახეების მიხედვით დაყოფას სააგენტო ცალკე აქვეყნებს.'))
body += fact(('Гана ввела сбор с ввозимой электроники', 'Ghana put a levy on imported electronics', 'განამ შემოტანილ ელექტრონიკაზე მოსაკრებელი შემოიღო'),
             [('Ввоз техники', 'Imported devices', 'შემოტანილი ტექნიკა'), ('Сбор', 'Levy', 'მოსაკრებელი'), ('Фонд переработки', 'Recycling fund', 'გადამუშავების ფონდი')],
             ('Закон 2016 года ввёл сбор с импортёров электроники и фонд для переработки электроотходов. Но официального учёта собранных отходов у Ганы, по данным ООН, по-прежнему нет: 2,2 кг на человека уходят неизвестно куда.',
              'A 2016 law introduced a levy on electronics importers and a fund for e-waste recycling. But according to the UN, Ghana still has no official record of collected waste: 2.2 kg per person go nobody knows where.',
              '2016 წლის კანონმა ელექტრონიკის იმპორტიორებზე მოსაკრებელი და ელექტრონული ნარჩენების გადამუშავების ფონდი შემოიღო. მაგრამ გაეროს მონაცემებით, განას შეგროვებული ნარჩენების ოფიციალური აღრიცხვა ისევ არ აქვს: ერთ ადამიანზე 2,2 კგ უცნობ მიმართულებით მიდის.'),
             ['gha', 'gem'],
             ('Текст закона в базе политик МЭА и таблица стран ООН.', 'The law’s text in the IEA policy database and the UN country table.', 'კანონის ტექსტი სააგენტოს პოლიტიკის ბაზაში და გაეროს ქვეყნების ცხრილი.'),
             ('Закон и данные — из официальных источников; как сбор работает на практике, они не показывают.', 'The law and data are official; they do not show how the levy works in practice.', 'კანონი და მონაცემები ოფიციალურია; ისინი არ აჩვენებს, როგორ მუშაობს მოსაკრებელი პრაქტიკაში.'))
body += '</div>\n'
out.append(section('strany-othody', ('Отходы', 'Waste', 'ნარჩენები'), body))

# ═════════ 5. ЧИСТОТА ЗА СЧЁТ ДРУГИХ ═════════
pairs = [(c, DATA[key(c)]['terr24'], DATA[key(c)].get('cons')) for c, g in ORDER]
pairs = [p for p in pairs if p[2] is not None]
pairs.sort(key=lambda p: -((p[2] - p[1]) / p[1]))
mx = max(max(p[1], p[2]) for p in pairs)
rows = ''
for c, tv, cv in pairs:
    d = round((cv - tv) / tv * 100)
    rows += ('<div class="db"><span class="db-n">%s</span><span class="db-t"><i class="db-a" style="--w:%.1f%%"></i><i class="db-b" style="--w:%.1f%%"></i></span>'
             '<b class="%s">%s%d%%</b></div>\n') % (t(*C[c]), tv / mx * 100, cv / mx * 100, 'up' if d > 0 else 'down', '+' if d > 0 else '−', abs(d))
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
out.append(section('strany-perenos', ('За счёт других', 'At others’ expense', 'სხვების ხარჯზე'), body))

# ═════════ 6. СТРАНЫ: ТАБЛИЦА И КАРТОЧКИ ═════════
LAW = {  # нулевые выбросы: (ru, en, ka, сортировочный ключ)
    'nor': ('Да, 2050', 'Yes, 2050', 'დიახ, 2050', 1), 'swe': ('Да, 2045', 'Yes, 2045', 'დიახ, 2045', 1), 'dnk': ('Да, 2050', 'Yes, 2050', 'დიახ, 2050', 1),
    'eu': ('Да, 2050', 'Yes, 2050', 'დიახ, 2050', 1), 'chl': ('Да, 2050', 'Yes, 2050', 'დიახ, 2050', 1), 'tur': ('Да, 2053', 'Yes, 2053', 'დიახ, 2053', 1),
    'cri': ('Обещание, 2050', 'Pledge, 2050', 'დაპირება, 2050', 2), 'chn': ('Обещание, 2060', 'Pledge, 2060', 'დაპირება, 2060', 2),
    'ind': ('Обещание, 2070', 'Pledge, 2070', 'დაპირება, 2070', 2), 'idn': ('Обещание, 2060', 'Pledge, 2060', 'დაპირება, 2060', 2),
    'gha': ('Обещание, 2060', 'Pledge, 2060', 'დაპირება, 2060', 2), 'rus': ('Обещание, 2060', 'Pledge, 2060', 'დაპირება, 2060', 2),
    'usa': ('Нет', 'No', 'არა', 3), 'cod': ('Нет', 'No', 'არა', 3), 'geo': ('Нет', 'No', 'არა', 3), 'arm': ('Нет', 'No', 'არა', 3), 'aze': ('Нет', 'No', 'არა', 3),
}
CHAIN = {
    'nor': ('Да, 2022', 'Yes, 2022', 'დიახ, 2022', 1), 'usa': ('Да, 2021', 'Yes, 2021', 'დიახ, 2021', 1),
    'eu': ('С 2029 года', 'From 2029', '2029 წლიდან', 2), 'swe': ('Через ЕС, с 2029', 'Via the EU, from 2029', 'ევროკავშირის გზით, 2029-დან', 2), 'dnk': ('Через ЕС, с 2029', 'Via the EU, from 2029', 'ევროკავშირის გზით, 2029-დან', 2),
}
hdr = [('Страна', 'Country', 'ქვეყანა', 's'), ('Выбросы, т/чел.', 'Emissions, t/person', 'ემისიები, ტ/ად.', 'n'), ('С импортом, т/чел.', 'With imports, t/person', 'იმპორტით, ტ/ად.', 'n'),
       ('Чистое электричество', 'Clean electricity', 'სუფთა ელექტროენერგია', 'n'), ('Электроотходы, кг/чел.', 'E-waste, kg/person', 'ელ. ნარჩენები, კგ/ად.', 'n'),
       ('Собрано', 'Collected', 'შეგროვებული', 'n'), ('Нулевые выбросы в законе', 'Net zero in law', 'ნულოვანი ემისიები კანონში', 'n'), ('Закон о цепочках', 'Supply-chain law', 'ჯაჭვების კანონი', 'n')]
th = ''.join('<th scope="col" aria-sort="none"><button type="button" data-k="%d" data-t="%s">%s</button></th>' % (i, h[3], t(*h[:3])) for i, h in enumerate(hdr))
trs = ''
for code, g in ORDER:
    d = DATA[key(code)]
    lw = LAW[code]
    chn = CHAIN.get(code, ('Нет', 'No', 'არა', 3))

    def cell(v, dd=1, suf=''):
        if v is None:
            return '<td data-v="-1">%s</td>' % t('нет данных', 'no data', 'მონაცემები არ არის')
        return '<td data-v="%s">%s</td>' % (v, n(v, 2 if 0 < v < 0.1 else dd, suf))

    def pcell(v):
        if v is None:
            return cell(None)
        return '<td data-v="%s">%s</td>' % (v, pct(v))
    trs += ('<tr data-g="%s"><th scope="row" data-v="%s"><a href="#c-%s">%s</a><span class="gtag %s">%s</span></th>%s%s%s%s%s<td data-v="%d">%s</td><td data-v="%d">%s</td></tr>\n') % (
        g, html.escape(C[code][0]), code, t(*C[code]), g, t(*G[g]), cell(d['terr']), cell(d.get('cons')), pcell(d.get('lowc')),
        cell(d.get('ew')), pcell(d.get('coll')),
        lw[3], t(*lw[:3]), chn[3], t(*chn[:3]))
filt = ''.join('<button type="button" data-g="%s" aria-pressed="%s">%s</button>' % (g, 'true' if g == 'all' else 'false', t(*lab))
               for g, lab in [('all', ('Все', 'All', 'ყველა')), ('g1', G['g1']), ('g2', G['g2']), ('g3', G['g3']), ('g4', G['g4'])])
body = chead(('17 стран', '17 countries', '17 ქვეყანა'), ('Сравнение и карточки', 'Comparison and cards', 'შედარება და ბარათები'),
             ('Нажмите на заголовок столбца, чтобы отсортировать. Название страны открывает её карточку ниже.', 'Tap a column header to sort. A country’s name opens its card below.', 'სვეტის სათაურზე დააჭირეთ დასალაგებლად. ქვეყნის სახელი ქვემოთ მის ბარათს ხსნის.'))
body += ('<div class="cfilt" role="group" aria-label="%s">%s</div>\n<div class="tscroll"><table class="ctbl" id="ctable">\n<thead><tr>%s</tr></thead>\n<tbody>\n%s</tbody></table></div>\n'
         '<p class="note">%s %s</p>\n') % (
    t('Фильтр по группе стран', 'Filter by country group', 'ფილტრი ქვეყნების ჯგუფის მიხედვით'), filt, th, trs,
    t('Выбросы — 2025 год, с импортом — 2024, электричество — 2025 (часть стран 2024), отходы — 2022. Для ЕС отходы — по Европе. Источники:', 'Emissions 2025, with imports 2024, electricity 2025 (some countries 2024), waste 2022. For the EU, waste is for Europe. Sources:', 'ემისიები — 2025 წელი, იმპორტით — 2024, ელექტროენერგია — 2025 (ზოგი ქვეყანა 2024), ნარჩენები — 2022. ევროკავშირისთვის ნარჩენები — ევროპის მიხედვით. წყაროები:'),
    src('gcb', 'gcbc', 'ember', 'gem'))

CARDS = {
    'nor': (('99% электричества без ископаемого топлива; 96% новых машин в 2025 году — электрические. Закон о прозрачности цепочек с 2022 года.', '99% of electricity without fossil fuels; 96% of new cars in 2025 were electric. A supply-chain transparency law since 2022.', 'ელექტროენერგიის 99% წიაღისეული საწვავის გარეშე; 2025 წელს ახალი ავტომობილების 96% ელექტრული იყო. ჯაჭვების გამჭვირვალობის კანონი 2022 წლიდან.'),
            ('Нефть и газ — около 57% стоимости экспорта товаров. Выбросы от их сжигания в Европе не входят в счёт Норвегии.', 'Oil and gas are about 57% of goods export value. Emissions from burning them in Europe are not counted for Norway.', 'ნავთობი და გაზი სასაქონლო ექსპორტის ღირებულების დაახლოებით 57%-ია. ევროპაში მათი წვის ემისიები ნორვეგიის ანგარიშზე არ იწერება.'), ['nor_ev', 'nor_oil', 'nor_tr']),
    'swe': (('Налог на углерод с 1991 года — 1 520 крон за тонну в 2026 году. Собирают 68% электроотходов.', 'A carbon tax since 1991: 1,520 kronor per tonne in 2026. 68% of e-waste is collected.', 'ნახშირბადის გადასახადი 1991 წლიდან — 1 520 კრონი ტონაზე 2026 წელს. ელექტრონული ნარჩენების 68% გროვდება.'),
            ('С учётом импорта след на 58% больше выбросов внутри страны. Ввезла более 3,7 млн т отходов в 2024 году.', 'Counting imports, the footprint is 58% above domestic emissions. Imported over 3.7 million t of waste in 2024.', 'იმპორტის გათვალისწინებით კვალი შიდა ემისიებზე 58%-ით მეტია. 2024 წელს 3,7 მლნ ტ-ზე მეტი ნარჩენი შემოიტანა.'), ['swe_tax', 'swe_waste']),
    'cri': (('Почти всё электричество из воды, ветра и вулканического тепла. Леса выросли с 21% территории в 1987 году до 59%.', 'Almost all electricity from water, wind and volcanic heat. Forests grew from 21% of the land in 1987 to 59%.', 'თითქმის მთელი ელექტროენერგია წყლიდან, ქარიდან და ვულკანური სითბოდან. ტყეები 1987 წლის ტერიტორიის 21%-დან 59%-მდე გაიზარდა.'),
            ('Официально собирают 9% электроотходов. С учётом импорта след на 62% выше выбросов внутри страны.', 'Only 9% of e-waste is formally collected. Counting imports, the footprint is 62% above domestic emissions.', 'ელექტრონული ნარჩენების მხოლოდ 9% გროვდება ოფიციალურად. იმპორტის გათვალისწინებით კვალი შიდა ემისიებზე 62%-ით მაღალია.'), ['cri', 'gem']),
    'dnk': (('Закон о климате 2020 года: −70% к 2030 году и нейтральность к 2050-му. 91% электричества без ископаемого топлива.', '2020 Climate Act: −70% by 2030 and neutrality by 2050. 91% of electricity without fossil fuels.', '2020 წლის კლიმატის კანონი: −70% 2030-ისთვის და ნეიტრალურობა 2050-ისთვის. ელექტროენერგიის 91% წიაღისეული საწვავის გარეშე.'),
            ('Самый большой разрыв в разделе: 4,5 т дома и 8,0 т с учётом импорта (2024). 22,3 кг электроотходов на человека.', 'The biggest gap in the section: 4.5 t at home and 8.0 t counting imports (2024). 22.3 kg of e-waste per person.', 'ყველაზე დიდი სხვაობა განყოფილებაში: 4,5 ტ სახლში და 8,0 ტ იმპორტით (2024). 22,3 კგ ელექტრონული ნარჩენი ერთ ადამიანზე.'), ['dnk', 'gcbc']),
    'chn': (('315 ГВт новых солнечных станций за 2025 год. След потребления на 12% меньше выбросов внутри страны: часть их — ради экспорта.', '315 GW of new solar in 2025. The consumption footprint is 12% below domestic emissions: part of them is for exports.', '315 გვტ ახალი მზის სადგურები 2025 წელს. მოხმარების კვალი შიდა ემისიებზე 12%-ით ნაკლებია: მათი ნაწილი ექსპორტისთვისაა.'),
            ('8,8 т на человека — почти вдвое больше среднего. Чистое электричество — 42%. Собирают 16% электроотходов. Нейтральность к 2060 году — обещание, не закон.', '8.8 t per person, almost double the average. Clean electricity 42%. 16% of e-waste collected. Neutrality by 2060 is a pledge, not a law.', '8,8 ტ ერთ ადამიანზე — საშუალოზე თითქმის ორჯერ მეტი. სუფთა ელექტროენერგია — 42%. ელექტრონული ნარჩენების 16% გროვდება. ნეიტრალურობა 2060-ისთვის დაპირებაა და არა კანონი.'), ['chn', 'gcb']),
    'usa': (('Собирают 56% электроотходов. С 2021 года товары из Синьцзяна нельзя ввозить без доказательства, что они сделаны без принудительного труда.', '56% of e-waste is collected. Since 2021, goods from Xinjiang cannot be imported without proof they were made without forced labour.', 'ელექტრონული ნარჩენების 56% გროვდება. 2021 წლიდან სინძიანის საქონლის შემოტანა შეუძლებელია მტკიცებულების გარეშე, რომ ის იძულებითი შრომის გარეშეა დამზადებული.'),
            ('14,5 т на человека — втрое больше среднего, а с импортом 15,8 т. 27 января 2026 года США вышли из Парижского соглашения.', '14.5 t per person, three times the average, and 15.8 t with imports. On 27 January 2026 the USA left the Paris Agreement.', '14,5 ტ ერთ ადამიანზე — საშუალოზე სამჯერ მეტი, იმპორტით კი 15,8 ტ. 2026 წლის 27 იანვარს აშშ პარიზის შეთანხმებიდან გავიდა.'), ['uflpa', 'paris']),
    'eu': (('Цель −90% к 2040 году записана в законе (2026). С 21 ноября 2026 года запрещён вывоз пластиковых отходов в страны вне ОЭСР.', 'The −90% target for 2040 is in law (2026). From 21 November 2026, plastic waste exports to non-OECD countries are banned.', '2040 წლისთვის −90%-იანი მიზანი კანონშია (2026). 2026 წლის 21 ნოემბრიდან პლასტმასის ნარჩენების გატანა ორგანიზაციის არაწევრ ქვეყნებში აკრძალულია.'),
           ('Закон о проверке цепочек сузили и отложили до 2029 года, проверку батарей — до 2027-го. С импортом след на 35% больше выбросов внутри ЕС.', 'The supply-chain law was narrowed and delayed to 2029, battery checks to 2027. With imports, the footprint is 35% above emissions inside the EU.', 'ჯაჭვების შემოწმების კანონი შეავიწროვეს და 2029-მდე გადადეს, ბატარეებისა — 2027-მდე. იმპორტით კვალი ევროკავშირის შიდა ემისიებზე 35%-ით მეტია.'), ['clim', 'omni', 'batt', 'ship']),
    'ind': (('2,2 т на человека — меньше половины среднего по миру. Цель нулевых выбросов к 2070 году.', '2.2 t per person, less than half the world average. A net zero target for 2070.', '2,2 ტ ერთ ადამიანზე — მსოფლიო საშუალოს ნახევარზე ნაკლები. ნულოვანი ემისიების მიზანი 2070 წლისთვის.'),
            ('Только 27% электричества без ископаемого топлива. Официально собирают 1,4% электроотходов.', 'Only 27% of electricity without fossil fuels. 1.4% of e-waste formally collected.', 'ელექტროენერგიის მხოლოდ 27% წიაღისეული საწვავის გარეშე. ელექტრონული ნარჩენების 1,4% გროვდება ოფიციალურად.'), ['ind', 'gem']),
    'cod': (('Почти всё электричество от ГЭС, 0,04 т CO₂ на человека. С октября 2025 года вывоз кобальта ограничен квотами.', 'Almost all electricity from hydro, 0.04 t of CO₂ per person. Since October 2025, cobalt exports are capped by quotas.', 'თითქმის მთელი ელექტროენერგია ჰესებიდან, 0,04 ტ CO₂ ერთ ადამიანზე. 2025 წლის ოქტომბრიდან კობალტის გატანა კვოტებით შეზღუდულია.'),
            ('Около 80% жителей без электричества. Кобальт для батарей всего мира добывают в том числе дети. Учёта электроотходов нет.', 'About 80% of people lack electricity. Cobalt for the world’s batteries is mined, among others, by children. No e-waste records.', 'მცხოვრებთა დაახლოებით 80% ელექტროენერგიის გარეშეა. მსოფლიოს ბატარეებისთვის კობალტს სხვებთან ერთად ბავშვებიც მოიპოვებენ. ელექტრონული ნარჩენების აღრიცხვა არ არის.'), ['cod_el', 'cod_q']),
    'chl': (('Нейтральность к 2050 году записана в законе 21.455 (2022). 66% электричества без ископаемого топлива.', 'Neutrality by 2050 is in Law 21.455 (2022). 66% of electricity without fossil fuels.', 'ნეიტრალურობა 2050-ისთვის კანონ 21.455-შია ჩაწერილი (2022). ელექტროენერგიის 66% წიაღისეული საწვავის გარეშე.'),
            ('Литий и медь для «зелёной» техники добывают в пустыне Атакама. Официально собирают 3% электроотходов.', 'Lithium and copper for “green” technology are mined in the Atacama Desert. 3% of e-waste formally collected.', 'ლითიუმსა და სპილენძს „მწვანე“ ტექნიკისთვის ატაკამას უდაბნოში მოიპოვებენ. ელექტრონული ნარჩენების 3% გროვდება ოფიციალურად.'), ['chl', 'gem']),
    'idn': (('С января 2020 года запрещён вывоз никелевой руды: её перерабатывают в стране.', 'Since January 2020, nickel ore exports are banned: it is processed in the country.', '2020 წლის იანვრიდან ნიკელის მადნის გატანა აკრძალულია: მას ქვეყანაში ამუშავებენ.'),
            ('Больше половины мирового никеля, в том числе для батарей. Только 18% электричества без ископаемого топлива. Учёта электроотходов нет.', 'More than half of the world’s nickel, including for batteries. Only 18% of electricity without fossil fuels. No e-waste records.', 'მსოფლიო ნიკელის ნახევარზე მეტი, მათ შორის ბატარეებისთვის. ელექტროენერგიის მხოლოდ 18% წიაღისეული საწვავის გარეშე. ელექტრონული ნარჩენების აღრიცხვა არ არის.'), ['idn_ban', 'usgs_ni']),
    'gha': (('Закон 2016 года ввёл сбор с ввозимой электроники и фонд переработки. 0,7 т CO₂ на человека.', 'A 2016 law introduced a levy on imported electronics and a recycling fund. 0.7 t of CO₂ per person.', '2016 წლის კანონმა შემოტანილ ელექტრონიკაზე მოსაკრებელი და გადამუშავების ფონდი შემოიღო. 0,7 ტ CO₂ ერთ ადამიანზე.'),
            ('Официального учёта собранных электроотходов нет. Только 36% электричества без ископаемого топлива.', 'No official record of collected e-waste. Only 36% of electricity without fossil fuels.', 'შეგროვებული ელექტრონული ნარჩენების ოფიციალური აღრიცხვა არ არის. ელექტროენერგიის მხოლოდ 36% წიაღისეული საწვავის გარეშე.'), ['gha', 'gem']),
    'geo': (('80% электричества без ископаемого топлива, в основном ГЭС. Есть закон, по которому за электроотходы отвечает производитель.', '80% of electricity without fossil fuels, mostly hydro. A law makes producers responsible for e-waste.', 'ელექტროენერგიის 80% წიაღისეული საწვავის გარეშე, ძირითადად ჰესები. არსებობს კანონი, რომლითაც ელექტრონულ ნარჩენებზე მწარმოებელი აგებს პასუხს.'),
            ('Официальной статистики сбора электроотходов нет. Закона о нулевых выбросах нет. С импортом след на 26% больше выбросов внутри страны.', 'No official e-waste collection statistics. No net zero law. With imports, the footprint is 26% above domestic emissions.', 'ელექტრონული ნარჩენების შეგროვების ოფიციალური სტატისტიკა არ არის. ნულოვანი ემისიების კანონი არ არის. იმპორტით კვალი შიდა ემისიებზე 26%-ით მეტია.'), ['gem', 'ember']),
    'arm': (('66% электричества без ископаемого топлива; 30,8% в 2024 году дала единственная АЭС.', '66% of electricity without fossil fuels; the single nuclear plant supplied 30.8% in 2024.', 'ელექტროენერგიის 66% წიაღისეული საწვავის გარეშე; 2024 წელს 30,8% ერთადერთმა ატომურმა სადგურმა მისცა.'),
            ('Учёта собранных электроотходов нет. Закона о нулевых выбросах нет.', 'No record of collected e-waste. No net zero law.', 'შეგროვებული ელექტრონული ნარჩენების აღრიცხვა არ არის. ნულოვანი ემისიების კანონი არ არის.'), ['arm', 'gem']),
    'aze': (('В 2024 году принимал климатическую конференцию ООН COP29.', 'Hosted the UN climate conference COP29 in 2024.', '2024 წელს გაეროს კლიმატის კონფერენციას COP29 მასპინძლობდა.'),
            ('Нефть и газ — около 87% экспорта (2024). Только 12% электричества без ископаемого топлива. Из 90 тыс. т электроотходов официально собрано 0,01 тыс. т.', 'Oil and gas are about 87% of exports (2024). Only 12% of electricity without fossil fuels. Of 90 thousand t of e-waste, 0.01 thousand t was formally collected.', 'ნავთობი და გაზი ექსპორტის დაახლოებით 87%-ია (2024). ელექტროენერგიის მხოლოდ 12% წიაღისეული საწვავის გარეშე. 90 ათასი ტ ელექტრონული ნარჩენიდან ოფიციალურად 0,01 ათასი ტ შეგროვდა.'), ['cop29', 'aze', 'gem']),
    'tur': (('Закон о климате 2025 года: нулевые выбросы к 2053 году и своя торговля квотами на выбросы.', '2025 Climate Law: net zero by 2053 and its own emissions trading.', '2025 წლის კლიმატის კანონი: ნულოვანი ემისიები 2053-ისთვის და ემისიების საკუთარი ვაჭრობა.'),
            ('Главный получатель пластиковых отходов ЕС: 510 000 т в 2025 году, 36% всего вывоза. Собирают 17% электроотходов.', 'The main destination of EU plastic waste: 510,000 t in 2025, 36% of all exports. 17% of e-waste collected.', 'ევროკავშირის პლასტმასის ნარჩენების მთავარი მიმღები: 510 000 ტ 2025 წელს, მთელი გატანის 36%. ელექტრონული ნარჩენების 17% გროვდება.'), ['tur', 'tur_pl']),
    'rus': (('Стратегия 2021 года обещает углеродную нейтральность не позже 2060 года. С учётом экспорта след потребления на 18% меньше выбросов внутри страны.', 'A 2021 strategy promises carbon neutrality by 2060 at the latest. Counting exports, the consumption footprint is 18% below domestic emissions.', '2021 წლის სტრატეგია ნახშირბადულ ნეიტრალურობას არაუგვიანეს 2060 წლისა გვპირდება. ექსპორტის გათვალისწინებით მოხმარების კვალი შიდა ემისიებზე 18%-ით ნაკლებია.'),
            ('12,3 т на человека — больше всех в разделе после США. Собирают 6% электроотходов. Стратегия во многом опирается на поглощение CO₂ лесами.', '12.3 t per person, the most in the section after the USA. 6% of e-waste collected. The strategy relies heavily on forests absorbing CO₂.', '12,3 ტ ერთ ადამიანზე — განყოფილებაში ყველაზე მეტი აშშ-ის შემდეგ. ელექტრონული ნარჩენების 6% გროვდება. სტრატეგია დიდწილად ტყეების მიერ CO₂-ის შთანთქმას ეყრდნობა.'), ['rus', 'gem']),
}
cards = ''
for code, g in ORDER:
    good, back, keys = CARDS[code]
    cards += ('<article class="card ccard" id="c-%s"><div class="top"><span class="gtag %s">%s</span></div><h3>%s</h3>\n'
              '<dl class="gb"><div><dt>%s</dt><dd>%s</dd></div><div><dt>%s</dt><dd>%s</dd></div></dl>\n<p class="csrc">%s</p></article>\n') % (
        code, g, t(*G[g]), t(*C[code]), t('Что делает', 'What it does', 'რას აკეთებს'), t(*good), t('Что за этим стоит', 'What lies behind it', 'რა დგას ამის მიღმა'), t(*back), src(*keys))
body += '<div class="ccards">\n%s</div>\n' % cards
out.append(section('strany-karty', ('17 стран', '17 countries', '17 ქვეყანა'), body))

# ═════════ 7. ПРОВЕРКА ═════════
STUD = [
    (('Global Carbon Budget 2026', 'Global Carbon Budget 2026', 'Global Carbon Budget 2026'), ('Global Carbon Project, около 100 учёных', 'Global Carbon Project, about 100 scientists', 'Global Carbon Project, დაახლოებით 100 მეცნიერი'), 5,
     ('Сводят энергетическую статистику стран, данные о цементе и торговле в ежегодный бюджет CO₂.', 'Combine national energy statistics, cement and trade data into an annual CO₂ budget.', 'ქვეყნების ენერგეტიკულ სტატისტიკას, ცემენტისა და ვაჭრობის მონაცემებს CO₂-ის წლიურ ბიუჯეტში აერთიანებენ.'),
     ('Выбросы на человека и след потребления для всех стран по одной методике.', 'Per-person emissions and consumption footprints for all countries using one method.', 'ემისიები ერთ ადამიანზე და მოხმარების კვალი ყველა ქვეყნისთვის ერთი მეთოდით.'),
     ('Сравнили значения 2025 года с данными Ember и национальными отчётами по нескольким странам.', 'Checked 2025 values against Ember and national reports for several countries.', '2025 წლის მნიშვნელობები ზოგიერთი ქვეყნისთვის Ember-ისა და ეროვნული ანგარიშების მონაცემებს შევადარეთ.'),
     ('Только CO₂ от топлива и цемента, без метана и вырубки лесов. След потребления — модель с погрешностью 10–20%.', 'Only CO₂ from fuel and cement, without methane or deforestation. The consumption footprint is a model with a 10–20% error.', 'მხოლოდ CO₂ საწვავიდან და ცემენტიდან, მეთანისა და ტყის ჭრის გარეშე. მოხმარების კვალი მოდელია 10–20%-იანი ცდომილებით.'), 'gcb'),
    (('Ember: электричество по странам', 'Ember: electricity by country', 'Ember: ელექტროენერგია ქვეყნების მიხედვით'), ('Ember, 2026', 'Ember, 2026', 'Ember, 2026'), 4,
     ('Сводят данные национальных энергосистем и статистических служб о выработке по источникам.', 'Compile data from national grids and statistics offices on generation by source.', 'ეროვნული ენერგოსისტემებისა და სტატისტიკის სამსახურების მონაცემებს წყაროების მიხედვით გამომუშავებაზე აერთიანებენ.'),
     ('Доля электричества без угля, нефти и газа.', 'The share of electricity without coal, oil and gas.', 'ნახშირის, ნავთობისა და გაზის გარეშე ელექტროენერგიის წილი.'),
     ('Цифры Норвегии, Китая и Армении совпали с официальными данными стран.', 'Figures for Norway, China and Armenia matched official national data.', 'ნორვეგიის, ჩინეთისა და სომხეთის ციფრები ქვეყნების ოფიციალურ მონაცემებს დაემთხვა.'),
     ('Ember — аналитический центр, а не госорган; для части стран данные 2024 года.', 'Ember is a think tank, not a government body; for some countries the data are from 2024.', 'Ember ანალიტიკური ცენტრია და არა სახელმწიფო ორგანო; ზოგი ქვეყნისთვის მონაცემები 2024 წლისაა.'), 'ember'),
    (('Global E-waste Monitor 2024', 'Global E-waste Monitor 2024', 'Global E-waste Monitor 2024'), ('ООН: UNITAR и МСЭ', 'UN: UNITAR and ITU', 'გაერო: UNITAR და ITU'), 4,
     ('Модель продаж техники и срока службы плюс национальные отчёты о сборе.', 'A model of device sales and lifetimes plus national collection reports.', 'ტექნიკის გაყიდვებისა და მომსახურების ვადის მოდელი, დამატებული შეგროვების ეროვნული ანგარიშები.'),
     ('Сколько электроотходов на человека и какая доля собрана официально.', 'E-waste per person and the share formally collected.', 'ელექტრონული ნარჩენები ერთ ადამიანზე და ოფიციალურად შეგროვებული წილი.'),
     ('Взяли цифры прямо из таблицы стран в приложении к отчёту.', 'Took the figures directly from the country table in the report’s annex.', 'ციფრები პირდაპირ ანგარიშის დანართის ქვეყნების ცხრილიდან ავიღეთ.'),
     ('Данные за 2022 год; у пяти стран нет учёта сбора; для ЕС только цифры по Европе.', 'Data for 2022; five countries have no collection records; for the EU only figures for Europe.', 'მონაცემები 2022 წლისაა; ხუთ ქვეყანას შეგროვების აღრიცხვა არ აქვს; ევროკავშირისთვის მხოლოდ ევროპის ციფრებია.'), 'gem'),
    (('Законы ЕС в официальном журнале', 'EU laws in the Official Journal', 'ევროკავშირის კანონები ოფიციალურ ჟურნალში'), ('EUR-Lex, Совет ЕС, Еврокомиссия', 'EUR-Lex, Council of the EU, European Commission', 'EUR-Lex, ევროკავშირის საბჭო, ევროკომისია'), 5,
     ('Тексты директив и регламентов с датами вступления в силу.', 'Texts of directives and regulations with their entry-into-force dates.', 'დირექტივებისა და რეგულაციების ტექსტები ძალაში შესვლის თარიღებით.'),
     ('Что ЕС принял и что отложил в 2024–2026 годах.', 'What the EU adopted and postponed in 2024–2026.', 'რა მიიღო და რა გადადო ევროკავშირმა 2024–2026 წლებში.'),
     ('Сверили даты по пресс-релизам Совета ЕС и страницам Еврокомиссии.', 'Checked dates against Council press releases and Commission pages.', 'თარიღები ევროკავშირის საბჭოს პრეს-რელიზებითა და ევროკომისიის გვერდებით შევამოწმეთ.'),
     ('Законы могут снова изменить; как их будут применять, пока неизвестно.', 'The laws may change again; how they will be applied is not yet known.', 'კანონები შეიძლება ისევ შეიცვალოს; როგორ გამოიყენებენ მათ, ჯერ უცნობია.'), 'omni'),
    (('Решения ДР Конго по кобальту', 'DR Congo’s cobalt decisions', 'კდრ-ის გადაწყვეტილებები კობალტზე'), ('ARECOMS, по базе политик МЭА', 'ARECOMS, via the IEA policy database', 'ARECOMS, სააგენტოს პოლიტიკის ბაზით'), 4,
     ('Решения регулятора о запрете и квотах.', 'The regulator’s decisions on the ban and quotas.', 'მარეგულირებლის გადაწყვეტილებები აკრძალვასა და კვოტებზე.'),
     ('Вывоз кобальта ограничен квотами до 2027 года.', 'Cobalt exports are capped by quotas until 2027.', 'კობალტის გატანა 2027 წლამდე კვოტებით შეზღუდულია.'),
     ('Даты и объём квоты совпадают в базе МЭА и отраслевой прессе.', 'Dates and quota volume match in the IEA database and the trade press.', 'თარიღები და კვოტის მოცულობა სააგენტოს ბაზასა და დარგობრივ პრესაში ემთხვევა.'),
     ('Полный текст решений мы не нашли; даты продления в источниках расходятся на день.', 'We did not find the full text of the decisions; extension dates differ by a day between sources.', 'გადაწყვეტილებების სრული ტექსტი ვერ ვიპოვეთ; გაგრძელების თარიღები წყაროებში ერთი დღით განსხვავდება.'), 'cod_q'),
    (('Обзор Коста-Рики', 'Costa Rica review', 'კოსტა-რიკის მიმოხილვა'), ('ОЭСР, 2023', 'OECD, 2023', 'ეკონომიკური თანამშრომლობის ორგანიზაცია, 2023'), 5,
     ('Экологический обзор страны по единой методике ОЭСР.', 'A country environmental review using the OECD’s common method.', 'ქვეყნის ეკოლოგიური მიმოხილვა ორგანიზაციის ერთიანი მეთოდით.'),
     ('Леса выросли с 21% до 59% территории.', 'Forests grew from 21% to 59% of the land.', 'ტყეები ტერიტორიის 21%-დან 59%-მდე გაიზარდა.'),
     ('Цифра совпадает с национальной лесной инвентаризацией, которую цитирует ФАО.', 'The figure matches the national forest inventory cited by the FAO.', 'ციფრი ემთხვევა ტყის ეროვნულ ინვენტარიზაციას, რომელსაც FAO ციტირებს.'),
     ('Разные инвентаризации дают 52–59% в зависимости от года и метода.', 'Different inventories give 52–59% depending on year and method.', 'სხვადასხვა ინვენტარიზაცია წლისა და მეთოდის მიხედვით 52–59%-ს იძლევა.'), 'cri'),
    (('Нефть и газ Норвегии', 'Norway’s oil and gas', 'ნორვეგიის ნავთობი და გაზი'), ('Норвежский нефтяной директорат', 'Norwegian Offshore Directorate', 'ნორვეგიის ნავთობის დირექტორატი'), 5,
     ('Государственная статистика экспорта.', 'State export statistics.', 'ექსპორტის სახელმწიფო სტატისტიკა.'),
     ('Нефть и газ — около 57% стоимости экспорта товаров в 2025 году.', 'Oil and gas were about 57% of goods export value in 2025.', 'ნავთობი და გაზი 2025 წელს სასაქონლო ექსპორტის ღირებულების დაახლოებით 57% იყო.'),
     ('Совпадает с оценками аналитических центров по доле норвежского газа в Европе.', 'Consistent with think-tank estimates of Norway’s share of Europe’s gas.', 'ემთხვევა ანალიტიკური ცენტრების შეფასებებს ევროპის გაზში ნორვეგიის წილზე.'),
     ('Доля зависит от цен на нефть и газ и меняется год от года.', 'The share depends on oil and gas prices and changes from year to year.', 'წილი ნავთობისა და გაზის ფასებზეა დამოკიდებული და წლიდან წლამდე იცვლება.'), 'nor_oil'),
    (('Пластиковые отходы ЕС', 'EU plastic waste', 'ევროკავშირის პლასტმასის ნარჩენები'), ('Совет ЕС, 2026', 'Council of the EU, 2026', 'ევროკავშირის საბჭო, 2026'), 5,
     ('Официальный документ с данными о вывозе за 2025 год.', 'An official document with 2025 export data.', 'ოფიციალური დოკუმენტი 2025 წლის გატანის მონაცემებით.'),
     ('Турция приняла 510 000 т, 36% вывоза.', 'Türkiye took 510,000 t, 36% of exports.', 'თურქეთმა 510 000 ტ მიიღო, გატანის 36%.'),
     ('По данным Евростата, Турция была главным получателем и в 2023–2024 годах.', 'According to Eurostat, Türkiye was also the main destination in 2023–2024.', 'ევროსტატის მონაცემებით, თურქეთი 2023–2024 წლებშიც მთავარი მიმღები იყო.'),
     ('Документ не показывает, сколько пластика в Турции действительно переработали.', 'The document does not show how much of the plastic was actually recycled in Türkiye.', 'დოკუმენტი არ აჩვენებს, რამდენი პლასტმასა გადამუშავდა რეალურად თურქეთში.'), 'tur_pl'),
]
st = ''
for i, (nm, who, sc_, method, claim, checked, weak, k) in enumerate(STUD):
    dots = ''.join('<i%s></i>' % (' class="f"' if j < sc_ else '') for j in range(5))
    st += ('<details class="card study"><summary><span class="no">%02d</span><span class="nm"><b>%s</b><span>%s</span></span>'
           '<span class="sc %s"><span class="dots" role="img" aria-label="%s">%s</span><em>%s</em></span></summary>'
           '<div class="body"><dl><dt>%s</dt><dd>%s</dd><dt>%s</dt><dd>%s</dd><dt>%s</dt><dd>%s</dd><dt>%s</dt><dd>%s</dd></dl>'
           '<a class="open" href="%s" target="_blank" rel="noopener noreferrer">%s</a></div></details>\n') % (
        i + 1, t(*nm), t(*who), 's-high' if sc_ >= 4 else 's-mid',
        t('Надёжность %d из 5' % sc_, 'Reliability %d of 5' % sc_, 'სანდოობა %d 5-დან' % sc_), dots,
        t(*{5: ('Надёжно', 'Reliable', 'სანდო'), 4: ('С оговорками', 'With caveats', 'შენიშვნებით')}[sc_]),
        t('Метод', 'Method', 'მეთოდი'), t(*method), t('Главный вывод', 'Main finding', 'მთავარი დასკვნა'), t(*claim),
        t('Что сверено', 'What we cross-checked', 'რა შევამოწმეთ'), t(*checked), t('Слабые места', 'Weak points', 'სუსტი მხარეები'), t(*weak),
        html.escape(S[k][0]), t('Открыть оригинал ↗', 'Open the original ↗', 'ორიგინალის გახსნა ↗'))
body = chead(('Метод', 'Method', 'მეთოდი'), ('Проверка источников', 'Checking the sources', 'წყაროების შემოწმება'),
             ('Только официальные данные: международные организации, правительства, научные базы. Нажмите на строку, чтобы открыть метод, что мы сверили и слабые места.',
              'Official data only: international organisations, governments, scientific databases. Tap a row to see the method, what we cross-checked and the weak points.',
              'მხოლოდ ოფიციალური მონაცემები: საერთაშორისო ორგანიზაციები, მთავრობები, სამეცნიერო ბაზები. დააჭირეთ სტრიქონს, რომ ნახოთ მეთოდი, რა შევამოწმეთ და სუსტი მხარეები.'))
body += '<div class="studies">\n%s</div>\n' % st
out.append(section('strany-proverka', ('Проверка', 'Verification', 'შემოწმება'), body))

# ═════════ 8. ВЫВОД ═════════
TL = [
    (('Действие', 'Action', 'ქმედება'), ('Страна объявляет себя «зелёной»: чистое электричество, электромобили, налог на углерод.', 'A country calls itself “green”: clean power, electric cars, a carbon tax.', 'ქვეყანა თავს „მწვანედ“ აცხადებს: სუფთა ელექტროენერგია, ელექტრომობილები, ნახშირბადის გადასახადი.')),
    (('Дома', 'At home', 'სახლში'), ('Выбросы внутри страны падают. Это реальное достижение.', 'Emissions inside the country fall. That is a real achievement.', 'ქვეყნის შიგნით ემისიები მცირდება. ეს რეალური მიღწევაა.')),
    (('В покупках', 'In purchases', 'შენაძენებში'), ('Товары с чужими выбросами едут обратно: у Дании след с ними почти вдвое больше.', 'Goods carrying other countries’ emissions come back in: with them, Denmark’s footprint nearly doubles.', 'სხვისი ემისიების მქონე საქონელი უკან ბრუნდება: მათთან ერთად დანიის კვალი თითქმის ორმაგდება.')),
    (('В экспорте', 'In exports', 'ექსპორტში'), ('Нефть и газ продают тем, кто их сожжёт, — выбросы уходят в чужой счёт.', 'Oil and gas are sold to those who will burn them, and the emissions go on someone else’s bill.', 'ნავთობსა და გაზს მათ ყიდიან, ვინც მათ დაწვავს, — ემისიები სხვის ანგარიშზე იწერება.')),
    (('Под землёй', 'Underground', 'მიწის ქვეშ'), ('Металлы для «зелёной» техники добывают в Конго, Чили и Индонезии, где нет света или учёта отходов.', 'Metals for “green” technology are mined in Congo, Chile and Indonesia, where there is no power or no waste records.', '„მწვანე“ ტექნიკისთვის ლითონებს კონგოში, ჩილესა და ინდონეზიაში მოიპოვებენ, სადაც სინათლე ან ნარჩენების აღრიცხვა არ არის.')),
    (('В конце', 'At the end', 'ბოლოს'), ('Отходы уезжают туда, где их считают хуже: пластик ЕС — в Турцию, старая техника — в страны без учёта.', 'Waste goes where it is counted worse: EU plastic to Türkiye, old devices to countries without records.', 'ნარჩენები იქ მიდის, სადაც მათ უარესად ითვლიან: ევროკავშირის პლასტმასა — თურქეთში, ძველი ტექნიკა — აღრიცხვის არმქონე ქვეყნებში.')),
]
VI = [
    (('Чистых стран в этом списке нет', 'There are no clean countries on this list', 'ამ სიაში სუფთა ქვეყნები არ არის'), ('У каждой страны есть строка, где она выглядит хорошо, и строка, которую она не показывает.', 'Every country has a line where it looks good and a line it does not show.', 'ყველა ქვეყანას აქვს სტრიქონი, სადაც კარგად გამოიყურება, და სტრიქონი, რომელსაც არ აჩვენებს.')),
    (('Считайте след потребления', 'Count the consumption footprint', 'დათვალეთ მოხმარების კვალი'), ('Выбросы на своей территории — половина правды. Вторая половина — в купленных товарах.', 'Emissions on one’s own territory are half the truth. The other half is in the goods one buys.', 'საკუთარ ტერიტორიაზე ემისიები ნახევარი სიმართლეა. მეორე ნახევარი ნაყიდ საქონელშია.')),
    (('Законы отстают от обещаний', 'Laws lag behind pledges', 'კანონები დაპირებებს ჩამორჩება'), ('Законы о цепочках есть у трёх из 17, и ЕС в 2025–2026 годах свой отложил.', 'Three of the 17 have supply-chain laws, and the EU postponed its own in 2025–2026.', 'ჯაჭვების კანონი 17-დან სამს აქვს, ევროკავშირმა კი თავისი 2025–2026 წლებში გადადო.')),
    (('Бедность выглядит чисто', 'Poverty looks clean', 'სიღარიბე სუფთად გამოიყურება'), ('Низкие выбросы ДР Конго или Ганы — это прежде всего отсутствие света и заводов.', 'Low emissions in DR Congo or Ghana mostly mean no electricity and no factories.', 'კდრ-ის ან განის დაბალი ემისიები, უპირველეს ყოვლისა, სინათლისა და ქარხნების არარსებობაა.')),
]
ACTS = [
    (('Смотрите на два числа', 'Look at two numbers', 'შეხედეთ ორ რიცხვს'), ('Выбросы страны и её след потребления. Если второе намного больше, часть грязи вывезена.', 'A country’s emissions and its consumption footprint. If the second is much bigger, some of the dirt has been exported.', 'ქვეყნის ემისიები და მისი მოხმარების კვალი. თუ მეორე გაცილებით დიდია, ჭუჭყის ნაწილი გატანილია.')),
    (('Покупайте реже', 'Buy less often', 'იყიდეთ უფრო იშვიათად'), ('Самый большой вклад жителя «чистой» страны — в товарах, сделанных где-то ещё.', 'The largest share of a “clean” country resident’s footprint is in goods made somewhere else.', '„სუფთა“ ქვეყნის მცხოვრების ყველაზე დიდი წვლილი სხვაგან დამზადებულ საქონელშია.')),
    (('Сдавайте технику официально', 'Hand in devices officially', 'ტექნიკა ოფიციალურად ჩააბარეთ'), ('Там, где сбор есть, только он гарантирует, что металлы не окажутся на свалке.', 'Where collection exists, only it ensures the metals do not end up on a dump.', 'სადაც შეგროვება არსებობს, მხოლოდ ის იძლევა გარანტიას, რომ ლითონები ნაგავსაყრელზე არ აღმოჩნდება.')),
    (('Спрашивайте законы, а не обещания', 'Ask for laws, not pledges', 'მოითხოვეთ კანონები და არა დაპირებები'), ('Цель в законе можно отстоять в суде, обещание в стратегии — нет.', 'A target in law can be defended in court; a pledge in a strategy cannot.', 'კანონში ჩაწერილი მიზნის სასამართლოში დაცვა შეიძლება, სტრატეგიაში ჩაწერილი დაპირებისა — არა.')),
]
body = chead(('Итог раздела', 'Section summary', 'განყოფილების შეჯამება'), ('Что стоит за «чистой» страной', 'What lies behind a “clean” country', 'რა დგას „სუფთა“ ქვეყნის მიღმა'),
             ('Одна страна и шесть звеньев, которые тянутся за её «зелёной» репутацией.', 'One country and six links trailing behind its “green” reputation.', 'ერთი ქვეყანა და ექვსი რგოლი, რომლებიც მის „მწვანე“ რეპუტაციას მოსდევს.'))
body += '<ol class="tl">\n' + ''.join('<li><span class="k">%s</span><p>%s</p></li>\n' % (t(*k), t(*p)) for k, p in TL) + '</ol>\n'
body += ('<div class="vbox">\n<div class="label">%s</div>\n<h2>%s</h2>\n<div class="vgrid">\n%s</div>\n<p class="vfinal">%s<em>%s</em></p>\n</div>\n') % (
    t('Вывод', 'Conclusion', 'დასკვნა'), t('Что показала проверка', 'What the check showed', 'რა აჩვენა შემოწმებამ'),
    ''.join('<article class="vi%s"><span class="vn">%02d</span><h3>%s</h3><p>%s</p></article>\n' % (' vi-main' if i == 0 else '', i + 1, t(*h), t(*p)) for i, (h, p) in enumerate(VI)),
    t('Чистая страна — ', 'A clean country is ', 'სუფთა ქვეყანა — '), t('та, что считает и чужие выбросы, которые покупает.', 'one that also counts the emissions it buys from others.', 'ისაა, რომელიც სხვისგან ნაყიდ ემისიებსაც ითვლის.'))
body += ('<div class="block"><div class="bh"><span class="tag t-good">%s</span><h3>%s</h3></div>\n<div class="acts2">\n%s</div></div>\n') % (
    t('Что делать', 'What to do', 'რა ვქნათ'), t('Четыре привычки читателя цифр', 'Four habits of a reader of numbers', 'ციფრების მკითხველის ოთხი ჩვევა'),
    ''.join('<div class="card a2"><h3>%s</h3><p>%s</p></div>\n' % (t(*h), t(*p)) for h, p in ACTS))
out.append(section('strany-vyvod', ('Вывод', 'Conclusion', 'დასკვნა'), body))

# ═════════ 9. ИСТОЧНИКИ ═════════
GROUPS = [
    ('src-eco', ('Климат и энергия', 'Climate and energy', 'კლიმატი და ენერგია'), ('Выбросы, электричество, налоги', 'Emissions, electricity, taxes', 'ემისიები, ელექტროენერგია, გადასახადები'), ['gcb', 'gcbc', 'ember', 'chn', 'swe_tax', 'cri', 'nor_ev', 'nor_oil', 'cod_el', 'arm']),
    ('src-people', ('Законы и цели', 'Laws and targets', 'კანონები და მიზნები'), ('Тексты законов и стратегий', 'Texts of laws and strategies', 'კანონებისა და სტრატეგიების ტექსტები'), ['csddd', 'omni', 'clim', 'batt', 'flr', 'cmr', 'uflpa', 'nor_tr', 'paris', 'dnk', 'chl', 'tur', 'ind', 'rus']),
    ('src-mining', ('Сырьё', 'Raw materials', 'ნედლეული'), ('Кобальт, никель, экспорт', 'Cobalt, nickel, exports', 'კობალტი, ნიკელი, ექსპორტი'), ['cod_q', 'idn_ban', 'usgs_ni', 'aze', 'cop29']),
    ('src-future', ('Отходы', 'Waste', 'ნარჩენები'), ('Электроника и пластик', 'Electronics and plastic', 'ელექტრონიკა და პლასტმასა'), ['gem', 'ship', 'tur_pl', 'swe_waste', 'gha']),
]
gr = ''
for cls, h, w, keys in GROUPS:
    gr += '<div class="srcgroup card %s"><h3>%s</h3><p class="what">%s</p><ol>\n%s</ol></div>\n' % (cls, t(*h), t(*w), ''.join('<li>%s</li>\n' % a(*S[k]) for k in keys))
body = chead(('Ссылки', 'Links', 'ბმულები'), ('Все источники раздела', 'All sources for this section', 'განყოფილების ყველა წყარო'),
             ('Только официальные: международные организации, правительства, научные базы. Ссылки открываются в новой вкладке.', 'Official only: international organisations, governments, scientific databases. Links open in a new tab.', 'მხოლოდ ოფიციალური: საერთაშორისო ორგანიზაციები, მთავრობები, სამეცნიერო ბაზები. ბმულები ახალ ჩანართში იხსნება.'))
body += '<div class="grid2">\n%s</div>\n' % gr
out.append(section('strany-istochniki', ('Источники', 'Sources', 'წყაროები'), body))

open(os.path.join(ROOT, 'src', 'sections', 'strany.html'), 'w', encoding='utf-8').write(''.join(out))

# ── словари ──
for lang, d in (('en', EN), ('ka', KA)):
    p = os.path.join(ROOT, 'src', 'i18n', lang + '.json')
    cur = json.load(open(p, encoding='utf-8'))
    conflicts = [k for k in d if k in cur and cur[k] != d[k]]
    for k in conflicts:
        print('уже есть с другим переводом (%s): %s' % (lang, k[:60]))
        del d[k]
    cur.update(d)
    open(p, 'w', encoding='utf-8').write(json.dumps(cur, ensure_ascii=False, indent=1) + '\n')
p = os.path.join(ROOT, 'src', 'i18n', 'nums-en.json')
cur = json.load(open(p, encoding='utf-8'))
cur.update(NUMS_EN)
open(p, 'w', encoding='utf-8').write(json.dumps(cur, ensure_ascii=False, indent=1) + '\n')
print('фраз:', len(EN), '| чисел EN:', len(NUMS_EN), '| размер раздела:', sum(len(x) for x in out) // 1024, 'КБ')
