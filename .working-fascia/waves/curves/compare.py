import numpy as np,subprocess
u=np.array([[5.87045,-0.51107],[5.24292,-0.43629],[4.64236,-0.23738],[4.07223,0.03798],[3.52113,0.35011],[2.97460,0.67022],[2.41956,0.97524],[1.84615,1.24386],[1.24942,1.45518],[0.63112,1.59032],[0,1.63666]])
a=np.array([33.,47.])/np.hypot(33,47)
b=np.array([-a[1],a[0]])
s=['<svg xmlns="http://www.w3.org/2000/svg" width="928" height="1248" viewBox="-116 0 232 312">']
def line(xy,wid=3.1):
 p=' '.join('%.3f,%.3f'%(x,-y)for x,y in xy)
 s.append(f'<polyline points="{p}" stroke-linecap="round" stroke-linejoin="round" stroke="#0b0e12" fill="none" stroke-width="{wid}"/>')
w=np.vstack((u*[-1,1],u[-2::-1]))
for k,(lift,stagger,shift) in enumerate([(8.1,1,3.5),(8.1,.4,3.5),(-8.1,1,-3.5),(6.5,0,2)]):
 s.append(f'<g transform="translate(0,{k*78+31.5})"><path fill="#40454a" d="M-116,-31.5 L116,-31.5 L70,40 L-70,40Z"/>')
 for j in range(4):
  line(w*3+[0,10-7.0875*j],2.6)
 for side in [-1,1]:
  for j in range(-1,2):
   xy=[np.array([66.3,0])+a*4.7*(1-stagger)*j-b*(6.7*j+shift)+a*x*4.55+b*lift*(z+.51107)/2.14773 for x,z in w]
   line(np.array(xy)*[side,1])
 s.append('</g>')
s.append('</svg>')
subprocess.run(['rsvg-convert','-o','options.png'],input=''.join(s).encode(),check=True)
