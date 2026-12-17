from solid76 import *
from pathlib import Path
import sys
dst=Path('../../outputs/R2 250/77 Camera proposals')
dst.mkdir(exist_ok=True)
work=Path('v77');work.mkdir(exist_ok=True)
silver='9aaebb'; pewter='405767';gold='d59943';rubber='04a69e'
def hexprism(o,d,x,af,l):
 return cq.Workplane(plane(o,x,d)).polygon(6,af/np.cos(np.pi/6)).extrude(l).val()
# Origin at the bearing surface, d points into the joint
def screw(o,d,x,length):
 g=cyl(o-2*d,d,1.9,2).fuse(cyl(o,d,.985,length))
 g=g.chamfer(.16,None,[e for e in g.Edges() if (np.array(e.Center().toTuple())-o)@d<-1.99])
 return g.cut(hexprism(o-2.1*d,d,x,1.52,1.20))
def insert(o,d):
 g=cyl(o,d,1.46,4)
 for t in [0.,.54,1.08,2.5,3.04,3.58]:g=g.fuse(cyl(o+t*d,d,1.6,.4))
 return g.cut(cyl(o-d*.1,d,1.01,4.2))
def pocket(g):
 return g.cut(B([0,-24.70,20.01],[5.3,3.9,9.56],.88), B([6.3,-24.27,21.85],[2.70,5.6,13],1.24,x=Y,n=X))
def tail():
 return B([0,0,8.57],[5.1,4.05,9.34],.44)
def bore(r):
 return cylZ(-1,r,5.03).fuse(cq.Solid.makeCone(3.20,r,.35,(0,0,-.24)),tail())
def A():
 # transverse clamp. The screw only loads the printed ears.
 h=np.array([0,5.04,3.16])
 g=base().fuse(mount(B([.95,4.65,3.16],[10.1,5.65,5.58],1.35,x=Y,n=X)))
 sl=B([0,5,3.6],[1.12,10,10])
 g=g.cut(mount(bore(2.79).fuse(cylZ(-1,2.95,2.32))),mount(sl))
 g=g.cut(mount(cyl(h-6*X,X,1.14,13)), mount(hexprism(h+3.98*X,X,Y,4.22,4)))
 nut=hexprism(h+3.98*X,X,Y,4,1.6).cut(cyl(h+3.9*X,X,1.02,2))
 return pocket(g),[
 ('M2 x 10',screw(h-4.1*X,X,Y,10),silver,[-11,0,0]),
 ('M2 nut',nut,gold,[9,0,0])]
def Bfork():
 # 0.8 mm flat key in a transverse slot. Axial stop at the rear of the objective.
 h=np.array([-6.48,0,1.72])
 lug=B([-5.24,0,5.43],[7.65,6.92,5.82],1.58)
 g=base().fuse(mount(lug))
 g=g.cut(mount(bore(2.86)),mount(B([-4.8,0,2.03],[12.9,6.44,1.0],.15)))
 # through side cut for key; large screw head stays outside
 g=g.cut(mount(cyl(h+.78*Z,Z,1.63,4.15)),mount(cyl(h+.8*Z,Z,1.16,5.2)))
 fork=B([-3.72,0,2.12],[10.30,6.04,.8],1.1)
 notch=cylZ(1.52,2.34,1.5).fuse(B([1.25,0,2.1],[2.5,4.68,1.6]))
 fork=fork.cut(notch,cyl(h-.1*Z,Z,1.13,1.2))
 return pocket(g),[('Fork',fork,pewter,[-10.5,0,0]),('M2 x 5',screw(h,Z,X,5),silver,[-10.5,0,-8]),('Insert',insert(h+.80*Z,Z),gold,[0,0,-4.6])]
def Csaddle():
 # Positive front and rear shoulders. Flat bridge on height-limiting lands.
 h=3.11; z=3.52;span=6.15
 # rounded side ears follow each stainless bridge end
 lug=B([0,.13,z],[17.86,5.82,6.04],2.68,x=X,n=Y)
 lug=lug.chamfer(.40,None,[e for e in lug.Edges() if e.Center().y<-2.87])
 g=base().fuse(mount(lug))
 # Machine the transverse bearing surface, open to the fan side
 g=g.cut(mount(B([0,h+6,3.46],[23,12,6.38])))
 for a,bb,r in [(-2,1.13,2.94),(1.13,2.44,2.36),(3.25,4.06,2.56)]:
  tool=cylZ(a,r,bb-a).fuse(B([0,6,(a+bb)/2],[2*r,12,bb-a]))
  g=g.cut(mount(tool))
 # Flank contact on the 5.32 mm collar. Centre relief for tolerant seating.
 w=2.95;d=2.68*np.sqrt(2);f=2.98
 cross=[(-w,7.5),(-w,w-d),(f-d,-f),(d-f,-f),(w,w-d),(w,7.5)]
 v_cut=cq.Workplane('XY',origin=(0,0,2.44)).polyline(cross).close().extrude(.81).val()
 g=g.cut(mount(v_cut))
 g=g.cut(mount(B([0,0,8.45],[5.1,4.05,9.52],.44).fuse(B([0,6,8.45],[5.1,12,9.52]))))
 bridge=B([0,h+.4,z],[16.9,5.4,.80],1.85,x=X,n=Y)
 # Short nonconductive resilient strip, represented under compression
 liner=B([0,h-.325,2.54],[3.18,2.18,.65],.15,x=X,n=Y).cut(cylZ(.8,2.66,4))
 kit=[('Liner',liner,rubber,[0,5,0])]
 for side,k in [(-1,'L'),(1,'R')]:
  q=np.array([span*side,h,z]);g=g.cut(mount(cyl(q+.1*Y,-Y,1.63,4.15)),mount(cyl(q,-Y,1.15,4.75)))
  bridge=bridge.cut(cyl(q-.1*Y,Y,1.14,1.2))
  kit.extend([('Insert '+k,insert(q,-Y),gold,[0,3.3,0]),('M2 x 5 '+k,screw(q+.8*Y,-Y,X,5),silver,[0,20,0])])
 kit.append(('Bridge',bridge,pewter,[0,11,0]))
 return pocket(g),kit
def prototype(k):
 g,a={'A':A,'B':Bfork,'C':Csaddle}[k]()
 g=g.clean()
 orig=cq.Shape.importBrep('../../.working-cpap/32_0.brep')
 full=orig.fuse(g,tol=.000001).clean().cut(B([0,LIP-1.93,44],[100,4,110])).clean()
 print(k,'base',len(g.Solids()),g.isValid(),len(full.Solids()),full.isValid(),flush=True)
 kit=[('Socket',g,'e02e1c',[0,0,0]),('Plate',full,'e02e1c',[0,0,0])]+[(name,mount(p),c,v[0]*X+v[1]*U+v[2]*D)for name,p,c,v in a]
 rec=[]
 for name,p,c,v in kit:
  print(k,name,p.isValid(),len(p.Solids()),flush=True)
  m=mesh(p)
  rec.append((name,m,c,np.array(v)))
  p.exportBrep(str(work/(k+name+'.brep')))
 pickle.dump(rec,open(work/(k+'.pkl'),'wb'))
if __name__=='__main__':prototype(sys.argv[1])
