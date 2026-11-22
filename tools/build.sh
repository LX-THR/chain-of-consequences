#!/bin/sh
# Собирает тестовую копию страницы со скелетом и проверяет синтаксис JS.
F="$1"
S="$2"
mkdir -p "$S"
{ printf '<!doctype html><html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><style>:root{color-scheme:light}body{margin:0;font:14px system-ui}img{max-width:100%%}[hidden]{display:none!important}</style></head><body>'; cat "$F"; printf '</body></html>'; } > "$S/index.html"
python3 -I -c "import re,sys;h=open(sys.argv[1],encoding='utf-8').read();open(sys.argv[2],'w',encoding='utf-8').write(re.findall(r'<script>(.*?)</script>',h,re.S)[-1])" "$S/index.html" "$S/check.js"
node --check "$S/check.js" && echo JS_OK
