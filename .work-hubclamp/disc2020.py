from clamp import *
from route import active
import math
ps=[(n,g.translate(tuple(-np.array(zeroPt))))for n,c,m,l,g in list(groups('lift'))[19:]+list(groups('extras'))+list(groups('housing'))]+[(n,g.translate(tuple(-np.array(zeroPt))))for n,g,c,m in active()if m=='bed']
basebb=bb
from functools import lru_cache
@lru_cache(None)
def cached(x):return basebb(x)
bb=cached
def fit(tag,p,holes,t):
 test=[('blank',p)]
 for k,row in enumerate(holes):
    for x in row:
        for n,h in [('screw',topScrew(x,0,t+1,t+6)),('washer',ring(t,t+1,2.66,5).translate((x,0,0))),('nut',slot(5,True).translate((x,0,0)))]:
            test.append((str(k)+' '+str(x)+' '+n,radial(h,k)))
 checked=[]
 for n,g in test:
    a,b=bb(g)
    for na,s in ps+checked:
        x,y=bb(s)
        if (a<y+4).all() and (x<b+4).all():
           v=overlap(g,s);d=g.distance(s)
           if v>.0001 or (n=='blank' and d<4 and '2020' not in na):print(tag,n,na,'overlap',round(v,4),'gap',round(d,4),flush=True)
    checked.append((n,g))
 print(tag,p.Volume()*.0027,'g',flush=True)
for name,holes,g in [('Round90',[(25,39)]*3,post(0,0,0,10,45)),('Square85',hubHoles,box(-50,50,-39,46,0,10))]:
 p=g.cut(*[radial(post(x,0,-1,12,2.75),k)for k,row in enumerate(holes)for x in row]);fit(name,p,holes,10);cq.exporters.export(p,'options2020/Checks/'+name+'.step')
