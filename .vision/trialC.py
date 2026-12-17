from pathlib import Path
s=Path('internal.py').read_text().split("if __name__")[0]
s=s.replace('Internal cameras','Camera C - rear rail').replace('R+Y*272,-X,-Z,[-185,-120,0],34','np.array([-265.,386.,-170.000001]),-Y,-Z,[70,-225.2,0],np.degrees(np.arctan2(11,np.hypot(70,225.2)))').replace('id==\'A\'','id in "AC"').replace('in "EF" else 20','in "EF" else (26 if id=="C" else 20)').replace('web=block(o+n*8+t*3,rail,n,10,8,12,1)','web=block(o+n*12+t*3,rail,n,10,8,20,1) if id=="C" else block(o+n*8+t*3,rail,n,10,8,12,1)')
exec(s)
if __name__=='__main__':
 import trimesh as tm
 camera(config[2])
 rail=cq.Shape.importBrep('../.feed43/motion/corner/frame273.brep')
 rec=[]
 a=cq.Assembly(name='C rear crossrail')
 for j,(k,g,c,pr) in enumerate(parts):
  a.add(g,name=k,color=cq.Color(*[q/255 for q in bytes.fromhex(c)]))
  if pr:
   g2=g.rotate((0,0,0),(1,0,0),180);b=g2.BoundingBox()
   g2=g2.translate((-b.xmin,-b.ymin,-b.zmin))
   g2.exportStl(str(out/'C rear cradle.stl'),.01,.08)
   m=tm.load(out/'C rear cradle.stl')
   print('print',m.is_volume,m.extents);assert m.is_volume and len(m.split())==1
  v,f=g.tessellate(.012,.17);rec.append((k,np.array([q.toTuple()for q in v]),np.array(f),c))
  for h in [rail]+[q[1]for q in parts[:j]]:
   b=g.intersect(h).Volume()
   if b>1e-4:print('overlap',k,b)
   assert b<1e-4
 a.export(str(out/'C rear rail.step'))
 pickle.dump(rec,open('newC.pkl','wb'))
 print('bracket done',flush=True)
 old=cq.importers.importStep('../outputs/R2 250/Internal cameras/70 Internal vision.step').solids().vals()
 orig=pickle.load(open('inner.pkl','rb'))
 assert len(old)==108
 kit=cq.Assembly(name='70 Internal vision')
 for j,((k,v,f,c),g) in enumerate(zip(orig,old)):
  if k.startswith('C'):
   assert k==parts[j-20][0]
   g=parts[j-20][1]
  kit.add(g,name=k,color=cq.Color(*[q/255 for q in bytes.fromhex(c)]))
 kit.export(str(out/'70 Internal vision - rear C.step'))
 for path in out.glob('*.step'):
  a=cq.importers.importStep(str(path)).solids().vals()
  print(path,len(a),all(b.isValid() for b in a),flush=True)
