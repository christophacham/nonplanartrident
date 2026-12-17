from run import *
centers=setup()
def samples(t):
 s=max(0,(t-1)*.3)
 a=t*2*pi
 tilt,degree,R,o,dz,sl,_=at(s)
 q=s*10
 c=centers[floor(q)]*(1-q%1)+centers[min(2190,ceil(q))]*(q%1)
 r0,amp=lerp(radii,s)
 w=7*(a-2.3*s/M)
 r=r0+amp*(cos(w)-.14*cos(2*w))
 loc=c+[0,0,46]+np.array([r*cos(a),r*sin(a),1.42*ramp(s,174,M)*cos(w)])@R
 return loc,R
n=731*126+1
v=np.empty((n,3));r=np.empty((n,3,3))
for i in range(n):v[i],r[i]=samples(i/126)
print('wall range',v.min(0),v.max(0),'width',np.ptp(v,axis=0),flush=True)
print('radial extent max',np.linalg.norm(v[:,:2],axis=1).max())
delta=np.einsum('ijk,ik->ij',r[252:],v[252:]-v[126:-126])
print('normal gap',delta[:,2].min(),delta[:,2].max(),'lateral shift',np.linalg.norm(delta[:,:2],axis=1).max())
np.savez('wall.npz',v=v,r=r)
# Whole-turn wall samples in the current nozzle frame. Broad first test of the tip plane / nearby deposited centre paths.
worst=(-999,);best=(-999,);high=0;oldAngle=0
for i in range(126,n,7):
 # Traverse earlier portions of the single-wall spiral and reject points safely below the nozzle.
 z=v[:i]@r[i,2]-v[i]@r[i,2]
 if z.max()<=0:continue
 j=np.flatnonzero(z>0)
 rel=(v[j]-v[i])@r[i].T
 h=np.hypot(rel[:,0],rel[:,1])
 m=h>1.2
 high=max(high,z.max())
 if not m.any():continue
 a=np.arctan2(rel[m,2],h[m]-.75)*180/pi; idx=a.argmax()
 worst=max(worst,(a[idx],i/126,rel[m,2][idx],h[m][idx]))
 m=h>5
 if m.any():
  a=np.arctan2(rel[m,2],h[m]-.75)*180/pi;idx=a.argmax()
  best=max(best,(a[idx],i/126,rel[m,2][idx],h[m][idx]))
print('max elevation',high,'max prev slope outside 1.2mm',worst,'outside 5mm',best)
