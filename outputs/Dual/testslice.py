exec(open('plates.py').read().split('write_3mf(\'Twin')[0])
from plots import render
import trimesh as tm
l=[]
m=[]
for nm,x,y in [('Fan fit gauge',60,90),('Three outlets',223,120)]:
 r={'fname':nm,'tris':read_stl('Test/'+nm+'.stl')}
 l.append(dict(r=r,tx=x,ty=y,deg=0))
 m.append((tm.load('Test/'+nm+'.stl').apply_translation([x,y,0]),'#128890'))
img=render(m,(170,-230,920),(156,160,10),115,512,512,up=(0,1,0))
write_3mf('Test/Twin 12032 - fit and bridge checks.3mf','Check fan and roof bridges',[('Test parts only',l,1,img)],{0:'#13848D'})
