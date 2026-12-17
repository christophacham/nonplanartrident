from revprobe import *
m=tr.load('sideLive2.stl')
for y in [120,195,270]:
 for h in [5.8,6.92,7.6,8,8.5,9,10,47,50,51.8,52.5,53]:
  pt=np.array([[-379.9,y+2.75*np.sin(a),-520-h+2.75*np.cos(a)] for a in np.arange(0,6.283,.14)])
  a,k,j=m.ray.intersects_location(pt, np.array([[-1,0,0]]*len(pt)),multiple_hits=True)
  a=-a[:,0]-380
  print(y,h,np.sum(a<.0005),'/',len(pt),'min depth',np.round(a[a>.0005].min(),2))
