"""Глава «Отходы (счётчик, гора техники, поток, пластик ЕС)»."""
from .core import *  # noqa: F401,F403 — общие помощники, данные, out
from .widgets import *  # noqa: F401,F403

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
