from pathlib import Path
s=Path('hardware.py').read_text().replace('(4,1),(8,5)','(4,3.5),(5.5,5)').replace("for j,y in enumerate([-10,10]):","for j,y in enumerate([-10,10]):")
s=s.replace("put('pad',slab([21,0,9.5],[20,16,1]),dark)","""for si in (-1,1):
  put('support '+str(si),slab([21,7.76*si,11.5],[20,2,5],.25),dark)""")
s=s.replace('10.55','14.55').replace('11.8','15.8').replace('12.65','16.65').replace('23.7,-5,11.6','20.5,0,13.5').replace('8,11.16','8,15.16')
s=s.replace(" sample=cq"," sample=cq")
s=s.replace("if vv[0]:print(n,vv)","""if vv[0]:print(n,vv)
  if n.startswith('Bed '):
   others=CollisionManager()
   for nn,v,f,c,t,k in pickle.load(open('bed','rb')):
    if not nn.startswith('Arm 3'): others.add_object(nn,tm.Trimesh(v+ax,f))
   print(n,others.min_distance_single(m,return_name=True))""")
s=s.replace("geo.export(str(dest/'Proposed instrumentation - level.step'))","""geo.export(str(dest/'Proposed instrumentation - level.step'))
parts=cq.importers.importStep(str(dest/'Proposed instrumentation - level.step')).solids().vals()
print(len(parts),'parts',all(p.isValid() for p in parts))""")
Path('hardware.py').write_text(s)
