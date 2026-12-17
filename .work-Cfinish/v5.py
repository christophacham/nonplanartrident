from pathlib import Path
p=Path('shell.inc');s=Path('w4shell.inc').read_text()
s=s[:s.index(' w=w.threePointArc((26.877')] + ''' w=w.threePointArc((26.87738636,27.22738636),(24.65,28.15)).lineTo(24.1,28.15)
 w=w.threePointArc((22.54436508,27.50563492),(21.9,25.95)).lineTo(21.9,22.55)
 w=curve(w,(21.9,21.78),(21.35,21.5),(20.6,21.5)).lineTo(4,21.5).close()
 # Wrap the stop around the end of the lower web with a shared outside radius.
 s=cq.Workplane('XZ',origin=(0,28.8,0)).moveTo(21.9,89.5).lineTo(27.8,89.5).lineTo(27.8,93.2)
 s=s.threePointArc((24.85,96.15),(21.9,93.2)).close().extrude(3.39).val()
 g=websection(28.8,27.12).fuse(s).clean()
 return g.intersect(w.extrude(29).val()).clean()
''' + s[s.index('def framepad()'):]
s=s.replace(" w=curve(w,(18.6,91.65)"," w=curve(w,(18.6,91.65)").replace('lineTo(22.2,91.65)','lineTo(21.78,91.65)')
p.write_text(s)
p=Path('drive.inc');s=Path('w4drive.inc').read_text()
s=s.replace(' g=g.cut(cq.Solid.makeCone(3.3,5.9,1.,(r,20.55,z),Y))',''' # Bring the follower insert flush with a shallow ramp to the screw shoulder.
 ramp=cq.Workplane("XY",origin=(0,0,90)).moveTo(25.2,21.4)
 ramp=curve(ramp,(27.1,21.4),(27.7,20.55),(29.35,20.55)).lineTo(40,20.55).lineTo(40,24).lineTo(25.2,24).close().extrude(32).val()
 g=g.cut(ramp)''')
p.write_text(s)
