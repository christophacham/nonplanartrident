from structure import *
from scipy.spatial import cKDTree
bed=[(n,g)for n,g,c,m,k in revised() if m=='bed']
for k in (0,2):
 arr=[];ids=[];names=[]
 for n,g in bed:
    q=bounds(g)-eyes[k]
    if np.maximum(q[0],-q[1]).max()>200:continue
    verts,faces=g.tessellate(.06,.18)
    p=np.array([v.toTuple()for v in verts])
    tri=p[np.array(faces)]
    p=np.vstack([p,tri.mean(1),.5*(tri[:,0]+tri[:,1]),.5*(tri[:,1]+tri[:,2]),.5*(tri[:,2]+tri[:,0])])
    if np.max(np.ptp(p,axis=0))>9:
      import trimesh
      p2,f2=trimesh.remesh.subdivide_to_size(p,np.array(faces),max_edge=4,max_iter=8)
      p=np.vstack([p,p2])
    p=p[np.linalg.norm(p-eyes[k],axis=1)<175]
    ids.extend([len(names)]*len(p));names.append(n);arr.append(p)
 a=np.vstack(arr)
 ids=np.array(ids)
 print('points',len(a),k,flush=True)
 span=range(-122 if k==2 else -75,8,3)
 r=np.ones((len(span),4))*500; names2=['' for i in span]
 for t in [0,15,24,28,30]:
    for h in range(0,360 if t else 1,6):
        R,O,dz,s,Q,e=compute(t,h)
        p=(a-eyes[k]-s[k]*U[k])@R.T@basis(k)
        y=np.abs(p[:,1]);x=p[:,0];z=p[:,2]
        ok=(x>=span[0])&(x<span[-1]+3)&(y<np.interp(x,[-104,-88,-62,-40,-25,-8], [32,26,23,21,19,13]))
        b=np.flatnonzero(ok)
        if not len(b):continue
        j=((x[b]-span[0])//3).astype(int)
        zz=np.ones(len(r))*500
        np.minimum.at(zz,j,z[b])
        for v in np.where(zz<r[:,0])[0]:
            ix=b[np.where(z[b]==zz[v])[0][0]]
            r[v]=[zz[v],p[ix,1],t,h];names2[v]=names[ids[ix]]
 print(k,flush=True)
 for a,b,n in zip(span,r,names2):print(a,*(b.round(2)),n,flush=True)
