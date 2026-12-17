from check import *
import csv
from scipy.spatial import ConvexHull
if __name__=='__main__':
 c,r,p=objects()
 sets=cad()
 tray=mesh(cq.importers.importStep(str(ROOT/'Inside bed cable cover/Source/22 Inside bed cable cover.step')).val().Solids()[1])
 stat=field(c)
 arm=field(r)
 foot=tm.util.concatenate([mesh(g) for n,g,k in sets[:22]])
 pts=foot.vertices[ConvexHull(foot.vertices).vertices]
 ref=field(tm.util.concatenate([p,foot]))
 a=wrap(foot);g=wrap(r)
 raw=np.genfromtxt(ROOT/'Four-wall truss arms/Bed travel.csv',delimiter=',',skip_header=1)
 rows=[]
 # Sample the rear limits and a range of tilted plates.
 for i,line in enumerate(raw):
  ang,hd,lo,hi=line[:4]
  rr,off,h=placed(ang,hd)
  corners=pts@rr.T+off
  if ang%5 or hd%15:continue
  a.setTransform(fcl.Transform(np.ascontiguousarray(rr),np.array(off)))
  g.setTransform(fcl.Transform(np.eye(3),np.array([0.,0.,h])))
  gap=dist(a,g)[0]
  v=lead(rr,off,h)
  t=np.r_[0,np.linalg.norm(np.diff(v,axis=0),axis=1).cumsum()]
  vp=CubicSpline(t,v)(np.linspace(0,t[-1],700))
  flex=vp[:258]
  d1,q=arm(flex-[0,0,h]);d2,q2=ref((flex[7:]-off)@rr);d3,q3=stat(flex+[0,0,lo]);d4,q4=stat(flex+[0,0,hi])
  rows.append([ang,hd,lo,hi,corners[:,2].min()+lo+500,-corners[:,2].max()-hi-170,gap,d1,d2,d3,d4,bend(vp),ds(vp)])
  if min(gap,d1,d2,d3,d4)<-.01:print('interference',rows[-1],q,q2,q3,q4,flush=True)
  if hd==0:print(ang,len(rows),flush=True)
 names='Tilt,Heading,Min lift,Max lift,Plate harness above deck plane,Plate harness below crossbar plane,Plate harness to rear arm,Free sleeve to rear hardware,Free sleeve to plate excluding entry,Free sleeve to static low,Free sleeve to static high,Minimum path radius estimate,Estimated length'
 np.savetxt(out/'Sampled cable path.csv',rows,fmt='%.3f',delimiter=',',header=names,comments='')
 print(len(rows),np.min(rows,axis=0),np.max(rows,axis=0))
