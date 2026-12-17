from travel import *
from scipy.spatial import ConvexHull
import csv
from geometry import pose
from pathlib import Path
from build import bend
def prep():
 arms,static,head=sets()
 kit=material()
 top=plate()[:10]+kit
 plateBody=tm.util.concatenate([mesh(g) for n,g,c in top])
 frameBody=tm.util.concatenate([mesh(g) for n,g,c in kit if 'stud' not in n])
 return arms,static,head,plateBody,frameBody
if __name__=='__main__':
 arms,static,head,plateBody,frameBody=prep()
 ft=field(plateBody)
 st=field(static)
 ar=field(arms[2])
 fixed=wrap(static);headg=wrap(head);mb=wrap(plateBody)
 fobj=wrap(frameBody)
 A=[wrap(k)for k in arms]
 rows=[];hits=[]
 for i,(r,o,rawp) in enumerate(zip(R,O,raw)):
  ang,d,lo,hi=rawp[:4]
  if ang%5 or d%15:continue
  h=HH[i,2]
  gapA=[]
  for j,a in enumerate(A):
   pose1(fobj,r,o-[0,0,HH[i,j]])
   gapA.append(dist(fobj,a)[0])
  v=lead(r,o,h)
  t=np.r_[0,np.linalg.norm(np.diff(v,axis=0),axis=1).cumsum()]
  vp=CubicSpline(t,v)(np.linspace(0,t[-1],960))
  flex=vp[:335]
  d1,q=ar(flex-[0,0,h]);d2,q2=ft((flex[10:]-o)@r)
  d3,q3=st(flex+[0,0,lo]);d4,q4=st(flex+[0,0,hi])
  na=[]
  for z0 in [lo,0,hi]:
   pose1(mb,r,o+[0,0,z0]);fix=dist(mb,fixed)[0];gan=dist(mb,headg)[0];na.extend([fix,gan])
   if fix<=0 or gan<=0:hits.append([ang,d,z0,fix,gan])
  rows.append([ang,d,lo,hi,ceilbeam[i],*gapA,d1,d2,d3,d4,bend(vp),ds(vp),*na])
  if d==0:print(ang,len(rows),time.strftime('%H:%M:%S'),flush=True)
  if min(*gapA,d1,d2,d3,d4)<0:print('check',rows[-1],q,q2,q3,q4,flush=True)
 print('minima',np.min(rows,axis=0))
 print('HITS',len(hits),hits[:5],flush=True)
 names='Tilt deg,Heading deg,Min lift by stroke,Max lift by stroke,Beam ceiling,Front left gap,Front right gap,Rear gap,Free lead to rear,Lead to moving plate excluding entry,Free lead to chassis low,Free lead to chassis high,Bend radius estimate,Path length,Fixed low,Parked gantry low,Fixed at zero,Parked gantry at zero,Fixed high,Parked gantry high'
 np.savetxt(out/'Fit samples.csv',np.array(rows),delimiter=',',fmt='%.4f',header=names,comments='')
