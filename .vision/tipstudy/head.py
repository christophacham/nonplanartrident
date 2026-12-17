import pickle,numpy as np,trimesh as tm
from pathlib import Path
root=Path('../../outputs/R2 250')
ref=pickle.load(open('../../.working-wire-motion/newhead.pkl','rb'))
fixed={n:tm.Trimesh(v,f,process=False) for n,(v,f)in ref.items()if not n.startswith('rail') and n not in ('31_57','35_0','35_1','35_2','35_3')}
air={n:tm.Trimesh(*ref[n],process=False)for n in ('35_0','35_1','35_2','35_3')}
fan={}
for i in [33,34]:
 g=tm.load(next(root.glob(str(i)+' *.stl')))
 if g.centroid[0]<-100:g.apply_translation([195.004,-153.251,204.809])
 fan[str(i)]=g
if __name__=='__main__':
 for n,m in (fixed|air|fan).items():
  if m.bounds[0,2]<38: print(n,m.bounds.flatten().round(3))
