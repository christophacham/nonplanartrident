from clamp import *
import render_fork as v
v.here=here
for tag,g,des in [('Flat',hub(),(.23,-.5,-1)),('Y clamp',clamp(),(.32,-.62,-1))]:
 v.picture(v.resample([(tag,g,'e7a23a','bed',-1)]),tag,des,(0,1,0),910,702,'eef3f6',1.12)
n=module()
def brass(g):return g.translate((195,-155.8,311))
rows=[(name,brass(g),c,'bed',0)for name,c,m,l,g in n]
sg('Side clamp and three profiles',rows,here/'CAD')
rows=rows[:-3]+[(tag,one(p.intersect(box(-84,84,-65,75,-24,20))),c,m,k)for tag,p,c,m,k in rows[-3:]]
v.picture(v.resample(rows),'Installed',(.3,-.85,-.84),(0,1,0),1330,895,'eef3f6',1.12)
