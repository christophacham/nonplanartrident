from clean import *
for k in 'EFGC':
 for t,W,H in [('a',1100,850),('m',676,850)]:
  if t=='a':
   a={'E':np.array([-1,-.08,.46]),'F':np.array([1,-.09,.39]),'C':np.array([.12,-1,.09]),'G':np.array([.06,1,.31])}[k]
   out=snap(meshes('r7',k,True),a,W,H,48,1.13)
  else:out=snap(installed(k),look(k),W,H,48,1.095)
  out.save(dest/(k+t+'.png'))
