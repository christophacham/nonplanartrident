from inspectw import *
import trimesh as tr, numpy as np
def read(k):return cq.Shape.importBrep(k+'.brep')
def rotator(s):return s.rotate((0,0,0),(0,0,1),180).translate((-390,362,0))
def printed(s):return s.translate((399,-65,205.5)).rotate((0,0,0),(0,1,0),-90)
def profile():
 # Read the four through-cut profiles where the bevel meets the straight wall on the toolhead.
 edges=[]
 for f in read('320').Faces():
  x,u,y,v,z,w=bounds(f)
  if x>-203 and u<-187 and z>-146 and w<-134 and v>124.1:
   for e in f.Edges():
    a,b,c,d,ee,ff=bounds(e)
    if abs(c-d)<1e-5 and c<124.2:edges.append(e)
 wires=cq.Wire.combine(edges,tol=0.00001)
 assert len(wires)==4
 for w in wires:
  w=w.translate((195.03363,-124.00823,139.97641)).scale(3).rotate((0,0,0),(0,0,1),90).translate((-358.5,181,-260.75))
  print('wave',bounds(w))
  yield cq.Solid.extrudeLinear(w,[],(-1.1,0,0))
if __name__=='__main__':
 s=read('400')
 floors=[f for f in s.Faces() if abs(f.Area()-131.0387)<.001]
 assert len(floors)==3
 closed=s.fuse(*[cq.Solid.extrudeLinear(f.outerWire(),[],(0.9,0,0)) for f in floors]).clean()
 print('filled',closed.isValid(),closed.Volume(),bounds(closed),len(closed.Faces()))
 out=closed.cut(*list(profile()))
 print('result',out.isValid(),len(out.Solids()),out.Volume(),bounds(out),len(out.Faces()))
 assert out.isValid() and len(out.Solids())==1
 out.exportBrep('sample.brep')
 out.exportStl('sample.stl',tolerance=.01,angularTolerance=.10,relative=False)
 q=printed(out)
 print('print',q.isValid(),bounds(q))
 q.exportStl('proposed.stl',tolerance=.01,angularTolerance=.10,relative=False)
 a=tr.load('proposed.stl')
 print('mesh',a.is_volume,a.volume,a.bounds)
