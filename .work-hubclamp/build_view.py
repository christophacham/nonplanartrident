from trilift import *
rows=[]
for n,g,c,m,k in revised():
 if m=='z':tag=m
 elif m=='bed':
    tag='other'
    if any(v in n for v in ('plate','MIC6','Spring sheet','Bed heater','Flex magnet')):tag='bed'
    if 'Arm ' in n:tag='arms'
    if 'Angle ' in n:tag='angles'
    if n in ('M5x12 button','Washer','M5 T nut'):tag='fasteners'
    if any(v in n for v in ('Bed slot','Stand-off','Bed screw')):tag='posts'
    if any(v in n for v in ('rail','Rail','Cap M3')):tag='rails'
 else:tag=m
 rows.append((n,local(g),c,tag,k))
mesh(rows)
v.picture(v.resample([r for r in rows if r[3] in ('arms','angles','fasteners','posts','rails','block')]),'Frame oblique',(-.44,-.79,.85),(0,1,0),1480,1030,'eff4f7',1.09)
