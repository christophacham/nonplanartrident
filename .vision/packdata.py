import numpy as np,json
a=np.load('final.npz');m=a['mask'][:,:6];s=np.load('cases.npz')['mask'][:,:,:6]
pack=[]
for z in [m,*s.transpose(1,0,2,3)]:
 pack.append([[np.flatnonzero(np.diff(np.r_[False,row,False])).tolist()for row in pose] for pose in z])
open('rays.txt','w').write('const xy='+json.dumps(a['coords'].tolist())+',runs='+json.dumps(pack,separators=(',',':'))+';')
