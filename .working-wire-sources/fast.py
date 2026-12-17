from pathlib import Path
import numpy as np,trimesh as tr,json,base64
here=Path(__file__).resolve().parent
def as64(n):return base64.b64encode(n.tobytes()).decode()
final=[]
for group,tint,vs,fs,ln in json.loads((here/'context.json').read_text()):
 v=np.frombuffer(base64.b64decode(vs),dtype='<i2').reshape(-1,3).astype(float)/40
 f=np.frombuffer(base64.b64decode(fs),dtype='<u'+ln).reshape(-1,3)
 obj=tr.Trimesh(v,f)
 lim={'#46545C':26000,'#485867':43000,'#73808A':34000,'#68757F':33000,'#C0C9D0':13500,'#B5BDC5':18000,'#40515D':19000,'#45535F':14800,'#74818D':11600,'#6E7D88':11500,'#788890':9500,'#C43535':13500,'#B73232':3700,'#303944':9000,'#d7d9d3':13600}.get(tint,6500 if group=='upper' else 8000)
 n=len(obj.faces)
 if n>lim*1.07:
  m=obj.simplify_quadric_decimation(face_count=lim,aggression=11)
  m.vertices[:]=np.clip(m.vertices,obj.bounds[0],obj.bounds[1])
  obj=m
 obj.update_faces(obj.nondegenerate_faces(height=.004));obj.remove_unreferenced_vertices()
 k='<u2' if len(obj.vertices)<65536 else '<u4'
 final.append([group,tint,as64(np.rint(obj.vertices*40).astype('<i2')),as64(obj.faces.astype(k)),k[-1]])
 print(group,tint,n,len(obj.faces),flush=True)
(here/'context.fast.json').write_text(json.dumps(final,separators=(',',':')))
