exec(open('stockread.py').read().split('out={}')[0])
import collections
for n,(u,v) in edges.items():
 if not (b'-nut' in line(n).lower() or b'x16' in line(n).lower() or b'x10' in line(n).lower() or b'Nut' in line(n)):continue
 try:T=top(u,transform(n));g=leaf(v)
 except:continue
 vec=Rotation.from_matrix(T[:3,:3]).as_rotvec(degrees=True)
 if np.linalg.norm(vec)>1e-6:g=g.rotate((0,0,0),tuple(vec),np.linalg.norm(vec))
 g=g.translate(tuple(T[:3,3]));b=g.BoundingBox()
 if abs(b.center.z+243.35)>12 or b.center.y>318:continue
 print(n,line(v).split(b"'")[1].decode(),np.round([b.xmin,b.ymin,b.zmin,b.xmax,b.ymax,b.zmax],3),flush=True)
 g.exportBrep('r%d.brep'%n)
