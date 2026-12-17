from audit import *
d=Path.home()/'Downloads'
glass=tm.load(d/'R2 52 glass - TD2 check.stl');glass.apply_translation([195,0,0])
live=tm.load(d/'R2 51E mesh - TD2 fit 060.stl');live.apply_translation([195,0,0])
print('glass',toglass(glass).bounds,toglass(glass).extents,flush=True)
print('Prior vs current',glass.identifier_hash == M['2727 Pi and display'].identifier_hash,flush=True)
M['2727 Pi and display']=glass
live.export('live.stl');glass.export('glass.stl')
audit(live,'CAD')
l=tm.load('through.stl')
for a,b in ((live,l),(l,live)):
 test=tm.sample.sample_surface(a,20000,seed=112)[0];print('surface delta',np.percentile(tm.proximity.closest_point(b,test)[1],[50,95,99,100]),flush=True)
