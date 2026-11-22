import json,sys,os,shutil
F,S,W=sys.argv[1:4]
keep=json.load(open(S+'/fontdl/keep.json'))
os.makedirs(W+'/fonts',exist_ok=True)
slug={'Unbounded':'unbounded','Onest':'onest','JetBrains Mono':'jetbrains-mono','Noto Sans Georgian':'noto-georgian'}
names={}
css=[]
for o in keep:
    n=names.setdefault(o['url'],'%s-%s.woff2'%(slug[o['fam']],o['sub']))
    shutil.copy(S+'/fontdl/files/'+os.path.basename(o['url']),W+'/fonts/'+n)
    css.append("@font-face { font-family: '%s'; font-style: normal; font-weight: %s; font-display: swap; src: url(fonts/%s) format('woff2'); unicode-range: %s; }"%(o['fam'],o['w'],n,o['rng']))
h=open(F,encoding='utf-8').read()
def rep(a,b):
    global h
    assert h.count(a)==1,a[:80]; h=h.replace(a,b)
rep('<link rel="preconnect" href="https://fonts.googleapis.com">\n<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Unbounded:wght@300;400;600&family=Onest:wght@400;500;600&family=JetBrains+Mono:wght@400;600&display=swap">\n',
    '<style>\n/* Шрифты лежат рядом со страницей (OFL): сторонние серверы не видят посетителя */\n'+'\n'.join(css)+'\n</style>\n')
rep("  if (LANG === 'ka') {\n    var gf = document.createElement('link'); gf.rel = 'stylesheet';\n    gf.href = 'https://fonts.googleapis.com/css2?family=Noto+Sans+Georgian:wght@400;500;600&display=swap';\n    document.head.appendChild(gf);\n  }\n","")
open(F,'w',encoding='utf-8').write(h)
print(len(css),'faces',sorted(set(names.values())))
