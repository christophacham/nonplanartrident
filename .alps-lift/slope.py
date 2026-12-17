from display import *
q=np.array([22.07579036849,-15.3055,0]);r=np.linalg.norm(q);u=q/r;ax=np.cross(np.array([0.,0.,1.]),u);eye=-ax
print('axis',ax,'view',eye,'r',r)
for z in [20.,24.5950726699]:
 phi=math.radians(z)
 a=Group()
 a.put('Build plate',gray,box((0,0,-3.1),(128,128,5),1.5,'Z'))
 a.put('Print surface',teal,box((0,0,-.3),(128,128,.6)))
 pt=(0,0,-.20)
 g=tm.transformations.translation_matrix(pt)@tm.transformations.rotation_matrix(-phi,ax)
 for n,c,m in a:m.apply_transform(g)
 gap=12.09586+.20-r*math.tan(phi)
 print('outlet intercept gap',gap)
 # Constrain to the local nozzle and duct detail to avoid giving the impression of machine-tilt validation.
 gg={'tip':tool(),'head':h(),'local slope':group(a)}
 dump('grade'+str(int(z)),gg,eye.tolist(),(u*3+[0,0,13]).tolist(),53,(1460,892))
