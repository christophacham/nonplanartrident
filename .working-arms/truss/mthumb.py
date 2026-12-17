from pathlib import Path
import sys,zipfile
red=sys.argv[1]=='Mred'
folder=Path('slice'+sys.argv[1])
src=Path('../../.working-fascia/build/flankplates.py').read_text()
src=src[src.index("r=open"):].replace("../render.py","../../.working-fascia/render.py")
src=src[:src.index("show('flankpack")] + ("""for x in (-50,0,50):
 show('kitM/Short cap x3',(.92,.036,.028),.16).SetPosition(x-15,-6.375,0)
""" if red else """for name,y in zip(['Front left arm','Front right arm','Rear arm'],[-74,-3,72]):
 a=show('kitM/'+name,(.245,.27,.296),.14)
 b=a.GetBounds();a.SetPosition(-(b[0]+b[1])/2,y-(b[2]+b[3])/2,0)
""") +src[src.index('cam=ren.GetActiveCamera()'):]
src=src.replace("'flankpack/H2S - '+side+' skirt.3mf'",repr('kitM/H2S - '+('three red caps' if red else 'four-wall truss arms')+'.3mf')).replace('140,-310,660','60,-320,685' if red else '185,-300,735').replace('(0,0,3)','(0,0,1)' if red else '(0,0,13)').replace('Scale(202)','Scale(82)' if red else 'Scale(156)')
if sys.argv[1]=='Mtest':
 src=src[:src.index('for name,y')] + """show('kitM/T8 insert test',(.24,.27,.30)).SetPosition(-39,-14,0)
show('kitM/Track and cap test',(.24,.27,.30)).SetPosition(13,-15,0)
""" + src[src.index('cam=ren.GetActiveCamera()'):]
 src=src.replace('Scale(156)','Scale(54)').replace('four-wall truss arms','two fit samples')
exec(src)
