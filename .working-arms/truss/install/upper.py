from limits import *
import csv
p=wrap(combined(lift[:16]));beam=wrap(fixed[1963])
pot=pickle.load(open('critical.pkl','rb'))
maxAllowed=ang[:,3].copy()
det=[]
for j,t,d,l,h in pot[1963][1]:
 x,y=l,h
 for i in range(19):
  center=.5*(x+y);setz(p,center,B[j],R[j])
  if hit(p,beam):y=center
  else:x=center
 maxAllowed[j]=x
 det.append([t,d,l,h,x,h-x])
det=np.array(det);np.save('safe',maxAllowed);np.save('contact',det)
print('low contact',det[det[:,4].argmin()],'worst',det[det[:,5].argmax()])
for t in range(27,31):
 a=det[det[:,0]==t]
 print(t,len(a),a[:,1].min(),a[:,1].max(),a[:,4].min(),a[:,5].max())
 print(a[:,1].astype(int))
print(det[det[:,1]==330])
for z in [30,210,330,145]:
 print(ang[(ang[:,0]==30)&(ang[:,1]==z)],maxAllowed[(ang[:,0]==30)&(ang[:,1]==z)])
# Conservative all-XY clearance bound in nominal 250 mm square. Includes translated gantry and moving head, all positive vertical shifts through the allowable range.
axes=R[:,:,2];n=axes/axes[:,2,None];top=(B*n).sum(axis=1)+max(v[:,2].max()for v,f in lift[:16])/axes[:,2]
# A world-space bounding box swept across the entire span of the moving X beam and slide
xasm=[]
for j,(g,r,chain,b)in scene.items():
 if j>735 and len(chain)>3 and chain[3]=='X Axis:1 <1>':
  xasm.append(j)
print('X carriage envelope',len(xasm))
# Use the support function of the moving assembly, conservative even when its geometry is beyond the plate.
verts=np.vstack([fixed[j][0]for j in xasm])
verts=verts[verts[:,2]<-145]
verts=verts[ConvexHull(verts).vertices]
Y0=153.25
beamlim=np.concatenate([(verts@nn.T).min(axis=0) for nn in np.array_split(n,42)])-top+np.minimum(n[:,1]*(30.8-Y0),n[:,1]*(280.8-Y0))
ht=np.load('headlimits.npy')
full=ht[:,1:5].min(axis=1)
np.save('moving',np.stack((beamlim,full),axis=1))
print('free XY incl moving beam',np.min(np.minimum(full,beamlim)-ang[:,2]),'all axes')
print('at 15/330',beamlim[1+14*360+330],full[1+14*360+330])
