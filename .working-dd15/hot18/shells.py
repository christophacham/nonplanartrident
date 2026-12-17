from section import *
k=sys.argv[1];m=cq.importers.importStep(k+'.step').val()
print(k,len(m.Solids()),len(m.Shells()),len(m.Faces()),len(m.Compounds()),flush=True)
for i,u in enumerate(m.Shells()):
 if any(u.isSame(v) for a in m.Solids() for v in a.Shells()):continue
 print('extra',i,len(u.Faces()),box(u).round(3),flush=True)
 u.exportBrep(f'{k}shell{i}.brep')
