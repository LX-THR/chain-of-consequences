"""Одноразово: «Страны» v23 — флаги и интерактивы (из чего свет, гора техники, поток отходов,
счётчик, пластик ЕС, гонка выбросов, тающий лес, своя страна).

Запуск: python3 -I tools/patches/v23-interactive.py tools/patches/make_strany.py
"""
import sys

gen = sys.argv[1]
s = open(gen, encoding='utf-8').read()


def rep(a, b, cnt=1):
    global s
    if s.count(a) != cnt:
        raise SystemExit('не найдено %d раз (%d): %s' % (cnt, s.count(a), a[:90]))
    s = s.replace(a, b)


# ── данные для интерактивов ──
rep("""PRESETS = json.load(open(os.path.join(ROOT, 'assets', 'map-presets.json'), encoding='utf-8'))""",
    """PRESETS = json.load(open(os.path.join(ROOT, 'assets', 'map-presets.json'), encoding='utf-8'))
CENT = json.load(open(os.path.join(ROOT, 'assets', 'map-centroids.json'), encoding='utf-8'))
RACE = json.load(open(os.path.join(ROOT, 'assets', 'race.json'), encoding='utf-8'))
PLAST = json.load(open(os.path.join(ROOT, 'assets', 'eu-plastic.json'), encoding='utf-8'))


def F(code, lg=False):
    \"\"\"Флаг страны (спрайт из src/parts/flags.css).\"\"\"
    return '<i class="fl f-%s%s" aria-hidden="true"></i>' % (code.lower(), ' fl-lg' if lg else '')


def jattr(o):
    \"\"\"JSON в атрибут data-*: компактно и с экранированием.\"\"\"
    return html.escape(json.dumps(o, ensure_ascii=False, separators=(',', ':')), quote=True)""")

# ── флаги в полосах, таблице и карточках ──
rep("""            rows += '<div class="hb"><span class="hb-n">%s</span><span class="hb-t"></span><b class="hb-na">%s</b></div>\\n' % (t(*C[code]),""",
    """            rows += '<div class="hb"><span class="hb-n">%s%s</span><span class="hb-t"></span><b class="hb-na">%s</b></div>\\n' % (F(code), t(*C[code]),""")
rep("""            rows += '<div class="hb"><span class="hb-n">%s</span><span class="hb-t"><i style="--w:%.1f%%"></i></span><b>%s</b></div>\\n' % (t(*C[code]), w,""",
    """            rows += '<div class="hb"><span class="hb-n">%s%s</span><span class="hb-t"><i style="--w:%.1f%%"></i></span><b>%s</b></div>\\n' % (F(code), t(*C[code]), w,""")
rep("""        rows += ('<div class="hb fb"><span class="hb-n">%s</span>""", """        rows += ('<div class="hb fb"><span class="hb-n">%s%s</span>""")
rep("""            t(*C[code]), 'neg' if v < 0 else 'pos', w,""", """            F(code), t(*C[code]), 'neg' if v < 0 else 'pos', w,""")
rep("""    rows += ('<div class="db"><span class="db-n">%s</span>""", """    rows += ('<div class="db"><span class="db-n">%s%s</span>""")
rep("""             '<b class="%s">%s%d%%</b></div>\\n') % (t(*C[c]),""", """             '<b class="%s">%s%d%%</b></div>\\n') % (F(c), t(*C[c]),""")
rep("""        name = '<a href="#c-%s">%s</a>' % (code, t(*C[code]))""", """        name = '%s<a href="#c-%s">%s</a>' % (F(code), code, t(*C[code]))""")
rep("""        name = t(*C[code])""", """        name = F(code) + t(*C[code])""")
rep("""    cards += ('<article class="card ccard" id="c-%s"><div class="top"><span class="gtag">%s</span></div><h3>%s</h3>\\n'""",
    """    cards += ('<article class="card ccard" id="c-%s"><div class="top"><span class="gtag">%s</span></div><h3>%s%s</h3>\\n'""")
rep("""        code, t(*REG[reg]), t(*C[code]), t('Что делает'""", """        code, t(*REG[reg]), F(code, True), t(*C[code]), t('Что делает'""")

