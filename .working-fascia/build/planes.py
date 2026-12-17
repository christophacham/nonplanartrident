import numpy as np,trimesh as tr
m=tr.load('openlive.stl')
for theta in range(-180,181,5):
 d=np.array([0,np.sin(np.deg2rad(theta)), np.cos(np.deg2rad(theta))])
 z=m.vertices@d
 a= m.face_normals @d
 p=m.area_faces
 print('%4d Z%4.0f low%7.1f contact%5.0f    severe %5.0f bad %5.0f mild %5.0f'%(theta,np.ptp(z),z.min(),p[z[m.faces].max(axis=1)<z.min()+.21].sum(),*(p[(a<-t)&(z[m.faces].mean(axis=1)>z.min()+.21)].sum() for t in [.94,.76,.715])))
