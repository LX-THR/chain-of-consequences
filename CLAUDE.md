# Chain of Consequences

Сайт о том, что стоит за смартфоном: добыча, детский и принудительный труд,
экология. Языки RU / EN / KA. Две сборки из одних исходников:

- артефакт claude.ai: https://claude.ai/artifact/5NYUcMYqPFDsQWJxmsgini
  (публичный по ссылке; публикация `dist/cena-ekrana.html` с этим `url`);
- сайт https://chain-of-consequences.chain-of-consequences.workers.dev
  (Cloudflare Workers, `npm run deploy`; сборка `dist/site/`, см. README.md).
- репозиторий (приватный): https://github.com/LX-THR/chain-of-consequences, ветка main.

## Где что лежит (правь только src/)

| Файл | Что там |
|---|---|
| `src/body.html` | разметка: шапка, настройки, 10 глав `<section class="view" id=…>` |
| `src/style.css` | весь CSS: токены `:root`, тёмная тема, эффекты, scroll-анимации |
| `src/app.js` | скрипт: язык, тема, роутер `show()`, `markDread`, исследования `STUDIES` (RU) |
| `src/i18n/en.json`, `ka.json` | переводы, ключ = нормализованная русская строка, по строке на фразу |
| `src/i18n/nums-*.json`, `studies-*.json` | форматы чисел, переводы 16 исследований |
| `src/head.html` | title, meta referrer, `<noscript>`-стили (артефакт) |
| `src/project.json` | контакт для сообщений об ошибках (пусто — строки нет) |
| `src/templates/topic.html` | шаблон новой темы с подписью Pure Radical и инструкцией |
| `src/site/` | `site.json` (домен, описание), `static/` (favicon) |
| `assets/brand/` | логотип Pure Radical (знак SVG, favicon); знак вставлен в `body.html` как `<symbol id="pr-mark">` |
| `assets/fonts/` | woff2 (OFL) + `fonts.json`; встраиваются base64 при сборке |
| `dist/` | результат сборки, не править, в git не входит |

Главы: glavnaya, telefon, dobycha, lyudi, kompanii, ekologia, budushchee,
proverka, vyvod, istochniki.

## Правила

- Меняешь русский текст → поменяй ключ в `en.json` и `ka.json` (иначе фраза
  останется по-русски). `data-notr` исключает узел из перевода.
- Словари читать через `has()`; настройки из `localStorage` — через белый список `pick()`.
- Внешние ссылки только https, `rel="noopener noreferrer"`; `innerHTML` только с `esc()`.
- Никаких внешних ресурсов (CSP сайта: `default-src 'none'`, скрипт по sha256).
  Инлайн-обработчики (`onclick=`) запрещены CSP — только `addEventListener`.
- Артефакт: файл без `<html>/<head>/<body>`, их добавляет хостинг.

## Команды

```bash
sh tools/check.sh                 # сборка обеих версий, node --check, аудит безопасности
python3 -I tools/check_links.py   # живы ли ссылки на источники (403 = защита от ботов)
python3 -I tools/serve.py         # dist/site на http://127.0.0.1:8766 с заголовками из _headers
```
Регрессия: 19 `.dread`, 16 исследований, 0 кириллицы в EN/KA, нет горизонтальной
прокрутки на 375px, нет нарушений CSP в консоли. Встроить сайт во фрейм нельзя
(frame-ancestors) — проверки в iframe не работают, проверять перезагрузкой.

`tools/patches/` — одноразовые скрипты прошлых правок, для истории.

## Логотип Pure Radical (компания-автор)

Связка над заголовком главной (`.maker`), строка в подвале (`.foot-maker`),
подпись темы `.pr-sig` (знак + «Раздел N · …», в каждой теме) и блок «О проекте»
(`.about`) в конце «Источников».
Брендбук: один сплошной цвет (`--pr-ink`: #0B0B0C светлая / #F4F2EE тёмная), без
теней и эффектов; знак ≈ 1,7 высоты заглавных, отступ 0,5 высоты знака; знак
< 24 px — без названия. Светлая тема: «PURE RADICAL» Space Grotesk 500, 0.22em;
тёмная: «Pure Radical» Cormorant Garamond 600, 0.02em (шрифты урезаны до этих букв).
