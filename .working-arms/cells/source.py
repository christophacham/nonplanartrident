from pathlib import Path
import shutil
for n in ['Front R2 blank.brep','Rear R2 blank.brep']:shutil.copy2(n,'kit/Source/'+n)
shutil.copy2('../kit/Voron LICENSE','kit/Voron LICENSE')
def segment(fn,a,b):
 src=Path(fn+'.py').read_text()
 return src[src.index(a):src.index(b,src.index(a))]
out=segment('old','from pathlib','if __name__').replace('def arm(', 'def compact(')
out='''"""R2 250 cellular bed lift. Run with CadQuery 2.8.
Millimeters, +X along the guide rods toward the cap. The origin is the level
ball center. Input solids preserve the original R2 mounting coordinates.
The Bambu files include local print modifiers that STEP and STL cannot carry.
"""
from math import hypot,sin,cos,pi
''' + out
out+=segment('buildcell','def nut','def roots')+segment('m4','def web','def model')+segment('m6','def gusset','def design')+segment('m7','def tunnel','if __name__')
out=out.replace('def finish(name,r):','def arm(r=False):').replace('g=nut(cq.Shape.importBrep(\'../y\'+str(2*r)+\'.brep\'),r)','g=nut(compact(r),r)').replace('def web(g,x):','def web(g,x):\n # A local diaphragm holds the two lower edges together near the inward load station.').replace('def tunnel(g,r):','def tunnel(g,r):\n # Lower hexagon plus two closed cells just beneath the guide seats.').replace('def ramp(g,r):','def ramp(g,r):\n # Vertical ribs taper toward the center of the bed.')
out+=Path('old.py').read_text()[Path('old.py').read_text().index("if __name__"):]
Path('kit/Source/build.py').write_text(out)
