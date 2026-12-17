import trimesh as tr,numpy as np, zipfile,xml.etree.ElementTree as E
z=zipfile.ZipFile("rearpack/H2S - curved front.3mf")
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
 t=tr.Trimesh(vertices=values('vertex','xyz',float),faces=values('triangle',['v1','v2','v3'],int))
 t.apply_transform(base@transform(o))
 print(t.is_volume,t.bounds,t.volume)
 assert t.is_volume and t.nondegenerate_faces().all() and t.unique_faces().all()
 p.append(t)
s=tr.util.concatenate(p)
print(s.extents,s.volume)
assert len(p)==2 and abs(s.volume-251145)<15
assert np.allclose(s.extents,[279.81,264.06,93.01],atol=.1)
