from pathlib import Path
s=Path('../geo.py').read_text().replace('C=-169.4;Y=296.5;Z=-307.0','C=-163.4;Y=294.5;Z=-314.4')
s=s[:s.index('def side():')]+'''rackshift=-80.
holes=[250.,273.]
def unused():
 return [t.translate((0,rackshift,0)) for t in cq.importers.importStep(str(R2/'WAGO 413/28 WAGO 3 port holder.step')).val().Solids()]
def side():
 # 13 mm rail standoff. The keyed shoulder locates the print while both M3 rail screws are fitted.
 pts=[(244,-310.8),(244,-299.3),(249,-297.85),(302.9,-297.85),(305.5,-300),(305.5,-305.3),(302,-307.65),(286,-309.1),(275,-310.8)]
 g=cq.Workplane('YZ',origin=(-185,0,0)).polyline(pts).close().extrude(13).edges('|X').fillet(1.55).val()
 g=g.fuse(box((-186.1,246.8,-307.68),(-184.75,278.,-302.32),.54,'X'))
 # Shaped underside on the rear arm side. Allow support-free printing on the outer face.
 cut=cq.Workplane('XY',origin=(0,0,-328)).polyline([(-190,291),(-185,297),(-175,309),(-190,309)]).close().extrude(40).val()
 g=g.cut(cut)
 for y in holes:
  g=g.cut(hrod(-187,-171,y,-305,1.74))
 for y in [Y-6.5,Y+6.5]:
  g=g.cut(hrod(-177.6,-171,y,HC,2.05)).cut(hrod(-172.4,-171,y,HC,2.36))
 # Inboard openings save material while preserving two skins and both mounting lands.
 for y0,y1 in [(255.,268.),(278.,282.5)]:
  g=g.cut(box((-185.6,y0,-307.3),(-175.4,y1,-300.55),1.8,'X'))
 return comp(g)
''' +s[s.index('def support():'):]
s=s.replace('for y in [285.8]','for y in holes').replace("'Rail M3 x 8 flush',shank(-181.5,y,-305,8)","'Rail M3 x 18',shank(-172,y,-305,18)").replace('hrod(-182,-178,y,HC,2.05).cut(hrod(-183,-177,y,HC,1.5))','hrod(-176,-172,y,HC,2.05).cut(hrod(-177,-171,y,HC,1.5))')
s=s.replace('(-227,-171,239.2,251','(-227,-169,239.2,251')
s=s.replace('x,273,Z+4.1','x,271.5,Z+4.1')
Path('geo.py').write_text(s)
