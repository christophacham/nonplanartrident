from verify77 import *
import json
parts=fixed|air|fan
lv=json.load(open('../../.working-full/paths.json'))
for r in lv:
 if r['id'].startswith('H'):print(r['id'],(np.array(r['points'])-datum)[:3].round(1).tolist())
sc=scene(parts);g=np.arange(-20,21,2);zs=[15,17,19,22,25,28,34,38,45,49,55,60,64,66,68,70,71,73,74,75,76,77,78,79,80]
print('  ',''.join('%4d'%x for x in g))
for h in zs:
 p=np.c_[g,g*0-35,g*0+h];t,k=shoot(sc,p,p*0+[0,1,0])
 print(h,''.join('   -' if v>27 else '%4d'%round(v-35) for v in t))
print('fan stop')
for h in [23,25,30,35,41,46,48]:
 p=np.c_[g,g*0-16.16,g*0+h];t,k=shoot(sc,p,p*0+[0,1,0])
 print(h,''.join('   -' if v>10 else '%4.1f'%v for v in t))
