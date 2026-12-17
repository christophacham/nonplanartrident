import cadquery as c,numpy as np
def bb(o):
 b=o.BoundingBox()
 return np.round([b.xmin,b.xmax,b.ymin,b.ymax,b.zmin,b.zmax],3)
def block(x,X,y,Y,z,Z):
 return c.Solid.makeBox(X-x,Y-y,Z-z,(x,y,z))
def mesh(o,name):
 o.exportStl(name+'.stl',tolerance=.03,angularTolerance=.14)
def near():return [o.translate((195,0,0)) for o in c.Shape.importBrep('../nearr2.brep').Solids()]
if __name__=='__main__':
 skirts=c.importers.importStep('../../outputs/R2 250/51 Honeycomb skirts.step').val().Solids()
 for i in [2,3]:
  o=skirts[i].translate((195,0,0)); o.exportBrep(str(i)+'.brep')
  print('side',i,bb(o),flush=True)
  p=o.intersect(block(-210,210,-10,162,-600,-512))
  mesh(p,'end'+str(i))
  for f in sorted(o.Faces(),key=lambda f:-f.Area()):
   b=bb(f)
   if b[2]<75 and f.geomType()=='PLANE' and f.Area()>160 and (abs(f.normalAt().x)>.3 or abs(f.normalAt().y)>.6):print(round(f.Area(),1),*b,np.round(f.normalAt().toTuple(),2))
 a=near()
 for j,i in [(9,3),(14,2)]:
  print('foot',j,*bb(a[j]))
  q=a[j]
  for f in sorted(q.Faces(),key=lambda f:-f.Area()):
   if f.Area()>120 and f.geomType()=='PLANE':print(round(f.Area(),1),*bb(f),np.round(f.normalAt().toTuple(),2))
  for s in q.intersect(c.Shape.importBrep(str(i)+'.brep')).Solids():print('overlap',s.Volume(),bb(s))
 mesh(block(-205,-185,-10,10,-520,-500).fuse(block(185,205,-10,10,-520,-500)),'post')
 for s in (1,-1):mesh(a[16].rotate((0,0,0),(0,0,1),90).translate((195*s,195,0)).intersect(block(-215,215,10,162,-522,-499)),str(s)+'endtop')
