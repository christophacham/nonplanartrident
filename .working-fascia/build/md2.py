import trimesh as tr,numpy as np, zipfile,xml.etree.ElementTree as E
z=zipfile.ZipFile("openpack/H2S - curved front.3mf")
root=E.fromstring(z.read('3D/3dmodel.model'))
objects=E.fromstring(z.read('3D/Objects/object_1.model'))
def transform(a):
 t=np.array(a.attrib['transform'].split(),dtype=float).reshape(4,3).T
 return np.vstack([t,[0,0,0,1]])
base=transform(root.find('.//{*}item'))
p=[]
for o in root.findall('.//{*}component'):
 item=objects.find('.//{*}object[@id="'+o.attrib['objectid']+'"]')
 def values(name,keys,d):
  return np.array([[e.get(k) for k in keys] for e in item.findall('.//{*}'+name)],dtype=d)
 t=tr.Trimesh(process=False,vertices=values('vertex','xyz',float),faces=values('triangle',['v1','v2','v3'],int))
 print(len(t.vertices),len(t.faces),t.is_volume,t.euler_number,t.is_winding_consistent,t.nondegenerate_faces().sum(),t.unique_faces().sum()); print("dup",len(t.vertices)-len(np.unique(t.vertices,axis=0))); t.apply_transform(base@transform(o))
 print(t.is_volume,t.bounds,t.volume)
 print("bad edges",t.edges_unique[np.bincount(t.edges_unique_inverse)!=2][:10]);print(t.vertices[t.edges_unique[np.bincount(t.edges_unique_inverse)!=2][:5]])
 p.append(t)
s=tr.util.concatenate(p)
print(s.extents,s.volume)
assert len(p)==2 and abs(s.volume-176947)<15
assert np.allclose(s.extents,tr.load('openpack/Front - one color.stl').extents,atol=.15)
