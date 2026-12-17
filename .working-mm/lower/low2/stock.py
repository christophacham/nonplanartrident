import sys
sys.path.insert(0,'../../../outputs/R2 250/Source')
from pathlib import Path
s=Path('../../../.working-bed-frame/stockread.py').read_text()
exec(s[:s.index('out={}')])
zs={}
for n in [6420,7431,7432,7433]:
 u,v=edges[n];T=top(u,transform(n));g=leaf(v)
 vec=Rotation.from_matrix(T[:3,:3]).as_rotvec(degrees=True)
 if np.linalg.norm(vec)>1e-6:g=g.rotate((0,0,0),tuple(vec),np.linalg.norm(vec))
 g=g.translate(tuple(T[:3,3]));b=g.BoundingBox();print(n,line(v).split(b"'")[1].decode(),np.round([b.xmin,b.ymin,b.zmin,b.xmax,b.ymax,b.zmax],4),flush=True);zs[n]=b.zmax
print('dist',zs[6420]-zs[7431])
