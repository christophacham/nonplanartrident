from catalog20 import *
for k in codes20:
 r=ring20(k)
 print(k,'angle',round(minang(k,head(k))[0],2),'ring',round(ac[k],2),'height mm',round(dZ[k]+37.25*np.tan(np.radians(ac[k])),3),len(r.Solids()),r.isValid(),flush=True)
