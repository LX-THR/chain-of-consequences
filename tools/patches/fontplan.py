import re,sys,json
html=open(sys.argv[1],encoding='utf-8').read()
chars=set(ord(c) for c in html)
out=[]
for css in sys.argv[2:]:
    t=open(css).read()
    for sub,body in re.findall(r'/\* ([a-z-]+) \*/\s*@font-face\s*\{(.*?)\}',t,re.S):
        fam=re.search(r"font-family: '([^']+)'",body).group(1)
        w=re.search(r'font-weight: (\d+)',body).group(1)
        url=re.search(r'url\((https://[^)]+)\)',body).group(1)
        rng=re.search(r'unicode-range: ([^;]+);',body).group(1)
        cps=set()
        for r in rng.split(','):
            r=r.strip()[2:]
            a,_,b=r.partition('-'); a=int(a,16); b=int(b,16) if b else a
            cps.update(range(a,b+1))
        hit=sorted(chars&cps)
        out.append(dict(fam=fam,w=w,sub=sub,url=url,rng=rng,need=bool(hit),sample=''.join(chr(c) for c in hit[:8])))
json.dump(out,open(sys.argv[1]+'.plan.json','w'))
for o in out:
    if o['need']: print(o['fam'],o['w'],o['sub'],repr(o['sample']))
print('needed urls:',len({o['url'] for o in out if o['need']}))
