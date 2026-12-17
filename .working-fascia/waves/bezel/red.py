import sys,json,trimesh as tr,zipfile,numpy as np
from pathlib import Path
folder=Path('red')
folder.mkdir(exist_ok=True)
name='R2 accent covers - both 12032 fans'
m=tr.load('pack/Accent cover - print two.stl')
assert m.is_volume
t=[(m.copy(),'Accent cover '+i,x,160) for i,x in [('1',99),('2',241)]]
src=Path('../../build/flushprint.py').read_text()
src=src[src.index('with zipfile.ZipFile'):].replace('rimpack/','../../build/rimpack/').replace("d['brim_width']='4'","d['brim_width']='4'").replace('"extruder" value="1"','"extruder" value="3"')
exec(src)
