from body2 import *
from detail import finish,deco
import time
def gen(k):
 g=build(k,True)
 assert g.isValid() and len(g.Solids())==1
 save(g,home/('plain'+k))
 g=deco(finish(g))
 assert g.isValid() and len(g.Solids())==1 and len(g.Shells())==1
 save(g,home/('mark'+k))
 m=mesh(g);print(m.bounds,m.is_volume,m.euler_number)
 m.export(home/('mark'+k+'.stl'))
 m.export(home/('shell'+k+'.stl'))
if __name__=='__main__':gen(sys.argv[1])
