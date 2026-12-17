import os, pickle, trimesh as tm,numpy as np, cadquery as cq
from pathlib import Path
base=Path('../outputs/R2 250')
ref=pickle.load(open('../.working-wire-motion/newhead.pkl','rb'))
offset=np.array([-195.004,153.251,-204.809])
def tess(g):
 v,f=g.tessellate(.03,.175)
 return np.array([a.toTuple()for a in v]),np.array(f)
top=cq.importers.importStep(str(base/'78 DownDraft M3/78 Cover with EZON and hardware.step')).solids().vals()
cover=[]
for j,g in enumerate(top):
 v,f=tess(g);print(j,np.round([*v.min(0),*v.max(0)],2),flush=True);cover.append((v,f))
for n in ['32_0','31_55','31_0','31_1']:
 print(n,np.round([*ref[n][0].min(0),*ref[n][0].max(0)],3),flush=True)
for h in ['cpap','4010']:
 rows=[(n,v+offset-([0,.65,0] if n in ['31_0','31_1'] else 0),f)for n,(v,f) in ref.items()if not n.startswith('rail') and n not in ('32_0','31_57') and not(h=='4010' and n in ['35_0','35_1','35_2','35_3'])]
 if h=='4010':
  for j in [3,7]:
   v,f=tess(cq.Shape.importBrep('../.working-cpap/31_'+str(j)+'.brep'));rows.append(('fan',v+offset,f))
  for j in [33,34]:
   g=tm.load(next(base.glob(str(j)+' *.stl')));rows.append(('duct',np.asarray(g.vertices),np.asarray(g.faces)))
 for j,(v,f)in enumerate(cover):rows.append(('78-'+str(j),v,f))
 pickle.dump(rows,open('illum/clipstudy/'+h+'.pkl','wb'))
