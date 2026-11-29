"""Глава «Климат и энергия (в т. ч. «Из чего электричество»)»."""
from .core import *  # noqa: F401,F403 — общие помощники, данные, out
from .widgets import *  # noqa: F401,F403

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
