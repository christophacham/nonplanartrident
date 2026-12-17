import numpy as np,trimesh as tm
m=tm.load("../.working-pi-ties/live.stl")
a=np.array([(x,-105,z) for z in (-528,-535,-543,-552,-560,-569,-574) for x in np.arange(78,155,4)])
r,i,t=m.ray.intersects_location(a,np.tile([0,1,0],(len(a),1)))
for k,(x,y,z) in enumerate(a):print(x,z, " ".join("%6.2f"%d for d in sorted(r[i==k,1])))
