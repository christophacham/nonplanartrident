from screen import *
for a in np.arange(0,19.1,1):
 u=pos(a);p=move(s[0],a).translate(tuple(u))
 print(a, 'pad touch',round(p.distance(d[1]),4),'intrusion',round(p.intersect(d[1]).Volume(),5),'bracket',round(p.distance(d[0]),3),'stock',round(move(lever,a).translate(tuple(u)).distance(d[1]),3),flush=True)
