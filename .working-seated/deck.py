import numpy as np, json,trimesh as tr
from pathlib import Path
D=json.load(open('../outputs/BLDC hex deck/CAD source/lattice.json'))
P=np.array(D['portals'])
C=P[:,:2]*[-1,1]+[-195,195];Angles=np.radians(-P[:,2]);U=np.stack([np.cos(Angles),np.sin(Angles)],axis=1);V=U[:,::-1]*[-1,1]
pull=Path('../.working-loom/kit/Source')
data=json.loads((pull/'Controls.json').read_text());wires={o['id']:o for o in data['routes']}
if __name__=='__main__':
 for y in sorted(set(C[:,1].round(1))):
  print('%5.1f'%y, ' '.join('%d%s'%(i,['','/','\\'][round(P[i,2]/60)]+'x'+str(round(-C[i,0]))) for i in np.where(C[:,1].round(1)==y)[0]))
