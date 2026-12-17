import os,sys
from pathlib import Path
parent=Path(__file__).parent.parent.resolve()
sys.path.insert(0,str(parent))
os.chdir(parent)
import graphics3
graphics3.dest=Path(os.environ["WEB"])/'public/hardware'
source=Path('chassis3.py').read_text().replace("from graphics3 import *","from graphics3 import *")
source=source.replace(" add(m,'static',cc,limit)",""" # Move the X beam with both Y trucks, and the MGN12 carriage with the tool.
 group='static'
 if '/X Axis/' in name:group='carriage' if '/MGN12H/' in name else 'beam'
 if i in range(287,293) or i in range(334,347):group="beam"
 if '_Belt:' in name: group='belts'
 add(m,group,cc,limit)""")
source=source.replace("export('trident',gr)","os.chdir('printstudy');export('trident',gr)")
exec(source)
