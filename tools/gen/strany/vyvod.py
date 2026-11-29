"""Глава «Вывод (ваша страна в восьми строках)»."""
from .core import *  # noqa: F401,F403 — общие помощники, данные, out
from .widgets import *  # noqa: F401,F403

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
