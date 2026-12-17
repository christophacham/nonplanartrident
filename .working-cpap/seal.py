from examine import *
from scipy import ndimage
import scipy.ndimage as nd
# Cap each part solid, mesh the resulting solid and identify its open and sealed voids from CAD shells
def capcheck(n,g):
 print(n,len(g.Solids()),len(g.Shells()),g.isValid(),[round(cq.Solid.makeSolid(s).Volume(),1) for s in g.Shells()])
def capfork(q):
 return q.fuse(cyl((-34.8,18,166),X,11,1.2).rotate((0,18,0),(0,18,1),-44),cyl((30.8,18.7,101.4),Z,7.35,.62),cyl((-30.8,18.7,101.4),Z,7.35,.62),tol=.00001)
def capriser(r):
 return r.fuse(cyl((29.6,-9.75,44.65),X,6.47,.6),cyl((30.8,18.7,105.48),Z,8.4,1.1),tol=.00001)
if __name__=='__main__':
 capcheck('fork',capfork(read('PLow fork with rear tab support')))
 capcheck('leg',capriser(read('PRight - swept riser')))
