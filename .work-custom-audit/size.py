from parts import *
import re,sys
def inspect(k,n,s):
 b=bb(s)
 axes=set()
 for f in s.Faces():
  if f.geomType()!='CYLINDER':continue
  surf=f._geomAdaptor();r=surf.Radius();ax=np.array(surf.Axis().Direction().Coord());j=np.argmax(abs(ax))
  if abs(ax[j])<.99999 or r<1.34 or r>5.6:continue
  pt=np.delete(np.array(surf.Location().Coord()),j)
  a=bb(f)[:,j]; span=np.ptp(a)
  if span<.85:continue
  axes.add(('XYZ'[j],round(r*2,2),*pt.round(2).tolist(),*a.round(2).tolist()))
 print(k,n.split('/')[-1],b.ravel().round(2))
 for q in sorted(axes):print(' ',*q)
if __name__=='__main__':
 for j in sys.argv[1:]:
  if j=='41':
   for i in range(25):inspect(i,'Eco',cq.Shape.importBrep(f'../.work-head-select/cache/e{i}.brep'))
  else:
   f=next(out.glob(j+' *.step')) if j.isdigit() else out/j
   for i,(n,g,c)in enumerate(read(f)):inspect(i,n,g)
