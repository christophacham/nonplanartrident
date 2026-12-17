from revise import *
t=loadb('carrier').intersect(box(-182,-48.15,-90,44,-591,-517))
print(t.isValid(),len(t.Solids()))
for k in t.Solids():show('sample',k)
s=max(t.Solids(),key=lambda v:v.Volume())
ext(s,'sample')
m=tr.load('sample.stl')
assert m.is_volume
m.apply_transform(tr.transformations.euler_matrix(np.deg2rad(-35),0,0));m.apply_translation([-m.bounds[:,0].mean(),-m.bounds[:,1].mean(),-m.bounds[0,2]])
m.export(str(out/'Fit sample - left corner and USB guide.stl'))
