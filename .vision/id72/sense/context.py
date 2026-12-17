import numpy as np,pickle,base64,json,trimesh as tm,fast_simplification as fs,sys
D=pickle.load(open('../../../.feed43/motion/corner/render.pkl','rb'))
g={}
def feed(tag,c,v,f):
 g.setdefault((tag,c),[]).append((v,f))
for (name,c),m in pickle.load(open('../../../.working-dock/scene.pkl','rb')).items():
 if name in ('Frame','Post','Idler') and c!='334957':feed('frame',c,m.vertices,m.faces)
for i,n,c,q,m in pickle.load(open('../../../.working-dd15/hw/10.pkl','rb')):
 if i>=675:feed('frame',c or '343842',m.vertices,m.faces)
for name,v,f,c,t,k in pickle.load(open('bed','rb')):
 tag=t+str(k) if t in ('eye','block','z') else 'plate' if t=='bed' else 'base'
 feed(tag,c,v,f)
for key in ('head','beam'):
 v,f=D[key]
 colors,bins=np.unique((v[f[:,0],6:9]*255).round().astype('u1'),axis=0,return_inverse=True)
 for j,col in enumerate(colors):feed(key,bytes(col).hex(),v[:,:3],f[bins.ravel()==j])
for k in 'CEFG':
 for n,v,f,c in pickle.load(open('../r7/'+k+'.pkl','rb')):feed('rgb',c,v,f)
model=pickle.load(open('../../../.feed43/snap/mr.pkl','rb'))
for name,col in zip(['flange','back','core','refill','label'],['E8E7E2','E8E7E2','AE8C60','CE1522','323B44']):
 v,f=model[name];feed('spool',col,v,f)
m=tm.load('../../../.work-bed-select/revised/40B Duct - print two.stl')
w=(m.vertices-[294.5,96,9])[:,[2,1,0]]*[1,1,-1]+[-390,181,-500]
for p in [w,w*[-1,-1,1]+[-390,362,0]]:feed('frame','334151',p,m.faces)
def enc(a):return base64.b64encode(a.tobytes()).decode()
rows=[]
for (tag,c),parts in g.items():
 vs=[];fsx=[];off=0
 for v,f in parts:
  if len(f)==0:continue
  ids,ix=np.unique(f.ravel(),return_inverse=True);vs.append(v[ids]);fsx.append(ix.reshape(-1,3)+off);off+=len(ids)
 v=np.vstack(vs);f=np.vstack(fsx)
 ratio={'frame':.33,'spool':.035,'head':.025,'base':.45,'beam':.28,'rgb':.19}.get(tag,.38)
 mesh=tm.Trimesh(v,f)
 if len(f)>700:
  v1,f1=fs.simplify(np.array(mesh.vertices),np.array(mesh.faces,dtype=np.int32),target_count=max(700,int(len(mesh.faces)*ratio)),agg=5)
  if len(f1):v,f=v1,f1
 rows.append([tag,c,enc(v.astype('f4')),enc(f.astype('u4'))])
 print(tag,c,len(f),flush=True)
json.dump(rows,open('context.json','w'))
