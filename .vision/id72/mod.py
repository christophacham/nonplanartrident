s=open('arm.py').read()
i=s.index('def mount(')
add="""
def windows(k,rev):
 # Rounded root, tapered through-window and half round end, extruded in the same skew as the body.
 if rev<2:return []
 left,top,bot,r,right,rt,rb,dy={
   'E':(13,-14.7,-33.2,6,111,-10.6,-20.,1.7),
   'F':(14,-25.6,-54.6,7,104,-21.4,-33.6,3.0),
   'C':(13,-20.8,-34.4,5,64,-11.9,-22.6,1.7),
   'G':(12,-6.,-14.6,3.8,37,-6.1,-12.4,.4)
 }[k]
 # Start at upper left, arcs blended into cubic rails
 q=cq.Workplane('XY').moveTo(left,bot+r).lineTo(left,top-r)
 def arc(q,x,y,rad,beg,last):
  def at(a):return x+rad*cos(a),y+rad*sin(a)
  return q.threePointArc(at((beg+last)*.5),at(last))
 q=arc(q,left+r,top-r,r,pi,pi/2)
 angle={'C':.264,'E':.13,'F':.48,'G':.033}[k]
 rx=(rt-rb)*.5;center=np.array([right,(rt+rb)*.5])
 e=np.array([cos(angle),sin(angle)]);b=np.array([-e[1],e[0]])
 ln=right-left-r
 q=bez(q,[left+r+ln*.36,top],center+rx*b-e*(ln*.32),center+rx*b)
 q=arc(q,*center,rx,pi*.5+angle,-pi*.5+angle)
 q=bez(q,center-rx*b-e*(ln*.31),[left+r+ln*.52,bot],[left+r,bot])
 q=arc(q,left+r,bot+r,r,-pi/2,-pi)
 return [q.close().val()]
def edgesAt(g,z,tol=.00002):
 return [e for e in g.Edges() if abs(e.BoundingBox().zmax-z)<tol and abs(e.BoundingBox().zmin-z)<tol]
def bore(pt,n,up,r,length):
 # Compass top. Arc tangent to two 45 degree shoulders, with a short bridge at the crown.
 ey=unit(up-n*(n@up));ex=unit(np.cross(ey,n));a=r/np.sqrt(2);p=.44 if r<2 else 1.0
 return (cq.Workplane(plane(pt,ex,n)).moveTo(-a,a).threePointArc((0,-r),(a,a))
    .lineTo(p,2*a-p).lineTo(-p,2*a-p).close().extrude(length).val())
def rib(k,point,n,s,height=17.):
 # key nests in the extrusion mouth. Taper on both edges, nominal 0.3 per side in a 6 mm slot.
 side=unit(np.cross(Z,n))
 return cq.Workplane(plane(point-Z*height/2,n,Z)).polyline([(0.5,-2.65),(0,-2.65),(-1.3,-1.35),(-1.3,1.35),(0,2.65),(.5,2.65)]).close().extrude(height).val()
"""
s=s[:i]+add+s[i:]
s=s.replace(' g=g.moved(tr)',''' if rev>1:
  for wi in windows(k,rev):g=g.cut(stamp(wi,wc*(sa-1),wc*(sb-sa+2))).clean()
  for z,r in [(sb,1.4),(sa,.48)]:
   if z>0:g=g.fillet(r,edgesAt(g,z))
   else:g=g.chamfer(r,None,edgesAt(g,z))
 g=g.moved(tr)''')
s=s.replace(' g=g.cut(cyl(o-u*11,u,3.45,15))\n for q in holes:g=g.cut(cyl(q-n,n,1.8,10))',''' if rev>1:
  g=g.cut(bore(o-11*u,u,s,3.45,15))
  for q in holes:g=g.cut(bore(q-n,n,s,1.8,10))
  g=g.fuse(rib(k,a+(upper+lower)*.5*Z,n,s))
 else:
  g=g.cut(cyl(o-u*11,u,3.45,15))
  for q in holes:g=g.cut(cyl(q-n,n,1.8,10))''')
open('arm.py','w').write(s)
