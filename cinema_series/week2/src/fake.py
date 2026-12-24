"""python3 fake.py NAME D t1,t2..  a stand-in timeline so the pictures can be tested before the voices exist"""
import sys,json,re,os
n,D,AT=sys.argv[1],float(sys.argv[2]),[float(x) for x in sys.argv[3].split(',')]; os.makedirs(n,exist_ok=True)
L=[l.strip().split('|') for l in open(f'/home/claude/cb/L/{n}.txt') if l.strip()]; assert len(L)==len(AT),(len(L),len(AT)); out=[]; env=[0]*(int(D*60)+2)
for t,(sp,md,tx) in zip(AT,L):
    tx=re.sub(r'\[.*?\]\s*','',tx); sp='spidey' if n=='spider' and sp=='goo' else sp; w=tx.split(); u=t; ws=[]
    for x in w: d=.12+.045*len(x); ws.append((x,round(u,3),round(u+d,3))); [env.__setitem__(k,.7 if k%14<9 else .15) for k in range(int(u*60),min(len(env),int((u+d)*60)))]; u+=d+.03
    out.append(dict(line=tx,t0=t,t1=round(u,3),spk=sp,words=ws)); print(t,round(u,2),sp,tx)
json.dump(dict(D=D,lines=out,env=env),open(n+'/tl.json','w'))
