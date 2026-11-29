# tools/gen — генераторы данных

В сборке (`tools/build.py`) не участвуют. Нужны, чтобы обновить цифры, карту, флаги
или текст раздела «Страны». Результат каждого скрипта лежит в git, поэтому для обычной
сборки ничего запускать не нужно.

Исходные выгрузки (CSV, PDF, TopoJSON) в репозиторий не входят: они большие и
скачиваются заново. Каждое скачивание — только из официальных баз. Складывайте файлы в
отдельную пустую папку, а Python запускайте с `-I`.

| Скрипт | Что делает | Вход | Выход |
|---|---|---|---|
| `make_world.py` | цифры всех стран | CSV Our World in Data (см. ниже), `gem.txt`, `elec.csv` | `assets/world-data.json` |
| `make_names.js` | названия стран RU/EN/KA (CLDR из Node) | `assets/world-data.json` | `assets/world-names.json` |
| `make_map.py` | карта Equal Earth, рамки приближения, центры стран | `countries-50m.json` (world-atlas 2.0.2) | `src/parts/map-strany.svg`, `assets/map-presets.json`, `assets/map-centroids.json` |
| `make_flags.py` | спрайт флагов WebP в CSS | папка `package` из flag-icons 7.2.3 | `src/parts/flags.css` |
| `make_race.py` | ряды для «гонки выбросов» | `cumulative-co-emissions.csv` | `assets/race.json` |
| `make_plastic.py` | вывоз пластика ЕС по странам | ответ Comext (JSON) | `assets/eu-plastic.json` |
| `make_strany.py` | разметка раздела «Страны» и переводы | всё из `assets/` | `src/sections/strany.html`, `src/i18n/*.json` |
| `clean_dicts.py` | удаляет из словарей фразы, которых больше нет | `src/` | `src/i18n/en.json`, `ka.json` |

Порядок полного обновления: `make_world` → `make_names` → `make_map` → `make_flags`
→ `make_race`, `make_plastic` → `make_strany` → `clean_dicts` → `sh tools/check.sh`.

## Откуда скачивать

Графики Our World in Data: `https://ourworldindata.org/grapher/<имя>.csv?v=1&csvType=full&useColumnShortNames=false`
- `co-emissions-per-capita`, `consumption-co2-per-capita`, `cumulative-co-emissions` — Global Carbon Budget;
- `share-electricity-low-carbon`, `share-electricity-coal`, `share-elec-by-source` — Ember;
- `share-of-the-population-with-access-to-electricity` — Всемирный банк;
- `forest-area-km` — ФАО ООН (FRA 2025).

Остальное:
- Global E-waste Monitor 2024 (ООН): https://ewastemonitor.info/wp-content/uploads/2024/03/GEM_2024_18-03_web_page_per_page_web.pdf → `pdftotext -layout` → `gem.txt` (таблица A2.4);
- контуры: https://cdn.jsdelivr.net/npm/world-atlas@2.0.2/countries-50m.json;
- флаги: https://registry.npmjs.org/flag-icons/-/flag-icons-7.2.3.tgz (MIT);
- Евростат Comext: адрес запроса записан в начале `make_plastic.py`.

Нужны `python3`, `node`, `rsvg-convert`, `magick`, `pdftotext` и `/usr/share/iso-codes`.
