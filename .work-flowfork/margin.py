from forks import *
def check(k):
    items=[*mount_new(k),*holder(k),*mech(k)]
    body=formed(k)
    zobj=object_for(put(body,k))
    geos=[(n,object_for(put(g,k)),m) for n,g,c,m in items if n.startswith(('Outer Rail stop','Inner Rail stop','PHS6 M6','MGN12 rail','2020','Roll carrier','MGN12C carriage'))]
    best=[(100.,0,0)for n,p,m in geos]
    for t in [0,20,27,30]:
        for h in range(0,360 if t else 1,2):
            pose=compute(t,h);place(zobj,*change(k,'z',pose))
            for i,(n,p,m)in enumerate(geos):
                place(p,*change(k,m,pose))
                best[i]=min(best[i],(distance(zobj,p),t,h))
    print(k,[(n,l)for(n,p,m),l in zip(geos,best)],flush=True)
if __name__=='__main__':check(2);check(0)
