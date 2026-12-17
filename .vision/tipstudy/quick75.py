from nozzle74 import *
import nozzle74 as prev
import trimesh as tm
out=Path('../../outputs/R2 250/75 Integrated faceplate - concept')
out.mkdir(exist_ok=True)
target=tip+np.array([0,-1,-.2])
D=(P-target)/np.linalg.norm(P-target);U=np.cross(D,X)
prev.U=U;prev.D=D;prev.P=P
tr=plane(P,X,D).location
def mount(g):return g.moved(tr)
def cover():
 v=cq.Shape.importBrep('../../.working-cpap/32_0.brep')
 rings=[]
 for d,rx,ry in [(-.22,3.54,3.54),(.18,3.88,3.88),(1.6,3.97,3.96),(3.4,4.12,4.01),(6.6,5.31,4.10),(10,8.25,4.40),(13.7,10.1,4.52),(17,10.7,4.52),(21,10.75,4.52)]:
  rings.append(cq.Workplane('XY',origin=(0,0,d)).ellipse(rx,ry).val())
 outer=mount(cq.Solid.makeLoft(rings))
 lim=B([0,LIP+14,11.0],[24,28,21.1])
 outer=outer.intersect(lim)
 # smooth cable support under the fan, growing back into the original front skin
 spine=B([.35,-24.64,17.89],[16.8,6.75,7.18],2.16,x=X,n=-Y)
 spine=taper(spine,-21.05,.5)
 outer=outer.fuse(spine).clean()
 new=v.fuse(outer,tol=.000001).clean()
 print('fused',len(new.Solids()),new.isValid(),bb(outer),flush=True)
 # stepped opening with a short lead-in 
 bore=cylZ(-1,2.97,5.1).fuse(cq.Solid.makeCone(3.28,2.97,.38,(0,0,-.24)), B([0,0,8.52],[5.12,4.12,9.4],.53))
 # the black horseshoe key enters from the right
 slot=B([2.15,0,1.86],[7.7,6.66,1.42],.4)
 def cuts(g):
  g=g.cut(mount(bore)).cut(mount(slot))
  g=g.cut(B([0,-24.70,20.01],[5.3,3.9,9.56],.88))
  g=g.cut(B([6.3,-24.27,21.85],[2.70,5.6,13],1.24,x=Y,n=X))
  return g.clean()
 g=cuts(new);add=cuts(outer)
 print('cut',g.isValid(),len(g.Solids()),g.Volume(), flush=True)
 return g,add
def clip():
 c=B([1.49,0,1.86],[5.66,6.34,1.02],.48)
 c=c.cut(cylZ(.9,2.34,2.2),B([-1.26,0,1.86],[2.52,4.46,2]))
 tab=B([4.58,0,1.86],[1.34,6.49,1.55],.47)
 return mount(c.fuse(tab).clean())
def create():
 g,extra=cover()
 a=[('Red faceplate',g,'dc3521'),('Keeper',clip(),'283745')]
 for n,b,c in camera():a.append(('EZON '+n,mount(b),c))
 for n,b,c in leadparts():
  if n.startswith('Lacing'):continue
  a.append((n,b,c))
 assert len(g.Solids())==1 and g.isValid()
 records=[]
 for k,b,c in a+[('Socket',extra,'dd3521')]:
  assert b.isValid()and len(b.Solids())==1,(k,b.isValid(),len(b.Solids()))
  v1,f1=b.tessellate(.045 if k.startswith("Flex")else .013,.39 if k.startswith("Flex") else .16);v,f=np.array([p.toTuple() for p in v1]),np.array(f1);records.append((k,v,f,c));print(k,len(f),flush=True)
 pickle.dump(records,open('preview75/light.pkl','wb'))
 return a
if __name__=='__main__':
 a=create()
