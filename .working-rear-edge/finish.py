from arc import *
def tool():
 # Extend the real chamfered edge down to the web, carrying the tangent radii.
 m=-544.9553626085;u=-34.359992765;v=-26.359992765;k=-24.859992765
 cz=11.8356805185
 f=q.Workplane('XZ', origin=(0,396,m)).moveTo(-37,14.9848062218).threePointArc((-35.1033648691,12.3427855655),(u,cz)).lineTo(v,7.216878365).threePointArc((-25.2619165537,6.1188021535),(k,4.6188021535)).lineTo(k,-4.6188021535).threePointArc((-25.2619165537,-6.1188021535),(v,-7.216878365)).lineTo(u,-cz).threePointArc((-35.1033648691,-12.3427855655),(-37,-14.9848062218)).close().extrude(9).val()
 return [f,f.mirror('YZ',(-195,0,0))]
def final(g):
 a=g.cut(*tool(),tol=.000001)
 b=a.cut(*cutters(),tol=.000001)
 for t in [a,b]:
  print(round(t.Volume(),4),t.isValid(),len(t.Solids()),flush=True)
 out=b.clean();return out if out.isValid() else b
if __name__=='__main__':
 g=read('endsRev')
 h=final(g)
 test(h,'tidy')
 for f in h.Faces():
  a,b,c,d,e,h1=bounds(f)
  if a< -37.2 or b>-32.3 or e<-562 or h1>-528 or c<383.9 or d>399.9 or f.Area()<.004:continue
  print(round(f.Area(),3),f.geomType()[:3],a,b,c,d,e,h1)
