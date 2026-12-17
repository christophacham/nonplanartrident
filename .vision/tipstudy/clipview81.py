from show81 import *
import gzip,base64,json
def enc(a):return base64.b64encode(a if isinstance(a,bytes)else a.tobytes()).decode()
def data():
 rows=[]
 def add(k,n,m,c):
  if n.startswith('Flex')and len(m.faces)>3000:m=tm.Trimesh(m.vertices,m.faces).simplify_quadric_decimation(face_count=2400)
  if n in ['33','34','31_55']and len(m.faces)>44000:m=tm.Trimesh(m.vertices,m.faces).simplify_quadric_decimation(face_count=39000)
  rows.append([k,n,c,enc(m.vertices.astype('<f')),enc(m.faces.astype('<I'))])
 for n,m in (fixed|air|fan).items():
  if n in ['31_0','31_1','31_2','31_6','31_3','31_7','31_54','31_55','31_26','31_4','31_5','31_8','35_0','35_1','33','34','32_1','32_2','32_3','32_4']:
   k='shared'if n in fixed else 'CPAP' if n in air else 'Dual 4010'
   add(k,n,m,cols.get(n,'546578'))
 for n,m in cover().items():
  add('cam' if n in module else ('body' if n=='Red' else 'wire'),n,m,cols.get(n,'343c46'))
 (work/'dat').write_text(enc(gzip.compress(json.dumps(rows).encode(),compresslevel=5)))
if __name__=='__main__':data()
