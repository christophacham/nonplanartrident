from fit import *
f=refs()
m=bvh(extract('Nebula'))
d=pickle.load(open(root/'.working-dock/scene.pkl','rb'))
h=loadhead('head')
gantry=tm.util.concatenate([v.copy().apply_translation([195.,-153.251,215.45]) for (n,c),v in d.items()if n=='Gantry'])
f['gantry']=bvh(gantry)
print('gap at 60, empty next',min((dist(m,f['duct'],[x,-y,74.5]),x,y)for x in [-60,0,60] for y in range(0,76)),flush=True)
for x in [-120,-60,0,60,120]:
 print('gantry',x,min((dist(m,f['gantry'],[x,-y,74.5]),y)for y in range(0,74,3)),flush=True)
for x in [-60,0,60]:
 print('gap arc',x,min((dist(m,f['duct'],[x,-y,74.5]),y)for y in range(0,74)),flush=True)
for j in range(1,11):
 print('shaft',j,round(dist(m,f['shaft'],[0,0,74.5-j]),2),round(dist(m,f['shaft'],[0,j,74.5]),2),flush=True)
for j in range(0,36,2):
 print('header',j,round(dist(m,f['header'],[0,0,74.5-j]),2),round(dist(m,f['header'],[0,-j,74.5]),2),flush=True)
r=combine([h[0],h[35],h[38]])
print('cpap',r.bounds,flush=True)
for z in [191,192,194,195,196,198]:
 print('underbar',z,z+min(msh.bounds[0,2] for n,c,msh in loadmesh('rack','moving'))-r.bounds[1,2])
