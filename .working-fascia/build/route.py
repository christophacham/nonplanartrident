import trimesh as t, numpy as np
m=t.util.concatenate([t.load(f'../w{i}.stl') for i in range(4)]+[t.load(f'../ideas/plug{i}.stl') for i in [1,4,7,10]])
x,y,z=m.vertices.T;x=-x
h=np.clip((-z-520)/51,0,1)
D=np.where(x>=152,0,np.where(x>136,(152-x)**2/32,144-x))
D *=1.01-.08*np.clip((115-x)/38,0,1)**2
for p in range(74,138,4):
 r=(x>p)&(x<p+4)
 if r.any():
  a=np.where(r,y+10+D*h,100);i=a.argmin()
  print(p,round(a[i],2),*[round(u[i],1) for u in [x,y,z]])
