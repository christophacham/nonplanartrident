from sweep import *
import csv
def levercheck(i,m):
 data=[]
 for a in np.arange(0,19.01,.25):
  rot=T(delta)@S.rot(a)@T(-delta)
  client.set_transform('H50',rot)
  arm.set_transform('lever',rot)
  pin=next(g for t,n,g in m if n in ['Axial pin','Horn pin','Rocker pin','Contact pin 3 x 25','Contact pin 3 x 18'])
  low=0;high=14
  for _ in range(16):
   dy=(low+high)/2
   if arm.in_collision_single(pin,transform=T([0,-dy,0])):high=dy
   else:low=dy
  tr=T([0,-low,0])
  other=[(t,n,g) for t,n,g in m if g!=pin and g.bounds[1,0]>16 and g.bounds[0,2]<105]
  dist,n,k=min([(*client.min_distance_single(g,transform=tr,return_name=True),n) for t,n,g in other])
  data.append([codes[i],a,low,dist,n,k])
 client.set_transform('H50',np.eye(4));arm.set_transform('lever',np.eye(4))
 print('press',names[i],min(data,key=lambda r:r[3]),data[-1][:3],flush=True)
 return data
def parkcheck(i,m):
 rows=[]
 # conservative moving envelope of every triangle over 250 mm square
 for t,name,mesh_ in m:
  ms=mesh_.copy().apply_transform(tmotion(i,t,13))
  for k,v in head.items():
   j,jj=ms.bounds
   datum=np.array([-.5,-.15,0])
   if np.any(v.bounds[0]+datum>jj+2.5) or v.bounds[1,2]<j[2]-2.5:continue
   a,b=v.triangles.min(1)+datum,v.triangles.max(1)+datum+[250,250,0]
   ds=np.linalg.norm(np.maximum(0,np.maximum(a-jj,j-b)),axis=1)
   mn=ds.min()
   if mn<2:
    p,q=ms.triangles.min(1),ms.triangles.max(1)
    mask=ds<2;a,b=a[mask],b[mask]
    filt=(q>=a.min(0)-2).all(1)&(p<=b.max(0)+2).all(1)
    p,q=p[filt],q[filt];mn=2
    if len(p):
     for z in range(0,len(a),24):
      diff=np.maximum(0,np.maximum(a[z:z+24,None]-q,p-b[z:z+24,None]))
      mn=min(mn,np.min(np.linalg.norm(diff,axis=-1)))
   rows.append((float(round(mn,4)),name,k))
 print('park',i,sorted(rows)[:3],flush=True)
def sweepcheck(i,m):
 results=[]
 for t,n,g in m:
  seq=[0] if t=='fixed' else np.arange(0,13.001,.25)
  for h in seq:
   if t=='spring':g1=g.copy().apply_transform(tmotion(i,t,h));mat=np.eye(4)
   else:mat=tmotion(i,t,h);g1=g
   if g1.bounds[1,0]<10:continue
   d,k=client.min_distance_single(g1,transform=mat,return_name=True)
   results.append((round(d,4),n,k,h))
 print('deploy',i,min(results),flush=True)
if __name__=='__main__':
 rows=[]
 for i in range(4):
  m=getmeshes(i)
  parkcheck(i,m);sweepcheck(i,m);rows+=levercheck(i,m)
 with open(folder/'press.csv','w')as f:
  w=csv.writer(f);w.writerow(['Station','Lever (deg)','Rearward (mm)','Other body clearance (mm)','Head part','Dock part']);w.writerows(rows)
