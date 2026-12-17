from setup import *
init('run13')
for k in ['K01','FL1','Z1','F01','F02','Z0','PU1','F00','S01','S10','K02','K04','D01','A32','Z2','M04']:
 p=detailed(R[k],.5);st=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))]
 g,i=cKDTree(p[:,:2]).query(C)
 z=[(round(st[i[j]]),round(g[j],1),int(j),round(-C[j,0]),round(C[j,1]),int(P[j,2])) for j in np.where(g<13)[0]if k!='FL1' or 135<st[i[j]]<320]
 print(k,' '.join('%d@%d(%d %d/%d:%d)'%(j,l,g,x,y,o) for l,g,j,x,y,o in sorted(z)[:12]))
