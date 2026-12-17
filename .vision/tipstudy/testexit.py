from cable76 import *
u=pickle.load(open('v76/upper.pkl','rb'))
p,r=routing()
print('radii',np.round(r,2))
for x,y in [(-278,336),(-278,326),(-271,333),(-286,332),(-265,326),(-257,330),(-293,327),(-274,340)]:
 p[-4:-1,1]=y;p[-3:,0]=x;r[-5:-3]=min(65,(y-222.85)*.492);r[-3]=9
 radiuscheck(p,r)
 v,_=fil(p,r);print(x,y)
 report(v,{k:u[k] for k in ['f5','f7','f8','h0','braid7','braid6']},2)
