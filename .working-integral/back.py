from detail import *
from contact import *
def datum(g):
 return g.cut(box((-52,14.5948,1),(52,16,122)),tol=.000001).clean()
for k in sys.argv[1:]:
 s=read(home/('mark'+k));g=datum(s)
 print(k,g.isValid(),len(g.Solids()),flush=True)
 m=mesh(g)
 assert m.is_volume and g.isValid() and len(g.Solids())==1
 save(g,home/('side'+k));m.export(home/('side'+k+'.stl'))
 m.export(home/('cfd/skin'+k+'.stl'))
