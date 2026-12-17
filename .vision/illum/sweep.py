from study import *
out=[]
for i,(x,xy) in enumerate(zip(X,XY)):
 cp=poles(x,xy);p=M@cp
 centers,rots=clipFrames(p,cp,x)
 for pts,r in zip([*p,centers],[10.5,3.5,2.5,21]):
  take=pts[pts[:,1]>315];out.append(np.c_[take,np.full(len(take),r)])
a=np.vstack(out);np.save('illum/sweep.npy',a)
print(len(a))
for x in [-310,-290,-90,-70]:
 for z in [-55,-75,-90,-105,-115,-125,-140]:
  b=a[(np.abs(a[:,0]-x)<a[:,3]+50)&(np.abs(a[:,2]-z)<a[:,3]+10)]
  if len(b):print(x,z,np.max(b[:,1]+b[:,3]).round(1),b[np.argmax(b[:,1]+b[:,3])].round(1))
