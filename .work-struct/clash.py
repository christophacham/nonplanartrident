from structure import *
g=revised()
for h in [32,35,145,152,90]:
 pose=compute(30,h)
 ff=moving(put(formed(2),2),*change(2,'z',pose))
 for n,p,c,m,k in g:
    if m!='bed':continue
    a=moving(p,*change(k,m,pose))
    if not ((bounds(a)[0]<bounds(ff)[1])&(bounds(ff)[0]<bounds(a)[1])).all():continue
    d=a.distance(ff)
    if d<2:
        intr=a.intersect(ff)
        print(h,n,round(d,3),intr.Volume(),flush=True)
        if intr.Volume()>1.e-7:
            back=moving(intr.translate(tuple(-eyes[2]-kin.Z*pose[2][2])),basis(2).T,np.zeros(3))
            print(bounds(back),flush=True)
