"""Глава «Леса (тающий лес)»."""
from .core import *  # noqa: F401,F403 — общие помощники, данные, out
from .widgets import *  # noqa: F401,F403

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
