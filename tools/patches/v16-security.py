"""Исправления безопасности и надёжности."""
import re
import sys

p = sys.argv[1]
h = open(p, encoding='utf-8').read()


def rep(old, new, cnt=1):
    global h
    assert h.count(old) == cnt, ('COUNT %d: ' % h.count(old)) + old[:100]
    h = h.replace(old, new)


# 1. Поиск в словаре только по собственным ключам (не по Object.prototype)
rep("  function T(s) { return Object.prototype.hasOwnProperty.call(I18N, s) ? I18N[s] : s; }",
    "  function has(o, k) { return Object.prototype.hasOwnProperty.call(o, k); }\n"
    "  function T(s) { return has(I18N, s) ? I18N[s] : s; }")
rep("      var tr = I18N[key] !== undefined ? I18N[key] : NUM[key];\n      if (tr === undefined) return;",
    "      var tr = has(I18N, key) ? I18N[key] : has(NUM, key) ? NUM[key] : undefined;\n      if (typeof tr !== 'string') return;")
rep("        var v = el.getAttribute(a); if (v && I18N[norm(v)] !== undefined) el.setAttribute(a, I18N[norm(v)]);",
    "        var v = el.getAttribute(a); if (v && has(I18N, norm(v))) el.setAttribute(a, I18N[norm(v)]);")

# 2. Сохранённые настройки — только из списка допустимых значений
rep("  var prefTheme = load('pd-theme', 'auto'), prefFx = load('pd-fx', 'auto');",
    "  function pick(k, allowed) {\n"
    "    var v = load(k, allowed[0]);\n"
    "    if (allowed.indexOf(v) === -1) { try { localStorage.removeItem(k); } catch (e) {} return allowed[0]; }\n"
    "    return v;\n"
    "  }\n"
    "  var prefTheme = pick('pd-theme', ['auto', 'light', 'dark']), prefFx = pick('pd-fx', ['auto', 'beauty', 'fast']);")

# 3. Подсказка устройства — без innerHTML, только текстовые узлы
rep("    el.innerHTML = T('Определено: ') + '<b>' + dev + '</b>' + reason + T('. Сейчас работает режим ') + '<b>' + T(fxNow() === 'fast' ? '«Быстро»' : '«Красиво»') + '</b>.';",
    "    function bold(t) { var x = document.createElement('b'); x.textContent = t; return x; }\n"
    "    el.textContent = '';\n"
    "    [T('Определено: '), bold(dev), reason + T('. Сейчас работает режим '), bold(T(fxNow() === 'fast' ? '«Быстро»' : '«Красиво»')), '.'].forEach(function (part) {\n"
    "      el.appendChild(typeof part === 'string' ? document.createTextNode(part) : part);\n"
    "    });")

# 4. Внешние ссылки: не передавать адрес страницы (noreferrer)
rep("  $$('a[href^=\"http\"]').forEach(function (a) { a.target = '_blank'; a.rel = 'noopener'; });",
    "  $$('a[href^=\"http\"]').forEach(function (a) { a.target = '_blank'; a.rel = 'noopener noreferrer'; a.referrerPolicy = 'no-referrer'; });")
rep("'<a class=\"open\" href=\"' + esc(s.url) + '\" target=\"_blank\" rel=\"noopener\">'",
    "'<a class=\"open\" href=\"' + esc(/^https:\\/\\//.test(s.url) ? s.url : '#') + '\" target=\"_blank\" rel=\"noopener noreferrer\" referrerpolicy=\"no-referrer\">'")
# то же в разметке — чтобы работало и без JavaScript
cut = h.index('<script>')
markup, script = h[:cut], h[cut:]


def add_rel(m):
    tag = m.group(0)
    if ' rel=' in tag:
        return tag
    return tag[:-1] + ' target="_blank" rel="noopener noreferrer">'


markup, n_links = re.subn(r'<a\s[^>]*href="https?://[^"]*"[^>]*>', add_rel, markup)
h = markup + script
rep('<title>Chain of Consequences</title>', '<title>Chain of Consequences</title>\n<meta name="referrer" content="no-referrer">')

# 5. Экранирование названий глав в навигации
rep("'</span><b>' + prevT + '</b></a>';", "'</span><b>' + esc(prevT) + '</b></a>';")
rep("phoneViews[i + 1].getAttribute('data-title') + '</b></a>';", "esc(phoneViews[i + 1].getAttribute('data-title')) + '</b></a>';")

# 6. Совместимость: padStart есть не во всех браузерах
rep("String(i + 1).padStart(2, '0')", "('0' + (i + 1)).slice(-2)")

# 7. Устойчивость: сбой в украшениях не должен ломать навигацию
rep("  (function markDread() {", "  try { (function markDread() {")
rep("    });\n  })();\n\n  /* время чтения каждой главы", "    });\n  })(); } catch (e) {}\n\n  /* время чтения каждой главы")
rep("  $$('.view[data-section=\"phone\"]').forEach(function (v) {\n    var words",
    "  try { $$('.view[data-section=\"phone\"]').forEach(function (v) {\n    var words")
rep("lab.appendChild(s); }\n  });", "lab.appendChild(s); }\n  }); } catch (e) {}")

# 8. Без JavaScript: показать все главы подряд, спрятать неработающие кнопки
for v in ['glavnaya', 'telefon', 'dobycha', 'lyudi', 'kompanii', 'ekologia', 'budushchee', 'proverka', 'vyvod', 'istochniki']:
    rep('<section class="view" data-view="%s"' % v, '<section class="view" id="%s" data-view="%s"' % (v, v))
rep('<meta name="referrer" content="no-referrer">',
    '<meta name="referrer" content="no-referrer">\n<noscript><style>\n'
    '.view[hidden] { display: block !important; }\n'
    '#subnav[hidden] { display: block !important; }\n'
    '#gear, #lang-sel, #pager, .filters, #toggle-all, .calc input { display: none !important; }\n'
    '.nojs { display: block !important; }\n'
    '</style></noscript>')
rep('<main>', '<main>\n<div class="wrap nojs" style="display:none;padding-top:16px"><p class="note">JavaScript отключён: главы показаны одной лентой, переключение языка и настройки недоступны. Список исследований из главы «Проверка» смотрите в главе «Источники». · JavaScript is off: chapters are shown as one page; languages and settings are unavailable.</p></div>')

open(p, 'w', encoding='utf-8').write(h)
print('ok; статических ссылок с rel:', n_links)
