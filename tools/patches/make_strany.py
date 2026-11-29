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


# ── данные по всем странам (Global Carbon Budget 2026, Ember 2026, Всемирный банк, ФАО, Global E-waste Monitor 2024) ──
DATA = json.load(open(os.path.join(ROOT, 'assets', 'world-data.json'), encoding='utf-8'))
NAMES = json.load(open(os.path.join(ROOT, 'assets', 'world-names.json'), encoding='utf-8'))
PRESETS = json.load(open(os.path.join(ROOT, 'assets', 'map-presets.json'), encoding='utf-8'))
CENT = json.load(open(os.path.join(ROOT, 'assets', 'map-centroids.json'), encoding='utf-8'))
RACE = json.load(open(os.path.join(ROOT, 'assets', 'race.json'), encoding='utf-8'))
PLAST = json.load(open(os.path.join(ROOT, 'assets', 'eu-plastic.json'), encoding='utf-8'))


def F(code, lg=False):
    """Флаг страны (спрайт из src/parts/flags.css)."""
    return '<i class="fl f-%s%s" aria-hidden="true"></i>' % (code.lower(), ' fl-lg' if lg else '')


def jattr(o):
    """JSON в атрибут data-*: компактно и с экранированием."""
    return html.escape(json.dumps(o, ensure_ascii=False, separators=(',', ':')), quote=True)


def num(v, d=1):
    if v is None:
        return None
    s = ('%.' + str(d) + 'f') % v
    return s.replace('.', ',')


NUMS_EN = {}


def pct(v):
    if v == 0:
        return '0%'
    return n(v, 2 if v < 0.1 else 1 if v < 10 else 0, '%')


def sgn(v, suffix='%'):
    """Изменение со знаком: +4,4% / −13,3% / 0%."""
    if round(v, 1) == 0:
        return '0' + suffix
    out = ('+' if v > 0 else '−') + num(abs(v), 1) + suffix
    if ',' in out:
        NUMS_EN[out] = out.replace(',', '.')
    return out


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
    'gcbcum': ('https://ourworldindata.org/grapher/cumulative-co-emissions', 'Global Carbon Budget: выбросы с 1750 года', 'Global Carbon Budget: emissions since 1750', 'Global Carbon Budget: ემისიები 1750 წლიდან'),
    'mix': ('https://ourworldindata.org/grapher/share-elec-by-source', 'Ember 2026: электричество по источникам', 'Ember 2026: electricity by source', 'Ember 2026: ელექტროენერგია წყაროების მიხედვით'),
    'comext': ('https://ec.europa.eu/eurostat/databrowser/view/ds-045409/default/table', 'Евростат: торговля ЕС, товар 3915 (отходы пластмасс)', 'Eurostat: EU trade, product 3915 (plastic waste)', 'ევროსტატი: ევროკავშირის ვაჭრობა, საქონელი 3915 (პლასტმასის ნარჩენები)'),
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


# названия стран (карточки) и регионы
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

out = []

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



# ═════════ данные и шаблоны для интерактивов ═════════
def wrow(k):
    d = DATA[k]
    return [d.get('terr24'), d.get('mix'), d.get('mix_y', 0), d.get('fs'), d.get('ewt'), d.get('ewd')]


WDATA = {k: wrow(k) for k in DATA if k != '_meta' and DATA[k].get('reg') and k in NAMES}
Wm = DATA['_meta']['world']
WDATA['WORLD'] = [None, Wm['mix'], 0, None, Wm['ewt'], Wm['ewd']]
OPTS = ''.join('<option value="%s">%s</option>' % (k, t(*C[k.lower()])) for k in sorted(WDATA, key=lambda k: NAMES[k][0] if k in NAMES else '') if k in NAMES)
ICONS = (
    '<svg class="icons" aria-hidden="true" focusable="false" width="0" height="0"><defs>'
    '<symbol id="ic0" viewBox="0 0 24 24"><rect x="7" y="2" width="10" height="20" rx="2"/><rect x="9" y="4.5" width="6" height="13" rx=".5" class="s"/></symbol>'
    '<symbol id="ic1" viewBox="0 0 24 24"><rect x="4" y="5" width="16" height="10" rx="1.2"/><rect x="5.6" y="6.5" width="12.8" height="7" class="s"/><path d="M2 17h20l-1.5 2.5h-17z"/></symbol>'
    '<symbol id="ic2" viewBox="0 0 24 24"><rect x="3" y="4" width="18" height="12" rx="1.2"/><rect x="4.6" y="5.6" width="14.8" height="8.8" class="s"/><path d="M10 16h4v3h3v1.5H7V19h3z"/></symbol>'
    '<symbol id="ic3" viewBox="0 0 24 24"><path d="M7 7h9l1.5 12a1.5 1.5 0 0 1-1.5 1.5H7A1.5 1.5 0 0 1 5.5 19z"/><path d="M8 4h7v3H8z"/><path d="M17 9.5c3 0 3 6 0 6" fill="none" stroke-width="1.8" class="k"/></symbol>'
    '<symbol id="ic4" viewBox="0 0 24 24"><rect x="6" y="2" width="12" height="20" rx="1.5"/><path d="M6.5 9.5h11" class="k" stroke-width="1.2"/><path d="M8.5 5v2.5M8.5 12v4" class="k" stroke-width="1.4"/></symbol>'
    '<symbol id="ic5" viewBox="0 0 24 24"><path d="M4 13a8 8 0 0 1 16 0v5a2 2 0 0 1-2 2h-1v-7h3M4 13v5a2 2 0 0 0 2 2h1v-7H4" /></symbol>'
    '</defs></svg>')
t('Выберите страну', 'Choose a country', 'აირჩიეთ ქვეყანა')
SEL_LABEL = t('Страна', 'Country', 'ქვეყანა')


def csel(sid, default):
    """Выбор страны: список подставляет app.js из шаблона #csel-tpl (без JS блок скрыт)."""
    return ('<label class="csel"><span>%s</span><i class="fl f-%s" aria-hidden="true"></i><select id="%s" data-def="%s">'
            '<option value="%s">%s</option></select></label>') % (SEL_LABEL, default.lower(), sid, default, default, t(*C[default.lower()]) if default != 'WORLD' else t('Весь мир', 'The whole world', 'მთელი მსოფლიო'))


def ival(ru, en, ka):
    """Строка для app.js: регистрируем перевод (T() в браузере) и ничего не выводим."""
    t(ru, en, ka)


MIXN = [('Уголь', 'Coal', 'ნახშირი'), ('Газ', 'Gas', 'გაზი'), ('Нефть', 'Oil', 'ნავთობი'), ('Атом', 'Nuclear', 'ატომი'),
        ('ГЭС', 'Hydro', 'ჰესი'), ('Солнце', 'Solar', 'მზე'), ('Ветер', 'Wind', 'ქარი'), ('Биоэнергия', 'Bioenergy', 'ბიოენერგია'), ('Прочие ВИЭ', 'Other renewables', 'სხვა განახლებადი')]
for x in MIXN:
    t(*x)
out[0] = out[0].replace('<div class="wrap">\n', '<div class="wrap">\n<div id="wdata" hidden data-j="%s"></div>\n<select id="csel-tpl" hidden aria-hidden="true" tabindex="-1">%s</select>\n%s\n' % (jattr(WDATA), OPTS, ICONS), 1)

