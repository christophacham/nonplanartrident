exec(open('compare.py').read().split('for k,(lift')[0])
from scipy.interpolate import CubicSpline
def draw(coords,rows,color=3.15):
 p=np.array(coords)
 t=np.hstack((0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))))
 spl=CubicSpline(t,p,axis=0,bc_type='natural')
 for i,(l,r) in enumerate(rows):
  a=np.linspace(l,t[-1]-r,80)
  q=spl(a);d=spl(a,1);nor=d[:,::-1]*[-1,1];nor/=np.linalg.norm(nor,axis=1,keepdims=True)
  line(q+nor*6.9*(i-1),color)
for k in range(4):
 s.append(f'<g transform="translate(0,{k*78+27.75})"><path fill="#40454a" d="M-116,-27.75 L116,-27.75 L70,42 L-70,42Z"/>')
 for j in range(4):
  line(w*3+[0,7.85-7.0875*j],2.6)
 if k==0:
  draw([[-92,13],[-76,10],[-63,1],[-52,-12],[-39,-20],[-29,-22]],[(7,17),(0,0),(13,7)])
  draw([[37,-16],[55,-14],[70,-5],[80,8],[92,16]],[(14,0),(4,9),(0,23)])
 if k==1:
  draw([[-94,13],[-73,10],[-62,4],[-50,-6],[-40,-10],[-30,-10]],[(14,11),(0,0),(9,17)])
  draw([[41,-24],[52,-17],[60,-6],[71,3],[86,7],[97,11]],[(2,0),(0,9),(12,20)])
 if k==2:
  draw([[-93,8],[-79,13],[-66,12],[-51,3],[-38,-2],[-29,-3]],[(5,0),(0,8),(10,19)])
  draw([[33,-18],[47,-17],[65,-8],[78,1],[92,3]],[(9,12),(0,0),(21,3)])
 if k==3:
  draw([[-86,16],[-80,8],[-67,1],[-59,-7],[-54,-17],[-47,-25]],[(0,16),(8,0),(12,8)])
  draw([[32,-17],[46,-15],[58,-8],[71,4],[88,9],[98,10]],[(21,4),(0,0),(4,16)])
 s.append('</g>')
s.append('</svg>')
subprocess.run(['rsvg-convert','-o','styles.png'],input=''.join(s).encode(),check=True)
