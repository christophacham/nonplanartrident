from stops import *
from forces import grid,sav
LOW=np.array([-80.51864,-80.51863,-102.035])
HIGH=np.array([115.14997]*3)
RIM=362.45-205.058523-.64
screwcentres=[(-162.99,-123.805,-127.385,205.615),(162.996,-123.803,-127.385,205.615),(.203,194.317,-128.385,204.615)]
def screws():
 return [fcl.CollisionObject(fcl.Cylinder(4.,z1-z0),fcl.Transform(np.eye(3),np.array([x,y,(z0+z1)/2]))) for x,y,z0,z1 in screwcentres]
def boxAt(w,h):return fcl.CollisionObject(fcl.Box(float(w),float(w),float(h)))
def setbox(b,r,p,h,offset=0):
 b.setTransform(fcl.Transform(np.ascontiguousarray(r),p+(45.7+h/2)*r[:,2]+[0.,0.,offset]))
def geom(w,h,step=5):
 # Transforms act on the level plate with ball origin at (0,0,0).
 A,D=np.meshgrid(np.arange(0,31,1),np.arange(0,360,step),indexing='ij')
 A=A.ravel();D=D.ravel()
 R,B,S=grid(A,D)
 P=B[:,0]+R@np.array([120.,85.,0.])
 assert np.max(abs(P[:,2]))<1.e-6
 frm=wrap(fixed)
 ss=screws()
 # The actual plate and 3 slides are already below the solid. Screen them separately.
 block=boxAt(w,h)
 rows=[]
 for a,d,r,b,p in zip(A,D,R,B,P):
  z0=RIM-(45.7+h)*r[2,2]
  dz=(w/2)*abs(r[2,:2]).sum()
  lo=max(LOW-b[:,2]);hi=min(HIGH-b[:,2])
  data=[]
  for z in [0,z0]:
   setbox(block,r,p,h,z)
   data.extend([*(int(hit(block,s)) for s in ss),int(hit(block,frm))])
  rows.append([w,h,a,d,lo,hi,z0,z0-lo,hi-z0,z0-dz-lo,hi-z0-dz,*data])
 return np.array(rows)
def firsts(w):
 # earliest screw contact at centre-of-top nozzle height. World Z chosen for printing.
 ss=screws()
 h=200
 a,d=np.meshgrid(np.arange(0,30.0001,.25),np.arange(0,360,1),indexing='ij')
 R,B,S=grid(a.ravel(),d.ravel())
 P=B[:,0]+R@np.array([120.,85.,0.])
 block=boxAt(w,h)
 found=[None]*3
 for A,D,r,p in zip(a.ravel(),d.ravel(),R,P):
  z0=RIM-(45.7+h)*r[2,2];setbox(block,r,p,h,z0)
  for k,s in enumerate(ss):
   if found[k] is None and hit(block,s):found[k]=[A,D]
  if all(f is not None for f in found):break
 print('first screw hit at top centre',w,found)
 # one specific counterexample over all viable Z positions
 for a,d,k in [(30,0,1),(30,90,2),(30,340,1),(30,330,1),(10,0,1),(10,345,1)]:
  R,B,S=grid([a],[d]);r=R[0];b=B[0];p=b[0]+r@np.array([120.,85.,0.])
  z0=RIM-(45.7+h)*r[2,2]
  lo=max(LOW-b[:,2]);hi=min(HIGH-b[:,2])
  Z=np.linspace(lo,hi,201)
  ok=[];deptr=[]
  for z in Z:
   setbox(block,r,p,h,z)
   if not hit(block,ss[k]):ok.append(z)
  setbox(block,r,p,h,z0)
  print('at',a,d,'z',lo,hi,'free of screw',k,len(ok),'at nozzle',z0,'screw',hit(block,ss[k]),'centre clear',z0-lo,'edge clear',z0-w/2*abs(r[2,:2]).sum()-lo)
  if a==30 and d==340:
   # screw axis passes inside the block at a fixed local height of 100 mm, if within segment
   x,y,zmin,zmax=screwcentres[k]
   xy=np.linalg.solve(r[:2,:2],np.array([x,y])-p[:2]-r[:2,2]*145.7)
   iz=(r@np.r_[xy,145.7])[2]+p[2]
   print('axis witness: block xy, abs Z min,max',xy,iz+lo,iz+hi,'axis spans',zmin,zmax)
   assert abs(xy).max()<w/2 and iz+lo>zmin and iz+hi<zmax
if __name__=='__main__':
 print('rim in study',RIM, 'level height upper bound', RIM-45.7-max(LOW))
 header='width_mm height_mm tilt_deg heading_deg min_z_mm max_z_mm top_centre_z_mm centre_bottom_gap_mm centre_top_gap_mm high_corner_bottom_gap_mm low_corner_top_gap_mm'.split()+[j+'_'+k for j in ['park','printCentre'] for k in ['FL_screw','FR_screw','rear_screw','fixed_frame']]
 tables=[]
 for w in [254,250]:
  firsts(w)
  for h in ([1,25,50,75,100,125,150,175,200] if w==254 else [200]):
   q=geom(w,h)
   tables.append(q)
   z=q[q[:,2]==30]
   print('w,h',w,h,'30 deg centre, edge, park collision, print collision, both clear',z[:,7:11].min(0),sum(z[:,11:15].any(axis=1)),sum(z[:,15:].any(axis=1)),sum((z[:,7:9].min(1)>=0)&~z[:,15:].any(axis=1)),flush=True)
   sav('Clearance.csv',header,np.vstack(tables))
