from d16 import *
def archcut():
 # bottom arch, tangent to the short flats beneath each screw
 x=-.02965;w=10.74
 def p(xx,zz):return cq.Vector(x+xx,-31,zz)
 a=p(-w,15);b=p(0,16.96);c=p(w,15)
 legs=[cq.Edge.makeBezier([a,p(-7.4,15),p(-4.8,16.96),b]),cq.Edge.makeBezier([b,p(4.8,16.96),p(7.4,15),c])]
 for u,v in [(c,p(w,13)),(p(w,13),p(-w,13)),(p(-w,13),a)]:legs.append(cq.Edge.makeLine(u,v))
 return cq.Solid.extrudeLinear(cq.Wire.assembleEdges(legs),[],(0,5,0))
def outercut(v):
 g=v.cut(archcut(),tol=1e-6).clean()
 print('arch',g.isValid(),len(g.Solids()),g.Volume(),len(g.Faces()))
 ed=[e for e in g.Edges() if abs(e.Center().x)>30.4 and 19<e.Center().z<21.1 and .45<e.Length()<.8]
 for e in ed:print('candidate',box(e))
 if len(ed)==2:
  for r0 in [3.4,2.5,1.8,1.0]:
   try:
    f=g.Solids()[0].fillet(r0,ed)
    print('roll',r0,f.isValid(),len(f.Solids()),f.Volume(),len(f.Faces()))
    if f.isValid() and len(f.Solids())==1 and f.Volume()>12600:
     return f
   except Exception as err:print(str(err)[:150])
 return g
if __name__=='__main__':
 a=outercut(cq.Shape.importBrep('root16.brep'))
 if a.isValid():a.exportBrep('arc16.brep')
