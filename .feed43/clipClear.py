from match import get,seg,fine,sample,W,np,norm,cKDTree
from pick import pick
import csv
from scipy.interpolate import CubicSpline
d=list(csv.reader(open('snap/Travel.csv')))
t=np.array(d[1:],float)
a=np.load('snap/poses.npz');P=a['p'];C=a['c'];H=a['h'];rows=[]
def rel(c,r,x,y,z):
 return (c-r)@np.array([x,y,z]).T
def moveC(p,c,h,a,k):
 new=c.copy();ts=seg(c);tab=sample(h,np.array([74.44,166.44,258.42,477.37]))
 clipdef=[];vals=[]
 for r,d,b in zip(a['ring'],a['tang'],a['cp']):
  y=b-r;y-=d*(y@d);y/=norm(y)
  x=np.cross(y,d)
  u=rel(c,r,x,y,d)
  # Cable is free to bear away from the short collar. Constrain it back to the original spline before the next dual saddle.
  best=np.argmin(norm(c-r,axis=1));j=np.arange(max(0,best-29),min(len(c),best+30))
  z=abs(u[j,2]);di=norm(u[j,:2],axis=1)
  target=np.sqrt(np.clip(3.7**2-np.maximum(0,z-2.8)**2,0,None))+11.55
  delta=0. if k==-1 else max(0,np.max((target-di)[z<6.6]))
  vec=(c[best]-r);vec-=d*(vec@d);vec/=norm(vec)
  uval=np.minimum(abs(ts-ts[best])/34,1)
  change=(.5+.5*np.cos(uval*np.pi))**1.23*(delta*1.13)
  new+=change[:,None]*vec
  clipdef.append((r,d,x,y))
 for r,d,x,y in clipdef:
  u=rel(new,r,x,y,d)
  su=np.column_stack([norm(u[:,:2],axis=1)-11.55,norm(u[:,:2]-[0,14.8],axis=1)-4.23])
  dist=np.hypot(np.maximum(0,su),np.maximum(abs(u[:,2])-2.8,0)[:,None]).min()-3
  vals.append(dist)
 g=np.min(cKDTree(new).query(p)[0])-5
 return new,min(vals),g,norm(new-c,axis=1).max(),seg(new)[-1]-seg(c)[-1]
for j in range(len(t)):
 v=pick(j-1)[-1]
 new,g,b,adj,dl=moveC(P[j],C[j],H[j],v,j-1)
 rows.append([g,b,adj,dl])
 C[j]=new
 for i,value in ((20,g),(8,b),(15,seg(new)[-1])):t[j,i]=value
 if g<.1 or b<.7:print(j-1, np.round(rows[-1],3))
print('corr',np.min(rows,0),np.max(rows,0))
with open('snap/data.csv','w')as fh:
 o=csv.writer(fh);o.writerow(d[0]+['Cable offset at new clips','Cable length change at new clips']);o.writerows(np.round(np.column_stack([t,np.array(rows)[:,2:]]),3))
np.savez_compressed('snap/corr.npz',p=P,h=H,c=C)
