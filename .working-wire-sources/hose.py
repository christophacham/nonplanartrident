def hose(add,root,dl,stl):
    import numpy as np,sys,trimesh as tr
    from zipfile import ZipFile
    sys.path.insert(0,str(root/'.working-cpap'))
    from lower import h,biarc
    es=h[:-1]+biarc(h[-1])
    lengths=np.cumsum([0]+[e.Length() for e in es])
    pts=[]
    for i,e in enumerate(es):
        p=np.linspace(0,1,int(e.Length()/.75)+2)
        pts.extend([e.positionAt(t).toTuple() for t in p[int(i>0):]])
    p=np.array(pts); s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))]
    tangent=np.gradient(p,axis=0);tangent/=np.linalg.norm(tangent,axis=1)[:,None]
    n=np.empty_like(tangent); n[0]=[0,0,1]
    for i in range(1,len(n)):
        n[i]=n[i-1]-np.dot(tangent[i],n[i-1])*tangent[i];n[i]/=np.linalg.norm(n[i])
    b=np.cross(tangent,n)
    a=np.linspace(0,2*np.pi,22,endpoint=False)[None,:,None]
    radius=(8.94-.55*np.cos(s*2*np.pi/4.35))[:,None,None]
    v=p[:,None]+radius*(n[:,None]*np.cos(a)+b[:,None]*np.sin(a))
    j=np.arange(len(p)*22).reshape((-1,22))[:-1];k=np.roll(j,-1,axis=1)
    f=np.vstack([np.stack([j,k,k+22],axis=-1).reshape(-1,3),np.stack([j,k+22,j+22],axis=-1).reshape(-1,3)])
    print('Tab 42 hose',len(f),'faces',s[-1],'mm',flush=True)
    add('upper','D1D9DB',tr.Trimesh(v.reshape(-1,3),f),26000)
    with ZipFile(dl/'R2 harness 42.zip') as z:
        for i,name in enumerate(z.namelist()):
            if i<2:continue
            add('upper',('48525C' if i in (4,10) else 'D7DADD' if i==2 else 'C43535'),stl(z.read(name)),1100)
