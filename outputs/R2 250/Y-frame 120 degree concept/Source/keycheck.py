from tristar import *
rows=list(items());bounds=[bb(g)for _,g,*_ in rows]
for i,A in enumerate([150,270,30]):
 for s in [-1,1]:
    key=turn(post(q+48,0,19.6,99.,2.).rotate(zero,X,90*s).translate((0,0,-10)),A+60*s)
    a,b=bb(key)
    near=[]
    for j,(n,g,*_)in enumerate(rows):
        x,y=bounds[j]
        if (a<y+2).all()and(x<b+2).all():
            d=g.distance(key)
            if d<1.5:near.append((n,round(d,2)))
    print('angle',i+1,'side',s,near)
