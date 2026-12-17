from design import *
from render import cad
from PIL import Image
app=[(i,tm.load('heatcore/H%d.stl'%i)) for i in range(20) if i not in [1,4,5,11,13]]
for i,g in app:
 g.apply_translation([0,0,-2.8])
 if g.volume<0:g.invert()
M=mm(tr(rd('dd27'),195.00063261,-158.90028064,210.90574685))
t=tm.collision.CollisionManager()
for i,g in app:t.add_object(str(i),g)
for k,m in [('RAPID',M)]+[(i,view(i)) for i in ['../flush','duct33','duct34','stock10','stock32','stock33','../s1','../s-1']]:
 print(k,t.min_distance_single(m,return_name=True),t.in_collision_single(m,return_names=True),flush=True)
 P=m.vertices;print(k,np.degrees(np.arctan2(P[:,2]+2.8,np.hypot(P[:,0],P[:,1])-.75)).min(),flush=True)
front=[(view(i),'#'+col(i)) for i in ['stock10','stock32','stock33','../flush']]+[(M,'#44667f')]+[(g,('#293340' if i==19 else '#c39650' if i==6 else '#9aa9b7')) for i,g in app]
src=[(view(i),'#'+col(i))for i in ['stock10','stock32','stock33','../flush','stock42','bbody','stock56']]
for label,bits in [('Bambu',src),('HeatCore',front)]:
 a=cad(bits,(435,-92,39),(0,7,39),46,865,840,True)
 im=Image.fromarray(a);im.save('heatcore/'+label+'.png');im.thumbnail((390,390));im.save('heatcore/'+label+'small.png')
