p='simple.py'
s=open(p).read().replace(' c=rounded(TIP,TIP+3.0,-15,15,-15.8,-1.65,1.1)',' c=rounded(TIP,TIP+3.0,-15,15,-15.8,-3.05,1.1)\n lip=cq.Workplane("XZ").polyline([(TIP+.2,-3.05),(TIP+5,-5.95),(TIP+5,1),(TIP+.2,1)]).close().extrude(18,both=True).val()\n c=c.cut(lip)')
open(p,'w').write(s)
