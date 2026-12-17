from parts import *
rt=tr.transformations.rotation_matrix(np.deg2rad(-35),[1,0,0])
def normal(obj):
 m=obj.copy()
 m.apply_translation([195,4.441,521])
 m.apply_transform(rt)
 return m
pi_d=pi()
m={k:normal(v) for k,v in pi_d.items()}
if __name__=='__main__':
 dump(m)
 for k,v in m.items():
  if k.startswith('2245'):
   for j in range(3):print(j,np.unique(v.vertices[:,j].round(2))[:66])
   print('raw bounds',v.bounds)
