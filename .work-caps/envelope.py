from cap import *
for k in (0,2):
    xs=np.array([[-25,-13.5],[-35,-24]])[k//2]
    zs=[(n,g)for n,g,c,m in mech(k)if m=='z']
    for n,g in zs[:1]:
        z=object_for(put(g,k))
        print('test',n,flush=True)
        for h in [25,24,23,22,21,20,19,18,17,16,15,14,13,12]:
            p=box(xs[0],xs[1],-8,8,h,27)
            g2=object_for(put(p,k))
            r=[]
            for a in range(0,360,5):
                pose=compute(30,a)
                place(z,*change(k,'z',pose));place(g2,*change(k,'bed',pose))
                if hit(g2,z):r.append(a)
            if r:print('height collision',k,n,h,r[0],r[-1],flush=True)