# ── ДР Конго: по Ember 2024 — 84% ГЭС и 16% солнце ──
rep("""    ('80%', ('жителей ДР Конго без электричества, хотя всё её электричество от ГЭС', 'of people in DR Congo lack electricity, though all of its power is hydro', 'კდრ-ის მცხოვრებთა ელექტროენერგიის გარეშეა, თუმცა მთელი მისი ელექტროენერგია ჰესებიდანაა'), 'cod_el'),""",
    """    ('78%', ('жителей ДР Конго без электричества, хотя всё её электричество — от воды и солнца', 'of people in DR Congo lack electricity, though all of its power comes from water and sun', 'კდრ-ის მცხოვრებთა ელექტროენერგიის გარეშეა, თუმცა მთელი მისი ელექტროენერგია წყლიდან და მზიდანაა'), 'cod_el'),""")
rep("""             ('Почти всё электричество ДР Конго дают гидростанции, а выбросы — 0,04 т на человека. При этом около 80% жителей не подключены к электричеству, в сёлах — почти никто.',
              'Almost all of DR Congo’s electricity comes from hydropower, and emissions are 0.04 t per person. Yet about 80% of people are not connected to electricity, and in rural areas almost nobody is.',
              'კდრ-ის თითქმის მთელ ელექტროენერგიას ჰიდროსადგურები იძლევა, ემისიები კი 0,04 ტ-ია ერთ ადამიანზე. ამავდროულად, მცხოვრებთა დაახლოებით 80% ელექტროენერგიაზე მიერთებული არ არის, სოფლებში კი — თითქმის არავინ.'),""",
    """             ('84% электричества ДР Конго дают гидростанции, остальное — солнце (2024), а выбросы — 0,04 т на человека. При этом около 78% жителей не подключены к электричеству, в сёлах — почти никто.',
              '84% of DR Congo’s electricity comes from hydropower and the rest from solar (2024), and emissions are 0.04 t per person. Yet about 78% of people are not connected to electricity, and in rural areas almost nobody is.',
              'კდრ-ის ელექტროენერგიის 84%-ს ჰიდროსადგურები იძლევა, დანარჩენს — მზე (2024), ემისიები კი 0,04 ტ-ია ერთ ადამიანზე. ამავდროულად, მცხოვრებთა დაახლოებით 78% ელექტროენერგიაზე მიერთებული არ არის, სოფლებში კი — თითქმის არავინ.'),""")
rep("""[('ГЭС', 'Hydro', 'ჰესი'), ('Сети нет', 'No grid', 'ქსელი არ არის'), ('80% без света', '80% without power', '80% სინათლის გარეშე')]""",
    """[('ГЭС и солнце', 'Hydro and solar', 'ჰესი და მზე'), ('Сети нет', 'No grid', 'ქსელი არ არის'), ('78% без света', '78% without power', '78% სინათლის გარეშე')]""")
rep("""    'cod': (('Почти всё электричество от ГЭС, 0,04 т CO₂ на человека. С октября 2025 года вывоз кобальта ограничен квотами.', 'Almost all electricity from hydro, 0.04 t of CO₂ per person. Since October 2025, cobalt exports are capped by quotas.', 'თითქმის მთელი ელექტროენერგია ჰესებიდან, 0,04 ტ CO₂ ერთ ადამიანზე. 2025 წლის ოქტომბრიდან კობალტის გატანა კვოტებით შეზღუდულია.'),""",
    """    'cod': (('84% электричества от ГЭС, остальное — солнце; 0,04 т CO₂ на человека. С октября 2025 года вывоз кобальта ограничен квотами.', '84% of electricity from hydro, the rest solar; 0.04 t of CO₂ per person. Since October 2025, cobalt exports are capped by quotas.', 'ელექტროენერგიის 84% ჰესებიდან, დანარჩენი მზიდან; 0,04 ტ CO₂ ერთ ადამიანზე. 2025 წლის ოქტომბრიდან კობალტის გატანა კვოტებით შეზღუდულია.'),""")
