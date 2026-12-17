from repos import *
from cut import *
g=rd('G_0')
for a in (0,90,-90,180):
 p=tr(g,r=a)
 x=p.intersect(rd('../stock10') if a==0 else tr(rd('../stock32'),z=20) if a==180 else rd('../duct33' if a==90 else '../duct34'),tol=1e-6)
 print(a,x.Volume(),[(box(v).round(2),round(v.Volume(),4)) for v in x.Solids()][:5],flush=True)
