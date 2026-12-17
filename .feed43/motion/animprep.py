from check import *
import cadquery as cq
import collections
g=collections.defaultdict(list)
def add(group,m,c):
 if not isinstance(m,tm.Trimesh):m=tm.Trimesh(*m)
 m=tm.graph.smooth_shade(m,angle=.63)
 v=np.asarray(m.vertices);f=np.array(m.faces);vn=np.asarray(m.vertex_normals)
 g[group].append((np.column_stack([v,vn,np.tile(np.array(list(bytes.fromhex(c)))/255,(len(v),1))]).astype('f4'),f))
for (name,c),m in pickle.load(open(root/'.working-dock/scene.pkl','rb')).items():
 if name in ['Head','Caddy','Lever']:add('head',m.apply_translation(O),c)
 if name=='Gantry':add('beam',m,c)
 if name=='Slide':add('head',m,c)
 if name in ['Frame','Post','Idler','Level bed'] and m.bounds[1,2]>-490:add('fixed',m,c)
for i,n,c,b,m in pickle.load(open(root/'.working-dd15/hw/10.pkl','rb')):
 if i>=675:add('fixed',m,'37404A' if i in [675,676,686]else c)
for i,n,c,b,m in pickle.load(open(root/'.working-dd15/hw/printstudy/feed/line.pkl','rb')):
 if i in (2,3,10,11):add('fixed',m,c)
path=next((root/'outputs/R2 250/Crossbow M3 option/Main').glob('*.step'))
for i,(geo,name,l,c)in enumerate(cq.Assembly.load(str(path))):
 add('fixed',mesh(geo.moved(l)),('343d47' if c is None else ''.join('%02x'%int(v**.4545*255)for v in c.toTuple()[:3])))
model=pickle.load(open('../snap/mr.pkl','rb'))
for name,col in zip(['flange','back','core','refill','label','material','ptfe'],['E8E7E2','E8E7E2','AE8C60','CE1522','323B44','CD1722','00BCAE']):
 v,f=model[name];m=tm.Trimesh(v,f)
 if name in ['material','ptfe']:
  keep=(m.vertices[:,1]>398.94)|(m.vertices[:,0]>15)
  m=m.submesh([np.where(np.all(keep[m.faces],axis=1))[0]],append=True,repair=False)
 add('fixed',m,col)
A=pickle.load(open('obs.pkl','rb'))
for group,item in [('saddle',A[-2]),('snap',A[-1])]:add(group,item,'DD1723')
# upper wire runs from 65
for n,(v,f)in A[3].items():add('head',(v,f),'215359')
out={}
for name,items in g.items():
 count=0;fb=[];vb=[]
 for v,f in items:
  vb.append(v);fb.append(count+f);count+=len(v)
 out[name]=(np.vstack(vb).astype('f4'),np.vstack(fb).astype('i4'));print(name,len(out[name][0]),len(out[name][1]),flush=True)
pickle.dump(out,open('render.pkl','wb'))
