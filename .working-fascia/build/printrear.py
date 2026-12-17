from revprobe import *
m=tr.load('endsRev.stl')
v=m.vertices
v=np.stack([v[:,1]-380,v[:,0]-1000,v[:,2]],axis=1);v[:,0]*=-1
m.vertices=v
m.export('revflat.stl')
