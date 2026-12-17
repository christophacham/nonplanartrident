from ray import *
from internal import config,bars,axes,out
import ray
import trimesh as tm
rec=pickle.load(open('inner.pkl','rb'))
def fitmesh():
 vv=[];ff=[];off=0
 for k,v,f,c in rec:
  m=tm.Trimesh(v,f,process=False)
  co=np.array(list(bytes.fromhex(c)))/255
  vv.append(np.c_[v,m.vertex_normals,np.tile(co,(len(v),1))]);ff.append(f+off);off+=len(v)
 return np.vstack(vv),np.vstack(ff)
D['kit']=fitmesh();ray.static['kit']=tri(*D['kit'])
def internalcams():
 for q in config:
  o,f,h,v=axes(q);p=o+f*4.38
  yield (p,p+f*240,96)
cc=list(internalcams())
if __name__=='__main__':
 ray.out=out
 ray.names[:6]=['Left rail','Right rail','Right rear','Front rail','Left upright','Right upright']
 for a,b in zip(keys,cc):cams[a]=b
 montage([125,125],'Internal views    /    2020 mounts','Internal views.jpg')
