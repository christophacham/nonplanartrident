from design import *
def path(j,d,orientation=0,high=14):
 l,r,y=sites[j]
 radi=3.4
 v=[];faces=[]
 def step(x,Z,a,twist=0):
  n=len(v)
  for t,w in ((-.7,-1.8),(.7,-1.8),(.7,1.8),(-.7,1.8)):
   c=np.cos(twist);s=np.sin(twist)
   v.append((x+t*np.cos(a)*c-w*s,y+w*c+t*np.cos(a)*s,z+Z+t*np.sin(a)))
  if n>0:
   for u in range(4):
    a0=n+u;a1=n+(u+1)%4
    faces.extend([[a0-4,a1-4,a1],[a1,a0,a0-4]])
 def turn(h):return np.deg2rad(orientation)*np.clip(h/5,0,1)
 for h in np.linspace(high,0,33):step(l+(d if j else 0)*h/14,h,0,turn(h) if j else 0)
 for a in np.linspace(0,np.pi/2,36):step(l+radi-radi*np.cos(a),-.05-radi*np.sin(a),a)
 for a in np.linspace(np.pi/2,np.pi,36):step(r-radi-radi*np.cos(a),-.05-radi*np.sin(a),a)
 for h in np.linspace(0,high,33):step(r+(8.6 if j else d)*h/14,h,np.pi,turn(h) if not j else 0)
 n=len(v)-4
 faces.extend([[0,2,1],[0,3,2],[n,n+1,n+2],[n,n+2,n+3]])
 m=tr.Trimesh(v,faces);m.fix_normals();assert m.is_volume
 return m
if __name__=='__main__':
 cms=[]
 for f in ['new.stl']+[ref/f'../w{i}.stl' for i in range(4)]:
  cm=tr.collision.CollisionManager();cm.add_object('item',tr.load(f));cms.append(cm)
 for j in (0,1):
  for d in ([-3.65,-3.85,-4.05] if j==0 else [-4.2]):
   for a in [0,12,18]:
    t=path(j,d,a)
    print(j,d,a,[round(c.min_distance_single(t),3) for c in cms],flush=True)
