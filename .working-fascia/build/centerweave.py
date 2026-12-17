import shapely as sh, numpy as np, trimesh as tr
from shapely.geometry import box,Polygon
from shapely.affinity import translate
def op(plate):
 m=tr.load(('sideLive2' if plate else 'endsRev')+'.stl')
 j=0 if plate else 1
 t=m.triangles
 fs=sh.union_all(sh.polygons(t[np.max(abs(t[:,:,j]-(-380 if plate else 380)),axis=1)<.0004][:,:,[1-j,2]]))
 return sh.union_all([Polygon(p) for p in fs.interiors if Polygon(p).area>25 and (plate or (-279<p.bounds[0]<-110))])
def cuts(side,phase,height):
 w=2.75
 r=w/np.sqrt(3)
 p=np.array([[0,2*r],[-w,r],[-w,-r],[0,-2*r],[w,-r],[w,r]])
 pts=[]
 for y in ([195] if side else [-247.9,-142.1]):
  for n in range(-6,4):
   b=-544.9554+n*np.sqrt(3)/2*6.25+height
   for k in range(-26,27):
    u=(k+(n%2)*.5)*6.25+phase
    if abs(u)>(154.2 if side else 28.2):continue
    if side and min((u-a)**2+(b-z)**2 for a in [-62.5,-12.5,12.5,62.5] for z in [-526.9218,-576.9218])<5.75**2: continue
    pts.append((y+u,b))
 return sh.polygons(p+np.array(pts)[:,None,:])
if __name__=='__main__':
 for plate in [True,False]:
  g=op(plate);m=sh.get_parts(g);arr=[]
  for x in [0,3.125]:
   for z in np.arange(.10,1.38,.06):
    q=cuts(plate,x,z)
    k=sh.STRtree(q).query(m)
    v=sh.intersection(m[k[0]],q[k[1]])
    a=sh.area(v);a=a[a>.0001]
    arr.append((sum(a<.35),sum(a<1.4),-round(a.sum()/g.area*100,2),x,round(z,2),round(a.min(),3)))
  print(plate,sorted(arr)[:6])
