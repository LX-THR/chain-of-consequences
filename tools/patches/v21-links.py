"""Одноразово: исправленные адреса источников раздела «Страны»."""
import sys

gen = sys.argv[1]
s = open(gen, encoding='utf-8').read()
R = [
    ("'https://www.government.se/government-policy/swedens-carbon-tax/'", "'https://government.se/carbontax'"),
    ("oecd-environmental-performance-reviews-costa-rica-2023_b60596af/full-report/component-8.html", "oecd-environmental-performance-reviews-costa-rica-2023_ec94fd4e-en/full-report/component-8.html"),
    ("Есть закон, по которому за электроотходы отвечает производитель. С 2023 года — кандидат в ЕС.'", "Есть закон, по которому за электроотходы отвечает производитель.'"),
    ("A law makes producers responsible for e-waste. An EU candidate since 2023.'", "A law makes producers responsible for e-waste.'"),
    ("არსებობს კანონი, რომლითაც ელექტრონულ ნარჩენებზე მწარმოებელი აგებს პასუხს. 2023 წლიდან — ევროკავშირის კანდიდატი.'", "არსებობს კანონი, რომლითაც ელექტრონულ ნარჩენებზე მწარმოებელი აგებს პასუხს.'"),
    ("['gem', 'geo', 'ember']),", "['gem', 'ember']),"),
    ("['cod_q', 'idn_ban', 'usgs_ni', 'aze', 'cop29', 'geo']", "['cod_q', 'idn_ban', 'usgs_ni', 'aze', 'cop29']"),
]
for a, b in R:
    if s.count(a) != 1:
        raise SystemExit('не найдено ровно один раз: %s (%d)' % (a[:70], s.count(a)))
    s = s.replace(a, b)
open(gen, 'w', encoding='utf-8').write(s)
print('замен:', len(R))
