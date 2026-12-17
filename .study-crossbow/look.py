from references import *
from env import *
sys.path.insert(0,str(folder.parent/'.working-dock'))
import render as rend
from PIL import Image,ImageDraw,ImageFont
import pickle
def data():
 objs=[]
 for i in range(4):
  scene={}
  for j,(t,n,g,c) in enumerate(variant(i,0)+refs(i)):
   if n=='Contact pin 3 x 25' or n.endswith(' pin'):c='efb43c'
   m=mesh(g)
   if len(m.faces)>45000:m=rend.small(m,14000)
   scene[(i,t,j,n,c)]=rend.normals(m)
  objs.append(scene);print(i,'meshes',len(scene),flush=True)
 pickle.dump(objs,open(folder/'local.pkl','wb'))
 return objs
def scenes():
 if not (folder/'local.pkl').exists():return data()
 return pickle.load(open(folder/'local.pkl','rb'))
def yaw(a):return tf.rotation_matrix(radians(a),Z)
def draw(yawDeg=0,view=(.56,-1,.5),high=1,width=1240,height=440,pick=range(4),show=True):
 frames={};dist=94;sc=scenes()
 for idx,i in enumerate(pick):
  shift=T([(idx-.5*(len(pick)-1))*dist,0,0])@yaw(yawDeg)@T([-16,-12,-110])
  for (k,t,j,n,c),m in sc[i].items():
   if not show and t in ['context','lever']:continue
   frames[str(i)+' '+str(j),c]=m.copy().apply_transform(shift)
 return rend.view(frames,view,np.zeros(3),max(119,dist*len(pick)*height/width),(width,height),high)
if __name__=='__main__':
 for j,(a,cam)in enumerate([(-52,(0,-1,.14)),(-52,(.86,-1,.92)),(-75,(0,-1,.23)),(-30,(0,-1,.11)),(-90,(0,-1,.1))]):
  im=draw(a,cam,width=1000,height=353);im.save(folder/('look'+str(j)+'.png'))