rep("""            ('Около 80% жителей без электричества.""", """            ('Около 78% жителей без электричества.""")
rep("""'About 80% of people lack electricity.""", """'About 78% of people lack electricity.""")
rep("""'მცხოვრებთა დაახლოებით 80% ელექტროენერგიის გარეშეა.""", """'მცხოვრებთა დაახლოებით 78% ელექტროენერგიის გარეშეა.""")

# ── общий блок: данные, шаблон списка стран, значки ──
COMMON = r'''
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
'''
rep("""# ═════════ полосы ═════════""", COMMON + """
# ═════════ полосы ═════════""")

# overview: данные и шаблон в первой главе (она всегда в DOM)
rep("""out.append(section('strany', ('Обзор', 'Overview', 'მიმოხილვა'), body, hidden=False))""",
    """out.append(section('strany', ('Обзор', 'Overview', 'მიმოხილვა'), body, hidden=False))""")

# ── Климат: из чего электричество ──
MIX = r'''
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
'''
rep("""body += '<div class="grid2">\\n'
body += fact(('Норвегия: электромобили дома, нефть на экспорт'""", MIX + """body += '<div class="grid2">\\n'
body += fact(('Норвегия: электромобили дома, нефть на экспорт'""")
rep("""    'coal': ('https://ourworldindata.org/grapher/share-electricity-coal',""",
    """    'mix': ('https://ourworldindata.org/grapher/share-elec-by-source', 'Ember 2026: электричество по источникам', 'Ember 2026: electricity by source', 'Ember 2026: ელექტროენერგია წყაროების მიხედვით'),
    'comext': ('https://ec.europa.eu/eurostat/databrowser/view/ds-045409/default/table', 'Евростат: торговля ЕС, товар 3915 (отходы пластмасс)', 'Eurostat: EU trade, product 3915 (plastic waste)', 'ევროსტატი: ევროკავშირის ვაჭრობა, საქონელი 3915 (პლასტმასის ნარჩენები)'),
    'coal': ('https://ourworldindata.org/grapher/share-electricity-coal',""")

# ── Отходы: счётчик, гора, поток, пластик ──
WASTE = r'''body += ('<div class="ticker" data-rate="%s"><span class="tk-l">%s</span><b class="tk-n" data-notr>0</b><span class="tk-u">%s</span></div>\n') % (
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
'''
rep("""body += '<div class="grid2 hb2">\\n'""", WASTE + """body += '<div class="grid2 hb2">\\n'""")

FLOW = r'''body += ('<div class="block ix ewflow"><div class="bh"><span class="tag t-ix">%s</span><h3>%s</h3><span class="muted small">%s</span></div>\n'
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
'''
rep("""    t('Источник:', 'Source:', 'წყარო:'), src('gem'))
body += '<div class="grid2">\\n'
body += fact(('Половина мира не знает""", """    t('Источник:', 'Source:', 'წყარო:'), src('gem'))
""" + FLOW + """body += '<div class="grid2">\\n'
body += fact(('Половина мира не знает""")

# ── Перенос: гонка выбросов ──
RACE_B = r'''race = {'y0': RACE['years'][0], 'w': RACE['world'], 's': RACE['s']}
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
'''
rep("""body += '<div class="grid2">\\n'
body += fact(('Долг, который копился 275 лет'""", RACE_B + """body += '<div class="grid2">\\n'
body += fact(('Долг, который копился 275 лет'""")

# ── Леса: тающий квадрат ──
SQ = r'''body += ('<div class="block ix sq"><div class="bh"><span class="tag t-ix">%s</span><h3>%s</h3><span class="muted small">%s</span></div>\n'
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
'''
rep("""body += '<div class="grid2">\\n'
body += fact(('Бразилия: минус 75 млн гектаров'""", SQ + """body += '<div class="grid2">\\n'
body += fact(('Бразилия: минус 75 млн гектаров'""")

# ── Вывод: ваша страна ──
MINE = r'''MROWS = [('terr', ('Дома', 'At home', 'სახლში'), ('т CO₂ на человека', 't CO₂ per person', 'ტ CO₂ ერთ ადამიანზე'), 'strany-klimat'),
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
'''
rep("""body += ('<div class="vbox">""", MINE + """body += ('<div class="vbox">""")

open(gen, 'w', encoding='utf-8').write(s)
print('готово')
