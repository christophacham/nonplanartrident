from pathlib import Path
base=Path('../outputs/R2 250/Source')
exec((base/'pars.py').read_text().replace('base=Path(__file__).resolve().parents[3]',"base=Path('..')"))
fcode=(Path('../outputs/R2 250/Source')/'core.py').read_text().split('roots=')[1]
exclude=set(n for n,(u,v) in edges.items() if u==2547916 and n not in (7485,7487))
exec(('roots='+fcode).replace("Path(__file__).resolve().parents[1]/'10 R2 chassis.step'","Path('feet.step')"))
from util import *
feet=c.importers.importStep('feet.step').val().Solids()
k=[]
for i,q in enumerate(feet):
 x,X,y,Y,z,Z=bb(q)
 if z<-514 and y<42:
  show(i,q)
  k.append(q)
c.Compound.makeCompound(k).exportBrep('nearfoot.brep')
