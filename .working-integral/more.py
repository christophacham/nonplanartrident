from info import *
for i in [2,4,5,6,8,26,56,'C0',50,34]:
 k='H'+str(i) if type(i)==int else i
 print(k,d[k].bounds.round(3).flatten())
g=d['duct34']
for j in g.facets_area.argsort()[-65:][::-1]:
 p=g.triangles[g.facets[j]].reshape(-1,3)
 if min(p[:,0])<19:print(round(g.facets_area[j],1),g.face_normals[g.facets[j][0]].round(3),p.min(0).round(2),p.max(0).round(2))
fig,ax=plt.subplots(2,3,figsize=(12,7))
for k,y in enumerate([-16,-12,-8,-4,0,5]):
 a=ax.flat[k]
 for key,m in d.items():
  if m.bounds[1,1]<y or m.bounds[0,1]>y:continue
  col=('#8490a2' if key.startswith('duct') else '#ee3322' if key in ['C0','H50'] else '#184488' if key in ['H26','H56'] else '#0b141b')
  slice(a,m,1,y,0,2,col)
 sty(a,(-1,35,0,34));a.set_title('y '+str(y))
plt.tight_layout();plt.savefig(home/'lips.png',dpi=100)
