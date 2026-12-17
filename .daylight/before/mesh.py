from base import *
import base64,json
res=[]
def add(v,f,col,step=1.1):
 a=np.rint(v[:,:3]/step).astype('i4')+1200
 h=(a[:,0]*2400+a[:,1]).astype('i8')*2400+a[:,2]
 _,idx,ind=np.unique(h,return_index=True,return_inverse=True)
 t=ind[f];t=t[(t[:,0]!=t[:,1])&(t[:,1]!=t[:,2])&(t[:,0]!=t[:,2])]
 x=lambda ar:base64.b64encode(ar.tobytes()).decode()
 c=np.rint(v[idx,6:]*255).astype('u1')if col is None else col
 res.append([x(v[idx,:3].astype('f')),x(t.astype('u4')),x(c) if col is None else c])
for k in ['fixed','beam','head']:
 v,f=D[k];add(v,f,None,1.3 if k=='fixed' else .9)
for k,v,f,c in read('imx'):add(v,f,c,1)
for i,k,v,f,c in read('phead-select'):
 if i==1:add(v,f,'008b8c',1.2)
json.dump(res,open('../.daylight/geo.json','w'))
