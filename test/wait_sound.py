import sys; sys.path.insert(0,'/home/claude/toonml')
import wave
src=open('soak_sound.py').read()
pre=src[:src.index('MG,FG=.56')]
pre=pre[:pre.index('SHOT=[]')]+'SHOT=[]\n'+pre[pre.index('def bus():'):]
pre=pre.replace("toonml/soak/tl.json","toonml/wait/tl.json")
exec(pre)
exec('\n'.join(l for l in src.split('\n') if l.startswith(('def drip','def pour','def thud','def swsh'))))
def thud(g=1): t=T(.22); return np.sin(2*np.pi*(95*np.exp(-t*18)+45)*t)*np.exp(-t*15)*g+hp(noise(.22),2500)*np.exp(-t*90)*.25
T2,T3,T4,T5,T6,T7,T8=2.4,4.6,6.8,9.0,11.0,12.7,14.1
# s1: tapping the watch, she slips in, door slams
groove(0,2.0,124,SLY,.8)
for q in range(5): add(fx,tick(),.18+q*.35,.45,.3)
add(fx,blup(420) if 'blup' in dir() else pop(420),.05,.35); add(fx,slide(500,900,.22),1.35,.14,.4); add(fx,slam(),2.08,.8,.4)
# waiting: ticking clock, the beat slows each jump
for t0,t1,step in ((2.4,4.6,.5),(4.6,6.8,.55),(6.8,9.0,.4),(9.0,11.0,.25)):
    x=t0
    while x<t1-.05: add(fx,tick(),x,.30,.2); x+=step
groove(2.4,4.6,96,MAJ,.55,lead=False); add(fx,pop(300),3.45,.3); add(fx,slide(420,220,.6),3.45,.14)
for t0 in (T3,T4,T5): add(fx,whoosh(.3,3200),t0-.12,.45); add(fx,thud(),t0,.6); add(fx,bell(n(79),.7),t0+.05,.22)
for q in (4.9,5.9): add(fx,snore(.55,70),q,.30,-.2)
add(mus,ep((45,52,57,60),2.0),4.65,.3)
add(fx,slide(180,520,1.2),6.85,.13); add(fx,creak(.5,160),8.1,.18); add(mus,ep((43,50,55,58),2.0),6.85,.3)
add(fx,whoosh(1.6,900),9.05,.25); add(mus,ep((41,48,53,56),1.9),9.05,.34); add(fx,creak(.7,120),9.7,.22,-.4)
# skeleton reveal
mus[int(10.95*SR):int(11.3*SR)]=0; add(fx,boom(1.2,70),11.0,.55)
for q,m in enumerate((76,72,79,69,74)): add(fx,bell(n(m),.14),11.08+q*.07,.28,(-1)**q*.3)
# door: ta-da, then she turns back
add(fx,creak(.25,300),11.25,.2,.4)
for i,m in enumerate((72,76,79,84)): add(fx,bell(n(m),.9),11.55+i*.07,.18,.3)
add(fx,slide(700,240,.5),12.85,.2,.3); add(fx,slide(400,900,.25),13.55,.14,.4); add(fx,slam(),13.9,.95,.4); add(fx,boom(.8,80),13.9,.4)
# jaw drop
add(fx,slide(900,140,.4),14.3,.2); add(fx,thud(),14.62,.7)
for q in range(9): add(fx,tick(),14.64+q*.045*(1+q*.05),.4,(-1)**q*.3)
groove(14.75,D-.05,118,SLY,.9)
out=mus*.56+fx*.75; out=np.tanh(out*1.05); f=int(.04*SR); out[-f:]*=np.linspace(1,0,f)[:,None]; out/=np.abs(out).max()/.9
w=wave.open('wait/mix.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out[:int(D*SR)]*32767).astype('<i2').tobytes()); w.close()
print('ok')
