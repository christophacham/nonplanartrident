from smoothmesh import *
src=tm.load('flush.stl');g=tmfm(M(src).simplify(.00001))
assert g.is_volume and g.body_count==1 and bad(g)==0 and abs(g.volume-src.volume)<.01
g.export('clean17.stl')
