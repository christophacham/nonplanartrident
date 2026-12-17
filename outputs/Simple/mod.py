s=open('fe.py').read()
s=s[:s.index(' from simple')] + ''' from simple import P,BLOC,NUT,BOTTOM,ZB
 a=radians(TH[k]);X=P[k,0]+x*cos(a)-y*sin(a);Y=P[k,1]+x*sin(a)+y*cos(a)
 rail=on(Y,BLOC[k,1])&(abs(X-BLOC[k,0])<=10.001)&(abs(z-ZB)<15)
 nut=on(z,BOTTOM)&(np.hypot(X-NUT[k,0],Y-NUT[k,1])<=11.01)
''' + s[s.index("print('clamped'"):]
open('fe.py','w').write(s)
