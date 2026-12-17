from positions import *
def system(k):
 p,R=axes(k)
 a,n,holes={'G':([10.,389.99970015,0],[1,0,0],[-213,-258]),'C':([-399.99970015,390.,0],[-1,0,0],[-85,-135]),'E':([-390,-9.99970015,0],[0,-1,0],[-209,-259]),'F':([-.00029985,-10,0],[0,-1,0],[-90,-140])}[k]
 return np.array(a),np.array(n,float),np.array(holes)
Z=np.eye(3)[2]
if __name__=='__main__':
 for k in setup:
  p,R=axes(k);a,n,hh=system(k)
  o=p+R@[0,-25,62]
  d0=o-a;d0[2]=0
  d=d0/np.linalg.norm(d0);s=np.cross(d,Z)
  rot=np.stack([d,s,Z],1)
  print(k,'origin',o.round(2),'D',np.linalg.norm(d0),'az',np.degrees(np.arccos(n@d)),'Rlocal',np.round(rot.T@R,3),'n local',n@rot)
  print('post bolt heights wrt shoe',hh-o[2])
  for j in (0,15,30,50,70,90,110,120,130):
   h=(R[:,1]@(o-a-j*d))/R[2,1]
   print(j, round(h,1),end=' / ')
  print()
