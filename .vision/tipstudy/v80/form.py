from pathlib import Path
s=Path('fresh78.py').read_text()
s=s[:s.index('def hardware()')]
s=s.replace("dst=Path('../../outputs/R2 250/78 DownDraft M3')","dst=Path('../../outputs/R2 250/80 Ring clip mockup')").replace("Path('v78')","Path('v80')")
s=s.replace('pts=[(0,12.98),(7.2,12.98),(10.5,14.26),(16.16,14.26),(23.3,14.26),(27.4,17.15),(27.4,25.9),(27.4,34.15),(21.6,44.4),(21.6,55.0),(21.6,61.4),(22.0,63.2),(22.,77.12),(18.78,79.6),(11.2,79.6)]','') if False else s
s=s[:s.index(' pts=')]+''' pts=[(0,12.72),(6,12.72),(11.6,14.14),(16.15,14.14),(22.8,14.14),(24.15,17.5),(24.15,22.6),(24.15,32.4),(19.9,45.7),(19.9,54.0),(19.9,60.5),(21.92,65.2),(21.92,70.6),(21.92,77.9),(18.6,79.6),(12.1,79.6)]
'''+s[s.index(' q=cq.Workplane(pl([0,F,0]'):]
s=s[:s.index('def saddle()')]+'''def clasp():
 # Open spring ring. Moulded lead-ins outside a full arc around the neck.
 w=cq.Workplane("XY",origin=(0,0,1.20)).moveTo(0,-2.265)
 w=w.threePointArc((2.265,0),(2.04118,.98174))
 w=w.bezier([(1.975,1.12),(1.974,1.20),(2.063,1.336)],includeCurrent=True)
 w=w.lineTo(2.53,1.98).threePointArc((2.78,2.073),(2.979,1.86))
 w=w.bezier([(3.064,1.51),(3.185,.49),(3.185,0)],includeCurrent=True)
 w=w.threePointArc((0,-3.185),(-3.185,0))
 w=w.bezier([(-3.185,.49),(-3.064,1.51),(-2.979,1.86)],includeCurrent=True)
 w=w.threePointArc((-2.78,2.073),(-2.53,1.98)).lineTo(-2.063,1.336)
 w=w.bezier([(-1.974,1.20),(-1.975,1.12),(-2.04118,.98174)],includeCurrent=True)
 w=w.threePointArc((-2.265,0),(0,-2.265)).close()
 clip=w.extrude(1.22).val()
 edges=end(clip,2,1.2)+end(clip,2,2.42)
 clip=clip.fillet(.115,edges)
 # root goes beneath the collar and joins the tapered body behind the clip
 root=b([0,-3.21,2.42],[2.95,1.00,2.44],.36)
 return optic(clip.fuse(root).clean())
def saddle():
 rings=[]
 for d,rx,ry in [(2.89,3.61,3.70),(3.34,3.99,4.05),(5.2,4.41,4.10),(8,5.76,4.10),(10.8,8.17,4.37),(14,10.36,4.53),(17.4,10.72,4.62),(21.,10.73,4.7)]:
  rings.append(cq.Workplane('XY',origin=(0,0,d)).ellipse(rx,ry).val())
 skin=optic(cq.Solid.makeLoft(rings)).intersect(box(-11.3,11.3,-29.25,-10,5,21.85))
 # The tail sits in an open channel, with shoulder grooves on both sides
 spine=b([.46,-24.57,17.80],[15.7,7.9,6.83],2.54,x=X,n=-Y)
 spine=spine.fillet(.45,end(spine,1,-24.57+6.83/2))
 return skin.fuse(spine).clean()
def seatCut(g,printable):
 tools=[]
 for a,z,r in [(2.42,3.24,2.74),(3.24,3.79,2.47)]:
  tools.extend([cyl([0,0,a],Z,r,z-a),b([0,6,(a+z)/2],[2*r,12,z-a])])
 tools.append(b([0,0,8.49],[4.95,3.94,9.48],.40))
 tools.append(b([0,6,8.49],[4.95,12,9.48]))
 # lower both edges at the nose
 tools.append(b([0,6.97,6.35],[13,10,7.3]))
 g=g.cut(*[optic(q)for q in tools])
 return g.cut(box(8.15,12.4,-25.45,-14.25,18.42,23.25),b([0,-24.70,20.01],[5.3,3.9,9.56],.88),b([6.50,-24.27,22.1],[3.0,6.42,13.25],1.26,x=Y,n=X)).fuse(clasp()).clean()
'''+s[s.index('def apertures('):]
s+="""
if __name__=='__main__':
 g=build()
 g.exportBrep('v80/mock.brep')
 print('Done',flush=True)
"""
Path('mock80.py').write_text(s)
