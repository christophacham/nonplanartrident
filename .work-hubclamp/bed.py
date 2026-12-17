from clamp import *
import render_fork as v
v.here=here
rows=[(n,g,c,m,0)for n,c,m,l,g in [*join(),*list(groups('lift'))[1:],*ties()]]
v.picture(v.resample(rows),'Bed',(.38,-.42,-1),(0,1,0),1120,994,'eff4f6',1.066)
