from pathlib import Path
t=Path('native3.py').read_text()
t='from routes import *\n'+t.replace('make()\n','build()\n').replace('def newpath','del boxes["J2"],boxes["J3"]\nfor k in ["EV1","EV2"]: ports[k+"-1"]=["J1"]\ndef newpath')
t=t[:t.index('ids=[k')]+'''ids=[k for k in R if not k.startswith('H')]
N=len(ids)
start={};size=0;mass={}
for k in ids:
 start[k]=size
 q=R[k]['path']
 m=np.zeros_like(q)
 if k in active:
  m[1:-1]=1.
  if k=='LP' or k=='LN':m[:18]=0.
  if k=='RP' or k=='RN':m[:17]=0.
  if k.startswith('EC'):m[:19]=0.
  if k.startswith('EV'):m[1]=0.
  if not k.startswith('EV'):m[-2,:2]=0
 mass[k]=m
 size+=q.size
'''+t[t.index('def grad'):]
t=t.replace('if set((k1,k2))','if k1 not in active and k2 not in active:continue\n  if set((k1,k2))').replace('if delta>.38:continue','if delta>.38 or j*ds<3 or (len(p)-1-j)*ds<2:continue').replace('goal=.365','goal=.185').replace('if gap[b]<.075','if gap[b]<.04').replace('.33-gap0','.17-gap0').replace("if delta>.38","if delta>.18").replace('if gap0<.07','if gap0<.03').replace('range(27)','range(30)').replace("Path('log'+tag)","(d/('log'+tag))").replace("Path(tag+'.json')","(d/(tag+'.json'))").replace("pack('view'+tag+'.json')","pack(d/('view'+tag+'.json'))")
Path('../.working-full/solve.py').write_text(t)
