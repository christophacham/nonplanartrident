from pathlib import Path
p=Path(__file__).with_name('rack.py')
s=p.read_text()
s=s.replace("mast=boxz((188,35.5,251),(13,13,330),1.25)", """mast=boxz((188,35.5,251),(13,13,330),1.25)
 # Clear the full 2020 side extrusion. The step forms a registration land
 # alongside the existing side member, backed by the unbroken guide rail.
 mast=mast.cut(box((193.3,35.5,185.45),(17.6,16,23.6),1.55,'Y'))
 mast=mast.fuse(boxz((183.,25.85,185.45),(3,7.5,31.),.52))
 for z in (313,339):mast=mast.cut(cx(191,42,z,3.12,5))""")
s=s.replace('13,330','13,330')
s=s.replace('(183.05,28.25,85.65),(2.4,2.6,3.3),.35','(183.05,28.45,85.65),(2.4,1.1,3.3),.25')
s=s.replace('(183.4,24,z),(3.8,10,11)','(182.5,24,z),(2,10,11)').replace('(179.8,21,z),(3.4,4.5,7)','(179.9,21,z),(3.2,4.5,7)')
s=s.replace('(176.9,21.75,103),(1.8,5,8)','(176.9,21.5,103),(1.8,5,8)')
s=s.replace('(196.5,55,B),(4.5,37,37)','(196.625,55,B),(4.25,37,37)').replace('191.45,55+u','191.7,55+u')
s=s.replace("  edge=cq.Edge.makeSplineApprox([cq.Vector(*p) for p in q],tol=.012,minDeg=3,maxDeg=6)","""  # Reconstruct tethers._shift with tangent lines and true circular arcs.
  # This avoids arbitrary spline oscillation at either straight lead.
  x,y,z=q[0];end=q[-1,1]
  delta=abs(end-y)
  sign=np.sign(end-y)
  if sign>0:
   rr=40.;first=z+23.;angle=math.acos(1-delta/(2*rr));span=2*rr*math.sin(angle)
  else:
   rr=120.;first=155.;span=260.
   angle=math.asin(2*rr/math.hypot(span,delta-2*rr))+math.atan2(delta-2*rr,span)
  def p(t,reverse=False):
   off=sign*rr*(1-math.cos(t));h=rr*math.sin(t)
   return cq.Vector(x,end-off,first+span-h) if reverse else cq.Vector(x,y+off,first+h)
  edges=[cq.Edge.makeLine(cq.Vector(*q[0]),p(0)),cq.Edge.makeThreePointArc(p(0),p(angle*.5),p(angle))]
  if (p(angle)-p(angle,True)).Length>1.e-5:edges.append(cq.Edge.makeLine(p(angle),p(angle,True)))
  edges.extend([cq.Edge.makeThreePointArc(p(angle,True),p(.5*angle,True),p(0,True)),cq.Edge.makeLine(p(0,True),cq.Vector(*q[-1]))])
  edge=cq.Wire.assembleEdges(edges)""")
p.write_text(s)
