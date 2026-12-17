from base import *
for j,ax in [(4,1),(4,2),(26,1),('dd0',1),('hc',2)]:
 s=rd(dd/'heatcore/H13').translate((-95.98594,-8,25.4)) if j=='hc' else rd(j if isinstance(j,str) else cp/('31_'+str(j)))
 print(j,ax);cy(s,ax,.91,99,1.35)
