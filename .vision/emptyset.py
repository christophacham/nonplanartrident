from camcompare import *
setkit(True)
cc[2]=newC
names=list("ABCDEF")
g=np.mgrid[-125:126:5,-125:126:5].T.reshape(-1,2);q=np.c_[g+[-195,155.8],np.full(len(g),-213.35)]
cams2=[project(*cam) for cam in cc]
p=np.repeat([s[0]for s in cams2],len(q),axis=0);v=np.tile(q,(6,1))-p
def hit(s,d=0):return (cast(s,p-d,v)['tfar']>.99999).reshape(6,-1)
base=hit(static['fixed'])&hit(static['kit'])
for j,(P,R,F)in enumerate(cams2):
 pts=(q-P)@R.T;base[j]&=(abs(pts[:,:2])<pts[:,2:]*F).all(1)
allm=[]
for xy in poses:
 d=np.r_[xy-[125,122.451],0]
 allm.append(base&hit(static['beam'],[0,d[1],0])&hit(static['head'],d)&hit(tri(*mobile(xy))))
a=np.array(allm);np.save('emptyset.npy',a)
for b in ['C','E','F','CE','CF','EF','CEF','CDEF']:
 m=a[:,sub(b)].sum(1);print(b,np.round([(m>0).mean(),(m>0).mean(1).min(),(m>1).mean()],4))
for k,v,f,c in newrec+rec:
 if 'COB' in k:print(k, np.round(np.ptp(v,axis=0),1))
