exec(open('compare.py').read().split('for k,(lift')[0])
def bez(a,b,c,d,t):
 return (1-t)**3*a+3*(1-t)**2*t*b+3*(1-t)*t**2*c+t**3*d
def draw(curve,rows):
 a,b,c,d=np.array(curve)
 for i,(l,r) in enumerate(rows):
  t=np.linspace(l,r,50)[:,None]
  p=bez(a,b,c,d,t)
  der=(1-t)**2*(b-a)+2*(1-t)*t*(c-b)+t*t*(d-c)
  nor=der[:,::-1]*[-1,1];nor/=np.linalg.norm(nor,axis=1,keepdims=True)
  line(p+nor*6.85*(i-1),3.1)
for k in range(4):
 s.append(f'<g transform="translate(0,{k*78+27.75})"><path fill="#40454a" d="M-116,-27.75 L116,-27.75 L70,42 L-70,42Z"/>')
 for j in range(4):line(w*3+[0,7.85-7.0875*j],2.6)
 if k==0:
  draw([[-94,9],[-62,26],[-58,-11],[-30,-9]],[(.17,1),(.04,.88),(.13,.72)])
  draw([[33,-21],[67,-22],[60,11],[96,12]],[(.2,.87),(0,1),(.11,.73)])
 if k==1:
  draw([[-91,13],[-56,13],[-71,-17],[-31,-19]],[(.08,.71),(0,1),(.15,.83)])
  draw([[34,-9],[66,-8],[71,22],[98,9]],[(0,.67),(.13,.94),(.27,.85)])
 if k==2:
  draw([[-94,9],[-62,26],[-58,-11],[-30,-9]],[(.17,1),(.04,.88),(.13,.72)])
  draw([[32,-2],[58,-1],[66,-25],[90,5]],[(.0,.80),(.13,.95),(.34,.86)])
 if k==3:
  draw([[-89,14],[-52,12],[-70,-29],[-34,-23]],[(.12,.68),(.0,.88),(.17,1)])
  draw([[32,-6],[56,-5],[56,16],[96,11]],[(.23,.93),(0,1),(.11,.71)])
 s.append('</g>')
s.append('</svg>')
subprocess.run(['rsvg-convert','-o','styles2.png'],input=''.join(s).encode(),check=True)
