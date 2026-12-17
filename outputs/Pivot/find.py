from motion import *
import itertools
def test(x=125,y=77,r=124,a=12,b=90,dx=0,w=8,prt=False):
 P,D=geo(x,y,r,a,b,dx);R,O,z,s=solve(P,D,np.ones(72)*30,np.arange(0,360,5))
 mn,mx=s.min(0),s.max(0)
 L=5*np.ceil((np.ptp(s,axis=0)+34)/5)
 low=mx+17-L; high=mx+17
 V=np.array([[-163,-123.8],[163,-123.8],[.2,194.32]])
 A=(P+low[:,None]*D)@R[:,:2,:2].transpose(0,2,1)+O[:,None,:2]+R[:,None,:2,2]*38
 B=D@R[:,:2,:2].transpose(0,2,1)
 t=np.clip(np.sum((V-A)*B,axis=2)/np.sum(B*B,axis=2),0,L)
 dist=np.linalg.norm(V-A-t[:,:,None]*B,axis=2).min(0)-4-w
 corners=A+L[:,None]*B
 edge=max(abs(corners[:,:2,0]).max()+w,0)
 # near side duct for fronts
 p=corners[:,0,:]
 duct=np.max(np.minimum(-p[:,0]+w-167,p[:,1]+w+65))
 if prt:print(x,y,r,a,b,dx,'travel',mn.round(1),mx.round(1),'L',L,'gap',dist.round(1),'edge',round(edge,1),'duct',round(duct,1),'split',np.max(np.ptp(z,axis=1)))
 return dist,edge,duct,L
if __name__=='__main__':
 for a in [0,10,15,25,35,45,55,65]:
  test(a=a,prt=True)
 for r in [110,115,120,125,130,135,140]:
  for dx in [0,26]:
   test(121,78,r,12,90,dx,prt=True)
