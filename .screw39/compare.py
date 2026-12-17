from workspace import *
for cy in (27.45,27.2,27.1,27.05,27.0):
 stem=mesh(cyl((33.56,cy,82.6),Z,1.5,20),.009)
 print('pin',cy,'engage',min((client.min_distance_single(stem,transform=T([min(x,11)-x,0,min(x,11)]),return_name=True),x)for x in np.arange(0,21.01,.5)),flush=True)
for cy,ry in [(27.45,2.85),(27.20,2.85),(27.1,2.85),(27.1,3.0),(27.05,3.05),(27.05,3.12),(27.,3.30)]:
 g=mesh(cyl((33.56,cy,95.05),Z,ry,7.55),.009)
 print('boss',cy,ry,min((client.min_distance_single(g,transform=T([min(x,11)-x,0,min(x,11)]),return_name=True),x)for x in np.arange(0,21.01,.5)),flush=True)
