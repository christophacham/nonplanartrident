from clean import *
from math import cos,pi
def cutters():
 x0=-37.;xc=-35.6799963825
 mid=-544.9553626085
 x1,x2,x3=-34.359992765,-26.359992765,-24.859992765
 z0,z1,z2=11.8356805185,7.216878365,4.6188021535
 zd=z0+(xc-x0)*(2-3**.5)
 u=q.Workplane('XZ',origin=(0,396,mid)).moveTo(x0,z0).threePointArc((xc,zd),(x1,z0)).lineTo(x2,z1).threePointArc((-25.2619165537,z2+1.5),(x3,z2)).lineTo(x3,-z2).threePointArc((-25.2619165537,-z2-1.5),(x2,-z1)).lineTo(x1,-z0).threePointArc((xc,-zd),(x0,-z0)).close().extrude(12).val()
 return [u,u.mirror('YZ',(-195,0,0))]
def make(g,tag):
 h=g.cut(*cutters(),tol=.000001)
 return h
if __name__=='__main__':
 g=read('endsRev');h=make(g,'arc')
 test(h,'arc')
 for f in h.Faces():
  a,b,c,d,e,h1=bounds(f)
  if a< -37.2 or b>-32.3 or e<-562 or h1>-528 or c<383.9 or d>395 or f.Area()<.004:continue
  print(round(f.Area(),3),f.geomType()[:3],a,b,c,d,e,h1)
