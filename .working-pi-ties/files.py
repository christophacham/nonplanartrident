from design import *
def orient(m,fn,a=0):
 m.apply_transform(tr.transformations.euler_matrix(np.deg2rad(-90),0,np.deg2rad(a)))
 m.apply_translation([-m.bounds[:,0].mean(),-m.bounds[:,1].mean(),-m.bounds[0,2]])
 m.merge_vertices(digits_vertex=5);m.update_faces(m.nondegenerate_faces()&m.unique_faces());m.remove_unreferenced_vertices()
 if not m.is_volume:m.fill_holes()
 m.export(kit/fn)
 n=tr.load(kit/fn)
 print(fn,n.is_volume,n.volume,n.extents,flush=True)
 assert n.is_volume and len(n.split())==1 and n.nondegenerate_faces().all()
def part(s,n):
 assert s.isValid() and len(s.Solids())==1
 s.exportStl(n+'.stl',tolerance=.009,angularTolerance=.1,relative=False)
 return tr.load(n+'.stl')
orient(tr.load('live.stl'),'Front - one color.stl',42.5)
sample=cut(box(-137,-96,-5.6,10,-581.8,z))
orient(part(sample,'coupon'),'Pi ties - threading test.stl',0)
q=cq.Shape.importBrep('new.brep')
section=q.intersect(box(-182,-17.50,-90,44,-591,-517))
orient(part(section,'left'),'Fit sample - left corner and USB fit.stl')
assembly=cq.Assembly(name='R2 curved front')
a=cq.importers.importStep(str(out/'R2 curved front - five parts.step')).val().Solids()
assert len(a)==5
for u in a:
 if u.BoundingBox().xlen>200:
  v=q.translate((-195,0,0));name='Open front - internal Pi ties'
 else:
  v=u;name=('Left' if v.Center().x<-195 else 'Right')+(' pad' if v.Center().z<-586 else ' front corner')
 assembly.add(v,name=name,color=cq.Color(*([.91,.008,.008] if 'pad' in name else [.14,.14,.14])))
fn=kit/'R2 curved front - five parts.step'
assembly.export(str(fn))
solids=cq.importers.importStep(str(fn)).val().Solids()
assert len(solids)==5
for s in solids:
 print(s.isValid(),s.Volume());assert s.isValid()
print('PASS')
