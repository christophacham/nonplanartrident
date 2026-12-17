from d17 import *
from smoothmesh import tmfm,issues
raw=tm.load('flush.stl')
m=raw.copy()
m.vertices=m.vertices[:,[2,0,1]]
m.vertices-=m.bounds[0]
n=M(raw)
for t in [.000025,.00005,.0001,.0002,.0004,.00075,.001,.0015,.002,.0025,.003,.005,.0075,.01]:
 h=tmfm(n.simplify(t));p=h.copy()
 p.vertices=p.vertices[:,[2,0,1]];p.vertices-=p.bounds[0]
 p.export('try17.stl');s=tm.load('try17.stl')
 badp=issues(s);badm=issues(h)
 print(t,h.is_volume,s.is_volume, len(h.faces),s.body_count,h.body_count,badp.sum(),badm.sum(),round(h.volume-raw.volume,6),s.triangles_center[badp].round(3)[:1],flush=True)
 if h.is_volume and s.is_volume and s.body_count==h.body_count==1 and not badp.any() and not badm.any():
  h.export('clean17.stl');break
