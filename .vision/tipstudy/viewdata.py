from show74 import *
import cadquery as cq,json,base64,gzip
for k in ['31_3','31_7']:
 g=cq.Shape.importBrep('../../.working-cpap/'+k+'.brep')
 v,f=g.tessellate(.04,.2);fan[k]=tm.Trimesh([a.toTuple() for a in v],f)
arr=[]
for n,m in (fixed|air|fan|assembly).items():
 if n not in assembly and n not in ['31_0','31_1','31_2','31_6','31_3','31_7','31_54','31_55','31_26','32_0','35_0','35_1','33','34']:continue
 v=np.asarray(m.vertices);f=np.array(m.faces)
 if n.startswith(('Flex','Lacing')) and len(f)>3400:
  m=tm.Trimesh(v,f).simplify_quadric_decimation(face_count=2250)
  v=np.asarray(m.vertices);f=np.array(m.faces)
 if n in ['33','34','31_55','31_26']and len(f)>38500:
  m=tm.Trimesh(v,f).simplify_quadric_decimation(face_count=35000)
  v=np.asarray(m.vertices);f=np.array(m.faces)
 c=cols.get(n,'475567')
 key='mount' if n in assembly else ('cover' if n in ['31_2','31_6','32_0'] else ('dual'if n in ['31_3','31_7','33','34'] else ('cpap' if n in ['35_0','35_1']else 'fixed')))
 shift=[0,0,0]
 if n.startswith('74-01'):shift=[0,-12,0]
 if n.startswith('M2x8'):shift=[0,-23,0]
 if n.startswith('M2 hex'):shift=[0,10,0]
 if n.startswith('EZON'):shift=list(-D*17)
 def encode(a):return base64.b64encode(a.tobytes()).decode()
 arr.append([n,key,shift,c,encode(v.astype('<f')),encode(f.astype('<I'))])
print(len(arr))
Path('orbit/data64').write_text(base64.b64encode(gzip.compress(json.dumps(arr).encode(),compresslevel=5)).decode())
