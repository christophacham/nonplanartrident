import numpy as np,sys,trimesh as tr,json,zipfile
from pathlib import Path
m=tr.load('kit/Pi ties - threading test.stl')
m.apply_transform(tr.transformations.rotation_matrix(np.deg2rad(42.5),[0,0,1]))
m.apply_translation([-m.bounds[:,0].mean(),-m.bounds[:,1].mean(),-m.bounds[0,2]])
folder=Path('finalE');folder.mkdir(exist_ok=True)
m.export(folder/'body6.stl')
t=[(m,'Pi cable ties - threading test',170,160)]
name='Front - 3.6 mm tie check'
src=Path('../.working-fascia/build/flushprint.py').read_text()
src=src[src.index('with zipfile.ZipFile('):].replace("rimpack/H2S - curved front.3mf","kit/H2S - curved front.3mf")
exec(src)
s=Path('../.working-bridges/decorate.py').read_text().replace("'Test a cable tie'","'H2S - Pi tie test'").replace("14 if side==","24 if side==").replace('Heat-set deck with tie bridges','Pi tie sample')
Path('smalldecor.py').write_text(s)
