from sheet import *
# confirm all wires pass inside the strap's own plane at the web
for q in info["ties"]:
 i=q["i"];x,y,angle=info['webs'][i][:3];v=np.radians(-angle)
 for k,t in q["w"].items():
  a=at(k,t)
  u=(a[0]+195+x)*np.cos(v)+(a[1]-195-y)*np.sin(v)
  b=(a[1]-195-y)*np.cos(v)-(a[0]+195+x)*np.sin(v)
  if abs(u)+allrows[k]["diameter"]/2>5.12 or abs(b)>.38:print('out',k,i,u,b)
for k in ['R1','R3','R5','R2','R4','R6','TU2']:
 g,q,d,n,w=T[k]
 for key,t in d.items():
  print(k,key,at(key,t).round(1),q)
