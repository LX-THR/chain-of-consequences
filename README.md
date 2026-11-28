# Chain of Consequences

Что стоит за смартфоном: добыча металлов, детский и принудительный труд,
экология. Русский, английский, грузинский. Один статический HTML-файл без
внешних запросов: шрифты встроены, аналитики и cookie нет.

## Сборка

```bash
sh tools/check.sh
```
Готовый сайт появится в `dist/site/` (index.html, 404.html, favicon.svg,
robots.txt, _headers, .nojekyll).

## Выкладка

Сайт: https://chain-of-consequences.chain-of-consequences.workers.dev
(Cloudflare Workers, статические файлы; настройки в `wrangler.jsonc`).

```bash
npm run deploy      # проверки + выкладка (ключ Cloudflare в .env, см. .env.example)
```

Заголовки защиты задаются в `_headers` (генерирует `tools/site_build.py`).
Проверка после выкладки: https://securityheaders.com,
https://developer.mozilla.org/en-US/observatory
