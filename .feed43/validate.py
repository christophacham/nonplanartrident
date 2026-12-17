import xml.etree.ElementTree as et,zipfile,numpy as np,os,trimesh as tm
from pathlib import Path
p=Path(os.environ['R2'])/'Bambu feed'
z=zipfile.ZipFile(p/'PTFE guide pair.3mf')
assert z.testzip()==None
doc=et.fromstring(z.read('3D/3dmodel.model'));ns={'m':doc.tag[1:].split('}')[0]}
v=[[float(e.get(k))for k in 'xyz']for e in doc.findall('.//m:vertex',ns)]
f=[[int(e.get(k))for k in ['v1','v2','v3']]for e in doc.findall('.//m:triangle',ns)]
b=tm.Trimesh(v,f,process=True);assert b.is_volume
items=doc.findall('.//m:item',ns)
assert len(items)==2
for e in items:
 t=np.array(e.get('transform').split(),float).reshape((4,3));m=b.copy().apply_translation(t[3])
 print(e.get('objectid'),m.bounds,m.volume)
 assert m.bounds.min()>=0 and 615<m.volume<615.5
print('3mf good')
