from fast import *
caps=[]
def box(name,x0,y0,z0,x1,y1,z1):
 a=np.array([x0,y0,z0]);c=np.array([x1,y1,z1])
 t=tr.creation.box(c-a);t.apply_translation((a+c)*.5)
 caps.append([name,a.tolist(),c.tolist()])
 q=check1(t.bounds.mean(0),t,'',max(t.extents)*.5+2)
 cm=CollisionManager();cm.add_object(name,t)
 print(name,q[:2],round(cm.min_distance_single(obj[name.split()[0]]),3),flush=True)
for k in ['A31','A32','C01','C02']:
 x,y,z=rows[k][-1][:3]
 a=2.93 if k.startswith('A')else 2.11
 box(k+' SSR lug',x-a,y-a,z-.5,x+a,y+a,z)
for k in ['A20','A21','A22']:
 x,y,z=rows[k][-1][:3]
 box(k+' RS25 contact',x-2,y-1.45,z-.45,x+2,y+1.45,z)
for k in ['C01','C02']:
 x,y,z=rows[k][0][:3]
 box(k+' HE1 collar',x-.34,y-1.98,z-1.46,x+.12,y+1.98,z+1.46)
for k in ['D01','D02','D03','D04']:
 x,y,z=rows[k][-1][:3]
 box(k+' PWR collar',x-1.86,y-.45,z-1.72,x+1.86,y,z+1.72)
for k in ['H06','H07']:
 x,y,z=rows[k][-1][:3]
 box(k+' header',x-2.1,212.72,z-1.95,x+2.1,213.798,z+1.92)
Path('cuffs.json').write_text(json.dumps(caps))
