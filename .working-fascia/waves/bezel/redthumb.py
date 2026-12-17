import zipfile,sys
from pathlib import Path
folder=Path('red')
src=Path('../../build/flankplates.py').read_text()
src=src[src.index("r=open"):].replace("../render.py","../../render.py")
src=src[:src.index("show('flankpack")] + """for x in (-71,71):
 show('pack/Accent cover - print two',(.91,.03,.02),.17).SetPosition(x,0,0)
""" +src[src.index('cam=ren.GetActiveCamera()'):]
src=src.replace("'flankpack/H2S - '+side+' skirt.3mf'","'pack/H2S - two accent covers.3mf'").replace('140,-310,660','0,-205,750').replace('(0,0,3)','(0,0,1)').replace('Scale(202)','Scale(161)')
exec(src)
