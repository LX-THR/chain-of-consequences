# Chain of Consequences

Сайт о том, что стоит за привычными вещами. Раздел 1 «Смартфон» (добыча, труд,
экология), раздел 2 «Страны» (17 стран: климат, законы, отходы, «чистота за счёт
других»). Языки RU / EN / KA. Две сборки из одних исходников:

- артефакт claude.ai: https://claude.ai/artifact/5NYUcMYqPFDsQWJxmsgini
  (публичный по ссылке; публикация `dist/cena-ekrana.html` с этим `url`);
- сайт https://chain-of-consequences.chain-of-consequences.workers.dev
  (Cloudflare Workers, `npm run deploy`; сборка `dist/site/`, см. README.md).
- репозиторий (приватный): https://github.com/LX-THR/chain-of-consequences, ветка main.

## Где что лежит (правь только src/)

| Файл | Что там |
|---|---|
| `src/body.html` | разметка: шапка, меню глав обоих разделов, главная, 10 глав «Смартфона» |
| `src/sections/strany.html` | раздел «Страны», 9 глав `strany-*`; подключается в body через `<!--@include …-->` |
| `src/parts/map-strany.svg` | карта (Natural Earth 110m, Equal Earth); генерирует `tools/patches/make_map.py` |
| `src/style.css` | весь CSS; блок «раздел «Страны»» в конце файла |
| `src/app.js` | язык, тема, роутер `show()` (разделы по `data-section`, якоря `#c-xxx` внутри глав), таблица стран, `markDread`, `STUDIES` (RU) |
| `src/i18n/en.json`, `ka.json` | переводы, ключ = нормализованная русская строка, по строке на фразу |
| `src/i18n/nums-*.json`, `studies-*.json` | форматы чисел (EN: точка вместо запятой), переводы исследований «Смартфона» |
| `src/head.html` | title, meta referrer, `<noscript>`-стили (артефакт) |
| `src/project.json` | контакт для сообщений об ошибках (пусто — строки нет) |
| `src/templates/topic.html` | шаблон новой темы с подписью Pure Radical и инструкцией |
| `src/site/` | `site.json` (домен, описание), `static/` (favicon, иконки) |
| `assets/strany-data.json` | цифры 17 стран: выбросы (GCB 2026), чистое электричество (Ember), электроотходы (GEM 2024) |
| `assets/brand/`, `assets/fonts/` | логотип Pure Radical; шрифты woff2 + `fonts.json` (встраиваются base64) |
| `dist/` | результат сборки, не править, в git не входит |

Главы «Смартфона»: glavnaya (главная), telefon, dobycha, lyudi, kompanii,
ekologia, budushchee, proverka, vyvod, istochniki. «Страны»: strany, strany-klimat,
strany-zakony, strany-othody, strany-perenos, strany-karty, strany-proverka,
strany-vyvod, strany-istochniki. Новый раздел = свой `data-section`, своё меню
`<nav class="subnav" data-sec="…">` и ссылка `data-nav-sec` в шапке.

## Правила

- Меняешь русский текст → поменяй ключ в `en.json` и `ka.json` (иначе фраза
  останется по-русски). Две фразы подряд без тега склеиваются в один текстовый
  узел — оборачивай в `<span>`. `data-notr` исключает узел из перевода.
- Числа с запятой в отдельных узлах (таблица, полосы) — добавь в `nums-en.json`.
- «Страны»: только официальные источники (международные организации, правительства,
  научные базы); СМИ не цитируем. Сравнение «своё/привезённое» — оба значения за один год.
- Словари читать через `has()`; настройки из `localStorage` — через белый список `pick()`.
- Внешние ссылки только https, `rel="noopener noreferrer"`; `innerHTML` только с `esc()`
  (включая подписи из словаря: `esc(T(...))`).
- Никаких внешних ресурсов (CSP сайта: `default-src 'none'`, скрипт по sha256).
  Инлайн-обработчики (`onclick=`) запрещены CSP — только `addEventListener`.
- Артефакт: файл без `<html>/<head>/<body>`, их добавляет хостинг.
- Ключ Cloudflare — только в `.env` (в git не входит), образец `.env.example`.

## Команды

```bash
sh tools/check.sh                 # сборка обеих версий, node --check, аудит безопасности
python3 -I tools/check_links.py   # живы ли ссылки (403 = защита от ботов, проверять в браузере)
python3 -I tools/serve.py         # dist/site на http://127.0.0.1:8766 с заголовками из _headers
```
Регрессия: 19 глав; `.dread` RU 21 / EN 19 / KA 21; 16 исследований «Смартфона» и
8 в «Странах»; 0 кириллицы в EN/KA (текст, aria-label, title, data-title); нет
горизонтальной прокрутки на 375px; карта → карточка (`#c-dnk`); сортировка таблицы;
нет нарушений CSP. Встроить сайт во фрейм нельзя (frame-ancestors) — проверять
перезагрузкой, не через iframe.

`tools/patches/` — одноразовые скрипты прошлых правок, для истории
(`make_strany.py` сгенерировал раздел «Страны» и его переводы).

## Логотип Pure Radical (компания-автор)

Связка над заголовком главной (`.maker`), строка в подвале (`.foot-maker`),
подпись темы `.pr-sig` (знак + «Раздел N · …», в каждой теме) и блок «О проекте»
(`.about`) в конце «Источников».
Брендбук: один сплошной цвет (`--pr-ink`: #0B0B0C светлая / #F4F2EE тёмная), без
теней и эффектов; знак ≈ 1,7 высоты заглавных, отступ 0,5 высоты знака; знак
< 24 px — без названия. Светлая тема: «PURE RADICAL» Space Grotesk 500, 0.22em;
тёмная: «Pure Radical» Cormorant Garamond 600, 0.02em (шрифты урезаны до этих букв).
