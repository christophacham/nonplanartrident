import numpy as np
# conservative necessary screen for approx flat views under the crossbar
# y positive towards rear. mechanical camera centred on a possible nozzle sightline
x,y,z=np.mgrid[-161:-81:1,298:366:1,-205:-190:1].reshape(3,-1)
grid=np.vstack((x,y,z)).T
results=[];total=0
for tilt in [0,2,4,6]:
 for a in range(-10,51,1):
  A,B=np.radians([a,tilt]);d=np.array([np.sin(A)*np.cos(B),np.cos(A)*np.cos(B),np.sin(B)])
  r=np.array([-np.cos(A),np.sin(A),0]);u=np.cross(d,r);g=grid
  tot=len(g);total+=tot
  def run(points,low=3,high=1):
   global g
   for pt in points:
    p=g+pt
    g=g[((p[:,1]>310.90+low)|(p[:,2]<-190-low)) & ((p[:,1]<403-high))]
  # upper front arc of hood rim in front of full rear-travel head
  run([u*15.4*np.cos(t)-np.sign(a)*r*15.4*np.sin(t)+.5*d for t in [0,.36,.64,.8,1.,1.2]])
  h=len(g)
  run([d*95.1+u*2.5,d*86.25+r*np.sign(a)*19.8+u*15])
  s=len(g)
  # corner of case closest to drive motor
  p=g+d*86-r*19.85
  g=g[((p[:,0]<-72.1)|(p[:,1]<353))];m=len(g)
  if len(g):
   # generous lower limit on radius: distance to CPAP centre axis, on horizontal slices at mid height
   t=np.array([-141.45,363.35])-g[:,:2]
   q=t@r[:2];e=(t@d[:2])/np.cos(B)
   gap=(np.hypot(np.maximum(abs(q)-19.9,0),np.maximum.reduce([0*q,37.5*np.cos(B)-e,e-86.5*np.cos(B)]))-9.5)
   g=g[gap>=2]
   if len(g):print('ex',g[0],a,tilt,len(g))
  results.append([a,tilt,tot,h,s,m,len(g)])
print(np.sum(np.array(results)[:,2:],axis=0))
np.savetxt('pcandidates.csv',results,delimiter=',',fmt='%d')
