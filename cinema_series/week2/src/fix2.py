import json,subprocess as sp
def P(f,*rs):
    s=open(f).read()
    for a,b in rs: assert s.count(a)==1,(f,s.count(a),a[:70]); s=s.replace(a,b)
    open(f,'w').write(s)
P('kit.py',("def cap2(c,t):\n","""CLEAN=os.environ.get('CLEAN','1')=='1'
def cap3(c,t):
    \"\"\"owner, 25 Dec: plain white captions at 70% of the height, only what is said\"\"\"
    for i,ch in enumerate(CHK):
        s0=ch[0][1]-.04 if (i or ch[0][1]>.15) else -1; nx=CHK[i+1][0][1]-.05 if i+1<len(CHK) else 1e9; end=min(nx,ch[-1][2]+.22,CAPEND.get(ch[-1][0],1e9))
        if not(s0<=t<end): continue
        w=' '.join(q[0] for q in ch); f=skia.Font(TF,86); sz=86*min(1,900/f.measureText(w)); k=lerp(.90,1,ez(cl((t-s0)/.07))); c.save(); c.translate(W/2,H*.70); c.scale(k,k); text(c,w,0,sz*.35,sz,'#ffffff','#000000',sz*.17,sh=sz*.05); c.restore(); return
def cap2(c,t):
    if CLEAN: return cap3(c,t)
"""),("    if lid: return f\n","    if lid and not CLEAN: return f\n"))
P('act.py',("def title(c,a,l1,l2,y=430,s1=132,s2=146):\n","def title(c,a,l1,l2,y=430,s1=132,s2=146):\n    if KT.CLEAN: return\n"),('    """comic sound word"""\n','    """comic sound word"""\n    if KT.CLEAN: return\n'))
P('spiderfilm.py',('    """the programme\'s caption: who we are looking at"""\n','    """the programme\'s caption: who we are looking at"""\n    if KT.CLEAN: return\n'),("    if (KT.TAU[0] or 9)<1.6: return\n","    if KT.CLEAN or (KT.TAU[0] or 9)<1.6: return\n"))
s=open('partfilm.py').read(); s=s.replace("def burst(","def burst(*a,**k): return\ndef burst0(",1).replace("def tv(c,T,strip=True)","def tv(c,T,strip=False)",1); open('partfilm.py','w').write(s)
s=open('photofilm.py').read(); i=s.index("title(c,a+.3,'LOOK'"); j=s.index("\nfilm('photo'"); s=s[:i].rstrip('; ')+s[j:]; a="    lab and text(c,lab"; assert a in s; s=s.replace(a,"    lab and not KT.CLEAN and text(c,lab"); a="text(c,'GORGEOUS',540,1380,138,'#ff4f8f','#ffffff',26)"; assert a in s; s=s.replace(a,"None"); open('photofilm.py','w').write(s)
s=open('norafilm.py').read(); a=",\n(26.55,'fin',R(1010,1010,2.0,0,980),R(1010,1005,2.25,0,980),'s','zoom',1560)]"; assert a in s; s=s.replace(a,"]"); open('norafilm.py','w').write(s)
for n,D in dict(photo=29.3,nora=26.6,chat=27.0,spider=30.3,part=23.3,soak=31.0,trip=32.0).items():
    d=json.load(open(n+'/tl.json')); t=[str(l['t0']) for l in d['lines']]; print(n,D,sp.run(['python3','lay2.py',n,str(D),','.join(t)],capture_output=True,text=True).stderr[-200:])
