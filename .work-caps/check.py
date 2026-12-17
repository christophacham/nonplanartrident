from cap import *
for k in [0,2]:
  test=[(n,object_for(put(g,k))) for n,g,c,m in [*mount_new(k),*mech(k)]if n.startswith(('Outer','MGN12 rail','Rail M3x'))]
  zs=[(n,object_for(put(g,k)))for n,g,c,m in mech(k) if m=='z']
  for n,g in test:
    for nz,z in zs:
        count=0
        for a in range(0,360,10):
            pose=compute(30,a)
            place(z,*change(k,'z',pose));place(g,*change(k,'bed',pose))
            if hit(g,z):count+=1
        if count:print(k,n,nz,count,flush=True)
