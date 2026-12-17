from verify import *
from collections import defaultdict
gs=allParts()
nodes={i:object_for(g) for i,(n,g,c,m,k) in enumerate(gs) if m in ('bed','z') and (k!=1 or m=='bed')}
indices=list(nodes)
bb=np.array([bounds(gs[i][1])for i in indices])
cent=bb.mean(1);rads=(bb[:,1]-bb[:,0])/2
bedids=np.array([j for j,i in enumerate(indices) if gs[i][3]=='bed'])
zids=np.array([j for j,i in enumerate(indices) if gs[i][3]=='z'])
logs=defaultdict(list)
for t in [15,20,25,30]:
 for h in range(0,360,5):
    pose=compute(t,h);R,O,dz,trav,qo,err=pose
    cc=cent.copy();rr=rads.copy()
    cc[bedids]=cent[bedids]@R.T+O;rr[bedids]=rads[bedids]@np.abs(R.T)
    for j in zids:cc[j,2]+=dz[gs[indices[j]][4]]
    test=np.abs(cc[bedids,None]-cc[zids])<rr[bedids,None]+rr[zids]+.0001
    for ii,jj in zip(*np.where(test.all(2))):
        i,j=indices[bedids[ii]],indices[zids[jj]]
        n=gs[i][0];nn,_,_,m,k=gs[j]
        if hit(place(nodes[i],R,O),place(nodes[j],I,dz[k]*kin.Z)):logs[(n,nn)].append((t,h))
for key,v in logs.items():print(key,len(v),v[0],v[-1])
