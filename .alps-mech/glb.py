from cartridge import *
import csv
p=pickle.load(open('groups.pkl','rb'));s=tm.Scene()
names=[]
for k,g in p.items():
 for i,(n,c,m) in enumerate(g):
  n2=f'{k} - {i+1:02d} {n}'
  m.visual.face_colors=np.uint8(list(bytes.fromhex(c))+[255])
  names.append([k,i+1,n,c,*[round(x,5) for x in m.bounds.flatten()]])
  s.add_geometry(m.apply_scale(.001),geom_name=n2,node_name=n2,parent_node_name=k)
 s.graph.update(frame_from='world',frame_to=k,matrix=np.eye(4))
s.export(folder/'C2 - Cartridge.glb')
t=tm.load(folder/'C2 - Cartridge.glb',force='scene');print(t.bounds,len(t.geometry))
with open(folder/'C2 - Mesh index.csv','w') as f:
 w=csv.writer(f);w.writerow(['Group','Item','Part','Colour sRGB','X min mm','Y min mm','Z min mm','X max mm','Y max mm','Z max mm']);w.writerows(names)
