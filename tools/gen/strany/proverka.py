"""Глава «Проверка источников»."""
from .core import *  # noqa: F401,F403 — общие помощники, данные, out
from .widgets import *  # noqa: F401,F403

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
