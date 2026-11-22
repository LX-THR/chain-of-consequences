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

**Cloudflare Pages** (рекомендуется: бесплатно, HTTPS, понимает `_headers`)
1. Аккаунт на dash.cloudflare.com → Workers & Pages → Create → Pages → Upload assets.
2. Перетащить содержимое папки `dist/site/`. Адрес будет вида `имя.pages.dev`.
3. Свой домен: Custom domains → Add.

**Netlify**: app.netlify.com/drop, перетащить `dist/site/`. `_headers` тоже работает.

**GitHub Pages**: бесплатно, но свои заголовки не задать; остаётся защита из
`<meta>` (CSP без `frame-ancestors`). Подходит, если нужен репозиторий на GitHub.

После выкладки: впишите адрес в `src/site/site.json` → `"url"`, пересоберите
и загрузите снова — появятся canonical, og:url и sitemap.xml. Проверка
заголовков: https://securityheaders.com, https://developer.mozilla.org/en-US/observatory
