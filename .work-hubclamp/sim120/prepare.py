from gl import *
import os,base64,trimesh
def ids(i):return ([i] if i in B else [])+sum([ids(j) for j in ns[i].get('children',[])],[])
base=np.array([-195,140.0820323027551,-311])
def enc(a):return base64.b64encode(a.tobytes()).decode()
items=[];info=[]
for j in (768,852,1024,1154,1421):
 for i in ids(j):
  name=N[i].split(':')[0];k=m[ns[i]['mesh']];v=[];ind=[];nn=0
  for p in k['primitives']:
   verts=raw(p['attributes']['POSITION'])
   v.append(verts);ind.append(raw(p['indices']).astype(int)+nn);nn+=len(verts)
  a=T[i];v=1000*(np.vstack(v)@a[:3,:3].T+a[:3,3]);faces=np.vstack(ind)
  if i in [926,957,991]:
   g=trimesh.creation.cylinder(radius=4,height=333,sections=32);v=g.vertices+(v.min(0)+v.max(0))/2;faces=g.faces
  dims=np.ptp(v,axis=0)
  include=(max(dims)>26 or dims.prod()>2350 or 'pulley' in name.lower())
  tag={768:'feet',852:'drives',1024:'panels',1154:'chassis',1421:'gantry'}[j]
  col={'feet':'334a5a','drives':'647887','chassis':'394858','gantry':'3e5061','panels':'9caeb9'}[tag]
  if 'MGN' in name or 'Leadscrew' in name or 'Linear Rail' in name:col='a2b6c2'
  if max(dims)<32:col='96a4b3'
  if 'Motor' in name:col='172734'
  if tag=='panels' and i!=1103:col='657584'
  info.append([i,name,tag,len(faces),int(include),*v.min(0).round(3),*v.max(0).round(3)])
  items.append([name,enc((v-base).astype('f')),enc(faces.astype('uint32')),col,tag,i])
json.dump(items,open('sim120/static.json','w'),separators=(',',':'))
import csv
with open('sim120/list.csv','w')as w:csv.writer(w).writerows(info)
print(len(items),sum(r[3]for r in info if r[4]))
