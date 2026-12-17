from stops import *
p=revised()
print('count',len(p),flush=True)
B=np.array([bounds(g) for n,g,c,m,k in p])
new=[i for i,(n,g,c,m,k)in enumerate(p)if n[3:].startswith(("Outer ","Inner ","Stay " )) or n.startswith(('Rear Outer','Rear Inner','Rear Stay'))]
print('changes',len(new),flush=True)
for i in new:
    n,g,c,m,k=p[i]
    for j in np.where(((B[:,1]>B[i,0]+.0001)&(B[:,0]<B[i,1]-.0001)).all(axis=1))[0]:
        if i==j or (j in new and j<i):continue
        num=overlap(g,p[j][1])
        if num>1e-4:print('contact',n,p[j][0],num,flush=True)
print('end')
