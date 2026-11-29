// Одноразово: названия стран RU / EN / KA из CLDR (Intl.DisplayNames в Node) + ручные правки.
// Запуск: node tools/patches/make_names.js assets/world-data.json assets/world-names.json
const fs = require('fs');
const d = JSON.parse(fs.readFileSync(process.argv[2]));
const iso = JSON.parse(fs.readFileSync('/usr/share/iso-codes/json/iso_3166-1.json'))['3166-1'];
const a2 = {}; iso.forEach(c => { a2[c.alpha_3] = c.alpha_2; });
const L = ['ru', 'en', 'ka'].map(l => new Intl.DisplayNames([l], { type: 'region' }));
const FIX = {
  USA: ['США', 'USA', 'აშშ'], COD: ['ДР Конго', 'DR Congo', 'კდრ'], COG: ['Республика Конго', 'Republic of the Congo', 'კონგოს რესპუბლიკა'],
  HKG: ['Гонконг', 'Hong Kong', 'ჰონკონგი'], MAC: ['Макао', 'Macao', 'მაკაო'], MMR: ['Мьянма', 'Myanmar', 'მიანმარი'],
  PSE: ['Палестина', 'Palestine', 'პალესტინა'], KOR: ['Южная Корея', 'South Korea', 'სამხრეთ კორეა'], SWZ: ['Эсватини', 'Eswatini', 'ესვატინი'],
  GBR: ['Великобритания', 'United Kingdom', 'დიდი ბრიტანეთი'], COK: ['Острова Кука', 'Cook Islands', 'კუკის კუნძულები'],
  ARE: ['ОАЭ', 'UAE', 'არაბთა გაერთიანებული საამიროები'], CAF: ['ЦАР', 'Central African Republic', 'ცენტრალური აფრიკის რესპუბლიკა'],
  EU: ['Евросоюз', 'European Union', 'ევროკავშირი'], ZAF: ['ЮАР', 'South Africa', 'სამხრეთ აფრიკა'], FSM: ['Микронезия', 'Micronesia', 'მიკრონეზია'], GRL: ['Гренландия', 'Greenland', 'გრენლანდია'],
};
const out = {};
for (const k of Object.keys(d).sort()) {
  if (k === '_meta' || !d[k].reg) continue;
  let n = FIX[k] || L.map(x => x.of(a2[k]));
  n = n.map(s => s.replace(/ &amp; | & /g, ' and ').replace(/^St\. /, 'Saint ').replace(/о-ва/, 'острова'));
  out[k] = n;
}
fs.writeFileSync(process.argv[3], JSON.stringify(out, null, 0).replace(/\],/g, '],\n') + '\n');
console.log('названий:', Object.keys(out).length);
