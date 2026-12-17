s=open('pre.py').read()
s=s.replace('ends(123.25,0,145.4,23)','ends(134.8,0,147.5,22.4)').replace('77,124,-79.6,-10','77,135.5,-79.6,-10').replace('[91,98.6,106.2,113.8]','[95,104,113,122]').replace('a+4.9','a+5.5').replace('a+3.3','a+3.9').replace('m*a+b-3.8','m*a+b-4.8').replace('m*(a+5.5)+b-3.8','m*(a+5.5)+b-4.8').replace('x+4)+4.0,Y+2.5','x+4)+4.1,Y+3.1').replace('x+4,X-1','x+4,X-1')
s=s.replace('sides(front([(77,-583.45),(79,-583.45),(79,-576.8),(77,-576.8)],-78,-12))','').replace('128.5,-583.5','137.5,-583.5').replace('130.35,-581.65','139.35,-581.65')
s=s.replace('mirrortemp','').replace('(-73,-584.5)','(-73,-584.5)')
s=s.replace('  ends(132.5,0,145.3,23)','  ends(150.5,0,160,21)').replace('71,133.7,-54,-10','73.4,151,-52,-10')
s=s.replace("  m=.48*(Y-y)/(X-x)","  m=.32*(Y-y)/(X-x)").replace('b=-535.2-m*X','b=-537-m*X').replace('  skin=wall(x,X,y,Y,-581,-510,(m,b),4.4)','  skin=wall(x,X,y,Y,-581.2,-510,(m,b),3.6)')
s=s.split('  for j in range(6):')[0]+'''  for j in range(4):
   a=80+j*6.3
   z=-577.5+j*8.22
   u=131+5*j
   pg=[(a,z),(u-3,z),(u,z+4.65),(a+3,z+4.65)]
   cuts.append(front(pg,-85,4))
  sides(skin.cut(*cuts).clean())
  recess(wall(x,X-1,y+4.8,Y+4.8,-580,-510,(m,b-1.1),1.25))
  # accent blades in the second course
  bar=[(87.6,-569.1),(130,-569.1),(132.7,-565.1),(90.3,-565.1)]
  red(front(bar,-65,10).intersect(wall(x,X,y+2,Y+2,-590,-510,None,1.2)))
  def capz(a,v):return -537+.32*(v+10)
  pts=[(x,y),(X,Y),(x,Y)]
  sides(hull([(a,v,capz(a,v)+d)for a,v in pts for d in [0,-2.5]]))
  sides(front([(74,-521),(152,-521),(152,-537.3),(74,-537.3)],-10,-6))
  sides(plan([(x,y),(X,Y),(x,Y)],-581.3,-579))
  sides(side([(-78,-576),(-10,-528),(-6,-527),(-6,-582),(-46,-582),(-63,-579)],72.5,74.0))
  bs.append(flat(octo(74,6,94,6.3),-8.7,-4.5))
  # Thin reveal directly beneath the glass
  rs.append(flat(octo(76.8,1,95.7,5),-6.3,-3.15).cut(flat(octo(73,1,92.3,5),-8,-1)))
  sides(block(72.7,75,-50,-9.5,-576,-554))
  sides(block(77.2,152,-10,-8,-585,-579))
 # Remove interior cheek material by the connector stack
 ports=block(-81.1,-66,-44.5,1.5,-579.5,-544.2)
 for j,g in enumerate(bs):
  b=g.BoundingBox()
  if b.xmax<-64 and b.xmax>-82 and b.zmin<-546:bs[j]=g.cut(ports)
  elif b.xmin<-70 and b.xmax>0 and b.zmin<-546:bs[j]=g.cut(ports)
'''+s[s.index(' for name,arr in'):];s=s.replace("  rs.append(plan(mirrorPts([(160", "  rs.append(plan(mirrorPts([(160")
s=s.replace("if b.xmax<-64 and b.xmax>-82 and b.zmin<-546:","if b.xmax<-64 and b.xmax>-82 and b.zmin<-546:")
s=s.replace('   if not q.isValid()', '   if not q.isValid()')
open('shapes.py','w').write(s)
