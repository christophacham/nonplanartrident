from trilift import *
for n,g,c,m,k in revised():
 if 'MIC6' in n or 'Cross pin D6' in n and k==2 or 'Roll shoulder' in n and k==2:
    print(n,bb(g))
    for f in g.Faces():
     if f.geomType()=='CYLINDER':
        v=f._geomAdaptor().Cylinder();pt=v.Location().Coord()
        if 'MIC6' not in n or min(np.linalg.norm(np.array(pt)[:2]-p)for p in [(-315,70.8),(-75,70.8),(-195,275.8)])<10:
            print('radius',round(v.Radius(),4),'xyz',np.round(pt,3),'z',bb(f)[:,2].round(3))
