from camcompare import *
setkit(True)
a=np.load('opt24.npz')
g=np.mgrid[-125:126:5,-125:126:5].T.reshape(-1,2)
Q=np.c_[g+[-195,155.8],np.full(len(g),-213.35)]
p,R,F=project(*newC)
dirs=Q-p;pr=dirs@R.T
print('lens',p,'view axis',R[2])
print('blocks by kit',((cast(ray.static['kit'],np.broadcast_to(p,Q.shape),dirs)['tfar']<1)&np.all(abs(pr[:,:2])<pr[:,2:]*F,axis=1)).sum())
for m,c in enumerate([oldC,newC]):
 pp,rr,ff=project(*c);q=np.c_[poses+[-320.004,30.8],np.full(len(poses),-205.7)];v=(q-pp)@rr.T;print('min fov',np.degrees(2*np.arctan(np.max(abs(v[:,:2]/v[:,2:]),axis=0))));d=(q-pp);print('tip projection',np.sum((cast(ray.static['kit'],np.broadcast_to(pp,d.shape),d)['tfar']<1)),norm(d,axis=1).min(),norm(d,axis=1).max())
with open(out/'C sightlines.csv','w') as file:
 w=csv.writer(file);w.writerow(['X','Y','Old below tip','Proposed below tip','Old plate %','Proposed plate %'])
 for i,xy in enumerate(poses):w.writerow([*xy,*a['t'][i,[0,1],0].astype(int),*np.round(a['m'][i,0,[0,1]].mean(1)*100,3)])
