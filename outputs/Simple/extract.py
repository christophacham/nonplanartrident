import re,numpy as np,cadquery as cq
f=open('ref/trident_assembly.step','rb').read()
sections=f.split(b'\nDATA;\n')
lines=re.split(b'\n(?=#\\d+=)',sections[1].split(b'ENDSEC;')[0])
for name,id_ in [('rear',30322),('left',30301)]:
 def l(n):
  i=n-10
  while not lines[i].startswith(b'#%d='%n):
   x=int(lines[i].split(b'=')[0][1:])
   i+=n-x
  return lines[i]
 ids=set(); todo=[id_,2544588 if name=="rear" else 2544562]
 while todo:
  n=todo.pop()
  if n in ids:continue
  ids.add(n)
  todo.extend([int(i) for i in re.findall(b'#(\\d+)',l(n).split(b'=',1)[1])])
 fn='ref/'+name+'.step'
 print(name,len(ids))
 open(fn,'wb').write(sections[0]+b'\nDATA;\n'+b'\n'.join(l(n) for n in sorted(ids))+b'\nENDSEC;\nEND-ISO-10303-21;\n')
 q=cq.importers.importStep(fn).val()
 def bb(sh):
  b=sh.BoundingBox()
  return np.round([b.xmin,b.ymin,b.zmin,b.xmax,b.ymax,b.zmax],4)
 print(q.Volume(),bb(q),len(q.Solids()))
 for i,a in enumerate(q.Faces()):
  if a.geomType()=='PLANE' and a.Area()>80 or a.geomType()=='CYLINDER' and a.Area()>40:
   print(i,round(a.Area()),bb(a),round(a._geomAdaptor().Cylinder().Radius(),3) if a.geomType()=='CYLINDER' else '')
