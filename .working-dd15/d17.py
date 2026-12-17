from d16 import *
out=root/'outputs/DownDraft17'
out.mkdir(exist_ok=True)
C=-.02970607
hw=30.50021126
yf=-29.40277112
# Two tangent cubic Beziers on each side of the fan, matching the selected B profile.
def border(y):
 def pt(x,z):return cq.Vector(x+C,y,z)
 q=[(0,18.34),(7,18.34),(10.2,13.93),(17.87,13.93),(25.22,13.93),(hw,16.15),(hw,24.68)]
 r=[pt(-x,z) for x,z in q[:0:-1]]+[pt(x,z) for x,z in q]
 return [cq.Edge.makeBezier(r[i:i+4]) for i in [0,3,6,9]]
def newskirt():
 arc=border(yf)
 # replace the skin below the fan, ending on the stock side flats
 qr=[(hw,24.68),(hw,26.42),(21.8,26.42),(20.64,23.42),(10.6,23.42),(8,20.88),(-8,20.88),(-10.6,23.42),(-20.64,23.42),(-21.8,26.42),(-hw,26.42),(-hw,24.68)]
 t=[cq.Vector(x+C,yf,z) for x,z in qr]
 u=cq.Wire.assembleEdges(arc+[cq.Edge.makeLine(a,b) for a,b in zip(t,t[1:])])
 sheet=cq.Solid.extrudeLinear(u,[],(0,2.251,0))
 es=[e for e in sheet.Edges() if abs(e.Center().y-yf)<1e-5 and e.geomType()=='BEZIER']
 print('bevel count',len(es),flush=True)
 sheet=sheet.chamfer(.40,None,es).clean()
 print('sheet',sheet.isValid(),sheet.Volume(),len(sheet.Solids()))
 # Recesses at the backs of each wing clear the 4010 housings
 backcut=[cub(C+20.64,37,yf+.975,-23,10,28),cub(-37,C-20.64,yf+.975,-23,10,28)]
 sheet=sheet.cut(*backcut,tol=.00001).clean()
 return sheet,qr
def hole(s):
 x=C+16.23*s
 # centered between the old offset access holes and corrected screw axis
 return cyl(x,3.,yf+.4,-26.91,19.445).fuse(cq.Solid.makeCone(3.7,3,.70,(x,yf-.3,19.445),(0,1,0)))
def body17():
 v=cq.Shape.importBrep('curve16.brep')
 sheet,qr=newskirt()
 print('trimmed',sheet.isValid(),len(sheet.Solids()),sheet.Volume())
 t=[cq.Vector(x+C,yf-1,z) for x,z in qr[1:-1]+[(-hw-1,26.42),(-hw-1,10),(hw+1,10),(hw+1,26.42)]]
 cutter=cq.Solid.extrudeLinear(cq.Wire.makePolygon(t,close=True),[],(0,3.251,0))
 cutter=cutter.cut(cub(C+20.64,37,yf+.975,-23,10,28),cub(-37,C-20.64,yf+.975,-23,10,28)).clean()
 print("cutter",cutter.Volume(),cutter.isValid(),box(cutter));body=v.cut(cutter,tol=.000025).clean()
 print('cut',body.isValid(),len(body.Solids()),body.Volume())
 body=body.fuse(sheet,tol=.000025).clean()
 print('assembled',body.isValid(),len(body.Solids()),body.Volume())
 body=body.cut(hole(-1),hole(1),tol=.00002).clean()
 print('drill',body.isValid(),len(body.Solids()),body.Volume())
 return body
if __name__=='__main__':
 v=body17()
 if v.isValid() and len(v.Solids())==1:
  v.exportBrep('b17.brep')
  v.exportStl('m17.stl',tolerance=.0025,angularTolerance=.083,relative=False)
