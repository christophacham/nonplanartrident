from mparts import *
g=cq.Shape.importBrep('M2.brep')
nut=g.intersect(cq.Solid.makeCylinder(14,12,(-82.2,0,-31)))
write(pbox(one(nut)),'T8 insert test')
# sample through the closing shoulder, cap and insert bosses with full underside tunnel
nose=one(g.intersect(box(24,60,-35,35,-40,10)))
# carry the unsupported magnet lips from a second short span at the sawn end
anchor=box(24,26.4,-4.5,4.5,-6.25,-4.85)
nose=one(nose.fuse(anchor))
write(pbox(nose),'Track and cap test')
m=tr.load('kitM/T8 insert test.stl')
n=tr.load('kitM/Track and cap test.stl')
t=[(m.copy(),'T8 insert test',145,160),(n.copy(),'Track and cap test',195,160)]
name='Trident R2 - two fit samples'
folder=Path('sliceMtest');folder.mkdir(exist_ok=True)
src=Path('../../.working-fascia/build/flushprint.py').read_text()
src=src[src.index('with zipfile.ZipFile'):].replace('rimpack/','../../.working-fascia/build/rimpack/')
from prepare import edit
exec(src.replace(" objs=''"," edit(d,4,5,0)\n objs=''"))
