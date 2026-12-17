from geo import *
exec('def zipband('+Path('../../verify.py').read_text().split('def zipband(')[1].split('def aswire')[0])
a=list(assembly())+added();out=Path('output');out.mkdir(exist_ok=True)
export(a,'29M MultiHead Zero',out/'29M MultiHead Zero.step')
for i,(n,g,c)in enumerate(a):
 print('%02d '%(i+1),n,bounds(g).mean(0).round(2),flush=True)
for n,g in [('G rail adapter',side().rotate((0,0,0),(0,1,0),90)),('Twin lead stay',support())]:
 g=g.translate(tuple(-bounds(g).mean(0)*[1,1,0]-bounds(g)[0]*[0,0,1]))
 g.exportStl(str(out/(n+'.stl')),.009,.1,relative=False);print(n,tm.load(out/(n+'.stl')).is_volume)
for j,q in enumerate(leadpts()):print(j,sum(e.Length()for e in bends(q,.5)))
