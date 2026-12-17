from trilift import *
from v4 import eyeGroup
from structure import carrier
p=Path(os.environ['AR']);v.here=p
rows=[]
for i,(n,g,c,m)in enumerate(eyeGroup()):
 dx=[0,107,0,0,0,0,23,10,0,55,69][i]
 dy=[0,0,0,-38,14,-8,0,0,8,0,0][i]
 col=['899bab','465e74','b79963','465e74','495a6d','e49f3b','c28b47','7c91a9','e49f3b','c28b47','7c91a9'][i]
 rows.append((n,g.translate((dx,dy,0)),col,'eye',-1))
rows.append(('carrier',carrier().translate((39,0,0)),'108181','carrier',0))
v.picture(v.resample(rows),'Joint hardware',(0,-.44,-1),(0,1,0),1800,824,'f1f5f8',1.065)
