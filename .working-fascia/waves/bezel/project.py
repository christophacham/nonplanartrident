from pathlib import Path
import trimesh as tr,sys,numpy as np,zipfile,json
side='Nonplanar'
folder=Path('slice')
folder.mkdir(exist_ok=True)
name='R2 center waves 12032 duct - print twice'
m=tr.load('pack/Nonplanar duct - print twice.stl')
assert m.is_volume
t=[(m,'Nonplanar duct with center waves',170,160)]
src=Path('../../build/flushprint.py').read_text()
src=src[src.index('with zipfile.ZipFile'):].replace('rimpack/','../../build/rimpack/').replace("d['brim_width']='4'","d['brim_width']='6'")
exec(src)
