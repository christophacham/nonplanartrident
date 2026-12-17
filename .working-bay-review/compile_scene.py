from basic import *
from collections import defaultdict
import base64, gzip, csv
from pathlib import Path
meshes=defaultdict(list)
def add(name,group,col,v,f,limit=0):
 if limit and len(f)>limit:
  import meshoptimizer as mo
  m=tr.Trimesh(v,f);v=m.vertices;f=m.faces
  vv=np.ascontiguousarray(v,dtype=np.float32);ff=np.ascontiguousarray(f,dtype=np.uint32).reshape(-1)
  out=np.empty_like(ff);count=mo.simplify(out,ff,vv,target_index_count=limit*3,target_error=.0014)
  if count>6:
   m=tr.Trimesh(vv,out[:count].reshape(-1,3),process=False);m.remove_unreferenced_vertices()
   v,f=m.vertices,m.faces
 meshes[(name,group,col)].append([v,f])
def paint(n,g,o,ac):
 # isolate all five moving lever faces using the original body's surface depths
 x=o.triangles_center;z=o.bounds[1,2]-x[:,2]
 m=(z>6.94)&(np.abs(o.face_normals[:,2])>.06)
 for mask,col in [(m,'ff8e20' if ac else '39c7e7'),(~m,'becbd0')]:
  v=o.vertices;f=o.faces[mask]
  add(n,g,col,v,f)
for k in conns:paint('WAGO '+k,'corner',obj(k),1)
for k in ['2779','2781','2784','1239','1277']:
 o=obj(k)
 add(k,'corner','717e8e' if k=='2784'else 'b6c4d0',o.vertices,o.faces,3000 if k!='2784'else 0)
for k in ['saddle','dc_a','dc_b','tie_a','tie_b']:
 m=tr.load(k+'.stl')
 if 'dc' in k:paint(k,'dc',m,0)
 else:add(k,'dc','475e73' if k=='saddle'else 'f3ce60',m.vertices,m.faces)
full={mkey(k):k for k in src}
for k,(v,f) in data.items():
 if k in corner+['1239','1277'] or k.startswith(('T f','41 ','USB ')) or k=='1040' or v[:,2].min()>-500.1:continue
 name=full[k];tag=name.split()[0];size=np.ptp(v,0).max()
 try:i=int(tag)
 except:i=-1
 if k in ('01 Controller and BLDC','02 Power','03 Front corner','04 Rear corner'):add(k,'deck','303943' if k!='03 Front corner' else '343f49',v,f,26000 if k.startswith('01')else 55000 if k.startswith('02')else 0);continue
 if 'Pi and display' in name:
  col=('354552' if k in ['2727','0031']else '337766'if size>56 else '818990' if size>8 else '273038')
  add('Pi and display','display',col,v,f,1800 if size>10 else 212);continue
 if 850<=i<1419:
  if i in [1169,1171,1173,1175]:add('Frame','frame','333b43',v,f,1000)
  elif i in [928,955,993,921,960,998]:add('Z motors','motors','39414a',v,f,4000)
  elif i in [926,957,991]:
   x,y=(v.min(0)[:2]+v.max(0)[:2])/2
   m=tr.creation.cylinder(4.1,35,sections=20);m.apply_translation([x,y,-536])
   add('Z screw','motors','78838d',m.vertices,m.faces)
  elif 1024<=i<=1034:pass
  elif size<=23:add('Frame bolts','frame','555e67',v,f,260)
  continue
 if k.startswith('56 '):add('Panel supports','rails','525d64',v,f,770);continue
 if k.startswith(('Left ','Right ','Rear ','front')):
  add('Skirts','skirt','c42923' if 'accent' in k else '2f3741',v,f,8000 if size>140 else 1200);continue
 if k in ['55 housing','54 housing']:
  add(k,'iec' if k[1]=='5'else 'psu','424b56',v,f,3000);continue
 if 'IEC' in name:
  add('IEC switch and inlet','iec','4e5661',v,f,2500 if size>18 else 300);continue
 if i in [2768,2769,2770,2771,2773,2774,2777,2778]or '6020' in name:
  add('Cooling','fans','414953'if i in [2769,2770,2774,2777] else '697482',v,f,2600);continue
 if i in [2785,2786,2787,2788,2789,2790,2791,2792,2793,2794]:
  add('Solid state relay','relay','adb9c1'if i==2790 else '859199',v,f,1300);continue
 if i==2775 or 2795<=i<=2814:
  add('5 V' if i==2775 else '24 V','psu','b6c3ca' if i in [2814,2775]else 'a8b5bf' if i in [2813,2801]else '727d88',v,f,18000 if size>40 else 440);continue
 if i>=0:
  add('Octopus','octo','1f7066' if i==2772 else '409075'if i==2903 else 'b8c0c5'if size<4 else '292f3a',v,f,2700 if size>36 else 450)
 else:add(name,'hardware','677487',v,f,700)
# Existing amber placeholders and deck ties from the actual assembly export
z=zipfile.ZipFile(Path.home()/'Downloads'/'R2 full routing - 65 check.zip')
for n in z.namelist():
 name=n.split(' - ',1)[1][:-4]
 if name.startswith('Surface'):continue
 a=tr.load(io.BytesIO(z.read(n)),file_type='stl')
 if name.startswith('MOCK'):
  key=name.split()[1];c='263341'if 'ID panel' in name else 'e39326'
  add(key,'fanctl' if key.startswith('J4') else 'mock',c,a.vertices,a.faces,620)
 elif name.startswith(('HX','T','R')):
  if a.bounds[0][2]>-500:continue
  add(name.split()[0],'ties','a7bbc6',a.vertices,a.faces,680)
 else:add('Socket shells','shell','475468',a.vertices,a.faces,80)
def encode(a):return base64.b64encode(a.tobytes()).decode()
meshset=[];draws=[]
for (n,g,c),l in meshes.items():
 m=tr.util.concatenate([tr.Trimesh(v,f,process=False)for v,f in l]);m.remove_unreferenced_vertices()
 v=np.rint(m.vertices*40).astype('<i2');ix='<u2' if len(v)<65535 else '<u4';f=np.array(m.faces,dtype=ix)
 meshset.append([n,g,c,encode(v),encode(f),int(ix[-1])])
 draws.append([n,g,c,np.array(m.vertices).astype('float32'),np.array(m.faces).astype('int32')])
print('geometry',len(meshset),sum(len(a[4])for a in draws))
wires=json.load(open('../.working-full/paths.json'))
for w in json.load(open('../.working-wire-sources/extra.json')):
 if w['id']=='REFS52':wires.append(w)
paths=[]
for wire in wires:
 p=np.array(wire['points'])
 if p[:,2].min()>-500:continue
 p=p[p[:,2]<-495]
 if len(p)<2:continue
 paths.append([wire['id'],wire['color'],wire['diameter'],p.round(3).tolist()])
Path('scene.dat').write_text(encode(np.frombuffer(gzip.compress(json.dumps([meshset,paths],separators=(',',':')).encode(),5),dtype='uint8')))
pickle.dump([draws,paths],open('draw.pkl','wb'))
