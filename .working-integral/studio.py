from pathlib import Path
import sys,zipfile
t=sys.argv[1]
side=t.startswith('Side')
folder=Path('slice'+t)
src=Path('../.working-fascia/build/flankplates.py').read_text()
src=src[src.index("r=open"):].replace("../render.py","../.working-fascia/render.py")
names=['Left - CPAP side','Right - CPAP side'] if side else ['Inlet - front','Inlet - back']
src=src[:src.index("show('flankpack")] + """for j,n in enumerate(names):
 a=show(str(folder/n),(.23,.265,.32),.15)
 b=a.GetBounds();a.SetPosition((2*j-1)*(31 if side else 49)-(b[0]+b[1])/2,-(b[2]+b[3])/2,-b[4])
""" +src[src.index('cam=ren.GetActiveCamera()'):]
dst=Path('release');dst.mkdir(exist_ok=True)
src=src.replace("'flankpack/H2S - '+side+' skirt.3mf'",repr('release/'+t+'.3mf')).replace('140,-310,660','190,-320,695').replace('(0,0,3)','(0,0,14)').replace('Scale(202)','Scale(78)' if side else 'Scale(111)')
exec(src)
