from examine import *
t=[]
for k,(g,c,l) in getParts('35','36','37','43').items():
 if not (k.startswith('Low fork') or 'riser' in k or 'grip boot' in k or 'red cuff' in k):continue
 m=mesh(g)
 if not l:m.apply_translation(-origin)
 if m.bounds[1,2]<90:continue
 t.extend([m.vertices,m.sample(round(m.area/.7))])
for k,m in base().items():
 if m.bounds[1,2]>99 and k!='H57':
  t.extend([m.vertices[::4],m.sample(round(m.area/1.25))])
p=np.vstack(t);p=p[p[:,2]>87];p=np.unique(np.round(p,0),axis=0)
print(p.shape);np.save('bound.npy',p)
