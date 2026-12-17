from close import *
stage=Path('rearpack')
kit=c.Assembly(name='R2 curved front')
q=loadb('back06')
a=c.importers.importStep(str(out/'R2 curved front - five parts.step')).val().Solids()
assert len(a)==5
for u in a:
 v=u
 if bb(v)[1]-bb(v)[0]>200:
  v=q.translate((-195,0,0));name='Open front - print on rear'
 else:
  name=('Left' if v.Center().x<-195 else 'Right')+(' pad' if v.Center().z<-586 else ' front corner')
 kit.add(v,name=name,color=c.Color(*([.91,.008,.008] if 'pad' in name else [.14,.14,.14])))
fn=stage/'R2 curved front - five parts.step'
kit.export(str(fn))
objs=c.importers.importStep(str(fn)).val().Solids()
assert len(objs)==5
for o in objs:
 print(o.isValid(),bb(o),round(o.Volume(),3))
 assert o.isValid()
s=q.intersect(box(-182,-48.15,-90,44,-591,-517))
assert len(s.Solids())==1 and s.isValid()
ext(s,'backsamp')
def stl(name,fn,deg):
 m=tr.load(name+'.stl')
 m.apply_transform(tr.transformations.euler_matrix(np.deg2rad(-90),0,np.deg2rad(deg)))
 m.apply_translation([-m.bounds[:,0].mean(),-m.bounds[:,1].mean(),-m.bounds[0,2]])
 m.merge_vertices(digits_vertex=5);m.update_faces(m.nondegenerate_faces()&m.unique_faces());m.remove_unreferenced_vertices();m.fill_holes()
 m.export(str(stage/fn))
 mm=tr.load(str(stage/fn));print(fn,mm.is_volume,mm.volume,mm.extents);assert mm.is_volume
stl('backsamp','Fit sample - left corner and USB fit.stl',0)
