from clamp import *
import render_fork as v
v.here=here
n=module()
def brass(g):return g.translate((195,-155.8,311))
rows=[(name,brass(g),c,'bed',0)for name,c,m,l,g in n]
rows=rows[:-3]+[(tag,one(p.intersect(box(-84,84,-65,75,-24,20))),c,m,k)for tag,p,c,m,k in rows[-3:]]
v.picture(v.resample(rows),'Clamp assembly',(.38,1,-.75),(0,0,1),1330,895,'eef3f6',1.12)
