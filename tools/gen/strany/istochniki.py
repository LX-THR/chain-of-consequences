"""Глава «Источники»."""
from .core import *  # noqa: F401,F403 — общие помощники, данные, out
from .widgets import *  # noqa: F401,F403

# ═════════ 9. ИСТОЧНИКИ ═════════
GROUPS = [
    ('src-eco', ('Климат и энергия', 'Climate and energy', 'კლიმატი და ენერგია'), ('Выбросы, электричество, налоги', 'Emissions, electricity, taxes', 'ემისიები, ელექტროენერგია, გადასახადები'), ['gcb', 'gcbc', 'gcbcum', 'ember', 'coal', 'wb', 'chn', 'swe_tax', 'cri', 'nor_ev', 'nor_oil', 'cod_el', 'arm', 'cop28', 'cop30']),
    ('src-people', ('Законы и цели', 'Laws and targets', 'კანონები და მიზნები'), ('Тексты законов и стратегий', 'Texts of laws and strategies', 'კანონებისა და სტრატეგიების ტექსტები'), ['csddd', 'omni', 'clim', 'batt', 'flr', 'cmr', 'uflpa', 'nor_tr', 'deu_ksg', 'deu_kvbg', 'deu_lksg', 'fra_lec', 'fra_vig', 'gbr_cca', 'gbr_msa', 'jpn', 'kor', 'can_nz', 'can_s211', 'aus_cca', 'aus_msa', 'mex', 'zaf', 'nga', 'paris', 'irn_paris', 'dnk', 'chl', 'tur', 'ind', 'rus', 'kaz', 'vnm', 'qat', 'sau', 'are']),
    ('src-mining', ('Сырьё и леса', 'Raw materials and forests', 'ნედლეული და ტყეები'), ('Кобальт, никель, экспорт, площадь лесов', 'Cobalt, nickel, exports, forest area', 'კობალტი, ნიკელი, ექსპორტი, ტყის ფართობი'), ['cod_q', 'idn_ban', 'usgs_ni', 'aze', 'cop29', 'fao']),
    ('src-future', ('Отходы', 'Waste', 'ნარჩენები'), ('Электроника и пластик', 'Electronics and plastic', 'ელექტრონიკა და პლასტმასა'), ['gem', 'ship', 'tur_pl', 'swe_waste', 'gha']),
]
gr = ''
for cls, h, w, keys in GROUPS:
    gr += '<div class="srcgroup card %s"><h3>%s</h3><p class="what">%s</p><ol>\n%s</ol></div>\n' % (cls, t(*h), t(*w), ''.join('<li>%s</li>\n' % a(*S[k]) for k in keys))
body = chead(('Ссылки', 'Links', 'ბმულები'), ('Все источники раздела', 'All sources for this section', 'განყოფილების ყველა წყარო'),
             ('Только официальные: международные организации, правительства, научные базы. Ссылки открываются в новой вкладке.', 'Official only: international organisations, governments, scientific databases. Links open in a new tab.', 'მხოლოდ ოფიციალური: საერთაშორისო ორგანიზაციები, მთავრობები, სამეცნიერო ბაზები. ბმულები ახალ ჩანართში იხსნება.'))
body += '<div class="grid2">\n%s</div>\n' % gr
out.append(section('strany-istochniki', ('Источники', 'Sources', 'წყაროები'), body))
