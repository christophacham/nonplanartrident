"""Repeat fixed-flow simulations at an estimated pressure match. Keep mesh and numerical methods.
Initial fields use dynamically similar scaling of the same case at 110 L/min."""
from analyze import *
import shutil
name=sys.argv[1]
src=Path('Cone'+name);dest=Path('Match'+name)
t=max(int(x.name) for x in src.glob('[1-9]*') if (x/'phi').exists())
prev=calc(src,t)[0]['Ptotal']
goal=calc('Standard',160)[0]['Ptotal']
s=(goal/prev)**(1/1.95) if len(sys.argv)<3 else float(sys.argv[2])/110.
print(name,'source iteration',t,'Pa',round(prev,2),'match target',goal,'rate',110*s,flush=True)
if dest.exists():raise RuntimeError(dest)
dest.mkdir()
for part in ('0','system','constant'):
 shutil.copytree(src/part,dest/part)
shutil.copyfile(src/'index.npz',dest/'index.npz')
mesh=dict(np.load(src/'mesh.npz'));mesh['vel']*=s;mesh['rate']*=s
np.savez_compressed(dest/'mesh.npz',**mesh)
speed=float(mesh['vel'])
ctl=dest/'system/controlDict';ctl.write_text(ctl.read_text().replace('endTime 160','endTime 80').replace('writeInterval 40','writeInterval 20'))
for field,fac in [('U',s),('p',s*s),('omega',s),('k',s*s),('nut',s)]:
 file=dest/'0'/field
 text=file.read_text()
 if field=='U':text=re.sub(r'uniform \(0 0 -[0-9.]+\)',lambda a:'uniform (0 0 %.9g)'%(-speed),text)
 if field in ['omega','k']:text=re.sub(r'uniform [0-9e.+-]+;',lambda a:'uniform %.10g;'%((speed*70 if field=='omega' else 1.5*(speed*.07)**2)),text)
 init=fac*read((src/str(t)/field).read_bytes())
 data=text.encode().replace(b'format ascii',b'format binary')
 sub=b'nonuniform List<'+(b'vector' if field=='U' else b'scalar')+b'>\n%d\n('%len(init)+init.tobytes()+b')'
 file.write_bytes(re.sub(rb'(?<=internalField )uniform [^;]+',lambda a:sub,data))
