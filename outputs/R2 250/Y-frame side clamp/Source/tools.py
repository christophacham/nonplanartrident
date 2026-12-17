from clamp import *
from route import active
from forks import carrier
items=[(n,g)for n,c,m,l,g in list(groups('lift'))[1:]+list(groups('housing'))+join()]+[(n,g)for n,g,c,m in active()if m=='bed']
def inspect(n,g):
    q=bb(g);near=[]
    for na,s in items:
        a,b=bb(s)
        if ((a<q[1]+2)&(q[0]<b+2)).all():
            v=overlap(g,s);d=g.distance(s)
            if v>.0001 or d<1.5:near.append((na,round(v,3),round(d,3)))
    print(n,near,flush=True)
for k,d in enumerate(signs):
 inspect('axis '+str(k),placed(radial(turn(ax(19.8,100.,-screwR[k]*d,-10.,2.2),90*d),k)))
print('neighbors',flush=True)
g=placed(clamp())
for n,p in items:
 if 'Hub' in n or 'washer' in n or 'M5' in n or '2020' in n or 'slot nut' in n:continue
 a,b=bb(p);q=bb(g)
 if ((a<q[1]+6)&(q[0]<b+6)).all():
  print(n,round(g.distance(p),4),flush=True)