# ═════════ полосы ═════════
def bars(items, unit, maxv, cls=''):
    rows = ''
    for code, v in items:
        if v is None:
            rows += '<div class="hb"><span class="hb-n">%s%s</span><span class="hb-t"></span><b class="hb-na">%s</b></div>\n' % (F(code), t(*C[code]), t('нет данных', 'no data', 'მონაცემები არ არის'))
        else:
            w = max(0.6, min(100, v / maxv * 100))
            rows += '<div class="hb"><span class="hb-n">%s%s</span><span class="hb-t"><i style="--w:%.1f%%"></i></span><b>%s</b></div>\n' % (F(code), t(*C[code]), w, pct(v) if unit == '%' else n(v, 1, unit))
    return '<div class="hbars %s">\n%s</div>\n' % (cls, rows)


def key(code):
    return 'EU' if code == 'eu' else code.upper()


def fbars(items):
    """Изменение (−/+) от центра: потери влево, рост вправо."""
    mx = max(abs(v) for c, v in items if v is not None)
    rows = ''
    for code, v in items:
        w = max(0.6, abs(v) / mx * 50)
        rows += ('<div class="hb fb"><span class="hb-n">%s%s</span><span class="hb-t"><i class="%s" style="--w:%.1f%%"></i></span><b class="%s">%s</b></div>\n') % (
            F(code), t(*C[code]), 'neg' if v < 0 else 'pos', w, 'down' if v < 0 else 'up', sgn(v))
    return '<div class="hbars fbars">\n%s</div>\n' % rows


def years(field, base):
    """Подпись «для X, Y — 2024», если у части карточек данные за другой год."""
    other = {}
    for c in ORDER:
        y = DATA[key(c)].get(field + '_y')
        if y and y != base:
            other.setdefault(y, []).append(c)
    return other


# ═════════ 2. КЛИМАТ И ЭНЕРГИЯ ═════════
low = sorted(((c, DATA[key(c)].get('lowc')) for c in ORDER), key=lambda x: -(x[1] or 0))
body = chead(('Тема 1 · Климат и энергия', 'Theme 1 · Climate and energy', 'თემა 1 · კლიმატი და ენერგია'),
             ('Чистое электричество — ещё не чистая страна', 'Clean electricity is not yet a clean country', 'სუფთა ელექტროენერგია ჯერ კიდევ არ ნიშნავს სუფთა ქვეყანას'),
             ('Доля электричества без угля, нефти и газа (возобновляемые источники и атом) почти ничего не говорит о том, что страна добывает, вывозит и сжигает в остальной экономике.',
              'The share of electricity made without coal, oil and gas (renewables and nuclear) says almost nothing about what a country extracts, exports and burns in the rest of its economy.',
              'ნახშირის, ნავთობისა და გაზის გარეშე (განახლებადი წყაროები და ატომი) წარმოებული ელექტროენერგიის წილი თითქმის არაფერს ამბობს იმაზე, თუ რას მოიპოვებს, აექსპორტებს და წვავს ქვეყანა ეკონომიკის დანარჩენ ნაწილში.'))
body += ('<div class="block"><div class="bh"><span class="tag t-show">Наглядно</span><h3>%s</h3><span class="muted small">%s</span></div>\n%s<p class="note">%s %s</p></div>\n') % (
    t('Доля чистого электричества, %', 'Share of clean electricity, %', 'სუფთა ელექტროენერგიის წილი, %'),
    t('2025 год; для ДР Конго, Ганы, Индонезии, Саудовской Аравии и ОАЭ — 2024', '2025; for DR Congo, Ghana, Indonesia, Saudi Arabia and the UAE, 2024', '2025 წელი; კდრ-ის, განის, ინდონეზიის, საუდის არაბეთისა და არაბთა საამიროებისთვის — 2024'),
    bars(low, '%', 100), t('Источник:', 'Source:', 'წყარო:'), src('ember'))

def mixrow(k):
    d = WDATA[k]
    nm = (F(k) + t(*C[k.lower()])) if k != 'WORLD' else t('Весь мир', 'The whole world', 'მთელი მსოფლიო')
    seg = ''.join('<i class="mx mx%d" style="--w:%s%%" title="%s"></i>' % (i, v, MIXN[i][0]) for i, v in enumerate(d[1]))
    return '<div class="mixr" data-k="%s"><span class="mixn">%s</span><span class="mixb">%s</span></div>' % (k, nm, seg)


