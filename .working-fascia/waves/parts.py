from inspectw import *
for num in ['32','40']:
 solids=geom(num)
 for i in range(0,len(solids),2):
  s=solids[i]
  s.exportBrep(num+str(i)+'.brep')
  f=sorted(s.Faces(),key=lambda f:f.Area(),reverse=True)[int(num=='40')]
  print(num,i,bounds(f),f.normalAt())
  for w in f.innerWires():
   print('   ',bounds(w),len(w.Edges()))
   if num=='32' and len(w.Edges())>=3:
    for e in w.Edges()[:8]: print(e.geomType(),bounds(e),round(e.Length(),5))
  if num=='40':
   for ef in s.Faces():
    x0,x1,y0,y1,z0,z1=bounds(ef)
    if y0>=150 and y1<=215 and z0>-310 and z1<-236 and ef.Area()>80:print('       ',ef.geomType(),bounds(ef),ef.Area())
