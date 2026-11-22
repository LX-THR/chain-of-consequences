# Chain of Consequences

Одностраничный сайт о том, что стоит за смартфоном: добыча, детский и
принудительный труд, экология. Языки RU / EN / KA. Опубликован как артефакт:
https://claude.ai/artifact/5NYUcMYqPFDsQWJxmsgini (публикация с того же
`file_path` = `cena-ekrana.html` обновляет эту ссылку).

## Не читать файл целиком

`cena-ekrana.html` ≈ 700 КБ, ~1550 строк, часть строк гигантские.
Только `grep -n`, `sed -n 'A,Bp' | cut -c1-300`, точечные Python-правки.

| Строки (≈) | Что там |
|---|---|
| 1–9 | `<title>`, meta referrer, `<noscript>`-стили |
| 10–21 | **base64-шрифты** (не открывать; менять через `tools/embed_fonts.py`) |
| 22–567 | основной CSS: токены `:root`, тёмная тема, эффекты, `@supports` scroll-анимации |
| 571–620 | шапка, выбор языка, панель настроек (`#gear`) |
| 622–1255 | `<main>`: 10 глав `<section class="view" id=… data-view=…>` |
| 1259–1553 | скрипт: `DICTS` (1272, одна строка), `NUMS` (1273), `STUDIES` (1373), `STUDIES_EN/KA` (1391–1392, одна строка каждая), `markDread`, роутер `show()` |

Главы: glavnaya, telefon, dobycha, lyudi, kompanii, ekologia, budushchee,
proverka, vyvod, istochniki.

## Как устроено

- Перевод: русский текст в разметке, `DICTS.en/ka` по нормализованной русской
  строке; меняешь русский текст — меняй ключи в обоих словарях. `data-notr`
  исключает узел из перевода. Язык в `localStorage['pd-lang']`, смена = перезагрузка.
- Поиск в словарях только через `has()` (защита от `constructor`, `__proto__`).
- Настройки из `localStorage` проходят белый список `pick()`.
- Внешние ссылки: `target=_blank rel="noopener noreferrer"`; `innerHTML` только с `esc()`.
- Шрифты Unbounded / Onest / JetBrains Mono / Noto Sans Georgian (OFL) встроены,
  к Google запросов нет. Исходники и диапазоны в `assets/fonts/fonts.json`.
- Хостинг артефактов: без внешних ресурсов, кроме cdnjs-скриптов и Google Fonts;
  файл оборачивается в скелет (своих `<html>/<head>/<body>` нет).

## Проверка перед публикацией

```bash
sh tools/check.sh            # сборка build/test, node --check, аудит безопасности
```
Просмотр: превью `cena-test` из `.claude/launch.json` (localhost:8765, `build/test`).
Регрессия по языкам: 19 `.dread`, 16 исследований, 0 кириллицы в EN/KA,
нет горизонтальной прокрутки, консоль чистая.

`tools/patches/` — одноразовые скрипты прошлых правок, для истории.
