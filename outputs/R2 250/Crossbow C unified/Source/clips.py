from route import *
length=10
def clip():
 # Print with the constant 10 mm extrusion normal to the plate. Slot at depth 0 (T-slot mouth).
 flank=[(4.27,-1.42),(4.55,-1.14),(4.55,-.13),(2.86,-.13),(2.86,2.13),(3.33,2.13),(3.33,2.49),(2.71,3.35),(2.045,3.35),(2.045,-.02)]
 v=flank+[(-x,z) for x,z in reversed(flank)]
 g=xy(v,0,length)
 # round the stress raiser at the flexure without reducing cable space
 verts=[e for e in g.Edges() if abs(e.Length()-length)<.01 and abs(e.Center().y+.02)<.01]
 g=g.fillet(.335,verts)
 return cham(g,.075,'not |Z')
def onTop(a,y):
 # X local stays X, depth Y to +Z, length Z points -Y
 return a.rotate((0,0,0),X,90).translate((-390,y+length/2,-40))
def onPost(a,z):
 # X local to +Y, depth is -X.
 return a.rotate((0,0,0),Z,90).translate((-380,390,z-length/2))
def tucked():
 # round lead envelope 3.2, no exterior plate run or drilling
 path=[(-364.45,-4.85,-81.109),(-364.45,-4.85,-50),(-364.45,17.5,-50),(-390,17.5,-50),(-390,45,-50),(-390,45,-37),(-390,354,-37),(-390,354,-48),(-390,377,-48),(-376.8,377,-48),(-376.8,390,-48),(-376.8,390,-66),(-383,390,-66),(-383,390,-490)]
 # Ease the transition into and out of the upright. The three existing strap anchors below the drive stay in place.
 p1=path[:-2]
 p1[-1]=(-376.8,390,-59)
 w,p,v=wire(p1,[9,9,9.5,6.2,6.2,5.3,5.3,6.0,5.5,7.])
 def link(a,b):
  u=np.array(a);v=np.array(b);dz=(v[-1]-u[-1])*.42
  return cq.Edge.makeBezier([cq.Vector(*q)for q in [u,u+[0,0,dz],v-[0,0,dz],v]])
 u=(-383.,390.,-83.);v1=(-383.,390.,-195.)
 e=(-373.4,390.1,-221.);f=(-373.4,390.1,-495.)
 line=cq.Edge.makeLine
 c=cq.Wire.assembleEdges(w.Edges()+[link(p1[-1],u),line(u,v1),link(v1,e),line(e,f)])
 return cq.Solid.sweep(cq.Wire.makeCircle(1.6,cq.Vector(*p),cq.Vector(*v)),[],c,True,False),c.Length()
def harness():
 a=clip()
 w,L=tucked()
 return [('Inside lead',w,"20D2BC")]+[('Rail clip '+str(i+1),onTop(a,y),"EF3539")for i,y in enumerate([66,151,236,324])]+[('Rear clip '+str(i+1),onPost(a,z),"EF3539")for i,z in enumerate([-97,-186])]
