from slice77 import *
import gzip,base64,json
def enc(a):return base64.b64encode(a if isinstance(a,bytes) else a.tobytes()).decode()
def meshdata():
 rows=[]
 def add(k,n,m,c,shift):
  if n.startswith(('Flex','Lacing'))and len(m.faces)>2800:m=tm.Trimesh(m.vertices,m.faces).simplify_quadric_decimation(face_count=1800)
  if n in ['33','34','31_55'] and len(m.faces)>46000:m=tm.Trimesh(m.vertices,m.faces).simplify_quadric_decimation(face_count=35000)
  rows.append([k,n,c,list(map(float,shift)),enc(m.vertices.astype('<f')),enc(m.faces.astype('<I'))])
 for name,m in (fixed|air|fan).items():
  if name in ['31_0','31_1','31_2','31_6','31_3','31_7','31_54','31_55','31_26','35_0','35_1','33','34']:
   k='core'if name in fixed else 'CPAP' if name in air else 'Dual 4010'
   add(k,name,m,cols.get(name,'465563'),[0]*3)
 for key,m in module.items():add('camera',key,m,cols.get(key,'444444'),[0]*3)
 for key,m in lead.items():add('wire',key,m,cols.get(key,'444444'),[0]*3)
 for k in 'ABC':
  mm,steps=read(k)
  for n,m in mm.items():
   off=steps[n]
   if k=='C':
    if n=='Bridge':off=16*U
    if n=='Liner':off=12*U
    if n.startswith('M2'):off=24*U
   add(k,n,m,cols[n],off)
 for name,m in section().items():add('section',name,m,cols[name],[0]*3)
 (work/'payload').write_text(enc(gzip.compress(json.dumps(rows).encode(),compresslevel=5)))
def html():
 p=Path('orbit/package');s=(work/'page').read_text()
 s=s.replace('PAYLOAD',(work/'payload').read_text()).replace('LICENSE_TEXT',(p/'LICENSE').read_text()).replace('THREE_LIB',(p/'build/three.min.js').read_text()).replace('ORBIT_SOURCE',(p/'examples/jsm/controls/OrbitControls.js').read_text().split("from 'three';")[1].split("export {")[0])
 (dst/'Compare in 3D.html').write_text(s)
if __name__=='__main__':meshdata()
