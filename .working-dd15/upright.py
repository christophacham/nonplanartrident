from upperinfo import *
v=cq.Shape.importBrep('curve16.brep')
def tr(g):
 for f in g.Faces():
  if f.geomType() not in ('CYLINDER','CONE'):continue
  t=BRepAdaptor_Surface(f.wrapped);s=t.Cylinder() if f.geomType()=='CYLINDER' else t.Cone()
  n=np.array(s.Axis().Direction().Coord());b=box(f);p=np.round(s.Location().Coord(),3)
  if abs(n[2])>.95 and 6<abs(p[0])<14 and -23<p[1]<-12 and b[5]>61:print(f.geomType()[:3],round(s.Radius() if f.geomType()=='CYLINDER' else s.RefRadius(),4),'x,y,z',*p[:2],b[4:].round(4),round(f.Area(),3))
for idx,g in [('V16',v),('stock',ref(37)),('duct L',ref(39)),('duct R',ref(41)),('mount',current(4)),('stock mount',ref(42))]+[(f'hw {i}',current(i)) for i in range(9,54) if box(current(i))[4]<91 and box(current(i))[5]>70 and box(current(i))[2]<-12 and box(current(i))[3]>-23]:
 print(idx);tr(g)
for s,x in [(-1,-10.7),(1,10.64)]:
 for g in [v,current(4),ref(41 if s==1 else 39),mk(37 if s==1 else 36)]:
  m=g if isinstance(g,tm.Trimesh) else mesh(g)
  l=np.arange(0,4.51,.25)
  p=np.c_[x+l*s,-17.20+l*0,l*0+40]
  a,i,j=m.ray.intersects_id(p,p*0+[0,0,1],return_locations=True)
  print('r z intersect',[(k,[round(float(b),3) for b in sorted(j[i==r,2]) if 60<b<90])for r,k in enumerate(l.tolist()) if r%2==0])
