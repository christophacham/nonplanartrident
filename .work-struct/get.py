from cap import *
for k in (0,2):
 s=root4(k);print('fork',k,s.Volume(),bounds(s))
 for f in sorted(s.Faces(),key=lambda f:-f.Area()):
    if f.geomType()=='CYLINDER' and f.Area()>28 or f.geomType()=='PLANE' and f.Area()>155:print(f.geomType()[:2],round(f.Area()),bounds(f).ravel().round(2),'n',f.normalAt().toTuple() if f.geomType()=='PLANE' else '')
print('volume',shoe().Volume(),hub().Volume())
with open('vol.csv','w') as f:
 w=csv.writer(f);w.writerow(['part','group','volume','x','y','z','dx','dy','dz'])
 for n,g,c,m,k in revised():
    b=bounds(g);w.writerow([n,m,round(g.Volume()/1000,4),*(np.array(g.Center().toTuple())-cen).round(2),*(b[1]-b[0]).round(1)])
