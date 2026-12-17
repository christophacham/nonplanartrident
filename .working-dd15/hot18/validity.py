from cfg import *
for k in ['dd29','dd28']:
 a=rd(k).moved(cq.Location(cq.Vector(195.00063261,-158.90028064,210.90574685)))
 print(k,a.isValid(),box(a));a.exportBrep(k+'shift.brep')
for k in ['ch6','ch11','bbodyfix','stock10']:
 print(k,rd(k).isValid(),len(rd(k).Solids()),len(rd(k).Faces()))
for k in ['dd134','dd136','dd138','dd146','stock37']:
 a=rd(k)
 print(k,sorted(set([round(BRepAdaptor_Surface(f.wrapped).Cylinder().Location().Z()+(210.90574685 if k[:2]=='dd' else 0),3) for f in a.Faces() if f.geomType()=='CYLINDER' and 11.3<BRepAdaptor_Surface(f.wrapped).Cylinder().Radius()<12.8])))
