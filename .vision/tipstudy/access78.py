from check78 import *
g=models()['Cover']
cm=CollisionManager();cm.add_object('cover',g)
dev=tm.util.concatenate(list(module.values()))
for s in (-1,1):
 p=P+X*s*span+D*depth+U*deck
 for r in [1.55,2.7,3.35]:
  a=tm.creation.cylinder(radius=r,segment=[p+U*.12,p+U*35],sections=48)
  print('iron',r,cm.min_distance_single(a,return_data=True)[0])
 print('m3 access',cm.min_distance_single(tm.creation.cylinder(radius=2.77,segment=[[s*16.135,-50,71.057],[s*16.135,-2,71.057]])))
print('camera insert',min(cm.min_distance_single(dev,transform=tm.transformations.translation_matrix(U*v))for v in np.arange(0,16,.2)))
for t in ['Bridge - 1 mm stainless','Left M3x6 BHCS','Right M3x6 BHCS']:
 a=models()[t]
 print(t,min(cm.min_distance_single(a,transform=tm.transformations.translation_matrix(U*v))for v in np.arange(.05,20,.4)))
for t in ['31_1']:
 print(t,min(cm.min_distance_single(fixed[t],transform=tm.transformations.translation_matrix(Y*v))for v in np.arange(0,20,.3)))
