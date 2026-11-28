"""Одноразово: «своё и привезённое» — оба показателя за один год (2024)."""
import json
import sys

gen, data, t24 = sys.argv[1:4]
d = json.load(open(data, encoding='utf-8'))
for k, v in json.load(open(t24)).items():
    d[k]['terr24'] = v
d['_meta']['terr24'] = 'Global Carbon Budget 2026, 2024 (для сравнения со следом потребления)'
json.dump(d, open(data, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

s = open(gen, encoding='utf-8').read()
R = [
    ("pairs = [(c, DATA[key(c)]['terr'], DATA[key(c)].get('cons')) for c, g in ORDER]", "pairs = [(c, DATA[key(c)]['terr24'], DATA[key(c)].get('cons')) for c, g in ORDER]"),
    ("('т на датчанина с учётом импорта — вдвое больше, чем выбросы внутри Дании', 'tonnes per Dane counting imports — twice the emissions inside Denmark', 'ტონა ერთ დანიელზე იმპორტის გათვალისწინებით — ორჯერ მეტი, ვიდრე დანიის შიგნით')",
     "('т на датчанина с учётом импорта — на 77% больше, чем выбросы внутри Дании (2024)', 'tonnes per Dane counting imports — 77% more than the emissions inside Denmark (2024)', 'ტონა ერთ დანიელზე იმპორტის გათვალისწინებით — 77%-ით მეტი, ვიდრე დანიის შიგნით (2024)')"),
    ("('Дания: 4,1 т дома и 8,0 т с покупками', 'Denmark: 4.1 t at home, 8.0 t with purchases', 'დანია: 4,1 ტ სახლში და 8,0 ტ შენაძენებით')",
     "('Дания: 4,5 т дома и 8,0 т с покупками', 'Denmark: 4.5 t at home, 8.0 t with purchases', 'დანია: 4,5 ტ სახლში და 8,0 ტ შენაძენებით')"),
    ("('След ×2', 'Footprint ×2', 'კვალი ×2')", "('След +77%', 'Footprint +77%', 'კვალი +77%')"),
    ("('Внутри Дании выбрасывается 4,1 т CO₂ на человека, а с учётом товаров, сделанных для датчан за границей, — 8,0 т. Похожий разрыв у Швеции (+59%), Коста-Рики (+60%) и Евросоюза в целом (+35%).',\n"
     "              'Inside Denmark, emissions are 4.1 t of CO₂ per person; counting goods made abroad for Danes, they are 8.0 t. Sweden (+59%), Costa Rica (+60%) and the EU as a whole (+35%) show similar gaps.',\n"
     "              'დანიის შიგნით ერთ ადამიანზე 4,1 ტ CO₂ გამოიყოფა, ხოლო საზღვარგარეთ დანიელებისთვის დამზადებული საქონლის გათვალისწინებით — 8,0 ტ. მსგავსი სხვაობაა შვედეთში (+59%), კოსტა-რიკასა (+60%) და მთლიანად ევროკავშირში (+35%).')",
     "('В 2024 году внутри Дании выбрасывалось 4,5 т CO₂ на человека, а с учётом товаров, сделанных для датчан за границей, — 8,0 т. Похожий разрыв у Коста-Рики (+62%), Швеции (+58%) и Евросоюза в целом (+35%).',\n"
     "              'In 2024, emissions inside Denmark were 4.5 t of CO₂ per person; counting goods made abroad for Danes, they were 8.0 t. Costa Rica (+62%), Sweden (+58%) and the EU as a whole (+35%) show similar gaps.',\n"
     "              '2024 წელს დანიის შიგნით ერთ ადამიანზე 4,5 ტ CO₂ გამოიყოფოდა, ხოლო საზღვარგარეთ დანიელებისთვის დამზადებული საქონლის გათვალისწინებით — 8,0 ტ. მსგავსი სხვაობაა კოსტა-რიკაში (+62%), შვედეთსა (+58%) და მთლიანად ევროკავშირში (+35%).')"),
    ("('У Китая след потребления на 13% меньше выбросов внутри страны, у России — на 18%, у Индии — на 16%.", "('У Китая след потребления на 12% меньше выбросов внутри страны, у России — на 18%, у Индии — на 16%."),
    ("'China’s consumption footprint is 13% below its domestic emissions, Russia’s 18% and India’s 16%.", "'China’s consumption footprint is 12% below its domestic emissions, Russia’s 18% and India’s 16%."),
    ("'ჩინეთის მოხმარების კვალი ქვეყნის შიდა ემისიებზე 13%-ით ნაკლებია,", "'ჩინეთის მოხმარების კვალი ქვეყნის შიდა ემისიებზე 12%-ით ნაკლებია,"),
    ("('С учётом импорта след на 59% больше выбросов внутри страны.", "('С учётом импорта след на 58% больше выбросов внутри страны."),
    ("'Counting imports, the footprint is 59% above domestic emissions.", "'Counting imports, the footprint is 58% above domestic emissions."),
    ("'იმპორტის გათვალისწინებით კვალი შიდა ემისიებზე 59%-ით მეტია.", "'იმპორტის გათვალისწინებით კვალი შიდა ემისიებზე 58%-ით მეტია."),
    ("С учётом импорта след на 60% выше выбросов внутри страны.", "С учётом импорта след на 62% выше выбросов внутри страны."),
    ("Counting imports, the footprint is 60% above domestic emissions.", "Counting imports, the footprint is 62% above domestic emissions."),
    ("იმპორტის გათვალისწინებით კვალი შიდა ემისიებზე 60%-ით მაღალია.", "იმპორტის გათვალისწინებით კვალი შიდა ემისიებზე 62%-ით მაღალია."),
    ("('Самый большой разрыв в разделе: 4,1 т дома и 8,0 т с учётом импорта. 22,3 кг электроотходов на человека.', 'The biggest gap in the section: 4.1 t at home and 8.0 t counting imports. 22.3 kg of e-waste per person.', 'ყველაზე დიდი სხვაობა განყოფილებაში: 4,1 ტ სახლში და 8,0 ტ იმპორტით. 22,3 კგ ელექტრონული ნარჩენი ერთ ადამიანზე.')",
     "('Самый большой разрыв в разделе: 4,5 т дома и 8,0 т с учётом импорта (2024). 22,3 кг электроотходов на человека.', 'The biggest gap in the section: 4.5 t at home and 8.0 t counting imports (2024). 22.3 kg of e-waste per person.', 'ყველაზე დიდი სხვაობა განყოფილებაში: 4,5 ტ სახლში და 8,0 ტ იმპორტით (2024). 22,3 კგ ელექტრონული ნარჩენი ერთ ადამიანზე.')"),
    ("След потребления на 13% меньше выбросов внутри страны: часть их — ради экспорта.", "След потребления на 12% меньше выбросов внутри страны: часть их — ради экспорта."),
    ("The consumption footprint is 13% below domestic emissions: part of them is for exports.", "The consumption footprint is 12% below domestic emissions: part of them is for exports."),
    ("მოხმარების კვალი შიდა ემისიებზე 13%-ით ნაკლებია: მათი ნაწილი ექსპორტისთვისაა.", "მოხმარების კვალი შიდა ემისიებზე 12%-ით ნაკლებია: მათი ნაწილი ექსპორტისთვისაა."),
    ("С импортом след на 29% больше выбросов внутри страны.", "С импортом след на 26% больше выбросов внутри страны."),
    ("With imports, the footprint is 29% above domestic emissions.", "With imports, the footprint is 26% above domestic emissions."),
    ("იმპორტით კვალი შიდა ემისიებზე 29%-ით მეტია.", "იმპორტით კვალი შიდა ემისიებზე 26%-ით მეტია."),
    ("('Товары с чужими выбросами едут обратно: у Дании след с ними вдвое больше.', 'Goods carrying other countries’ emissions come back in: with them, Denmark’s footprint doubles.', 'სხვისი ემისიების მქონე საქონელი უკან ბრუნდება: მათთან ერთად დანიის კვალი ორმაგდება.')",
     "('Товары с чужими выбросами едут обратно: у Дании след с ними почти вдвое больше.', 'Goods carrying other countries’ emissions come back in: with them, Denmark’s footprint nearly doubles.', 'სხვისი ემისიების მქონე საქონელი უკან ბრუნდება: მათთან ერთად დანიის კვალი თითქმის ორმაგდება.')"),
]
for a, b in R:
    if s.count(a) != 1:
        raise SystemExit('не найдено ровно один раз: ' + a[:80] + ' (%d)' % s.count(a))
    s = s.replace(a, b)
open(gen, 'w', encoding='utf-8').write(s)
print('замен:', len(R))