QUICK = ['NOR', 'FRA', 'POL', 'ZAF', 'CHN', 'GEO', 'SAU', 'BRA']
body += ('<div class="block ix mixw"><div class="bh"><span class="tag t-ix">%s</span><h3>%s</h3><span class="muted small">%s</span></div>\n'
         '<div class="ixctl">%s<div class="quick">%s</div></div>\n<div class="mixrows">%s%s</div>\n<div class="mixlg">%s</div>\n<p class="note">%s %s</p></div>\n') % (
    t('Интерактив', 'Interactive', 'ინტერაქტივი'), t('Из чего электричество', 'What electricity is made from', 'რისგან მზადდება ელექტროენერგია'),
    t('Выберите страну и сравните с миром', 'Pick a country and compare it with the world', 'აირჩიეთ ქვეყანა და შეადარეთ მსოფლიოს'),
    csel('mix-sel', 'NOR'), ''.join('<button type="button" data-k="%s">%s%s</button>' % (k, F(k), t(*C[k.lower()])) for k in QUICK),
    mixrow('NOR'), mixrow('WORLD'),
    ''.join('<span><i class="mx mx%d"></i>%s</span>' % (i, t(*m)) for i, m in enumerate(MIXN)),
    t('2025 год, для части стран — 2022–2024. Наведите на полосу, чтобы увидеть долю. Источник:', '2025, for some countries 2022–2024. Hover over a bar to see the share. Source:', '2025 წელი, ზოგი ქვეყნისთვის — 2022–2024. მიიტანეთ კურსორი ზოლზე წილის სანახავად. წყარო:'), src('mix'))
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
             [('ГЭС и солнце', 'Hydro and solar', 'ჰესი და მზე'), ('Сети нет', 'No grid', 'ქსელი არ არის'), ('78% без света', '78% without power', '78% სინათლის გარეშე')],
             ('84% электричества ДР Конго дают гидростанции, остальное — солнце (2024), а выбросы — 0,04 т на человека. При этом около 78% жителей не подключены к электричеству, в сёлах — почти никто.',
              '84% of DR Congo’s electricity comes from hydropower and the rest from solar (2024), and emissions are 0.04 t per person. Yet about 78% of people are not connected to electricity, and in rural areas almost nobody is.',
              'კდრ-ის ელექტროენერგიის 84%-ს ჰიდროსადგურები იძლევა, დანარჩენს — მზე (2024), ემისიები კი 0,04 ტ-ია ერთ ადამიანზე. ამავდროულად, მცხოვრებთა დაახლოებით 78% ელექტროენერგიაზე მიერთებული არ არის, სოფლებში კი — თითქმის არავინ.'),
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
coal = sorted(((c, DATA[key(c)].get('coal')) for c in ORDER if (DATA[key(c)].get('coal') or 0) >= 1), key=lambda x: -x[1])
body += ('<div class="block"><div class="bh"><span class="tag t-show">Наглядно</span><h3>%s</h3><span class="muted small">%s</span></div>\n%s<p class="note">%s %s</p></div>\n') % (
    t('Доля угля в электричестве, %', 'Coal share of electricity, %', 'ნახშირის წილი ელექტროენერგიაში, %'),
    t('Страны раздела, где уголь даёт больше 1%; 2025 год, для Индонезии — 2024', 'Countries in the section where coal gives more than 1%; 2025, for Indonesia 2024', 'განყოფილების ქვეყნები, სადაც ნახშირი 1%-ზე მეტს იძლევა; 2025, ინდონეზიისთვის — 2024'),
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
out.append(section('strany-klimat', ('Климат', 'Climate', 'კლიმატი'), body))

# ═════════ 3. ЗАКОНЫ ═════════
tl = [
    ('2015', ('Великобритания: крупные компании обязаны ежегодно публиковать отчёт о мерах против рабства в цепочках поставок.', 'UK: large companies must publish an annual statement on steps against slavery in their supply chains.', 'დიდი ბრიტანეთი: მსხვილი კომპანიები ვალდებულნი არიან ყოველწლიურად გამოაქვეყნონ ანგარიში მიწოდების ჯაჭვებში მონობის წინააღმდეგ მიღებულ ზომებზე.')),
    ('2017', ('Франция: закон об «обязанности бдительности» — крупные компании составляют план проверки своих поставщиков.', 'France: the “duty of vigilance” law — large companies draw up a plan for checking their suppliers.', 'საფრანგეთი: „სიფხიზლის ვალდებულების“ კანონი — მსხვილი კომპანიები თავიანთი მომწოდებლების შემოწმების გეგმას ადგენენ.')),
    ('2019', ('Австралия: компании с выручкой от 100 млн австралийских долларов отчитываются о рисках рабства.', 'Australia: companies with revenue of A$100 million or more report on slavery risks.', 'ავსტრალია: 100 მლნ ავსტრალიურ დოლარზე მეტი შემოსავლის მქონე კომპანიები მონობის რისკებზე ანგარიშს აბარებენ.')),
    ('2021', ('ЕС: проверка «конфликтных минералов» — олова, тантала, вольфрама и золота — для импортёров.', 'EU: “conflict minerals” checks for importers of tin, tantalum, tungsten and gold.', 'ევროკავშირი: „კონფლიქტური მინერალების“ — კალის, ტანტალის, ვოლფრამისა და ოქროს — შემოწმება იმპორტიორებისთვის.')),
    ('2021', ('США: ввоз товаров из Синьцзяна запрещён, пока компания не докажет, что их сделали без принудительного труда.', 'USA: goods from Xinjiang are banned unless the company proves they were made without forced labour.', 'აშშ: სინძიანიდან საქონლის შემოტანა აკრძალულია, სანამ კომპანია არ დაამტკიცებს, რომ ისინი იძულებითი შრომის გარეშეა დამზადებული.')),
    ('2022', ('Норвегия: закон о прозрачности обязал крупные компании проверять поставщиков и отвечать на вопросы граждан.', 'Norway: the Transparency Act made large companies check suppliers and answer citizens’ questions.', 'ნორვეგია: გამჭვირვალობის კანონმა მსხვილ კომპანიებს მომწოდებლების შემოწმება და მოქალაქეების კითხვებზე პასუხი დაავალა.')),
    ('2023', ('Германия: закон о цепочках поставок обязал крупные компании искать нарушения у поставщиков.', 'Germany: the supply chain act made large companies look for abuses among their suppliers.', 'გერმანია: მიწოდების ჯაჭვის კანონმა მსხვილ კომპანიებს მომწოდებლებთან დარღვევების ძებნა დაავალა.')),
    ('2024', ('Канада: компании ежегодно отчитываются о рисках принудительного и детского труда.', 'Canada: companies report every year on forced and child labour risks.', 'კანადა: კომპანიები ყოველწლიურად აბარებენ ანგარიშს იძულებითი და ბავშვთა შრომის რისკებზე.')),
    ('2024', ('ЕС: директива о проверке цепочек поставок и регламент против принудительного труда (вступит в силу в декабре 2027 года).', 'EU: the supply-chain due diligence directive and the forced labour regulation (applies from December 2027).', 'ევროკავშირი: მიწოდების ჯაჭვის შემოწმების დირექტივა და რეგულაცია იძულებითი შრომის წინააღმდეგ (ძალაში შევა 2027 წლის დეკემბერში).')),
    ('2025', ('ЕС: проверку цепочек для батарей перенесли с 2025 на август 2027 года.', 'EU: supply-chain checks for batteries moved from 2025 to August 2027.', 'ევროკავშირი: ბატარეების ჯაჭვის შემოწმება 2025-დან 2027 წლის აგვისტოში გადაიტანეს.')),
    ('2026', ('ЕС: «Омнибус I» сузил директиву о цепочках и отложил её до июля 2029 года.', 'EU: “Omnibus I” narrowed the supply-chain directive and delayed it to July 2029.', 'ევროკავშირი: „ომნიბუს I“-მა ჯაჭვების დირექტივა შეავიწროვა და 2029 წლის ივლისამდე გადადო.')),
]
body = chead(('Тема 2 · Законы', 'Theme 2 · Laws', 'თემა 2 · კანონები'),
             ('Законы о цепочках: приняли, потом отложили', 'Supply-chain laws: passed, then postponed', 'ჯაჭვების კანონები: მიიღეს, შემდეგ გადადეს'),
             ('Законы, которые обязывают компании проверять поставщиков, есть у Норвегии, Германии, Франции и Евросоюза; США запрещают ввоз товаров, сделанных принудительным трудом. Великобритания, Канада и Австралия требуют только публичных отчётов. Остальные страны раздела действуют иначе: квотами, запретами на вывоз руды или климатическими законами.',
              'Norway, Germany, France and the EU have laws that make companies check their suppliers; the USA bans imports made with forced labour. The UK, Canada and Australia only require public reports. The other countries in the section act differently: with quotas, bans on exporting ore, or climate laws.',
              'კანონები, რომლებიც კომპანიებს მომწოდებლების შემოწმებას ავალდებულებს, აქვს ნორვეგიას, გერმანიას, საფრანგეთსა და ევროკავშირს; აშშ იძულებითი შრომით დამზადებული საქონლის შემოტანას კრძალავს. დიდი ბრიტანეთი, კანადა და ავსტრალია მხოლოდ საჯარო ანგარიშებს მოითხოვს. განყოფილების დანარჩენი ქვეყნები სხვაგვარად მოქმედებენ: კვოტებით, მადნის გატანის აკრძალვით ან კლიმატის კანონებით.'))
body += '<ol class="tl">\n' + ''.join('<li><span class="k">%s</span><p>%s</p></li>\n' % (y, t(*p)) for y, p in tl) + '</ol>\n'
body += '<p class="note">%s %s</p>\n' % (t('Тексты законов:', 'Legal texts:', 'კანონების ტექსტები:'), src('gbr_msa', 'fra_vig', 'aus_msa', 'cmr', 'uflpa', 'nor_tr', 'deu_lksg', 'can_s211', 'csddd', 'flr', 'batt', 'omni'))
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
body += fact(('Климат в законе и в обещаниях', 'Climate in law and in pledges', 'კლიმატი კანონში და დაპირებებში'),
             [('Обещание', 'Pledge', 'დაპირება'), ('Закон', 'Law', 'კანონი'), ('Обязанность', 'Obligation', 'ვალდებულება')],
             ('Нулевые выбросы записаны в законе в Германии и Швеции (к 2045 году), Дании, Франции, Великобритании, Японии, Южной Корее, Канаде, Австралии, Чили (к 2050-му), Турции (к 2053-му) и Нигерии (между 2050 и 2070 годами). У Китая, Индии, России, Индонезии, Саудовской Аравии, ОАЭ, Казахстана и Вьетнама это пока обещания в стратегиях.',
              'Net zero is written into law in Germany and Sweden (by 2045), Denmark, France, the UK, Japan, South Korea, Canada, Australia, Chile (by 2050), Türkiye (by 2053) and Nigeria (between 2050 and 2070). For China, India, Russia, Indonesia, Saudi Arabia, the UAE, Kazakhstan and Viet Nam these are still pledges in strategies.',
              'ნულოვანი ემისიები კანონშია ჩაწერილი გერმანიასა და შვედეთში (2045 წლისთვის), დანიაში, საფრანგეთში, დიდ ბრიტანეთში, იაპონიაში, სამხრეთ კორეაში, კანადაში, ავსტრალიაში, ჩილეში (2050-ისთვის), თურქეთში (2053-ისთვის) და ნიგერიაში (2050-დან 2070 წლამდე). ჩინეთის, ინდოეთის, რუსეთის, ინდონეზიის, საუდის არაბეთის, არაბთა საამიროების, ყაზახეთისა და ვიეტნამისთვის ეს ჯერ სტრატეგიებში ჩაწერილი დაპირებებია.'),
             ['deu_ksg', 'dnk', 'fra_lec', 'gbr_cca', 'jpn', 'kor', 'can_nz', 'aus_cca', 'chl', 'tur', 'nga', 'ind', 'rus', 'kaz'],
             ('Тексты законов и стратегий, поданных в ООН.', 'The texts of laws and of strategies filed with the UN.', 'კანონებისა და გაეროში წარდგენილი სტრატეგიების ტექსტები.'),
             ('Закон можно оспорить в суде, обещание — нет. Поэтому мы их разделяем.', 'A law can be enforced in court; a pledge cannot. That is why we keep them apart.', 'კანონის სასამართლოში დაცვა შეიძლება, დაპირებისა — არა. ამიტომ მათ ვმიჯნავთ.'))
body += '</div>\n'
out.append(section('strany-zakony', ('Законы', 'Laws', 'კანონები'), body))

# ═════════ 4. ОТХОДЫ ═════════
ew = sorted(((c, DATA[key(c)].get('ew')) for c in ORDER), key=lambda x: -(x[1] or 0))
co = sorted(((c, DATA[key(c)].get('coll')) for c in ORDER), key=lambda x: -(x[1] if x[1] is not None else -1))
body = chead(('Тема 3 · Отходы', 'Theme 3 · Waste', 'თემა 3 · ნარჩენები'),
             ('Больше всего выбрасывают те, кто лучше всех собирает', 'Those who throw away most also collect best', 'ყველაზე მეტს ისინი ყრიან, ვინც ყველაზე კარგად აგროვებს'),
             ('Электроотходы — старые телефоны, техника, кабели. Данные ООН за 2022 год: сколько килограммов приходится на человека и какую долю официально собрали и переработали.',
              'E-waste means old phones, appliances and cables. UN data for 2022: how many kilograms per person, and what share was formally collected and recycled.',
              'ელექტრონული ნარჩენები — ძველი ტელეფონები, ტექნიკა, კაბელები. გაეროს მონაცემები 2022 წლისთვის: რამდენი კილოგრამი მოდის ერთ ადამიანზე და რა წილი შეაგროვეს და გადაამუშავეს ოფიციალურად.'))
body += ('<div class="ticker" data-rate="%s"><span class="tk-l">%s</span><b class="tk-n" data-notr>0</b><span class="tk-u">%s</span></div>\n') % (
    round(62e9 / (365.25 * 86400), 2), t('Пока вы читаете эту главу, мир выбросил', 'While you have been reading this chapter, the world has thrown away', 'სანამ ამ თავს კითხულობთ, მსოფლიომ გადააგდო'),
    t('кг электроники', 'kg of electronics', 'კგ ელექტრონიკა'))
ival('Пока вы читаете эту главу', 'While you read this chapter', 'სანამ ამ თავს კითხულობთ')
# гора техники
body += ('<div class="block ix pilew"><div class="bh"><span class="tag t-ix">%s</span><h3>%s</h3><span class="muted small">%s</span></div>\n'
         '<div class="ixctl">%s<label class="fam"><span>%s</span><input type="number" id="pile-n" min="1" max="12" value="3" inputmode="numeric"></label></div>\n'
         '<p class="pile-t" aria-live="polite"></p><div class="pile" aria-hidden="true"></div>\n'
         '<div class="pile-lg"><span><svg class="pi ok"><use href="#ic0"></use></svg>%s</span><span><svg class="pi"><use href="#ic0"></use></svg>%s</span><span class="pile-scale"></span></div>\n'
         '<p class="note">%s %s</p></div>\n') % (
    t('Интерактив', 'Interactive', 'ინტერაქტივი'), t('Гора техники за год', 'A year’s pile of devices', 'ტექნიკის გროვა ერთ წელიწადში'),
    t('Один значок — один килограмм', 'One icon is one kilogram', 'ერთი ნიშანი — ერთი კილოგრამი'),
    csel('pile-sel', 'DEU'), t('Человек в семье', 'People in the household', 'ადამიანი ოჯახში'),
    t('собрано официально', 'formally collected', 'ოფიციალურად შეგროვებული'), t('неизвестно, куда делось', 'nobody knows where it went', 'უცნობია, სად წავიდა'),
    t('Средние килограммы на человека за 2022 год: сюда входит вся техника, от телефонов до холодильников. Значки условные. Источник:', 'Average kilograms per person in 2022: this covers all equipment, from phones to fridges. The icons are symbolic. Source:', 'საშუალო კილოგრამები ერთ ადამიანზე 2022 წელს: აქ შედის ყველა ტექნიკა, ტელეფონებიდან მაცივრებამდე. ნიშნები პირობითია. წყარო:'), src('gem'))
for x in (('Ваша семья из %n человек в стране «%c» за год выбрасывает около %k кг техники. Официально собирают %s кг, остальное — неизвестно где.',
           'A household of %n in %c throws away about %k kg of devices a year. %s kg is formally collected; the rest, nobody knows where.',
           '%n-კაციანი ოჯახი ქვეყანაში „%c“ წელიწადში დაახლოებით %k კგ ტექნიკას ყრის. ოფიციალურად %s კგ გროვდება, დანარჩენი — უცნობია სად.'),
          ('Один человек в стране «%c» за год выбрасывает около %k кг техники. Официально собирают %s кг, остальное — неизвестно где.',
           'One person in %c throws away about %k kg of devices a year. %s kg is formally collected; the rest, nobody knows where.',
           'ერთი ადამიანი ქვეყანაში „%c“ წელიწადში დაახლოებით %k კგ ტექნიკას ყრის. ოფიციალურად %s კგ გროვდება, დანარჩენი — უცნობია სად.'),
          ('В стране «%c» не ведут учёт собранных электроотходов: куда девается вся эта техника, неизвестно.',
           '%c keeps no record of collected e-waste: nobody knows where all these devices go.',
           'ქვეყანა „%c“ შეგროვებული ელექტრონული ნარჩენების აღრიცხვას არ აწარმოებს: სად მიდის მთელი ეს ტექნიკა, უცნობია.'),
          ('1 значок = %k кг', '1 icon = %k kg', '1 ნიშანი = %k კგ'), ('Для этой страны нет данных', 'No data for this country', 'ამ ქვეყნისთვის მონაცემები არ არის')):
    ival(*x)
body += '<div class="grid2 hb2">\n'
body += '<div class="block"><div class="bh"><span class="tag t-show">Наглядно</span><h3>%s</h3></div>\n%s</div>\n' % (t('Электроотходы, кг на человека', 'E-waste, kg per person', 'ელექტრონული ნარჩენები, კგ ერთ ადამიანზე'), bars(ew, '', 30))
body += '<div class="block"><div class="bh"><span class="tag t-show">Наглядно</span><h3>%s</h3></div>\n%s</div>\n' % (t('Собрано официально, %', 'Formally collected, %', 'ოფიციალურად შეგროვებული, %'), bars(co, '%', 100, 'hb-green'))
body += '</div>\n<p class="note"><span>%s</span> %s %s</p>\n' % (
    t('Для Евросоюза — данные по Европе в целом. «Нет данных» значит, что страна не ведёт официального учёта сбора.', 'For the EU, figures are for Europe as a whole. “No data” means the country keeps no official record of collection.', 'ევროკავშირისთვის — მონაცემები მთლიანად ევროპისთვის. „მონაცემები არ არის“ ნიშნავს, რომ ქვეყანა შეგროვების ოფიციალურ აღრიცხვას არ აწარმოებს.'),
    t('Источник:', 'Source:', 'წყარო:'), src('gem'))
body += ('<div class="block ix ewflow"><div class="bh"><span class="tag t-ix">%s</span><h3>%s</h3><span class="muted small">%s</span></div>\n'
         '<div class="ixctl">%s<div class="quick"><button type="button" data-k="WORLD">%s</button></div></div>\n'
         '<svg class="flowsvg" viewBox="0 0 640 260" role="img" aria-label="%s"></svg>\n<p class="note">%s %s</p></div>\n') % (
    t('Интерактив', 'Interactive', 'ინტერაქტივი'), t('Куда девается электроника', 'Where electronics end up', 'სად მიდის ელექტრონიკა'),
    t('2022 год, по данным ООН', '2022, UN data', '2022 წელი, გაეროს მონაცემებით'),
    csel('flow-sel', 'WORLD'), t('Весь мир', 'The whole world', 'მთელი მსოფლიო'),
    t('Схема: сколько электроотходов собрано официально и сколько пропало из учёта', 'Diagram: how much e-waste is formally collected and how much disappears from the records', 'სქემა: რამდენი ელექტრონული ნარჩენი შეგროვდა ოფიციალურად და რამდენი გაქრა აღრიცხვიდან'),
    t('«Неизвестно куда» значит: хранится дома, выброшено с мусором, сожжено, разобрано вручную или вывезено. Источник:', '“Nobody knows where” means kept at home, thrown out with rubbish, burnt, dismantled by hand or shipped abroad. Source:', '„უცნობია სად“ ნიშნავს: სახლში ინახება, ნაგავთან ერთად გადაყრილია, დამწვარია, ხელით დაშლილია ან გატანილია. წყარო:'), src('gem'))
for x in (('Выброшено', 'Thrown away', 'გადაყრილი'), ('Собрано и переработано официально', 'Formally collected and recycled', 'ოფიციალურად შეგროვებული და გადამუშავებული'),
          ('Неизвестно куда', 'Nobody knows where', 'უცნობია სად'), ('Учёт не ведётся', 'No records kept', 'აღრიცხვა არ წარმოებს'),
          ('тыс. т', 'thousand t', 'ათასი ტ'), ('млн т', 'million t', 'მლნ ტ')):
    ival(*x)
# пластик ЕС: стрелки от Нидерландов (главные порты вывоза) к странам назначения
T25 = PLAST['total']['2025']
top = [p for p in PLAST['top'] if p['i'] in CENT][:10]
ox, oy = CENT['NLD']
xs = [CENT[p['i']][0] for p in top] + [ox]
ys = [CENT[p['i']][1] for p in top] + [oy]
pad = 26
vb = (min(xs) - pad, min(ys) - pad, max(xs) - min(xs) + 2 * pad, max(ys) - min(ys) + 2 * pad)
arrows, labels = '', ''
for n_, p in enumerate(top):
    x, y = CENT[p['i']]
    mx, my = (ox + x) / 2, (oy + y) / 2 - (abs(x - ox) * 0.18 + 6)
    w = 0.6 + 9 * (p['t25'] / top[0]['t25']) ** 0.8
    oecd = p['i'] in ('TUR', 'GBR', 'CHE', 'USA')
    arrows += '<path class="pa%s" d="M%.1f %.1fQ%.1f %.1f %.1f %.1f" style="--sw:%.2f;--dl:%dms"></path>' % ('' if oecd else ' nono', ox, oy, mx, my, x, y, w, n_ * 120)
    arrows += '<circle class="pd%s" cx="%.1f" cy="%.1f" r="2.2"></circle>' % ('' if oecd else ' nono', x, y)
plist = ''.join('<li%s>%s<span>%s</span><b>%s</b><em>%s</em></li>' % (
    '' if p['i'] in ('TUR', 'GBR', 'CHE', 'USA') else ' class="nono"', F(p['i']), t(*C[p['i'].lower()]),
    n(p['t25'] / 1000, 0, ''), pct(p['t25'] / T25 * 100)) for p in top)
non = sum(p['t25'] for p in PLAST['top'] if p['i'] not in ('TUR', 'GBR', 'CHE', 'USA'))
body += ('<div class="block ix plast"><div class="bh"><span class="tag t-ix">%s</span><h3>%s</h3><span class="muted small">%s</span></div>\n'
         '<div class="plgrid"><svg class="plsvg" viewBox="%.1f %.1f %.1f %.1f" role="img" aria-label="%s"><g class="pm-base"></g><g class="pm-ar">%s</g>'
         '<circle class="po" cx="%.1f" cy="%.1f" r="3.6"></circle></svg>\n'
         '<div><ol class="plist">%s</ol><p class="pl-k"><span><i class="ok"></i>%s</span><span><i class="nono"></i>%s</span></p></div></div>\n'
         '<p class="note">%s %s</p></div>\n') % (
    t('Интерактив', 'Interactive', 'ინტერაქტივი'), t('Куда ЕС везёт пластиковые отходы', 'Where the EU ships its plastic waste', 'სად აგზავნის ევროკავშირი პლასტმასის ნარჩენებს'),
    t('Вывоз за пределы ЕС в 2025 году, тыс. т', 'Exports outside the EU in 2025, thousand t', 'გატანა ევროკავშირის გარეთ 2025 წელს, ათასი ტ'),
    vb[0], vb[1], vb[2], vb[3], t('Карта: стрелки от ЕС к странам, куда вывозят пластиковые отходы', 'Map: arrows from the EU to the countries receiving its plastic waste', 'რუკა: ისრები ევროკავშირიდან იმ ქვეყნებისკენ, სადაც პლასტმასის ნარჩენები გააქვთ'),
    arrows, ox, oy, plist,
    t('страна ОЭСР: вывоз разрешён', 'OECD country: exports allowed', 'ორგანიზაციის წევრი: გატანა ნებადართულია'),
    t('вне ОЭСР: с 21 ноября 2026 года запрещено', 'outside the OECD: banned from 21 November 2026', 'ორგანიზაციის გარეთ: 2026 წლის 21 ნოემბრიდან აკრძალულია'),
    t(*[x.replace('%P', pct(non / T25 * 100)).replace('%T', n(T25 / 1e6, 2, '') if i_ != 1 else n(T25 / 1e6, 2, '').replace(',', '.')) for i_, x in enumerate((
        'Всего за пределы ЕС вывезено %T млн т. Не меньше %P из них ушло в страны вне ОЭСР — туда с 21 ноября 2026 года вывоз запрещён. Документ Совета ЕС даёт для Турции чуть другую оценку: 510 000 т, 36%. Источники:',
        'In total %T million t left the EU. At least %P of it went to countries outside the OECD, where exports have been banned since 21 November 2026. A Council of the EU document gives a slightly different figure for Türkiye: 510,000 t, 36%. Sources:',
        'ევროკავშირის გარეთ სულ %T მლნ ტ გავიდა. აქედან არანაკლებ %P ორგანიზაციის არაწევრ ქვეყნებში წავიდა — იქ გატანა 2026 წლის 21 ნოემბრიდან აკრძალულია. ევროკავშირის საბჭოს დოკუმენტი თურქეთისთვის ოდნავ განსხვავებულ შეფასებას იძლევა: 510 000 ტ, 36%. წყაროები:'))]),
    src('comext', 'ship', 'tur_pl'))
body += '<div class="grid2">\n'
body += fact(('Половина мира не знает, куда девается его электроника', 'Half the world does not know where its electronics go', 'მსოფლიოს ნახევარმა არ იცის, სად მიდის მისი ელექტრონიკა'),
             [('Старая техника', 'Old devices', 'ძველი ტექნიკა'), ('Учёта нет', 'No records', 'აღრიცხვა არ არის'), ('Сжигание и свалки', 'Burning and dumps', 'წვა და ნაგავსაყრელები')],
             ('Данные о собранных электроотходах есть только у 84 из 193 стран, закон об электроотходах — у 81. В разделе учёта нет у ДР Конго, Ганы, Нигерии, Индонезии, Вьетнама, Саудовской Аравии, Грузии и Армении. Индия официально собирает 1,4%, Бразилия и Чили — по 3%, Россия — 6%. Остальное, по оценке ООН, разбирают вручную, сжигают или выбрасывают.',
              'Only 84 of 193 countries have data on collected e-waste, and 81 have an e-waste law. In this section, DR Congo, Ghana, Nigeria, Indonesia, Viet Nam, Saudi Arabia, Georgia and Armenia keep no records. India formally collects 1.4%, Brazil and Chile 3% each, Russia 6%. The rest, the UN estimates, is dismantled by hand, burnt or dumped.',
              'შეგროვებულ ელექტრონულ ნარჩენებზე მონაცემები 193 ქვეყნიდან მხოლოდ 84-ს აქვს, ელექტრონული ნარჩენების კანონი კი — 81-ს. განყოფილებაში აღრიცხვა არ აქვს კდრ-ს, განას, ნიგერიას, ინდონეზიას, ვიეტნამს, საუდის არაბეთს, საქართველოსა და სომხეთს. ინდოეთი ოფიციალურად 1,4%-ს აგროვებს, ბრაზილია და ჩილე — 3%-ს, რუსეთი — 6%-ს. დანარჩენს, გაეროს შეფასებით, ხელით შლიან, წვავენ ან ყრიან.'),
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
body += ('<div class="block ix sq"><div class="bh"><span class="tag t-ix">%s</span><h3>%s</h3><span class="muted small">%s</span></div>\n'
         '<div class="ixctl">%s<div class="quick">%s</div></div>\n'
         '<div class="sqgrid"><svg class="sqsvg" viewBox="0 0 300 300" role="img" aria-label="%s"><rect class="sq0" x="20" y="20" width="260" height="260"></rect>'
         '<rect class="sq1" x="20" y="20" width="260" height="260"></rect><text class="sqy" x="150" y="160" text-anchor="middle" data-notr>2025</text></svg>\n'
         '<div class="sqtxt" aria-live="polite"></div></div>\n<p class="note">%s %s</p></div>\n') % (
    t('Интерактив', 'Interactive', 'ინტერაქტივი'), t('Тающий лес', 'The melting forest', 'დნობადი ტყე'),
    t('Площадь квадрата = площадь лесов страны', 'The square’s area is the country’s forest area', 'კვადრატის ფართობი = ქვეყნის ტყის ფართობი'),
    csel('sq-sel', 'BRA'), ''.join('<button type="button" data-k="%s">%s%s</button>' % (k, F(k), t(*C[k.lower()])) for k in ['BRA', 'COD', 'NGA', 'IDN', 'CHN', 'VNM', 'RUS', 'GEO']),
    t('Квадрат лесов страны: пунктир — 2000 год, заливка — выбранный год', 'Square of the country’s forest: dashed line for 2000, fill for the chosen year', 'ქვეყნის ტყის კვადრატი: წყვეტილი ხაზი — 2000 წელი, შევსება — არჩეული წელი'),
    t('Пунктир — лес в 2000 году, заливка — по годам до 2025-го. Футбольное поле — 105 × 68 м (0,714 га). Источник:', 'Dashed line: forest in 2000; fill: year by year to 2025. A football pitch is 105 × 68 m (0.714 ha). Source:', 'წყვეტილი ხაზი — ტყე 2000 წელს, შევსება — წლების მიხედვით 2025-მდე. საფეხბურთო მოედანი — 105 × 68 მ (0,714 ჰა). წყარო:'), src('fao'))
for x in (('С 2000 по 2025 год лесов стало меньше на %a млн га (%p).', 'From 2000 to 2025 forest area fell by %a million ha (%p).', '2000-დან 2025 წლამდე ტყის ფართობი %a მლნ ჰა-ით შემცირდა (%p).'),
          ('С 2000 по 2025 год лесов стало больше на %a млн га (%p).', 'From 2000 to 2025 forest area grew by %a million ha (%p).', '2000-დან 2025 წლამდე ტყის ფართობი %a მლნ ჰა-ით გაიზარდა (%p).'),
          ('Это в среднем %f футбольных полей в день.', 'That is on average %f football pitches a day.', 'ეს საშუალოდ დღეში %f საფეხბურთო მოედანია.'),
          ('Площадь лесов почти не изменилась.', 'Forest area has barely changed.', 'ტყის ფართობი თითქმის არ შეცვლილა.'),
          ('Лес в 2025 году: %a млн га.', 'Forest in 2025: %a million ha.', 'ტყე 2025 წელს: %a მლნ ჰა.'),
          ('Лес в 2025 году: %a тыс. га.', 'Forest in 2025: %a thousand ha.', 'ტყე 2025 წელს: %a ათასი ჰა.')):
    ival(*x)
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

# ═════════ 6. СТРАНЫ: ТАБЛИЦА И КАРТОЧКИ ═════════
LAW = {  # нулевые выбросы: (ru, en, ka, сортировочный ключ)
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


def acell(v):
    """Доступ к свету: 99,8% не округляем до 100%."""
    if v is None or v >= 100 or v < 10:
        return pcell('acc', v)
    return '<td data-m="acc" data-v="%s">%s</td>' % (v, n(v, 1, '%'))


def row(code, card):
    d = DATA[key(code)]
    reg = d.get('reg')
    if card:
        lw, chn = LAW[code], CHAIN.get(code, ('Нет', 'No', 'არა', 3))
        name = '%s<a href="#c-%s">%s</a>' % (F(code), code, t(*C[code]))
        laws = '<td data-v="%d">%s</td><td data-v="%d">%s</td>' % (lw[3], t(*lw[:3]), chn[3], t(*chn[:3]))
    else:
        name = F(code) + t(*C[code])
        laws = '<td data-v="9">—</td><td data-v="9">—</td>'
    fv = d.get('for')
    fcell = ('<td data-m="for" data-v="%s">%s</td>' % (fv, sgn(fv))) if fv is not None else cell('for', None)
    return ('<tr data-i="%s" data-r="%s"%s%s><th scope="row" data-v="%s">%s</th><td data-v="%s">%s</td>%s%s%s%s%s%s%s%s%s%s</tr>\n') % (
        key(code), reg, '' if card else ' class="more" hidden', ' data-c="1"' if card else '',
        html.escape(C[code][0]), name, reg, t(*REG[reg]),
        cell('terr', d.get('terr')), cell('cons', d.get('cons')), pcell('cumsh', d.get('cumsh')),
        pcell('lowc', d.get('lowc')), pcell('coal', d.get('coal')), acell(d.get('acc')), fcell,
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
            ('Больше всех выбросов в истории: 23% всего CO₂ с 1750 года. 14,5 т на человека — втрое больше среднего, а с импортом 15,8 т. 27 января 2026 года США вышли из Парижского соглашения.', 'The most emissions in history: 23% of all CO₂ since 1750. 14.5 t per person, three times the average, and 15.8 t with imports. On 27 January 2026 the USA left the Paris Agreement.', 'ისტორიაში ყველაზე მეტი ემისია: მთელი CO₂-ის 23% 1750 წლიდან. 14,5 ტ ერთ ადამიანზე — საშუალოზე სამჯერ მეტი, იმპორტით კი 15,8 ტ. 2026 წლის 27 იანვარს აშშ პარიზის შეთანხმებიდან გავიდა.'), ['uflpa', 'paris', 'gcbcum']),
    'eu': (('Цель −90% к 2040 году записана в законе (2026). С 21 ноября 2026 года запрещён вывоз пластиковых отходов в страны вне ОЭСР.', 'The −90% target for 2040 is in law (2026). From 21 November 2026, plastic waste exports to non-OECD countries are banned.', '2040 წლისთვის −90%-იანი მიზანი კანონშია (2026). 2026 წლის 21 ნოემბრიდან პლასტმასის ნარჩენების გატანა ორგანიზაციის არაწევრ ქვეყნებში აკრძალულია.'),
           ('Закон о проверке цепочек сузили и отложили до 2029 года, проверку батарей — до 2027-го. С импортом след на 35% больше выбросов внутри ЕС.', 'The supply-chain law was narrowed and delayed to 2029, battery checks to 2027. With imports, the footprint is 35% above emissions inside the EU.', 'ჯაჭვების შემოწმების კანონი შეავიწროვეს და 2029-მდე გადადეს, ბატარეებისა — 2027-მდე. იმპორტით კვალი ევროკავშირის შიდა ემისიებზე 35%-ით მეტია.'), ['clim', 'omni', 'batt', 'ship']),
    'ind': (('2,2 т на человека — меньше половины среднего по миру. Цель нулевых выбросов к 2070 году.', '2.2 t per person, less than half the world average. A net zero target for 2070.', '2,2 ტ ერთ ადამიანზე — მსოფლიო საშუალოს ნახევარზე ნაკლები. ნულოვანი ემისიების მიზანი 2070 წლისთვის.'),
            ('Только 27% электричества без ископаемого топлива. Официально собирают 1,4% электроотходов.', 'Only 27% of electricity without fossil fuels. 1.4% of e-waste formally collected.', 'ელექტროენერგიის მხოლოდ 27% წიაღისეული საწვავის გარეშე. ელექტრონული ნარჩენების 1,4% გროვდება ოფიციალურად.'), ['ind', 'gem']),
    'cod': (('84% электричества от ГЭС, остальное — солнце; 0,04 т CO₂ на человека. С октября 2025 года вывоз кобальта ограничен квотами.', '84% of electricity from hydro, the rest solar; 0.04 t of CO₂ per person. Since October 2025, cobalt exports are capped by quotas.', 'ელექტროენერგიის 84% ჰესებიდან, დანარჩენი მზიდან; 0,04 ტ CO₂ ერთ ადამიანზე. 2025 წლის ოქტომბრიდან კობალტის გატანა კვოტებით შეზღუდულია.'),
            ('Около 78% жителей без электричества. Кобальт для батарей всего мира добывают в том числе дети. Учёта электроотходов нет.', 'About 78% of people lack electricity. Cobalt for the world’s batteries is mined, among others, by children. No e-waste records.', 'მცხოვრებთა დაახლოებით 78% ელექტროენერგიის გარეშეა. მსოფლიოს ბატარეებისთვის კობალტს სხვებთან ერთად ბავშვებიც მოიპოვებენ. ელექტრონული ნარჩენების აღრიცხვა არ არის.'), ['cod_el', 'cod_q']),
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
            ('12,3 т на человека — в 2,6 раза больше среднего. 6,5% всех выбросов мира с 1750 года — третье место. Собирают 6% электроотходов. Стратегия во многом опирается на поглощение CO₂ лесами.', '12.3 t per person, 2.6 times the average. 6.5% of all the world’s emissions since 1750, third place. 6% of e-waste collected. The strategy relies heavily on forests absorbing CO₂.', '12,3 ტ ერთ ადამიანზე — საშუალოზე 2,6-ჯერ მეტი. მსოფლიოს ყველა ემისიის 6,5% 1750 წლიდან — მესამე ადგილი. ელექტრონული ნარჩენების 6% გროვდება. სტრატეგია დიდწილად ტყეების მიერ CO₂-ის შთანთქმას ეყრდნობა.'), ['rus', 'gem', 'gcbcum']),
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
            ('У 37,5% жителей нет электричества. Лесов с 2000 года стало меньше на 16%. Учёта собранных электроотходов нет.', '37.5% of people have no electricity. Forest area down 16% since 2000. No record of collected e-waste.', 'მცხოვრებთა 37,5%-ს ელექტროენერგია არ აქვს. ტყის ფართობი 2000 წლიდან 16%-ით შემცირდა. შეგროვებული ელექტრონული ნარჩენების აღრიცხვა არ არის.'), ['nga', 'wb', 'fao']),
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
            ('Чистые источники дают 6% электричества, остальное — газ и нефть. 9,3 т на человека — вдвое больше среднего. Парижское соглашение подписал в 2016 году, но так и не ратифицировал.', 'Clean sources give 6% of electricity; the rest is gas and oil. 9.3 t per person, twice the average. Signed the Paris Agreement in 2016 but never ratified it.', 'სუფთა წყაროები ელექტროენერგიის 6%-ს იძლევა, დანარჩენი გაზი და ნავთობია. 9,3 ტ ერთ ადამიანზე — საშუალოზე ორჯერ მეტი. პარიზის შეთანხმებას 2016 წელს მოაწერა ხელი, მაგრამ არ მოახდინა მისი რატიფიცირება.'), ['irn_paris', 'ember', 'gcb']),
}
cards = ''
for code in ORDER:
    good, back, keys = CARDS[code]
    reg = DATA[key(code)]['reg']
    cards += ('<article class="card ccard" id="c-%s"><div class="top"><span class="gtag">%s</span></div><h3>%s%s</h3>\n'
              '<dl class="gb"><div><dt>%s</dt><dd>%s</dd></div><div><dt>%s</dt><dd>%s</dd></div></dl>\n<p class="csrc">%s</p></article>\n') % (
        code, t(*REG[reg]), F(code, True), t(*C[code]), t('Что делает', 'What it does', 'რას აკეთებს'), t(*good), t('Что за этим стоит', 'What lies behind it', 'რა დგას ამის მიღმა'), t(*back), src(*keys))
