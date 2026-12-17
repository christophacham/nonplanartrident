import numpy as np, pickle,trimesh as tm
from probe import *
from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
out=root/'74 Nozzle camera'
def norm(x):
 return x/np.maximum(1.e-9,np.linalg.norm(x,axis=-1,keepdims=True))
rec=pickle.load(open('74.pkl','rb'))
assembly={k:tm.Trimesh(v,f,process=False)for k,v,f,c in rec};cols={k:c for k,v,f,c in rec}
cols.update({'32_0':'e64024','31_54':'383f48','31_55':'c88a4c','31_1':'2b3541','31_0':'1f2530','31_2':'8393a6','31_6':'8393a6','74-01 Front clamp':'273644','74-02 Camera cradle':'445360','EZON Optical glass':'06465b','EZON Black bezel':'131922','EZON Ring board':'252c31','EZON Objective':'191c23'})
for k in (air|fan):cols[k]='37485a'
D=norm(np.array([0,-16.,10.5]));P=[0,-16,9.86]
def show(meshes,eye,target,width,W,H,hi=False):
 aim=norm(np.array(target)-eye);u=norm(np.cross(aim,[0,0,1]));v=np.cross(u,aim)
 def uv(pt):
  r=np.array(pt)-target;return np.array([W*.5+W/width*(r@u),H*.5-W/width*(r@v)])
 gy,gx=np.mgrid[0:H,0:W];org=eye+(gx.reshape(-1,1)-W/2)*u*width/W-(gy.reshape(-1,1)-H/2)*v*width/W
 sc,_=scene(meshes)
 rr=sc.run(np.require(org,'f4','C'),np.require(np.broadcast_to(aim,org.shape),'f4','C'),output=1)
 depth=rr['tfar'];ids=rr['geomID'];mask=ids>=0
 rgb=np.tile([226.,232,233],(len(org),1))+gy.reshape(-1,1)*15./H
 ns=np.zeros_like(rgb)
 for i,(key,m) in enumerate(meshes.items()):
  a=ids==i
  if not a.any():continue
  nm=m.face_normals[rr['primID'][a]].copy()
  nm[nm@aim>0]*=-1
  ns[a]=nm
  b=np.array(list(bytes.fromhex(cols.get(key,'80919c'))))
  f=-nm@aim
  diffuse=np.maximum(0,nm@norm(-aim*.65+v*.92-u*.62))
  other=np.maximum(0,nm@norm(aim*.27+v*.46+u*.86))
  hot=np.maximum(0,nm@norm(-aim*.93+v*.34-u*.40))
  metallic=key.startswith(('M2','EZON Optical','31_55','74-01','EZON Top'))
  rgb[a]=b*(.60+.51*diffuse+.31*other+.04*f)[:,None]+(16*(1-f)**3+ (86 if metallic else 23)*hot**34)[:,None]
  if key.startswith('EZON Phosphor'):rgb[a]=[255,196,53]
 if hi:
  # Ray traced ambient contact on printed parts
  p=(org[mask]+depth[mask,None]*aim)+ns[mask]*.018
  shade=np.zeros(len(p))
  for j in range(hi):
   z=(j+.5)/hi;a=j*2.39996;d=-z*aim+np.sqrt(1-z*z)*(np.cos(a)*u+np.sin(a)*v)
   r=sc.run(np.require(p,"f4","C"),np.require(np.broadcast_to(d,p.shape),"f4","C"),output=1)["tfar"]
   shade+=np.clip(1-r/(width*.18),0,1)*((ns[mask]@d)>.02)
  rgb[mask]*=(1-.80*shade[:,None]/hi)
 depth=np.minimum(1e3,depth.reshape(H,W));ao=np.zeros_like(depth)
 for j in range(22):
  a=j*2.39996;r=1+(j*.15)**2*W/1180
  q=depth-np.roll(depth,[int(np.cos(a)*r),int(np.sin(a)*r)],(0,1))
  ao+=np.clip(q*2,0,1)*np.clip((width*.42-q)*8/width,0,1)
 rgb=rgb.reshape(H,W,3)*(1-.023*ao[:,:,None])
 return Image.fromarray(np.uint8(np.clip(rgb,0,255))),uv
def exploded():
 res={}
 for k,m in assembly.items():
  shift=np.array([0,0,0])
  if k.startswith('74-01'):shift=[0,-12,0]
  if k.startswith('M2x8'):shift=[0,-23,0]
  if k.startswith('M2 hex'):shift=[0,10,0]
  if k.startswith('EZON'):shift=-D*17
  if not k.startswith(('Lead','Flex','Lacing')):res[k]=m.copy().apply_translation(shift)
 return res
def installed(which='CPAP'):
 return {k:m for k,m in (fixed|(air if which=='CPAP' else fan)|assembly).items() if m.bounds[0,2]<65}
def overview():
 scenes=[(installed(),[30,-137,-58],[0,-18,17],60),(installed('B'),[33,70,-114],[0,-16,14],47),(assembly,[55,76,-89],[0,-21,15],42),(assembly,[60,64,85],[0,-21,16.5],40),(exploded(),[-85,38,-49],[0,-29,12],60),(exploded(),[90,-62,-51],[0,-29,13],62)]
 im=Image.new('RGB',(1310,1160),'white')
 for i,(m,o,t,f)in enumerate(scenes):
  a,_=show(m,o,t,f,648,378);im.paste(a,(i%2*658,i//2*385))
 im.save('which.jpg',quality=95)
if __name__=='__main__':overview()
