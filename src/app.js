(function () {
  'use strict';
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };

  /* ── язык: по браузеру (ru/ka/иначе en), выбор запоминается; перевод применяется до всех остальных скриптов ── */
  var LANGS = ['ru', 'en', 'ka'];
  var LANG = (function () {
    var s = null; try { s = localStorage.getItem('pd-lang'); } catch (e) {}
    if (LANGS.indexOf(s) !== -1) return s;
    if (s !== null) { try { localStorage.removeItem('pd-lang'); } catch (e) {} }
    var b = navigator.language || '';
    return /^ru/i.test(b) ? 'ru' : /^ka/i.test(b) ? 'ka' : 'en';
  })();
  var DICTS = { en: @@I18N_EN@@, ka: @@I18N_KA@@ };
  var NUMS = { en: @@NUMS_EN@@, ka: @@NUMS_KA@@ };
  var I18N = DICTS[LANG] || {}, NUM = NUMS[LANG] || {};
  function has(o, k) { return Object.prototype.hasOwnProperty.call(o, k); }
  function T(s) { return has(I18N, s) ? I18N[s] : s; }
  function norm(s) { return s.replace(/\s+/g, ' ').trim(); }
  document.documentElement.lang = LANG;
  if (LANG !== 'ru') {
    var tw = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT, null), tn, tlist = [];
    while ((tn = tw.nextNode())) { var pe = tn.parentElement; if (pe && !pe.closest('script, style, [data-notr]')) tlist.push(tn); }
    tlist.forEach(function (node) {
      var raw = node.nodeValue, key = norm(raw);
      if (!key) return;
      var tr = has(I18N, key) ? I18N[key] : has(NUM, key) ? NUM[key] : undefined;
      if (typeof tr !== 'string') return;
      node.nodeValue = raw.match(/^\s*/)[0] + tr + raw.match(/\s*$/)[0];
    });
    $$('[aria-label], [data-title], [title]').forEach(function (el) {
      ['aria-label', 'data-title', 'title'].forEach(function (a) {
        var v = el.getAttribute(a); if (v && has(I18N, norm(v))) el.setAttribute(a, I18N[norm(v)]);
      });
    });
  }
  document.title = 'Chain of Consequences';
  function setLang(l) { try { localStorage.setItem('pd-lang', l); } catch (e) {} if (l !== LANG) location.reload(); }
  var langSel = document.getElementById('lang-sel');
  langSel.value = LANG;
  langSel.addEventListener('change', function () { setLang(langSel.value); });
  $$('[data-lang-set]').forEach(function (b) {
    b.setAttribute('aria-pressed', b.getAttribute('data-lang-set') === LANG ? 'true' : 'false');
    b.addEventListener('click', function () { setLang(b.getAttribute('data-lang-set')); });
  });

  /* ── настройки: тема и эффекты ── */
  var root = document.documentElement;
  var hostTheme = root.getAttribute('data-theme');
  function load(k, d) { try { return localStorage.getItem(k) || d; } catch (e) { return d; } }
  function save(k, v) { try { localStorage.setItem(k, v); } catch (e) {} }
  function pick(k, allowed) {
    var v = load(k, allowed[0]);
    if (allowed.indexOf(v) === -1) { try { localStorage.removeItem(k); } catch (e) {} return allowed[0]; }
    return v;
  }
  var prefTheme = pick('pd-theme', ['auto', 'light', 'dark']), prefFx = pick('pd-fx', ['auto', 'beauty', 'fast']);
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var nav = navigator, cores = nav.hardwareConcurrency || 0, mem = nav.deviceMemory || 0, conn = nav.connection || {};
  var detected = 'beauty', why = [];
  if (reduce) { detected = 'fast'; why.push(T('в системе включено «уменьшить движение»')); }
  if (cores && cores <= 2) { detected = 'fast'; why.push(cpu(cores) + T(' процессора')); }
  if (mem && mem <= 2) { detected = 'fast'; why.push(mem + T(' ГБ памяти')); }
  if (conn.saveData) { detected = 'fast'; why.push(T('включена экономия трафика')); }
  if (/(^|-)2g$|^3g$/.test(conn.effectiveType || '')) { detected = 'fast'; why.push(T('медленная сеть')); }
  function cpu(n) { return LANG === 'en' ? n + (n === 1 ? ' core' : ' cores') : LANG === 'ka' ? n + ' ბირთვი' : pl(n, 'ядро', 'ядра', 'ядер'); }
  function pl(n, a, b, c) { var x = n % 10, y = n % 100; return n + ' ' + (x === 1 && y !== 11 ? a : (x >= 2 && x <= 4 && (y < 12 || y > 14) ? b : c)); }
  function fxNow() { return prefFx === 'auto' ? detected : prefFx; }
  function hint() {
    var el = document.getElementById('fx-hint'), spec = [];
    if (cores) spec.push(cpu(cores)); if (mem) spec.push(mem + T(' ГБ'));
    var dev = T(detected === 'fast' ? 'слабое устройство' : 'мощное устройство');
    var reason = why.length ? ' (' + why.join(', ') + ')' : (spec.length ? ' (' + spec.join(', ') + ')' : '');
    function bold(t) { var x = document.createElement('b'); x.textContent = t; return x; }
    el.textContent = '';
    [T('Определено: '), bold(dev), reason + T('. Сейчас работает режим '), bold(T(fxNow() === 'fast' ? '«Быстро»' : '«Красиво»')), '.'].forEach(function (part) {
      el.appendChild(typeof part === 'string' ? document.createTextNode(part) : part);
    });
  }
  function applyTheme() {
    if (prefTheme === 'auto') { if (hostTheme) root.setAttribute('data-theme', hostTheme); else root.removeAttribute('data-theme'); }
    else root.setAttribute('data-theme', prefTheme);
    $$('[data-theme-set]').forEach(function (b) { b.setAttribute('aria-pressed', b.getAttribute('data-theme-set') === prefTheme ? 'true' : 'false'); });
  }
  function applyFx() {
    root.setAttribute('data-fx', fxNow());
    $$('[data-fx-set]').forEach(function (b) { b.setAttribute('aria-pressed', b.getAttribute('data-fx-set') === prefFx ? 'true' : 'false'); });
    hint();
  }
  applyTheme(); applyFx();
  try { localStorage.removeItem('pd-style'); } catch (e) {}
  $$('[data-theme-set]').forEach(function (b) { b.addEventListener('click', function () { prefTheme = b.getAttribute('data-theme-set'); save('pd-theme', prefTheme); applyTheme(); }); });
  $$('[data-fx-set]').forEach(function (b) { b.addEventListener('click', function () { prefFx = b.getAttribute('data-fx-set'); save('pd-fx', prefFx); applyFx(); }); });
  var gear = document.getElementById('gear'), panel = document.getElementById('panel');
  function setPanel(open) { panel.hidden = !open; gear.setAttribute('aria-expanded', open ? 'true' : 'false'); }
  gear.addEventListener('click', function (e) { e.stopPropagation(); setPanel(panel.hidden); });
  document.addEventListener('click', function (e) { if (!panel.hidden && !panel.contains(e.target)) setPanel(false); });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && !panel.hidden) { setPanel(false); gear.focus(); } });
  /* замер плавности: если кадры идут медленно, в режиме «Авто» переключаемся на «Быстро» */
  if (detected === 'beauty' && document.visibilityState === 'visible') {
    var ts = [], last = 0, n = 0;
    (function probe(t) {
      if (last) ts.push(t - last); last = t;
      if (++n < 45) return requestAnimationFrame(probe);
      ts.sort(function (a, b) { return a - b; });
      var med = ts[Math.floor(ts.length / 2)];
      if (med > 24) { detected = 'fast'; why.push(T('кадры отрисовываются медленно, ') + Math.round(1000 / med) + T(' к/с')); applyFx(); }
    })(0);
  }

  /* внешние ссылки — в новой вкладке */
  $$('a[href^="http"]').forEach(function (a) { a.target = '_blank'; a.rel = 'noopener noreferrer'; a.referrerPolicy = 'no-referrer'; });

  /* ── исследования ── */
  var STUDIES = [
    { t: 'people', name: 'UNICEF: ≈40 000 детей на шахтах юга ДРК', who: 'UNICEF, 2014', method: 'Оценка по данным полевых программ в Катанге', claim: 'Около 40 000 детей работали на рудниках юга ДРК', checked: 'Цифру независимо используют Amnesty и Минтруда США, который держит кобальт ДРК в списке детского труда с 2009 года', weak: 'Оценке 12 лет, метод не раскрыт, новых сопоставимых данных нет', score: 3, verdict: 'С оговорками', url: 'https://www.amnesty.org/en/latest/campaigns/2016/06/drc-cobalt-child-labour/' },
    { t: 'people', name: 'Amnesty: «Вот за что мы умираем»', who: 'Amnesty International и Afrewatch, 2016', method: 'Интервью с 87 шахтёрами (17 детей) на пяти рудниках, отслеживание поставок, запросы компаниям', claim: 'Кобальт с детским трудом попадает в цепочки крупных брендов', checked: 'Ответы компаний опубликованы; Apple раскрыла плавильщиков, Samsung SDI начала проверку', weak: 'Выборка небольшая, связь прослежена до переработчика, а не до конкретного телефона', score: 4, verdict: 'Надёжно', url: 'https://www.amnesty.org/en/latest/news/2016/01/child-labour-behind-smart-phone-and-electric-car-batteries/' },
    { t: 'people', name: 'Amnesty: выселения в Колвези', who: 'Amnesty International и IBGDH, 2023', method: 'Более 130 интервью на шести горных проектах, два выезда, запросы компаниям', claim: 'Расширение медно-кобальтовых рудников сопровождается принудительными выселениями', checked: 'Ответы компаний опубликованы в приложении; выводы пересказаны Al Jazeera и Mining.com', weak: 'Отчёт правозащитной организации, а не суда; позиции компаний мы подробно не изучали', score: 4, verdict: 'Надёжно', url: 'https://www.amnesty.org/en/latest/news/2023/09/drc-cobalt-and-copper-mining-for-batteries-leading-to-human-rights-abuses/' },
    { t: 'people', name: 'RAID: субподряд на промышленных рудниках', who: 'RAID и CAJJ, 2021', method: 'Исследование 28 месяцев в районе Колвези, интервью с рабочими', claim: 'До 57% из 26 455 рабочих пяти крупнейших рудников наняты через субподрядчиков, что порождает нарушения', checked: 'Цифры приводятся на сайте RAID и в пересказах BHRRC', weak: 'Пересказы расходятся в числе рудников и интервью (5 или 6 рудников); полный текст мы не читали построчно', score: 3, verdict: 'С оговорками', url: 'https://raid-uk.org/wp-content/uploads/2023/03/report_road_to_ruin_evs_cobalt_workers_nov_2021.pdf' },
    { t: 'people', name: 'ASPI: «Уйгуры на продажу»', who: 'Австралийский институт стратегической политики, 2020', method: 'Открытые китайские документы, госСМИ, спутниковые снимки, данные о поставщиках', claim: '27 заводов использовали переведённых уйгуров; связи с 83 брендами', checked: 'Список брендов и их ответы собраны независимым BHRRC', weak: 'ASPI частично финансируется правительствами; обвинение касается субподрядчиков', score: 3, verdict: 'С оговорками', url: 'https://www.aspistrategist.org.au/uyghurs-for-sale-re-education-forced-labour-and-surveillance-beyond-xinjiang/' },
    { t: 'people', name: 'Самоубийства на Foxconn', who: 'Дженни Чан, Пунь Нгай', method: 'Полевые интервью и анализ условий труда', claim: '18 попыток, 14 смертей за 2010 год', checked: 'Совпадает с репортажами AP того же года', weak: 'Доля самоубийств ниже средней по Китаю; связь с работой — интерпретация', score: 3, verdict: 'С оговорками', url: 'https://ira.lib.polyu.edu.hk/bitstream/10397/96926/1/Chan_2022_The_Foxconn_Suicide_Express.pdf' },
    { t: 'people', name: 'Группа экспертов ООН: M23 и Рубая', who: 'Совбез ООН, 2024–2025', method: 'Полевые расследования, документы, свидетельства', claim: 'M23 контролирует >15% мирового тантала и собирает ≥$800 тыс. в месяц', checked: '$300 тыс. — только колтан, $800 тыс. — с другими металлами. Контроль M23 в 2026 году подтверждает Bellingcat', weak: 'Налоговый доход группировки, а не стоимость добычи', score: 4, verdict: 'Надёжно', url: 'https://www.news24.com/world/africa/rebel-group-m23-hits-mining-jackpot-in-drc-generating-800-000-per-month-20250312' },
    { t: 'health', name: 'Кобальт в организме жителей Катанги', who: 'Banza и др., Environmental Research, 2009', method: 'Пробы мочи у 351 человека, 17 элементов, масс-спектрометрия, контрольная группа в 400 км', claim: 'Кобальт выше нормы у 53% взрослых и 87% детей, живущих ближе 3 км от рудников', checked: 'Работа 2018 года в Nature Sustainability (Колвези) подтвердила высокое воздействие и нашла повреждения ДНК у детей', weak: 'Пути воздействия и последствия для здоровья авторы оставили для дальнейших работ', score: 5, verdict: 'Надёжно', url: 'https://pubmed.ncbi.nlm.nih.gov/19486963/' },
    { t: 'health', name: 'Горнодобыча и врождённые пороки', who: 'Van Brusselen и др., Lancet Planetary Health, 2020', method: 'Исследование «случай — контроль», 138 случаев и 108 контролей, 2013–2015', claim: 'Работа отца в горнодобыче связана с риском пороков ×5,5', checked: 'Опубликовано в рецензируемом журнале Lancet; пересказано BHRRC', weak: 'Малая выборка, широкий разброс (1,2–25), механизм не доказан', score: 4, verdict: 'Надёжно', url: 'https://repository.uantwerpen.be/link/irua/204690' },
    { t: 'health', name: 'ВОЗ: дети и цифровые свалки', who: 'ВОЗ, 2021', method: 'Обзор литературы и оценка групп риска', claim: 'До 18 млн детей в неформальном секторе и 2,9–12,9 млн женщин под угрозой', checked: 'Поздняя страница ВОЗ уточнила: для женщин это диапазон', weak: 'Группа риска, а не подсчёт работающих на свалках', score: 4, verdict: 'Надёжно', url: 'https://www.who.int/publications/i/item/9789240023901' },
    { t: 'eco', name: 'Суд Индонезии: ущерб от олова', who: 'Суд по коррупции Джакарты, 2024', method: 'Расчёт эколога Бамбанга Херо Сахарджо (IPB), принятый судом', claim: 'Экологический ущерб от нелегальной добычи в зоне PT Timah — 271 трлн рупий', checked: 'Сумма совпадает в Tempo, Mongabay Indonesia и Katadata', weak: 'Расчёт оспаривается в высших судах; это оценка, а не измерение', score: 3, verdict: 'С оговорками', url: 'https://en.tempo.co/amp/1835566/pt-timah-tin-mining-corruption-case-causes-rp271-06-trillion-of-state-loss-environmental-expert-says' },
    { t: 'eco', name: 'Global E-waste Monitor 2024', who: 'ITU и UNITAR (ООН), 2024', method: 'Статистика по странам, торговые данные, модели', claim: '62 млн т отходов в 2022 году, переработано 22,3%; 82 млн т к 2030', checked: 'Совпадает на страницах ITU и UNITAR; $62 млрд — потерянная часть от $91 млрд', weak: 'Во многих странах учёта нет, данные моделируются', score: 5, verdict: 'Надёжно', url: 'https://www.itu.int/en/ITU-D/Environment/Pages/Publications/The-Global-E-waste-Monitor-2024.aspx' },
    { t: 'eco', name: 'Углеродный след смартфона', who: 'Deloitte, GSMA, JRC', method: 'Оценка жизненного цикла', claim: '80–95% выбросов приходится на производство', checked: 'Три независимых источника сходятся', weak: 'Deloitte — консалтинг, а не научный журнал; модели телефонов различаются', score: 4, verdict: 'Надёжно', url: 'https://publications.jrc.ec.europa.eu/repository/handle/JRC124077' },
    { t: 'eco', name: 'Проседание Салар-де-Атакама', who: 'Чилийский университет, IEEE TGRS, 2024', method: 'Радарная спутниковая интерферометрия SAOCOM-1', claim: 'Участок у зоны добычи проседает на 1–2 см в год', checked: 'Рецензируемый журнал; пересказ Reuters и Mongabay', weak: 'Albemarle отрицает связь; зона ≈8×5 км; даты наблюдений в пересказах расходятся', score: 4, verdict: 'Надёжно', url: 'https://www.mining.com/web/lithium-mining-is-slowly-sinking-chiles-atacama-salt-flat-study-shows/' },
    { t: 'market', name: 'МЭА: спрос на критические металлы', who: 'МЭА, 2025 и 2026', method: 'Сценарное моделирование', claim: 'Спрос на литий к 2040: ×5 (2025), ×3 (2026)', checked: 'Оба доклада на сайте МЭА; снижение объясняется батареями LFP', weak: 'Сценарий, а не факт; пересматривается ежегодно', score: 3, verdict: 'Прогноз', url: 'https://www.iea.org/reports/global-critical-minerals-outlook-2026/executive-summary' },
    { t: 'market', name: 'WEEE Forum: 5,3 млрд телефонов', who: 'WEEE Forum и UNITAR, 2022', method: 'Торговые данные и опросы домохозяйств', claim: '5,3 млрд телефонов вышли из употребления за 2022, всего ≈16 млрд', checked: 'Совпадает в пресс-релизе UNITAR и в СМИ', weak: 'Прогноз на год, а не измерение; многие телефоны лежат дома', score: 3, verdict: 'С оговорками', url: 'https://unitar.org/about/news-stories/news/16-billion-mobile-phones-possessed-worldwide-53-billion-will-become-waste-2022' }
  ];
  var STUDIES_EN = @@STUDIES_EN@@;
  var STUDIES_KA = @@STUDIES_KA@@;
  if (LANG === 'en') STUDIES = STUDIES.map(function (s, i) { return Object.assign({}, s, STUDIES_EN[i]); });
  if (LANG === 'ka') STUDIES = STUDIES.map(function (s, i) { return Object.assign({}, s, STUDIES_KA[i]); });
  var box = document.getElementById('studies');
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function dots(n) { var s = ''; for (var i = 0; i < 5; i++) s += '<i' + (i < n ? ' class="f"' : '') + '></i>'; return s; }
  var openAll = false;
  function renderStudies(f) {
    var html = '';
    STUDIES.forEach(function (s, i) {
      if (f !== 'all' && s.t !== f) return;
      var cls = s.score >= 4 ? 's-high' : 's-mid';
      html += '<details class="card study"' + (openAll ? ' open' : '') + '><summary>' +
        '<span class="no">' + ('0' + (i + 1)).slice(-2) + '</span>' +
        '<span class="nm"><b>' + esc(s.name) + '</b><span>' + esc(s.who) + '</span></span>' +
        '<span class="sc ' + cls + '"><span class="dots" role="img" aria-label="' + esc(T('Надёжность')) + ' ' + s.score + esc(T(' из 5')) + '">' + dots(s.score) + '</span><em>' + esc(s.verdict) + '</em></span>' +
        '</summary><div class="body"><dl><dt>' + esc(T('Метод')) + '</dt><dd>' + esc(s.method) + '</dd><dt>' + esc(T('Главный вывод')) + '</dt><dd>' + esc(s.claim) + '</dd>' +
        '<dt>' + esc(T('Что сверено')) + '</dt><dd>' + esc(s.checked) + '</dd><dt>' + esc(T('Слабые места')) + '</dt><dd>' + esc(s.weak) + '</dd></dl>' +
        '<a class="open" href="' + esc(/^https:\/\//.test(s.url) ? s.url : '#') + '" target="_blank" rel="noopener noreferrer" referrerpolicy="no-referrer">' + esc(T('Открыть оригинал ↗')) + '</a></div></details>';
    });
    box.innerHTML = html;
  }
  renderStudies('all');
  var curFilter = 'all', tAll = document.getElementById('toggle-all');
  tAll.addEventListener('click', function () {
    openAll = !openAll;
    $$('#studies details').forEach(function (d) { d.open = openAll; });
    tAll.textContent = T(openAll ? 'Свернуть все' : 'Развернуть все');
    tAll.setAttribute('aria-pressed', openAll ? 'true' : 'false');
  });


  /* тяжёлые слова: смерть и вред людям — еле заметное красное свечение */
  try { (function markDread() {
    /* в английских текстах встречаются оба написания: labor (названия отчётов США) и labour */
    var reEn = /(^|[^A-Za-z])(suicides?|attempted suicide|deaths?|died|dies|dying|killed|child labou?r|forced labou?r|war zones?|war|poisoned|poisoning|birth defects|defects|evictions?|evicted)(?![A-Za-z])/gi;
    var reKa = /(^|[^ა-ჰ])(თვითმკვლელობ[ა-ჰ]*|სიკვდილ[ა-ჰ]*|დაიღუპ[ა-ჰ]*|დაღუპ[ა-ჰ]*|ბავშვთა შრომ[ა-ჰ]*|იძულებით[ა-ჰ]* შრომ[ა-ჰ]*|ომის|ომი|ომში|მოწამვლ[ა-ჰ]*|მანკ[ა-ჰ]*|გამოსახლ[ა-ჰ]*|ასახლებ[ა-ჰ]*)(?![ა-ჰ])/g;
    var re = LANG === 'en' ? reEn : LANG === 'ka' ? reKa : /(^|[^а-яёА-ЯЁ])(самоубийств[а-яё]*|покончить с собой|смерт[а-яё]*|гибел[а-яё]*|погиб[а-яё]*|гибнет|умира[а-яё]*|детск[а-яё]* труд[а-яё]*|принудительн[а-яё]* труд[а-яё]*|войн[а-яё]*|отравлени[а-яё]*|порок[а-яё]*|выселени[а-яё]*|выселя[а-яё]*)/gi;
    var skip = 'a, .cite, .chain, .tag, .pill, .label, .src, .from, button, h1, h2, h3, .dread, .odo, svg';
    $$('.view p').forEach(function (block) {
      var walker = document.createTreeWalker(block, NodeFilter.SHOW_TEXT, null);
      var nodes = [], n;
      while ((n = walker.nextNode())) { if (!n.parentElement.closest(skip)) nodes.push(n); }
      nodes.forEach(function (node) {
        var t = node.nodeValue; re.lastIndex = 0;
        if (!re.test(t)) return;
        re.lastIndex = 0;
        var frag = document.createDocumentFragment(), last = 0, m;
        while ((m = re.exec(t))) {
          var start = m.index + m[1].length;
          if (start > last) frag.appendChild(document.createTextNode(t.slice(last, start)));
          var s = document.createElement('span'); s.className = 'dread'; s.textContent = m[2];
          frag.appendChild(s);
          last = start + m[2].length;
        }
        if (last < t.length) frag.appendChild(document.createTextNode(t.slice(last)));
        node.parentNode.replaceChild(frag, node);
      });
    });
  })(); } catch (e) {}

  /* время чтения каждой главы: ≈180 слов в минуту */
  try { $$('.view[data-section]:not([data-section="home"])').forEach(function (v) {
    var words = (v.textContent || '').trim().split(/\s+/).length;
    var min = Math.max(1, Math.round(words / 180));
    var lab = v.querySelector('.chead .label, .manifest .label');
    if (lab) { var s = document.createElement('span'); s.className = 'rt'; s.textContent = T(' · чтение ≈ ') + min + T(' мин'); lab.appendChild(s); }
  }); } catch (e) {}
  $$('.filters button').forEach(function (b) {
    b.addEventListener('click', function () {
      $$('.filters button').forEach(function (x) { x.setAttribute('aria-pressed', x === b ? 'true' : 'false'); });
      curFilter = b.getAttribute('data-f'); renderStudies(curFilter);
    });
  });

  /* ── калькулятор ── */
  var r = document.getElementById('years'), yv = document.getElementById('yv'), py = document.getElementById('perYear'), sv = document.getElementById('saved'), mt = document.getElementById('meter');
  var PROD = 81, USE = 2, BASE = PROD + USE;
  function plural(n) { if (LANG === 'en') return n === 1 ? 'year' : 'years'; if (LANG === 'ka') return 'წელი'; var a = n % 10, b = n % 100; if (a === 1 && b !== 11) return 'год'; if (a >= 2 && a <= 4 && (b < 12 || b > 14)) return 'года'; return 'лет'; }
  function updCalc() {
    var y = parseInt(r.value, 10), per = PROD / y + USE;
    yv.textContent = y + ' ' + plural(y);
    py.textContent = Math.round(per) + T(' кг');
    sv.textContent = y === 1 ? '0%' : '−' + Math.round((1 - per / BASE) * 100) + '%';
    mt.style.width = (per / BASE * 100).toFixed(1) + '%';
  }
  r.addEventListener('input', updCalc);
  updCalc();

  /* ── числа-барабаны: каждая цифра прокручивается, как в механическом счётчике ── */
  function odo(el, base) {
    var txt = el.getAttribute('data-txt') || el.textContent;
    if (!/\d/.test(txt)) return;
    clearTimeout(el._odoT);
    el.setAttribute('data-txt', txt); el.setAttribute('aria-label', txt);
    var html = '', i = 0;
    Array.prototype.forEach.call(txt, function (ch) {
      if (/\d/.test(ch)) {
        var strip = ''; for (var k = 0; k < 20; k++) strip += '<span>' + (k % 10) + '</span>';
        html += '<span class="reel" aria-hidden="true"><span data-t="' + (10 + +ch) + '" style="transition-delay:' + (base + i * 70) + 'ms">' + strip + '</span></span>';
        i++;
      } else html += '<span aria-hidden="true">' + esc(ch) + '</span>';
    });
    el.innerHTML = html; el.classList.add('odo-on');
    void el.offsetWidth;
    $$('.reel > span', el).forEach(function (s) { s.style.transform = 'translateY(-' + s.getAttribute('data-t') + 'em)'; });
    el._odoT = setTimeout(function () { el.textContent = txt; el.classList.remove('odo-on'); el.removeAttribute('aria-label'); }, 1400 + base + i * 70 + 150);
  }
  function runOdo(root) { $$('.odo', root).forEach(function (el, n) { odo(el, n * 90); }); }

  /* ── раздел «Страны»: таблица (сортировка, регион, поиск, «все страны») и карта мира ── */
  try { (function () {
    var tbl = document.getElementById('ctable'); if (!tbl) return;
    var body = tbl.tBodies[0], dir = {}, region = 'all', showAll = false, q = '';
    /* строки «остальных стран» (~170) строятся здесь из data-more: [ISO3, регион, выбросы, с импортом, доля с 1750,
       чистое эл., уголь, доступ, леса, электроотходы, сбор]. Формат чисел — как в tools/gen/strany/core.py */
    (function () {
      var raw = body.getAttribute('data-more'); if (!raw) return;
      var REGN = { Europe: 'Европа', Asia: 'Азия', Americas: 'Америка', Africa: 'Африка', Oceania: 'Океания' };
      var M = ['terr', 'cons', 'cumsh', 'lowc', 'coal', 'acc', 'for', 'ew', 'coll'];
      function rnd(v, d) { /* «половина вверх», как decimal.ROUND_HALF_UP в генераторе */
        var p = Math.pow(10, d), r = Math.round(Math.abs(v) * p + 1e-7) / p, s = r.toFixed(d);
        if (v < 0 && r !== 0) s = '-' + s;
        return LANG === 'en' ? s : s.replace('.', ',');
      }
      function pct(v) { return v === 0 ? '0%' : v > 0 && v < 0.005 ? '<' + rnd(0.01, 2) + '%' : rnd(v, v < 0.1 ? 2 : v < 10 ? 1 : 0) + '%'; }
      function text(m, v) {
        if (v === null || v === undefined) return T('нет данных');
        if (m === 'for') { var r = rnd(Math.abs(v), 1); return (r === '0,0' || r === '0.0') ? '0%' : (v > 0 ? '+' : '−') + r + '%'; }
        if (m === 'acc') return v >= 100 || v < 10 ? pct(v) : rnd(v, 1) + '%';
        if (m === 'cumsh' || m === 'lowc' || m === 'coal' || m === 'coll') return pct(v);
        return rnd(v, v > 0 && v < 0.1 ? 2 : 1);
      }
      var tr0 = document.createDocumentFragment();
      JSON.parse(raw).forEach(function (d) {
        if (!/^[A-Z]{2,3}$/.test(d[0])) return;
        /* название уже переведено: берём его из списка стран #csel-tpl (там те же коды) */
        var opt = document.querySelector('#csel-tpl option[value="' + d[0] + '"]'), name = opt ? norm(opt.textContent) : d[0];
        var tr = document.createElement('tr'), th = document.createElement('th'), fl = document.createElement('i');
        tr.setAttribute('data-i', d[0]); tr.setAttribute('data-r', d[1]); tr.className = 'more'; tr.hidden = true;
        th.setAttribute('scope', 'row'); th.setAttribute('data-v', name);
        fl.className = 'fl f-' + d[0].toLowerCase(); fl.setAttribute('aria-hidden', 'true');
        th.appendChild(fl); th.appendChild(document.createTextNode(name)); tr.appendChild(th);
        var rg = document.createElement('td'); rg.setAttribute('data-v', d[1]); rg.textContent = T(REGN[d[1]] || d[1]); tr.appendChild(rg);
        M.forEach(function (m, i) {
          var v = d[i + 2], td = document.createElement('td');
          td.setAttribute('data-m', m); td.setAttribute('data-v', v === null ? '-999' : String(v)); td.textContent = text(m, v);
          tr.appendChild(td);
        });
        for (var j = 0; j < 2; j++) { var td2 = document.createElement('td'); td2.setAttribute('data-v', '9'); td2.textContent = '—'; tr.appendChild(td2); }
        tr0.appendChild(tr);
      });
      body.appendChild(tr0);
      body.removeAttribute('data-more');
    })();
    var rows = Array.prototype.slice.call(body.rows);
    var none = document.querySelector('.cnone'), allBtn = document.getElementById('call'), search = document.getElementById('csearch');
    var NC = rows.filter(function (r) { return r.hasAttribute('data-c'); }).length;
    function low(s) { return norm(s).toLocaleLowerCase(); }
    rows.forEach(function (r) { r._name = low(r.cells[0].textContent); });
    function hit(name) { /* совпадение с началом названия или любого слова в нём */
      return name.indexOf(q) === 0 || name.split(/[\s\-–(]+/).some(function (w) { return w.indexOf(q) === 0; });
    }
    function apply() {
      var n = 0;
      rows.forEach(function (r) {
        var on = (showAll || q !== '' || r.hasAttribute('data-c')) && (region === 'all' || r.getAttribute('data-r') === region) && (q === '' || hit(r._name));
        r.hidden = !on; if (on) n++;
      });
      if (none) none.hidden = n > 0;
    }
    $$('thead button', tbl).forEach(function (b) {
      b.addEventListener('click', function () {
        var k = +b.getAttribute('data-k'), num = b.getAttribute('data-t') === 'n';
        dir[k] = dir[k] === 'desc' ? 'asc' : (num ? 'desc' : 'asc');
        var sign = dir[k] === 'asc' ? 1 : -1;
        rows.sort(function (x, y) {
          var a = x.cells[k].getAttribute('data-v'), c = y.cells[k].getAttribute('data-v');
          if (!num) return sign * String(x.cells[k].textContent).localeCompare(String(y.cells[k].textContent), LANG);
          a = parseFloat(a); c = parseFloat(c);
          if (a === -999 || c === -999) return (a === -999) - (c === -999); /* «нет данных» всегда внизу */
          return sign * (a - c);
        });
        rows.forEach(function (r) { body.appendChild(r); });
        $$('thead th', tbl).forEach(function (th, i) { th.setAttribute('aria-sort', i === k ? (dir[k] === 'asc' ? 'ascending' : 'descending') : 'none'); });
      });
    });
    $$('.cfilt button').forEach(function (b) {
      b.addEventListener('click', function () {
        region = b.getAttribute('data-r');
        $$('.cfilt button').forEach(function (x) { x.setAttribute('aria-pressed', x === b ? 'true' : 'false'); });
        apply();
      });
    });
    function allLabel() { allBtn.textContent = showAll ? T('Только 35 подробных') : T('Показать все страны') + ' (' + allBtn.getAttribute('data-n') + ')'; }
    if (allBtn) {
      allLabel();
      allBtn.addEventListener('click', function () { showAll = !showAll; allBtn.setAttribute('aria-pressed', String(showAll)); allLabel(); apply(); });
    }
    if (search) {
      search.placeholder = T('Найти страну');
      search.addEventListener('input', function () { q = low(search.value); apply(); });
    }

    /* ── карта: раскраска по выбранной цифре; данные берутся из строк таблицы ── */
    var svg = document.querySelector('.wmap'); if (!svg) return;
    var box = svg.parentNode, tip = box.querySelector('.mtip'), panel = document.querySelector('.mpanel'), lg = document.querySelector('.maplg');
    var byIso = {}; rows.forEach(function (r) { byIso[r.getAttribute('data-i')] = r; });
    var heads = {}, order = [];
    $$('thead button[data-m]', tbl).forEach(function (b) { heads[b.getAttribute('data-m')] = norm(b.textContent); order.push(b.getAttribute('data-m')); });
    var SC = {
      terr: [[1, 2.5, 5, 8, 12], 'b', 'т CO₂ на человека, 2025'],
      cons: [[1, 2.5, 5, 8, 12], 'b', 'т CO₂ на человека с учётом импорта, 2024'],
      cumsh: [[0.1, 0.5, 1, 3, 10], 'b', '% всех выбросов CO₂ мира с 1750 года'],
      lowc: [[20, 40, 60, 80, 95], 'g', '% электричества без угля, нефти и газа'],
      coal: [[5, 20, 40, 60, 80], 'b', '% электричества из угля'],
      acc: [[50, 75, 90, 99, 99.95], 'g', '% жителей с электричеством, 2024'],
      'for': [[-20, -10, -2, 2, 10], 'd', 'изменение площади лесов с 2000 года, %'],
      ew: [[3, 7, 12, 17, 22], 'b', 'кг электроотходов на человека, 2022'],
      coll: [[5, 15, 30, 50, 70], 'g', '% электроотходов собрано официально, 2022']
    };
    var DIV = ['qb5', 'qb4', 'qb2', 'qn', 'qg2', 'qg4'];
    function color(t, i) { return 'var(--' + (t === 'd' ? DIV[i] : 'q' + t + (i + 1)) + ')'; }
    function bin(v, br) { var i = 0; while (i < br.length && v >= br[i]) i++; return i; }
    function cellOf(iso, m) { var r = byIso[iso]; return r ? r.querySelector('[data-m="' + m + '"]') : null; }
    function val(iso, m) { var c = cellOf(iso, m); if (!c) return null; var v = parseFloat(c.getAttribute('data-v')); return isNaN(v) || v === -999 ? null : v; }
    function fnum(x, t) { var s = String(x === 99.95 ? 100 : x); if (LANG !== 'en') s = s.replace('.', ','); return (t === 'd' && x > 0 ? '+' : '') + s.replace('-', '−'); }
    var els = $$('.mc[data-i]', svg), cur = 'terr', sel = null;
    function paint(m) {
      cur = m; var sc = SC[m], br = sc[0];
      els.forEach(function (el) { var v = val(el.getAttribute('data-i'), m); el.style.setProperty('--fc', v === null ? 'var(--qx)' : color(sc[1], bin(v, br))); });
      var h = '<span class="lgt">' + esc(T(sc[2])) + '</span>';
      for (var i = 0; i <= br.length; i++) {
        var dash = sc[1] === 'd' ? ' … ' : '–';
        var lab = i === 0 ? '< ' + fnum(br[0], sc[1]) : i === br.length ? (m === 'acc' ? '100' : '≥ ' + fnum(br[i - 1], sc[1])) : fnum(br[i - 1], sc[1]) + dash + fnum(br[i], sc[1]);
        h += '<span class="lgq"><i style="background:' + color(sc[1], i) + '"></i>' + esc(lab) + '</span>';
      }
      h += '<span class="lgq"><i style="background:var(--qx)"></i>' + esc(T('нет данных')) + '</span>';
      lg.innerHTML = h;
      if (sel) select(sel);
    }
    $$('.mapm button').forEach(function (b) {
      b.addEventListener('click', function () {
        $$('.mapm button').forEach(function (x) { x.setAttribute('aria-pressed', x === b ? 'true' : 'false'); });
        paint(b.getAttribute('data-m'));
        setHash();
      });
    });
    function nameOf(el) { var t = el.querySelector('title'); return t ? norm(t.textContent) : ''; }
    function select(el) {
      if (sel) sel.classList.remove('sel');
      sel = el; el.classList.add('sel'); el.parentNode.appendChild(el);
      var iso = el.getAttribute('data-i'), r = byIso[iso];
      var h = '<h3><i class="fl f-' + esc(iso.toLowerCase()) + '" aria-hidden="true"></i>' + esc(nameOf(el)) + '</h3>';
      if (!r) h += '<p class="muted small">' + esc(T('нет данных')) + '</p>';
      else {
        h += '<p class="muted small">' + esc(norm(r.cells[1].textContent)) + (el.hasAttribute('data-eu') ? ' · ' + esc(T('Член Евросоюза')) : '') + '</p><dl>';
        order.forEach(function (m) {
          var c = cellOf(iso, m);
          h += '<div' + (m === cur ? ' class="on"' : '') + '><dt>' + esc(heads[m]) + '</dt><dd>' + esc(c ? norm(c.textContent) : '—') + '</dd></div>';
        });
        h += '</dl>';
        if (r.hasAttribute('data-c')) h += '<a class="mgo" href="#c-' + esc(iso.toLowerCase()) + '">' + esc(T('Открыть карточку →')) + '</a>';
        else if (el.hasAttribute('data-eu')) h += '<a class="mgo" href="#c-eu">' + esc(T('Карточка Евросоюза →')) + '</a>';
      }
      panel.innerHTML = h;
    }
    function hideTip() { tip.hidden = true; }
    svg.addEventListener('pointermove', function (e) {
      if (e.pointerType === 'touch' || drag) { hideTip(); return; }
      var el = e.target.closest ? e.target.closest('.mc[data-i]') : null;
      if (!el) { hideTip(); return; }
      var c = cellOf(el.getAttribute('data-i'), cur), rc = box.getBoundingClientRect();
      tip.innerHTML = '<i class="fl f-' + esc(el.getAttribute('data-i').toLowerCase()) + '" aria-hidden="true"></i>' + esc(nameOf(el) + ' · ' + (c ? norm(c.textContent) : T('нет данных')));
      tip.style.left = (e.clientX - rc.left) + 'px'; tip.style.top = (e.clientY - rc.top) + 'px';
      tip.hidden = false;
    });
    svg.addEventListener('pointerleave', hideTip);
    svg.addEventListener('pointerover', function (e) {
      var el = e.target.closest ? e.target.closest('.mc[data-i]') : null;
      if (el && e.pointerType !== 'touch' && el.nextElementSibling && !drag) el.parentNode.appendChild(el); /* поднять над соседями */
    });
    svg.addEventListener('click', function (e) {
      var el = e.target.closest ? e.target.closest('.mc[data-i]') : null;
      if (!el) return;
      e.preventDefault();
      if (moved) return;
      select(el);
      setHash();
    });
    svg.addEventListener('keydown', function (e) {
      if (e.key !== 'Enter' && e.key !== ' ') return;
      var el = e.target.closest ? e.target.closest('.mc[data-i]') : null;
      if (el) { e.preventDefault(); select(el); setHash(); }
    });

    /* ── приближение: кнопки, Ctrl + колесо, щипок, перетаскивание ── */
    var W = +svg.getAttribute('data-w'), H = +svg.getAttribute('data-h'), vb = [0, 0, W, H], anim = 0, animT = 0;
    function clamp(v) {
      var w = Math.max(W / 14, Math.min(W, v[2])), h = w * H / W;
      var x = Math.max(0, Math.min(W - w, v[0])), y = Math.max(0, Math.min(H - h, v[1]));
      return [x, y, w, h];
    }
    function setVB(v) {
      vb = clamp(v); svg.setAttribute('viewBox', vb.map(function (n) { return n.toFixed(2); }).join(' '));
      box.classList.toggle('zoomed', vb[2] < W - 0.5);
    }
    function animate(to) {
      to = clamp(to); cancelAnimationFrame(anim);
      if (fxNow() === 'fast') { setVB(to); return; }
      var from = vb.slice(), t0 = performance.now();
      clearTimeout(animT); animT = setTimeout(function () { cancelAnimationFrame(anim); setVB(to); }, 700); /* если вкладка в фоне и кадры не идут */
      (function step(now) {
        var k = Math.min(1, (now - t0) / 520), e = k < .5 ? 4 * k * k * k : 1 - Math.pow(-2 * k + 2, 3) / 2;
        setVB(from.map(function (f, i) { return f + (to[i] - f) * e; }));
        if (k < 1) anim = requestAnimationFrame(step); else clearTimeout(animT);
      })(t0);
    }
    function zoomAt(f, cx, cy) { var w = vb[2] / f, h = w * H / W; return [cx - (cx - vb[0]) * w / vb[2], cy - (cy - vb[1]) * h / vb[3], w, h]; }
    $$('.mapz [data-vb]').forEach(function (b) {
      b.addEventListener('click', function () {
        var p = b.getAttribute('data-vb').split(' ').map(Number), w = Math.max(p[2], p[3] * W / H), h = w * H / W;
        animate([p[0] + p[2] / 2 - w / 2, p[1] + p[3] / 2 - h / 2, w, h]);
      });
    });
    $$('.mapz [data-zs]').forEach(function (b) {
      b.addEventListener('click', function () { animate(zoomAt(+b.getAttribute('data-zs'), vb[0] + vb[2] / 2, vb[1] + vb[3] / 2)); });
    });
    function toMap(cx, cy) { var r = svg.getBoundingClientRect(); return [vb[0] + (cx - r.left) / r.width * vb[2], vb[1] + (cy - r.top) / r.height * vb[3]]; }
    svg.addEventListener('wheel', function (e) {
      if (!e.ctrlKey && !e.metaKey) return;
      e.preventDefault(); cancelAnimationFrame(anim);
      var p = toMap(e.clientX, e.clientY); setVB(zoomAt(Math.exp(-e.deltaY * 0.004), p[0], p[1]));
    }, { passive: false });
    var pts = {}, drag = false, moved = false, last = null;
    function ptsList() { return Object.keys(pts).map(function (k) { return pts[k]; }); }
    svg.addEventListener('pointerdown', function (e) {
      pts[e.pointerId] = [e.clientX, e.clientY]; moved = false;
      var l = ptsList();
      if (l.length === 2 || box.classList.contains('zoomed')) { drag = true; last = null; }
    });
    svg.addEventListener('pointermove', function (e) {
      if (!pts[e.pointerId]) return;
      var prev = pts[e.pointerId]; pts[e.pointerId] = [e.clientX, e.clientY];
      if (!drag) return;
      var l = ptsList(), r = svg.getBoundingClientRect(), s = vb[2] / r.width;
      if (l.length === 1) {
        var dx = e.clientX - prev[0], dy = e.clientY - prev[1];
        if (Math.abs(dx) + Math.abs(dy) > 3 && !moved) { moved = true; try { svg.setPointerCapture(e.pointerId); } catch (x) {} }
        if (moved) setVB([vb[0] - dx * s, vb[1] - dy * s, vb[2], vb[3]]); else pts[e.pointerId] = prev;
      } else if (l.length === 2) {
        var d = Math.hypot(l[0][0] - l[1][0], l[0][1] - l[1][1]), m = [(l[0][0] + l[1][0]) / 2, (l[0][1] + l[1][1]) / 2];
        if (last) { var p = toMap(m[0], m[1]); setVB(zoomAt(d / last, p[0], p[1])); moved = true; }
        last = d;
      }
    });
    function up(e) { delete pts[e.pointerId]; last = null; if (!ptsList().length) drag = false; }
    svg.addEventListener('pointerup', up); svg.addEventListener('pointercancel', up);
    paint('terr');
    /* ссылка на страну и режим карты: #strany/GEO, #strany/coal, #strany/coal/GEO (без перезагрузки и запросов) */
    function setHash() {
      if ((location.hash || '').split('/')[0] !== '#strany') return;
      var p = ['strany']; if (cur !== 'terr') p.push(cur); if (sel) p.push(sel.getAttribute('data-i'));
      var h = '#' + p.join('/');
      if (h !== location.hash) { try { history.replaceState(null, '', h); } catch (x) {} }
    }
    document.addEventListener('cc:route', function (e) {
      var d = e.detail; if (d.view !== 'strany') return;
      var mode = null, iso = null;
      d.sub.forEach(function (x) { if (has(SC, x)) mode = x; else if (/^[A-Z]{2,3}$/.test(x)) iso = x; });
      if (mode) { $$('.mapm button').forEach(function (b) { b.setAttribute('aria-pressed', String(b.getAttribute('data-m') === mode)); }); paint(mode); }
      var el = iso ? svg.querySelector('.mc[data-i="' + iso + '"]') : null;
      if (el) select(el);
      setTimeout(function () { box.scrollIntoView({ block: 'center' }); }, 60);
    });
  })(); } catch (e) {}

  /* ── «Страны»: интерактивы (из чего свет, гора техники, поток отходов, счётчик, пластик ЕС, гонка, лес, своя страна) ── */
  try { (function () {
    var wd = document.getElementById('wdata'), tpl = document.getElementById('csel-tpl'); if (!wd || !tpl) return;
    var W = JSON.parse(wd.getAttribute('data-j'));
    var rowOf = {}; $$('#ctable tbody tr').forEach(function (r) { rowOf[r.getAttribute('data-i')] = r; });
    var DEC = LANG === 'en' ? '.' : ',', GRP = LANG === 'en' ? ',' : ' ';
    function fmt(v, d) { var p = Math.abs(v).toFixed(d).split('.'); p[0] = p[0].replace(/\B(?=(\d{3})+(?!\d))/g, GRP); return (v < 0 && +p.join('.') !== 0 ? '−' : '') + p.join(DEC); }
    function nm(k) { if (k === 'WORLD') return T('Весь мир'); var r = rowOf[k]; return r ? norm(r.cells[0].textContent) : k; }
    function cv(k, m) { var r = rowOf[k], c = r && r.querySelector('[data-m="' + m + '"]'); if (!c) return null; var v = parseFloat(c.getAttribute('data-v')); return isNaN(v) || v === -999 ? null : v; }
    function ct(k, m) { var r = rowOf[k], c = r && r.querySelector('[data-m="' + m + '"]'); return c ? norm(c.textContent) : '—'; }
    function flag(k) { return k === 'WORLD' ? '' : '<i class="fl f-' + esc(k.toLowerCase()) + '" aria-hidden="true"></i>'; }
    function fast() { return fxNow() === 'fast'; }
    var opts = Array.prototype.slice.call(tpl.options).map(function (o) { return [o.value, norm(o.textContent)]; })
      .sort(function (a, b) { return a[1].localeCompare(b[1], LANG); });
    function fillSel(box, withWorld, onch, def) {
      var sel = box.querySelector('.csel select'), fl = box.querySelector('.csel .fl');
      sel.innerHTML = '';
      if (withWorld) sel.appendChild(new Option(T('Весь мир'), 'WORLD'));
      opts.forEach(function (o) { sel.appendChild(new Option(o[1], o[0])); });
      sel.value = def || sel.getAttribute('data-def');
      function upd() {
        if (fl) { fl.className = 'fl f-' + sel.value.toLowerCase(); fl.hidden = sel.value === 'WORLD'; }
        $$('.quick button', box).forEach(function (b) { b.setAttribute('aria-pressed', String(b.getAttribute('data-k') === sel.value)); });
        onch(sel.value);
      }
      sel.addEventListener('change', upd);
      $$('.quick button', box).forEach(function (b) { b.addEventListener('click', function () { sel.value = b.getAttribute('data-k'); upd(); }); });
      upd();
      return function (k) { if (has(W, k) || k === 'WORLD') { sel.value = k; upd(); } };
    }
    function once(el, fn) { /* один раз, когда блок впервые виден на экране */
      if (!('IntersectionObserver' in window)) { fn(); return; }
      var io = new IntersectionObserver(function (es) { if (es.some(function (e) { return e.isIntersecting; })) { io.disconnect(); fn(); } }, { threshold: 0.35 });
      io.observe(el);
    }

    /* из чего электричество */
    (function () {
      var box = document.querySelector('.mixw'); if (!box) return;
      var names = $$('.mixlg span', box).map(function (s) { return norm(s.textContent); });
      var rows = $$('.mixr', box);
      function paint(row, k) {
        var d = W[k], mix = d && d[1];
        row.querySelector('.mixn').innerHTML = flag(k) + esc(nm(k)) + (d && d[2] ? ' <small>' + esc(String(d[2])) + '</small>' : '');
        row.classList.toggle('nodata', !mix);
        $$('.mx', row).forEach(function (s, i) {
          var v = mix ? mix[i] : 0;
          s.style.setProperty('--w', v + '%'); s.title = names[i] + ': ' + fmt(v, 1) + '%';
        });
        row.setAttribute('data-nd', T('нет данных'));
      }
      paint(rows[1], 'WORLD');
      fillSel(box, false, function (k) { paint(rows[0], k); });
    })();

    /* счётчик электроотходов, пока открыта глава */
    (function () {
      var tk = document.querySelector('.ticker'); if (!tk) return;
      var out = tk.querySelector('.tk-n'), rate = +tk.getAttribute('data-rate'), view = tk.closest('.view'), t0 = null;
      setInterval(function () {
        if (view.hidden || document.hidden) { t0 = null; return; }
        if (t0 === null) t0 = Date.now();
        out.textContent = fmt((Date.now() - t0) / 1000 * rate, 0);
      }, 200);
    })();

    /* гора техники */
    (function () {
      var box = document.querySelector('.pilew'); if (!box) return;
      var pile = box.querySelector('.pile'), txt = box.querySelector('.pile-t'), sc = box.querySelector('.pile-scale'), inp = document.getElementById('pile-n'), cur;
      function draw(k) {
        cur = k;
        var n = Math.max(1, Math.min(12, parseInt(inp.value, 10) || 1)), ew = cv(k, 'ew'), coll = cv(k, 'coll');
        if (ew === null) { pile.innerHTML = ''; txt.textContent = T('Для этой страны нет данных'); sc.textContent = ''; return; }
        var kg = ew * n, unit = Math.max(1, Math.ceil(kg / 140)), cnt = Math.max(1, Math.round(kg / unit)), ok = coll === null ? 0 : Math.round(cnt * coll / 100);
        var h = '';
        for (var i = 0; i < cnt; i++) h += '<svg class="pi' + (i < ok ? ' ok' : '') + '" style="--i:' + i + '"><use href="#ic' + ((i * 7 + 3) % 6) + '"></use></svg>';
        pile.innerHTML = h;
        var s = coll === null ? T('В стране «%c» не ведут учёт собранных электроотходов: куда девается вся эта техника, неизвестно.')
          : n === 1 ? T('Один человек в стране «%c» за год выбрасывает около %k кг техники. Официально собирают %s кг, остальное — неизвестно где.')
          : T('Ваша семья из %n человек в стране «%c» за год выбрасывает около %k кг техники. Официально собирают %s кг, остальное — неизвестно где.');
        txt.textContent = s.replace('%n', n).replace('%c', nm(k)).replace('%k', fmt(kg, kg < 10 ? 1 : 0)).replace('%s', fmt(kg * (coll || 0) / 100, kg * (coll || 0) / 100 < 10 ? 1 : 0));
        sc.textContent = T('1 значок = %k кг').replace('%k', unit);
      }
      inp.addEventListener('input', function () { draw(cur); });
      fillSel(box, false, draw);
    })();

    /* поток: сколько собрано и сколько пропало */
    (function () {
      var box = document.querySelector('.ewflow'); if (!box) return;
      var svg = box.querySelector('.flowsvg'), st = { c: 0, t: 0 }, anim = 0;
      function tons(v) { return v >= 1000 ? fmt(v / 1000, 1) + ' ' + T('млн т') : fmt(v, v < 10 ? 1 : 0) + ' ' + T('тыс. т'); }
      function render(c, tot, nd) {
        var H = 200, y0 = 30, g = 14, h1 = Math.max(nd ? 0 : 3, H * c), h2 = H - h1, x0 = 46, x1 = 520;
        var r1y = y0 - g / 2, r2y = r1y + h1 + g;
        function rib(ya, yb, h, cls) { return '<path class="' + cls + '" d="M' + x0 + ' ' + ya + 'C' + (x0 + 200) + ' ' + ya + ' ' + (x1 - 200) + ' ' + yb + ' ' + x1 + ' ' + yb + 'L' + x1 + ' ' + (yb + h) + 'C' + (x1 - 200) + ' ' + (yb + h) + ' ' + (x0 + 200) + ' ' + (ya + h) + ' ' + x0 + ' ' + (ya + h) + 'z"></path>'; }
        var s = '<rect class="fl-n" x="26" y="' + y0 + '" width="20" height="' + H + '"></rect>';
        if (!nd) s += rib(y0, r1y, h1, 'fl-ok') + '<rect class="fl-okn" x="' + x1 + '" y="' + r1y + '" width="20" height="' + h1 + '"></rect>';
        s += rib(y0 + h1, nd ? r1y : r2y, h2, 'fl-lost') + '<rect class="fl-lostn" x="' + x1 + '" y="' + (nd ? r1y : r2y) + '" width="20" height="' + h2 + '"></rect>';
        s += '<text x="26" y="' + (y0 - 10) + '" class="fl-t">' + esc(T('Выброшено')) + ' · ' + esc(tons(tot)) + '</text>';
        if (!nd) s += '<text x="' + (x1 - 8) + '" y="' + (r1y + Math.max(h1 / 2, 6) + 4) + '" text-anchor="end" class="fl-t ok">' + esc(T('Собрано и переработано официально')) + ' · ' + fmt(c * 100, 1) + '%</text>';
        s += '<text x="' + (x1 - 8) + '" y="' + ((nd ? r1y : r2y) + h2 / 2 + 4) + '" text-anchor="end" class="fl-t lost">' + esc(nd ? T('Учёт не ведётся') : T('Неизвестно куда')) + (nd ? '' : ' · ' + fmt((1 - c) * 100, 1) + '%') + '</text>';
        svg.innerHTML = s;
      }
      function draw(k) {
        var d = W[k], tot = d && d[4], doc = d && d[5], nd = doc === null || doc === undefined;
        if (!tot) { svg.innerHTML = '<text x="320" y="130" text-anchor="middle" class="fl-t">' + esc(T('Для этой страны нет данных')) + '</text>'; st = { c: 0, t: 0 }; return; }
        var c = nd ? 0 : Math.min(1, doc / tot), from = { c: st.c, t: st.t || tot }, t0 = performance.now();
        cancelAnimationFrame(anim);
        if (fast()) { st = { c: c, t: tot }; render(c, tot, nd); return; }
        (function step(now) {
          var q = Math.min(1, (now - t0) / 600), e = 1 - Math.pow(1 - q, 3);
          st = { c: from.c + (c - from.c) * e, t: from.t + (tot - from.t) * e };
          render(st.c, st.t, nd);
          if (q < 1) anim = requestAnimationFrame(step);
        })(t0);
        setTimeout(function () { if (st.c !== c) { st = { c: c, t: tot }; render(c, tot, nd); } }, 700);
      }
      fillSel(box, true, draw);
    })();

    /* пластик ЕС: подложка — копия большой карты */
    (function () {
      var box = document.querySelector('.plast'), src = document.querySelector('.wmap .wm-g'); if (!box || !src) return;
      var base = box.querySelector('.pm-base'), g = src.cloneNode(true), dest = {};
      $$('.plist li', box).forEach(function (li) { var f = li.querySelector('.fl'); if (f) dest[f.className.replace(/.*f-(\w+).*/, '$1').toUpperCase()] = !li.classList.contains('nono'); });
      $$('[data-i]', g).forEach(function (el) {
        var i = el.getAttribute('data-i');
        el.removeAttribute('style'); el.classList.remove('sel');
        if (el.tagName.toLowerCase() === 'a') el.setAttribute('tabindex', '-1');
        if (i in dest) el.classList.add(dest[i] ? 'pm-ok' : 'pm-no');
        else if (el.hasAttribute('data-eu')) el.classList.add('pm-eu');
      });
      while (g.firstChild) base.appendChild(g.firstChild);
      once(box, function () { box.classList.add('go'); });
    })();

    /* гонка выбросов */
    (function () {
      var box = document.querySelector('.race'); if (!box) return;
      var R = JSON.parse(box.getAttribute('data-r')), y0 = R.y0, N = R.w.length, codes = Object.keys(R.s), TOP = 10, RH = 30;
      var bars = box.querySelector('.race-bars'), yl = box.querySelector('.race-y'), wl = box.querySelector('.race-w'), rg = box.querySelector('.race-r'), pb = box.querySelector('.race-play');
      bars.style.height = TOP * RH + 'px';
      var el = {};
      codes.forEach(function (c) {
        var d = document.createElement('div'); d.className = 'rb';
        d.innerHTML = '<span class="rb-n">' + flag(c) + esc(nm(c)) + '</span><span class="rb-t"><i></i></span><b></b>';
        bars.appendChild(d); el[c] = d;
      });
      function at(arr, yf) { var i = Math.max(0, Math.min(N - 1, Math.floor(yf - y0))), j = Math.min(N - 1, i + 1), f = yf - y0 - i; return arr[i] + (arr[j] - arr[i]) * Math.max(0, Math.min(1, f)); }
      function draw(yf) {
        var vals = codes.map(function (c) { return [c, at(R.s[c], yf)]; }).sort(function (a, b) { return b[1] - a[1]; });
        var mx = vals[0][1] || 1, w = at(R.w, yf);
        vals.forEach(function (v, r) {
          var d = el[v[0]];
          d.style.transform = 'translateY(' + Math.min(r, TOP) * RH + 'px)';
          d.style.opacity = r < TOP ? 1 : 0;
          d.querySelector('.rb-t i').style.width = (v[1] / mx * 100) + '%';
          d.querySelector('b').textContent = fmt(v[1], v[1] < 10 ? 1 : 0) + ' · ' + fmt(w ? v[1] / w * 100 : 0, 0) + '%';
        });
        yl.textContent = Math.floor(yf); wl.textContent = T('Весь мир: %v млрд т').replace('%v', fmt(w, 0));
      }
      var playing = false, last = 0, yf = 2025;
      function stop() { playing = false; pb.textContent = '▶'; pb.setAttribute('aria-label', T('Запустить')); }
      function tick(now) {
        if (!playing) return;
        yf = Math.min(2025, yf + (now - last) / 1000 * 9); last = now;
        rg.value = Math.floor(yf); draw(yf);
        if (yf >= 2025) stop(); else requestAnimationFrame(tick);
      }
      function play() {
        if (fast()) { yf = 2025; rg.value = 2025; draw(yf); return; }
        if (yf >= 2025) yf = 1850;
        playing = true; pb.textContent = '❚❚'; pb.setAttribute('aria-label', T('Пауза')); last = performance.now(); requestAnimationFrame(tick);
      }
      pb.addEventListener('click', function () { if (playing) stop(); else play(); });
      rg.addEventListener('input', function () { stop(); yf = +rg.value; draw(yf); });
      draw(2025);
      once(box, function () { if (!fast()) { yf = 1850; play(); } });
    })();

    /* тающий лес */
    (function () {
      var box = document.querySelector('.sq'); if (!box) return;
      var s0 = box.querySelector('.sq0'), s1 = box.querySelector('.sq1'), yl = box.querySelector('.sqy'), txt = box.querySelector('.sqtxt'), YRS = [2000, 2010, 2015, 2020, 2025], tm = [];
      function draw(k) {
        tm.forEach(clearTimeout); tm = [];
        var fs = W[k] && W[k][3];
        if (!fs) { txt.textContent = T('Для этой страны нет данных'); s0.style.transform = s1.style.transform = 'scale(0)'; yl.textContent = ''; return; }
        var mx = Math.max.apply(null, fs), sc = function (a) { return 'scale(' + Math.sqrt(a / mx) + ')'; };
        var dA = fs[4] - fs[0], p = dA / fs[0] * 100;
        box.classList.toggle('loss', dA < 0);
        s0.style.transform = sc(fs[0]);
        var parts = [];
        if (Math.abs(p) < 0.5) parts.push(T('Площадь лесов почти не изменилась.'));
        else {
          parts.push(T(dA < 0 ? 'С 2000 по 2025 год лесов стало меньше на %a млн га (%p).' : 'С 2000 по 2025 год лесов стало больше на %a млн га (%p).')
            .replace('%a', fmt(Math.abs(dA), Math.abs(dA) < 1 ? 2 : 1)).replace('%p', (p > 0 ? '+' : '') + fmt(p, 1) + '%'));
          parts.push(T('Это в среднем %f футбольных полей в день.').replace('%f', fmt(Math.abs(dA) * 1e6 / 0.714 / 9132, 0)));
        }
        parts.push(fs[4] < 0.1 ? T('Лес в 2025 году: %a тыс. га.').replace('%a', fmt(fs[4] * 1000, fs[4] < 0.01 ? 1 : 0)) : T('Лес в 2025 году: %a млн га.').replace('%a', fmt(fs[4], fs[4] < 1 ? 2 : 1)));
        txt.innerHTML = '<p class="sqn">' + flag(k) + esc(nm(k)) + '</p>' + parts.map(function (x) { return '<p>' + esc(x) + '</p>'; }).join('');
        if (fast()) { s1.style.transform = sc(fs[4]); yl.textContent = '2025'; return; }
        s1.style.transform = sc(fs[0]); yl.textContent = '2000';
        YRS.forEach(function (y, i) { if (i) tm.push(setTimeout(function () { s1.style.transform = sc(fs[i]); yl.textContent = y; }, i * 650)); });
      }
      fillSel(box, false, draw);
    })();

    /* ваша страна в восьми строках */
    (function () {
      var box = document.querySelector('.mycty'); if (!box) return;
      var head = box.querySelector('.mine-h'), rows = $$('.mine-r', box), wt = cv;
      function draw(k) {
        var world = k === 'WORLD';
        head.innerHTML = world ? '<p class="muted">' + esc(T('Выберите страну вверху')) + '</p>'
          : '<h3>' + flag(k) + esc(nm(k)) + '</h3>' + (rowOf[k] && rowOf[k].hasAttribute('data-c') ? '<a href="#c-' + esc(k.toLowerCase()) + '">' + esc(T('Подробная карточка →')) + '</a>' : '');
        rows.forEach(function (r) {
          var m = r.getAttribute('data-m'), w = r.getAttribute('data-w'), wv = w === '' ? null : +w;
          var v = world ? wv : wt(k, m), vb = r.querySelector('.mine-v'), cmp = r.querySelector('.mine-c');
          if (world) vb.textContent = wv === null ? '—' : (m === 'for' ? (wv > 0 ? '+' : '') + fmt(wv, 1) + '%' : fmt(wv, wv < 10 ? 1 : 0) + (/^(lowc|acc|coll|cumsh)$/.test(m) ? '%' : ''));
          else vb.textContent = m === 'coll' && v === null && cv(k, 'ew') !== null ? T('учёт не ведётся') : ct(k, m);
          var c = '';
          if (!world && v !== null && wv !== null) {
            var ref = m === 'cons' ? +rows[0].getAttribute('data-w') : wv;
            if (m !== 'for') c = Math.abs(v - ref) <= ref * 0.1 ? T('около среднего') : v > ref ? T('выше среднего') : T('ниже среднего');
            c += (c ? ' · ' : '') + T('мир: %w').replace('%w', m === 'for' ? fmt(ref, 1) + '%' : fmt(ref, ref < 10 ? 1 : 0) + (/^(lowc|acc|coll)$/.test(m) ? '%' : ''));
            r.setAttribute('data-s', m === 'for' ? (v < 0 ? 'bad' : 'good') : ((v > ref) === /^(terr|cons|ew)$/.test(m) ? 'bad' : 'good'));
          } else r.removeAttribute('data-s');
          cmp.textContent = c;
        });
      }
      var setMine = fillSel(box, true, function (k) {
        draw(k);
        /* ссылкой на «свою страну» можно поделиться: #strany-vyvod/GEO */
        if ((location.hash || '').split('/')[0] === '#strany-vyvod') {
          var h = '#strany-vyvod' + (k === 'WORLD' ? '' : '/' + k);
          if (h !== location.hash) { try { history.replaceState(null, '', h); } catch (x) {} }
        }
      }, LANG === 'ka' ? 'GEO' : 'WORLD');
      document.addEventListener('cc:route', function (e) {
        var d = e.detail;
        if (d.view === 'strany-vyvod' && /^[A-Z]{2,3}$/.test(d.sub[0] || '')) { setMine(d.sub[0]); setTimeout(function () { box.scrollIntoView({ block: 'start' }); }, 60); }
      });
    })();
  })(); } catch (e) {}

  /* ── маршруты: несколько разделов, у каждого своё меню глав ── */
  var views = $$('.view'), ids = views.map(function (v) { return v.getAttribute('data-view'); });
  var secViews = {};
  views.forEach(function (v) { var sc = v.getAttribute('data-section'); if (sc !== 'home') (secViews[sc] = secViews[sc] || []).push(v); });
  var subs = $$('.subnav[data-sec]'), navSec = $$('[data-nav-sec]'), pager = document.getElementById('pager');
  var navHome = document.getElementById('nav-home');
  var ANCHOR = /^[A-Za-z0-9-]{1,40}$/;
  var first = true, doneT = null, navTok = 0;
  function show(id) {
    var target = null, sub = [];
    /* подмаршрут: #strany/coal/GEO — глава, затем параметры для её интерактивов (проверяют их сами) */
    if (id.indexOf('/') > 0) { sub = id.split('/').slice(1, 4); id = id.split('/')[0]; }
    if (ids.indexOf(id) === -1) {
      /* якорь внутри главы (#c-nor): открыть главу и прокрутить к нему */
      var el = ANCHOR.test(id) ? document.getElementById(id) : null;
      var holder = el && el.closest ? el.closest('.view') : null;
      if (holder) { target = el; id = holder.getAttribute('data-view'); } else id = ids[0];
    }
    var view = views[ids.indexOf(id)], sec = view.getAttribute('data-section'), list = secViews[sec] || null;
    var still = fxNow() === 'fast' || document.visibilityState !== 'visible';
    clearTimeout(doneT);
    views.forEach(function (v) {
      var on = v === view;
      v.hidden = !on; v.classList.remove('on'); v.classList.remove('done');
      if (on) {
        v.classList.add('done');
        if (!still) {
          var tk = ++navTok;
          requestAnimationFrame(function () { requestAnimationFrame(function () {
            if (tk !== navTok || v.hidden) return;
            v.classList.remove('done'); void v.offsetWidth; v.classList.add('on');
            runOdo(v);
            doneT = setTimeout(function () { v.classList.add('done'); }, 1600);
          }); });
        }
      }
    });
    root.setAttribute('data-ch', id);
    var activeSub = null;
    subs.forEach(function (n) { var on = n.getAttribute('data-sec') === sec; n.hidden = !on; if (on) activeSub = n; });
    navSec.forEach(function (a) { if (a.getAttribute('data-nav-sec') === sec) a.setAttribute('aria-current', 'page'); else a.removeAttribute('aria-current'); });
    if (sec === 'home') navHome.setAttribute('aria-current', 'page'); else navHome.removeAttribute('aria-current');
    var p = '';
    if (list && activeSub) {
      var i = list.indexOf(view), links = $$('a', activeSub), prog = activeSub.querySelector('.progress i');
      links.forEach(function (a) { if (a.getAttribute('href') === '#' + id) a.setAttribute('aria-current', 'page'); else a.removeAttribute('aria-current'); });
      if (prog) prog.style.width = ((i + 1) / list.length * 100) + '%';
      if (links[i] && !first) links[i].scrollIntoView({ block: 'nearest', inline: 'center' });
      var prevId = i > 0 ? list[i - 1].getAttribute('data-view') : 'glavnaya', prevT = i > 0 ? list[i - 1].getAttribute('data-title') : T('Все темы');
      p += '<a class="prev" href="#' + prevId + '"><span class="label">' + esc(T('← Назад')) + '</span><b>' + esc(prevT) + '</b></a>';
      if (i < list.length - 1) p += '<a class="next" href="#' + list[i + 1].getAttribute('data-view') + '"><span class="label">' + esc(T('Дальше →')) + '</span><b>' + esc(list[i + 1].getAttribute('data-title')) + '</b></a>';
    } else {
      p += '<a class="prev" href="#strany"><span class="label">' + esc(T('Начать →')) + '</span><b>' + esc(T('Раздел «Страны»')) + '</b></a>';
      p += '<a class="next" href="#telefon"><span class="label">' + esc(T('Начать →')) + '</span><b>' + esc(T('Раздел «Смартфон»')) + '</b></a>';
    }
    pager.innerHTML = p;
    if (target) { var tg = target; setTimeout(function () { tg.scrollIntoView({ block: 'start' }); }, first ? 60 : 0); }
    else if (!first) window.scrollTo(0, 0);
    if (sub.length) document.dispatchEvent(new CustomEvent('cc:route', { detail: { view: id, sub: sub } }));
    first = false;
  }
  window.addEventListener('hashchange', function () { show((location.hash || '').slice(1)); });
  show((location.hash || '').slice(1));
})();
