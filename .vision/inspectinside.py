from study import *
import trimesh as tr,cadquery as cq
for i,n,c,b,m in load('.working-dd15/hw/10'):
 if (b[5]>-275 and b[2]<-140 and (b[4]<30 or b[1]<12)) and i not in range(157,272) and i<675:
  print(i,n.split('/')[-1][:30],np.round(b,1))
 if i==485:
  a=m.section(plane_normal=[1,0,0],plane_origin=[-195,0,0]);print([np.round(p[p[:,2]<-33,1:],2)[::max(1,len(p[p[:,2]<-33])//35)].tolist() for p in a.discrete][:2])