body += '<div class="ccards">\n%s</div>\n' % cards
out.append(section('strany-karty', ('Все страны', 'All countries', 'ყველა ქვეყანა'), body))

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
    (('Всемирный банк: доступ к электричеству', 'World Bank: electricity access', 'მსოფლიო ბანკი: ელექტროენერგიაზე წვდომა'), ('Всемирный банк, отчёт по цели ООН № 7', 'World Bank, UN Goal 7 tracking report', 'მსოფლიო ბანკი, გაეროს მე-7 მიზნის ანგარიში'), 5,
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
    (('Законы отстают от обещаний', 'Laws lag behind pledges', 'კანონები დაპირებებს ჩამორჩება'), ('Закон, обязывающий проверять поставщиков, есть лишь у Норвегии, Германии, Франции и ЕС, и ЕС в 2025–2026 годах свой отложил.', 'Only Norway, Germany, France and the EU have laws requiring supplier checks, and the EU postponed its own in 2025–2026.', 'მომწოდებლების შემოწმების სავალდებულო კანონი მხოლოდ ნორვეგიას, გერმანიას, საფრანგეთსა და ევროკავშირს აქვს, ევროკავშირმა კი თავისი 2025–2026 წლებში გადადო.')),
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
MROWS = [('terr', ('Дома', 'At home', 'სახლში'), ('т CO₂ на человека', 't CO₂ per person', 'ტ CO₂ ერთ ადამიანზე'), 'strany-klimat'),
         ('cons', ('В покупках', 'In purchases', 'შენაძენებში'), ('т CO₂ с учётом импорта', 't CO₂ counting imports', 'ტ CO₂ იმპორტის გათვალისწინებით'), 'strany-perenos'),
         ('cumsh', ('В истории', 'In history', 'ისტორიაში'), ('всех выбросов мира с 1750 года', 'of all the world’s emissions since 1750', 'მსოფლიოს ყველა ემისიისა 1750 წლიდან'), 'strany-perenos'),
         ('lowc', ('Электричество', 'Electricity', 'ელექტროენერგია'), ('без угля, нефти и газа', 'without coal, oil and gas', 'ნახშირის, ნავთობისა და გაზის გარეშე'), 'strany-klimat'),
         ('acc', ('Свет в домах', 'Power at home', 'სინათლე სახლებში'), ('жителей с электричеством', 'of people with electricity', 'მცხოვრებთა ელექტროენერგიით'), 'strany-klimat'),
         ('for', ('Леса', 'Forests', 'ტყეები'), ('изменение с 2000 года', 'change since 2000', 'ცვლილება 2000 წლიდან'), 'strany-lesa'),
         ('ew', ('Отходы', 'Waste', 'ნარჩენები'), ('кг электроники на человека в год', 'kg of electronics per person a year', 'კგ ელექტრონიკა ერთ ადამიანზე წელიწადში'), 'strany-othody'),
         ('coll', ('Сбор отходов', 'Waste collected', 'ნარჩენების შეგროვება'), ('электроотходов собрано официально', 'of e-waste formally collected', 'ელექტრონული ნარჩენებისა ოფიციალურად შეგროვებული'), 'strany-othody')]
WV = {'terr': Wm['terr'], 'cons': Wm['terr'], 'cumsh': None, 'lowc': Wm['lowc'], 'acc': Wm['acc'], 'for': Wm['for'], 'ew': 7.8, 'coll': 22.3}
mrows = ''.join('<a class="mine-r" href="#%s" data-m="%s" data-w="%s"><span class="mine-k">%s</span><b class="mine-v">—</b><span class="mine-d">%s</span><span class="mine-c"></span></a>' % (
    ch, m, '' if WV[m] is None else WV[m], t(*k), t(*d)) for m, k, d, ch in MROWS)
body += ('<div class="block ix mycty"><div class="bh"><span class="tag t-ix">%s</span><h3>%s</h3><span class="muted small">%s</span></div>\n'
         '<div class="ixctl">%s</div>\n<div class="mine-h" aria-live="polite"></div><div class="mine-g">%s</div>\n<p class="note">%s</p></div>\n') % (
    t('Интерактив', 'Interactive', 'ინტერაქტივი'), t('Ваша страна в восьми строках', 'Your country in eight lines', 'თქვენი ქვეყანა რვა სტრიქონში'),
    t('Выберите страну: все цифры раздела в одном месте', 'Pick a country: all of the section’s figures in one place', 'აირჩიეთ ქვეყანა: განყოფილების ყველა ციფრი ერთ ადგილას'),
    csel('mine-sel', 'WORLD'), mrows,
    t('Сравнение — со средним по миру. Нажмите на строку, чтобы открыть главу. Источники — в главе «Источники».', 'Compared with the world average. Tap a line to open its chapter. Sources are in the Sources chapter.', 'შედარება — მსოფლიო საშუალოსთან. დააჭირეთ სტრიქონს, რომ თავი გახსნათ. წყაროები — თავში „წყაროები“.'))
for x in (('мир: %w', 'world: %w', 'მსოფლიო: %w'), ('выше среднего', 'above average', 'საშუალოზე მეტი'), ('ниже среднего', 'below average', 'საშუალოზე ნაკლები'),
          ('около среднего', 'about average', 'დაახლოებით საშუალო'), ('учёт не ведётся', 'no records kept', 'აღრიცხვა არ წარმოებს'),
          ('Выберите страну вверху', 'Choose a country above', 'აირჩიეთ ქვეყანა ზემოთ'), ('Подробная карточка →', 'Detailed card →', 'დაწვრილებითი ბარათი →')):
    ival(*x)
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
    ('src-eco', ('Климат и энергия', 'Climate and energy', 'კლიმატი და ენერგია'), ('Выбросы, электричество, налоги', 'Emissions, electricity, taxes', 'ემისიები, ელექტროენერგია, გადასახადები'), ['gcb', 'gcbc', 'gcbcum', 'ember', 'coal', 'wb', 'chn', 'swe_tax', 'cri', 'nor_ev', 'nor_oil', 'cod_el', 'arm', 'cop28', 'cop30']),
    ('src-people', ('Законы и цели', 'Laws and targets', 'კანონები და მიზნები'), ('Тексты законов и стратегий', 'Texts of laws and strategies', 'კანონებისა და სტრატეგიების ტექსტები'), ['csddd', 'omni', 'clim', 'batt', 'flr', 'cmr', 'uflpa', 'nor_tr', 'deu_ksg', 'deu_kvbg', 'deu_lksg', 'fra_lec', 'fra_vig', 'gbr_cca', 'gbr_msa', 'jpn', 'kor', 'can_nz', 'can_s211', 'aus_cca', 'aus_msa', 'mex', 'zaf', 'nga', 'paris', 'irn_paris', 'dnk', 'chl', 'tur', 'ind', 'rus', 'kaz', 'vnm', 'qat', 'sau', 'are']),
    ('src-mining', ('Сырьё и леса', 'Raw materials and forests', 'ნედლეული და ტყეები'), ('Кобальт, никель, экспорт, площадь лесов', 'Cobalt, nickel, exports, forest area', 'კობალტი, ნიკელი, ექსპორტი, ტყის ფართობი'), ['cod_q', 'idn_ban', 'usgs_ni', 'aze', 'cop29', 'fao']),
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
