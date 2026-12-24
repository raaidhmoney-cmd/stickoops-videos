import re,json,subprocess as sp
def P(f,*rs):
    s=open(f).read()
    for a,b in rs: assert s.count(a)==1,(f,s.count(a),a[:70]); s=s.replace(a,b)
    open(f,'w').write(s)
P('photofilm.py',
("(0,'v',R(520,1150,1.12,0,960),R(520,1100,1.30,0,940)","(0,'v0',R(610,1150,1.0,0,1130),R(600,1130,1.08,0,1110)"),
("film('photo',EDL_,dict(v=view,","def view0(c,t,a,d):\n    view(c,t,a,d); title(c,a+.3,'LOOK','BEHIND HER',330,120,150); k=8*math.sin(t*12); c.save(); c.resetMatrix(); q=(860+k*.4,980+k); z=cub([(720,560),(850,620),(890,760),(860,900)],False); S(c,z,40); S(c,z,22,'#ffe14a'); z=hexs_([(q[0]-62,q[1]-96),(q[0]+62,q[1]-96),(q[0],q[1])]); F(c,z,'#ffe14a'); S(c,z,12); c.restore()\nfilm('photo',EDL_,dict(v0=view0,v=view,"),
("s_,x,y=.16,1010,1330","s_,x,y=.22,945,1345"),
("text(c,lab,x,y-r_-22,38,cc,LN,8)","text(c,lab,min(max(x,190),890),y-r_-30,64,cc if cc!='#ff3b4e' else '#ffffff',LN,16)"),
("for x,s_ in ((-20,1),(1100,-1)): c.save(); c.resetMatrix(); c.translate(x,1360); c.scale(s_,1)","for x,s_ in ((20,1),(1060,-1)): c.save(); c.resetMatrix(); c.translate(x,1360); c.scale(s_*1.15,1.15)"),
("(-120,160)],False); F(c,z,'#f2b04a')","(-120,160)],False); F(c,z,'#c4691f')"),
(" [spark(c,240+(q*167)%640,360+(q*211)%800,.2+q*.13,.7) for q in range(7)];",""),
("title(c,a-.5,'WHO TAKES'","title(c,a-.12,'WHO TAKES'"))
P('norafilm.py',
("(0,'r',R(640,1130,1.62,-2,820),R(700,1110,1.80,0,820),'s','',1500),\n(1.55,'r',R(560,1050,.80,0,900),R(560,1050,.86,0,900),'s','whipl',1580)","(0,'r0',R(620,1060,.80,0,1090),R(680,1070,.88,0,1080),'s','',1620),\n(1.14,'r',R(650,1130,1.55,-2,820),R(690,1110,1.75,0,820),'s','zoom',1500)"),
("film('nora',EDL_,dict(r=room5,","def room0(c,t,a,d): room5(c,t,a,d); title(c,a+.3,'THE WITNESS IS','A SMART SPEAKER',250,112,122)\nfilm('nora',EDL_,dict(r0=room0,r=room5,"),
("title(c,a-.35,'WHAT","title(c,a-.05,'WHAT"))
P('chatfilm.py',
("(0,'sp',M0(1.0),M0(1.12),'s','',1165),","(0,'sp0',M0(1.0),M0(1.08),'s','',1165),\n(1.98,'so',(500,1130,1.15,3),(500,1120,1.32,0),'s','zoom',1560),\n(A_[1]-.10,'sp',M0(1.05),M0(1.16),'s','cut',1165),"),
("(540,960,1.0,-3),(540,960,1.12,3)","(540,960,1.12,-3),(540,960,1.24,3)"),
("film('chat',EDL_,dict(sp=split,","def split0(c,t,a,d):\n    split(c,t,a,d); a<1.55 and title(c,a+.3,\"HE'S IN THE\",'WRONG CHAT',620,130,170)\nfilm('chat',EDL_,dict(sp0=split0,sp=split,"),
("title(c,a-.2,\"WHO'S","title(c,a-.0,\"WHO'S"))
P('spiderfilm.py',
("def intro(c,t,a,d):\n    T=KT.TAU[0];","def dangle(c,T):\n    y=lerp(250,790,ez(seg(T,-.6,2.2)))+10*math.sin(T*5); x=1000+14*math.sin(T*2.2); L(c,x,-400,x,y-60,5,'#ffffff'); spidey(c,x,y,.50,T,dict(px=-.7,bob=.5))\ndef intro(c,t,a,d):\n    T=KT.TAU[0];"),
("    if T<1.0:      # through the binoculars","    c.save(); cam(c,*KT.OV[0]); dangle(c,T); c.restore()\n    if T<1.0:      # through the binoculars"),
("    if t<3.3: chr_(c,'mike',t,ML(t))\n    if t>11.75","    if t<3.3 and (KT.TAU[0] or 9)>3.48: chr_(c,'mike',t,ML(t))\n    if t>11.75"),
("title(c,a-.2,'WOULD","title(c,a-.0,'WOULD"))
P('partfilm.py',
("bright" if False else "k=bk(seg(a,.25,.45),1.5))","k=bk(seg(a,.10,.28),1.5)); title(c,a-.75,'HOW MANY ARE','HIDING IN YOURS?',1420,118,118)"),
("c.restore(); tv(c,T)\ndef s_wife","c.restore(); tv(c,T); T<1.5 and burst(c,205,1010,190,'LONELY','WIFE?','#ffe14a',-10+4*math.sin(T*6),bk(seg(T,-.3,-.1),1.4))\ndef s_wife"))
P('soakfilm.py',("title(c,a-1.15,'HOW LONG","title(c,a-.55,'HOW LONG"))
P('tripfilm.py',
("(0,'s1',R(610,1200,1.55,-1,900),R(640,1195,1.75,0,900)","(0,'s0',R(625,1200,1.50,0,980),R(640,1195,1.62,0,960)"),
("film('trip',EDL_,dict(s1=scene_,","film('trip',EDL_,dict(s0=lambda c,t,a,d:(scene_(c,t,a,d),title(c,a+.3,\"HE'D RATHER DIE\",'THAN TAKE 2 TRIPS',270,118,118)),s1=scene_,"))
for n,D in dict(photo=29.9,nora=28.0,chat=27.8,spider=30.9,part=24.5,soak=31.4,trip=32.4).items():
    d=json.load(open(n+'/tl.json')); t=[str(l['t0']) for l in d['lines']]; print(n,d['D'],'->',D,sp.run(['python3','lay2.py',n,str(D),','.join(t)],capture_output=True,text=True).stderr[-200:])
