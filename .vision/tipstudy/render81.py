from show81 import *
from show74 import norm
import mitsuba as mi,drjit as dr,time
mi.set_variant('llvm_ad_rgb')
dr.set_thread_count(12)
tf=mi.ScalarTransform4f
def rgb(a):return {'type':'rgb','value':list(np.array(a,dtype=float))}
def color(k):
 mat=.05;gl=.39
 c=cols.get(k,'626e73')
 if k=='Red':c='dc2419';gl=.36
 if k.startswith('EZON Optical'):c='0e526b';mat=.48;gl=.14
 if k.startswith('EZON Phosphor'):c='ffcd43';gl=.32
 if k.startswith('EZON Emitter'):c='f9f3e6'
 if k.startswith('EZON Objective')or k.startswith('EZON Black'):c='242831';gl=.32;mat=.43
 if k.startswith(('31_2','31_5','31_6','31_8')):mat=.45
 if k=='31_54':c='30333b';mat=.01
 if k=='31_55':c='bf8351';mat=.53
 if k in ('31_1','31_0'):c='24262b'
 if k in ('33','34','35_0','35_1'):c='333a45';gl=.45
 if k in ('31_44','31_4','31_50'):c='47515d'
 return np.power(np.array(list(bytes.fromhex(c)))/255,2.2),mat,gl
def materials(k):
 c,m,r=color(k)
 bs=mi.load_dict({'type':'principled','metallic':m,'roughness':r,'base_color':rgb(c),'specular':.32})
 return mi.load_dict({'type':'twosided','material':bs}) if k.startswith('31_')else bs
def shape(k,m):
 if k in ("31_55","31_2","31_6","31_5","31_8"):
  m=tm.Trimesh(m.vertices,m.faces);m.fix_normals(multibody=True)
 ob=mi.Mesh('dd',len(m.vertices),len(m.faces))
 p=mi.traverse(ob);p['vertex_positions']=np.array(m.vertices,dtype='f4').ravel();p['faces']=np.array(m.faces,dtype='u4').ravel()
 p.update()
 ob.set_bsdf(materials(k))
 return ob
def render(m,angle,T,width,W,H,spp=8):
 t=time.time()
 cen=np.array(T);d=norm(np.array(angle));r=norm(np.cross(Z,d));v=norm(np.cross(d,r))
 org=cen+d*240;cam=tf.look_at(origin=org,target=cen,up=v)@tf.scale([width/2,width/2,1])
 sc={'type':'scene','integrator':{'type':'path','hide_emitters':True,'max_depth':5,'rr_depth':3},'sensor':{'type':'orthographic','to_world':cam,'near_clip':.1,'far_clip':600,'film':{'type':'hdrfilm','width':W,'height':H,'pixel_format':'rgba','filter':{'type':'gaussian','stddev':.75}},'sampler':{'type':'independent','sample_count':spp}}}
 sc['ambient']={'type':'constant','radiance':rgb([.71,.78,.88])}
 def strip(name,local,w,h,p,c=[1.,1.,1.]):
  uo=cen+norm(np.array(local)@np.array([r,v,d]))*140
  sc[name]={'type':'rectangle','to_world':tf.look_at(origin=uo,target=cen,up=v)@tf.scale([w,h,1]),'emitter':{'type':'area','radiance':rgb(np.array(c)*p)}}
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
vws=[(cover(),[61,102,6],vec(0,.6,3),17),({'Red':red},[-48,91,-30],vec(0,0,3),14),(cover(6.8),[107,69,-14],vec(0,3.6,4.0),22),(installed('CPAP'),[23,-140,5],[0,-17,43],82),(installed('4010'),[9,65,-122],[0,-14,11],38),(cover(),[80,100,62],vec(0,0,8),32)]

if __name__=='__main__':
 shots=[(0,[54,109,-2],vec(0,.30,2.76),16.0,1140,824,144),
 (1,[-67,91,-21],vec(0,.3,2.9),14.2,862,630,112),
 (2,[99,66,-5],vec(0,3.26,4.5),24.0,862,630,112),
 (3,[12,-150,-17],[0,-18,40],86,920,1115,96),
 (4,[10,79,-139],[0,-14,11],44,1110,734,112)]
 for i,o,t,s,W,H,N in shots:
  y=render(vws[i][0],o,t,s,W,H,min(N,64))
  y.save(work/('hero%d.png'%i))
