from generate import *
for n in ['52','53','50','56']:
 f=next(Path('../../outputs/R2 250').glob(n+' *.step'))
 a=c.importers.importStep(str(f)).val().Solids()
 b=[]
 for i,v in enumerate(a):
  v=v.translate((195,9,-1) if n=='52' else (195,0,0))
  x,X,y,Y,z,Z=bb(v)
  if y<45 and z<-517 and Z>-595:
   b.append(v)
 m=c.Compound.makeCompound(b);m.exportBrep(n+'.brep');print(n,len(b))
 if b:m.exportStl(n+'.stl',tolerance=.05,angularTolerance=.15)
