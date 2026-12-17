exec(open('side4/build.py').read().split('for name,g,c in items')[0])
b=mount('G')[0];m=tm.Trimesh(*tess(b));m.apply_transform(tm.transformations.rotation_matrix(np.pi/2,[0,1,0]));m.apply_translation(-m.bounds[0]);m.export(out/'G - bracket prototype.stl');m=tm.load(out/'G - bracket prototype.stl');print(m.is_volume,m.extents,len(m.split()),flush=True)
for name,g,c in items('G'):A.add(g.Solids()[0],name=name,color=cq.Color(*[b/255 for b in bytes.fromhex('109f97' if name=='Bracket'else c)]))
duct=cq.importers.importStep('../.work-bed-select/revised/40B R2 clearance ducts.step').solids().vals()
A.add(max(duct,key=lambda o:o.Center().x),name='40B right cooler',color=cq.Color(.22,.26,.29))
for i in [478,272,47]:
 a=cq.Shape.importBrep(f'../.feed43/motion/corner/frame{i}.brep')
 A.add(a,name='Frame '+str(i),color=cq.Color(.11,.14,.17))
f=out/'G - cooler and frame detail.step';A.export(str(f));q=cq.importers.importStep(str(f)).solids().vals();print(len(q),all(g.isValid()for g in q))
