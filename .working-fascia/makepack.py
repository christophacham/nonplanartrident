from util import *
import shutil, trimesh as tr
out=p/'Slim front'
out.mkdir(exist_ok=True)
for i in ['Cover','Cable guide','Cable path']:shutil.copy(i+'.png',out/(i+'.png'))
s=c.Shape.importBrep('all.brep')
assert s.isValid() and len(s.Solids())==1
s.translate((-195,0,0)).exportStep(str(out/'R2 slim front - installed.step'))
st=c.importers.importStep(str(out/'R2 slim front - installed.step')).val()
print(len(st.Solids()),st.isValid(),st.Volume(),s.Volume())
single=tr.load('all.stl')
assert single.is_volume and len(single.split(only_watertight=False))==1
T=tr.transformations.euler_matrix(np.deg2rad(-35),0,np.deg2rad(42.5))
single.apply_transform(T)
single.apply_translation([-single.bounds.mean(axis=0)[0],-single.bounds.mean(axis=0)[1],-single.bounds[0,2]])
single.export(out/'R2 slim front - one color.stl')
print(single.bounds,single.extents)
for x in ['black','red','all','opt0','opt1']:
 m=tr.load(x+'.stl'); print(x,m.volume,m.is_volume,len(m.split(only_watertight=False)))
