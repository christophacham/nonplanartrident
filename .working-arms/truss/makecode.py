from pathlib import Path
import shutil
def part(file,i,j):
 s=Path(file+'.py').read_text()
 return s[s.index(i):s.index(j,s.index(i))]
dir=Path('kitK/Source')
src='''"""Trident R2 250 four-wall bed lift. Generate the three arms and cap with CadQuery 2.8.
All dimensions are millimeters. X points along the guide rods and Z points up.
The zero of each arm is its ball center at level. STEP and STL output is oriented flat.
"""
'''
src+=part('layout','import numpy','if __name__').replace('def outline','def plan')
src+=part('new','import cadquery','if __name__').replace('pts=outline(r,spread)','pts=shapeplan(r,spread)')
src+=part('model','def tunnel','def trim')+part('model','def slab','def save')
src+=part('reinforce','def post_relief','def chords')
src+=part('design','def openings','def beam')
src+=part('wide','def widened','def stout').replace('def widened(r,extra=1.55):\n import new\n local=outline(r,extra)','def shapeplan(r,extra):\n local=plan(r,extra)').replace(' new.outline=lambda rear,f:local\n g=post_relief(new.blank(r))\n return g',' return local')
src+=part('arch','def deck','if __name__').replace('g=widened(r,1.55)','g=post_relief(blank(r,1.55))').replace('def deck(name,r):','def deck(r):').replace('openings(g,r,name)','openings(g,r)').replace('s*0.-6.8','-6.8')
src=src.replace('def openings(g,r,style):','def openings(g,r):')
src+=part('rise','def crown','def trial')
src+='def arm(r=False):\n return crown(deck(r),r)\n'
src+=part('../cells/kit/Source/build','def cap()','def nut(g,r)')
src+=Path('../cells/kit/Source/build.py').read_text().split('if __name__')[1].join(['if __name__',''])
(dir/'build.py').write_text(src)
shutil.copy2('../cells/kit/Voron LICENSE','kitK/Voron LICENSE')
for p in ['layout.py','simp.py']:
 shutil.copy2(p,dir/p)
