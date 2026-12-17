import os,sys
sys.path.insert(0,os.environ['R']+'/Source')
from pars import *
todo=[sdr[pds[2548263]],sr[refs(sdr[pds[2548263]])[1]]]
picked=set()
while todo:
 n=todo.pop()
 if n in picked:continue
 picked.add(n);todo.extend(refs(n))
with open('terminal.step','wb') as out:
 out.write(f[0]+b'\nDATA;\n')
 for n in sorted(picked):out.write(line(n)+b'\n')
 out.write(b'ENDSEC;\nEND-ISO-10303-21;\n')
g=cq.importers.importStep('terminal.step').val()
print(len(g.Solids()))
for i,o in enumerate(g.Solids()):
 b=o.BoundingBox()
 print(i,np.round([b.xmin,b.ymin,b.zmin,b.xmax,b.ymax,b.zmax],4))
 for e in o.Faces():
  if e.geomType()=='CYLINDER' and e.Area()>10:print(e.Area(),np.round(e.Center().toTuple(),2))
