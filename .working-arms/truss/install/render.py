import sys
sys.path.insert(0,'tools')
import fast_simplification as fs
from scan import *
from final42 import fetch
from collections import defaultdict
import json,base64,gzip
from pathlib import Path
dest=Path('../../../outputs/R2 250/Four-wall truss arms')
def packscene():
 palette=[np.round(np.array(c['pbrMetallicRoughness']['baseColorFactor'])[:3]*255).astype(int) for c in col]
 stack=defaultdict(list)
 def add(v,f,idx,tag):
  # Use the dominant material per connected body
  color=palette[idx]
  if tag=="clip":color=np.array([248,87,47])
  if tag=='wire':color=np.array([48,97,114])
  if tag in ('fl','fr','rear') and idx==14:color=np.array([61,67,73])
  if tag=='plate' and color.mean()>130:color=np.array([136,156,175])
  if tag=='gantry' and color.mean()<45:color=np.array([52,54,58])
  if tag=='frame' and color.mean()<38:color=np.array([53,59,65])
  name=''.join(f'{a:02x}' for a in color)
  if not len(f):return
  # Remove seam duplicates in each solid before rendering
  mm=tm.Trimesh(v,f,process=False)
  mm.merge_vertices(digits_vertex=4);mm.remove_unreferenced_vertices()
  budget={'wire':1500,'clip':1000,'frame':2400,'static':4000,'duct':10000,'head':2800,'gantry':1800,'plate':3400,'rear':9800,'fl':9800,'fr':9800}.get(tag,1800)
  if len(f)>budget and tag not in ('wire','clip'):
   v1,f1=fs.simplify(np.ascontiguousarray(mm.vertices,dtype='d').copy(),np.ascontiguousarray(mm.faces,dtype=np.int32).copy(),target_count=budget,agg=6.3)
   if not len(f1):return
  else:v1,f1=mm.vertices,mm.faces
  stack[tag,name].append((v1,f1))
 for i,(ni,b,v,f,mc) in enumerate(pieces):
  if mp[i]>=0:
   if i not in matched:continue
   z=mp[i];v,f=lift[z];tag='plate' if z<16 else ['fl','fr','rear'][(z-16)//31]
  elif i in [173,322]:
   part=fetch(2 if i==173 else 11);v,f=part.vertices,part.faces;tag='wire' if i==173 else 'clip'
  elif classify(i)=='head':tag='head'
  elif i in (239,113):tag='duct'
  elif i==64:tag='hose'
  elif i in (131,261,85,175):tag='back'
  elif b[5]<-507 and b[1]>15 and b[4]<380 and b[0]>-378 and b[3]<-12:continue
  else:tag='static'
  if i==64:
   # Simplified continuous tube along the matching hose centerline
   from revise42 import paths,sweep,mesh
   v,f=mesh(sweep(paths()[0],9.5))
  add(v,f,np.bincount(mc).argmax(),tag)
 for i,(j,r,chain,b) in scene.items():
  if i<732:continue
  if len(chain)>2 and chain[2].startswith('15 R2') and b[5]-b[2]>300:continue
  if len(chain)>2 and chain[2].startswith('16 R2'):continue
  if any('t-nut' in p.lower() for p in chain) and (b[3:]-b[:3]).max()<24:continue
  tag='beam' if i==1963 else 'gantry' if len(chain)>2 and chain[2].startswith('11 R2') else 'frame'
  v,f=bone(i)
  add(v,f,np.bincount(meshes[j][2]).argmax(),tag)
 payload=[]
 for (tag,name),val in stack.items():
  v,f=combined(val)
  assert abs(v).max()<810
  enc=lambda b:base64.b64encode(b).decode()
  payload.append([tag,name,enc((v*40).round().astype('<i2').tobytes()),enc(f.astype('<i4').tobytes())])
 file=base64.b64encode(gzip.compress(json.dumps(payload).encode(),compresslevel=6)).decode()
 print('payload',len(file),len(payload))
 Path('geometry.txt').write_text(file)
if __name__=='__main__':packscene()
