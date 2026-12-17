from render import *
for k in codes:
 draw(hot[k]+[mount[k]]+fast[k]+['stock10','stock32','stock33','../flush'],k+'seats',(450,-96,39.5),(0,8,39.5),46,1250,1120)
 # Orthographic section of the tip silhouette, projected at the limiting azimuth.
 v=np.array(res[k][0][2][:2]);v/=np.linalg.norm(v)
 t=(xref[k],0,6+zref[k]);eye=(t[0]+320*v[1],-320*v[0],t[2])
 draw(hot[k],k+'lim',eye,t,8.6,1540,684)
