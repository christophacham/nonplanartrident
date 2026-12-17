import numpy as np, trimesh as tm, pickle, math, sys
from PIL import Image
from positions import *
from pathlib import Path
Z=np.eye(3)[2]
def norm(a):return a/np.linalg.norm(a)
import mitsuba as mi,drjit as dr,time
mi.set_variant('llvm_ad_rgb')
dr.set_thread_count(12)
tf=mi.ScalarTransform4f
def rgb(a):return {'type':'rgb','value':list(np.array(a,dtype=float))}
def shape(k,m):
 c=m.vcolor
 ob=mi.Mesh('p',len(m.vertices),len(m.faces))
 p=mi.traverse(ob);p['vertex_positions']=np.array(m.vertices,dtype='f4').ravel();p['faces']=np.array(m.faces,dtype='u4').ravel();p.update()
 mat,r=.06,.41
 if c in ('9aa7b5','9aaab5','737d89','565d65'):mat,r=.65,.27
 if c in ('096580',):mat,r=.72,.12
 if k.endswith('Arm'):mat,r=.04,.43
 ob.set_bsdf(mi.load_dict({'type':'principled','metallic':mat,'roughness':r,'base_color':rgb(np.power(np.array(list(bytes.fromhex(c)))/255,2.2)),'specular':.35}))
 return ob
def render(m,angle,T,width,W,H,spp=8):
 t=time.time()
 cen=np.array(T);d=norm(np.array(angle));r=norm(np.cross(Z,d));v=norm(np.cross(d,r))
 org=cen+d*425;cam=tf.look_at(origin=org,target=cen,up=v)@tf.scale([width/2,width/2,1])
 sc={'type':'scene','integrator':{'type':'path','hide_emitters':True,'max_depth':5,'rr_depth':3},'sensor':{'type':'orthographic','to_world':cam,'near_clip':.1,'far_clip':1000,'film':{'type':'hdrfilm','width':W,'height':H,'pixel_format':'rgba','filter':{'type':'gaussian','stddev':.75}},'sampler':{'type':'independent','sample_count':spp}}}
 sc['ambient']={'type':'constant','radiance':rgb([.71,.78,.88])}
 def strip(name,local,w,h,p,c=[1.,1.,1.]):
  uo=cen+norm(np.array(local)@np.array([r,v,d]))*310
  sc[name]={'type':'rectangle','to_world':tf.look_at(origin=uo,target=cen,up=v)@tf.scale([w*2.2,h*2.2,1]),'emitter':{'type':'area','radiance':rgb(np.array(c)*p)}}
 strip('key',[-.68,.95,.76],65,47,4.1,[1,.955,.89])
 strip('right',[.95,.50,.015],13,85,8.0,[.83,.92,1.0])
 strip('left',[-.96,.01,-.35],25,89,6,[1,.98,.94])
 strip('fill',[.35,-.81,.62],66,36,1.50)
 for i,(k,j)in enumerate(m.items()):sc['mesh'+str(i)]=shape(k,j)
 scene=mi.load_dict(sc)
 px=sum(np.array(mi.render(scene,spp=min(spp,8),seed=j))for j in range(max(1,spp//8)))/max(1,spp//8)
 alpha=px[:,:,3,None];sig=px[:,:,:3]*.79
 sig=sig/(.91+sig*.28)
 bg=np.linspace(.762,.896,H).reshape(H,1,1)*np.array([.965,.986,1])
 result=(sig+bg*(1-alpha)).clip(0,1)
 out=Image.fromarray(np.uint8(result**(1/2.2)*255))
 print('render',W,H,spp,round(time.time()-t,2),flush=True)
 return out
def meshes(rev,k,arm_only=False):
 dct={};pts=pickle.load(open(Path(rev)/(k+'.pkl'),'rb'))
 for j,(name,v,f,c) in enumerate(pts):
  if arm_only and j:continue
  m=tm.Trimesh(v,f);m.vcolor=c if j else '384149';dct[k+name]=m
 return dct
def snap(dc,angle,W,H,spp,pad=1.14):
 allv=np.vstack([m.vertices for m in dc.values()]);d=norm(np.array(angle));r=norm(np.cross(Z,d));v=norm(np.cross(d,r))
 A=np.stack([r,v,d],1);vs=allv@A;sz=np.ptp(vs,0);T=A@(.5*(vs.max(0)+vs.min(0)))
 return render(dc,d,T,max(sz[0],sz[1]*W/H)*pad,W,H,spp)
def beholder(k):
 n={'C':[.49365,-.86966,0],'E':[-1,.0168,0],'F':[1,.01563,0],'G':[-.24214,.97024,0]}[k];s=np.array(n);d=np.cross(s,Z)*(1 if k!='E'else -1)
 return s,d
def see(rev,k,mode,ang=.2,high=.34,width=620,height=420,spp=8):
 dc=meshes(rev,k,mode=='a')
 s,d=beholder(k)
 return snap(dc,s+d*ang+Z*high,width,height,spp)
if __name__=='__main__':
 rev=sys.argv[1]
 im=Image.new('RGB',(1240,840))
 for j,k in enumerate('CEFG'):
  px=see(rev,k,'a',.33,.48)
  im.paste(px,(620*(j%2),420*(j//2)));im.save(rev+'/family.png')
