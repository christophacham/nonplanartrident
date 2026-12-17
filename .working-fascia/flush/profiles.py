from inspectbase import *
q=c.Shape.importBrep('2.brep')
# Convert left section into right front datum. x = 197 - y.  y = x + 195
q=q.rotate((0,0,0),(0,0,1),90).translate((197,195,0))
q.exportBrep('donor.brep')
p=near()[9]
for o in [q,p]:
 print('part')
 for i,f in enumerate(o.Faces()):
  b=bb(f)
  if b[0]<85 or b[2]>-7 or b[1]<138 or f.Area()<12:continue
  if b[0] > 180:continue
  if b[3]-b[2]<0.1 or b[0]>157 or b[1]>166 or f.Area()>150:
   print(i,f.geomType(),round(f.Area()),*b)
for x in [2,3]:
 u=c.Shape.importBrep(str(x)+'.brep')
 fronts=[v for v in u.Faces() if v.geomType()=='PLANE' and v.Area()>2000 and v.Area()<2100]
 print([bb(v) for v in fronts])
