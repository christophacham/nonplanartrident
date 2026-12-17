from pathlib import Path
s=Path('geo.py').read_text().replace('C=-163.4;Y=294.5;Z=-314.4','C=-153.4;Y=299.;Z=-322.4')
s=s[:s.index('def side():')]+'''def side():
 # Flat printed face against the Mellow. Two recessed rail screws and a keyed seat.
 pts=[(244,-310.6),(244,-299.9),(249,-298.5),(276,-298.5),(307,-304.3),(309.85,-306.3),(309.85,-314.8),(305.1,-316.6),(289,-316.6),(268,-311.0)]
 g=cq.Workplane('YZ',origin=(-185,0,0)).polyline(pts).close().extrude(23).edges('|X').fillet(1.7).val()
 # Shallow front landing for both rails. A diagonal outer rib carries the tip.
 rear=cq.Workplane('XY',origin=(0,0,-331)).polyline([(-190,277),(-185,283),(-167.85,305),(-167.75,316),(-190,316)]).close().extrude(50).val()
 g=g.cut(rear)
 # Recesses leave 7 mm under the heads. Print with sensor face on bed.
 for y in holes:
  g=g.cut(hrod(-187,-161,y,-305,1.73)).cut(hrod(-178,-161,y,-305,3.49))
 for y in [Y-6.5,Y+6.5]:
  g=g.cut(hrod(-167.6,-161,y,HC,2.05)).cut(hrod(-162.4,-161,y,HC,2.36))
 # Pocket openings with generous perimeter ribs on the rail side
 g=g.cut(box((-186,255,-308.3),(-165.3,267.8,-301.2),2.0,'X'))
 g=g.cut(box((-186,278.65,-312.1),(-169.,291.5,-303.7),1.72,'X'))
 g=g.fuse(box((-186.1,247.2,-307.7),(-184.75,252.8,-302.3),.56,'X')).fuse(box((-186.1,270.2,-307.7),(-184.75,275.8,-302.3),.56,'X'))
 return comp(g)
''' +s[s.index('def support():'):]
s=s.replace('hrod(-176,-172,y,HC,2.05).cut(hrod(-177,-171,y,HC,1.5))','hrod(-166,-162,y,HC,2.05).cut(hrod(-167,-161,y,HC,1.5))')
s=s.replace("'Rail M3 x 18',shank(-172,y,-305,18)","'Rail M3 x 12',shank(-178,y,-305,12)")
s=s.replace('(-227,-169,239.2,251','(-227,-159,239.2,251').replace('[-180,-220]','[-170,-220]').replace('(x,271.5,Z+4.1),(x,257,-319.1)','(x,269,Z+4.1),(x,257,-319.1)').replace('(-182,y,-319.1)','(-171,y,-319.1)')
s=s.replace('output','output')
Path('low2/geo.py').write_text(s)
