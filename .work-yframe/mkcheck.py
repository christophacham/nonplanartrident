from pathlib import Path
import os
src=Path(os.environ['OUT'])/'Source'
s=(Path(os.environ['V4'])/'Source'/'verify.py').read_text()
t=s[s.index('def meshes():'):s.index("if __name__")]
t=t.replace('group=allParts()','group=everything()').replace("out/'V4 travel.csv'","out/'Y travel.csv'").replace('if step==1 else Path','if step==1 else Path')
t=t.replace("obj('bed',-1)","obj('bed',-1)").replace("obj('bed',k,lambda n:'rail 100' not in n and 'Rail M3' not in n)","obj('bed',k,lambda n:'rail 100' not in n)")
t=t.replace('groups=meshes()', '''groups=meshes()''')
(src/'check_y.py').write_text("from yframe import *\n"+t+"\nif __name__=='__main__':sweep(int(sys.argv[1]))\n")
