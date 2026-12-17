from pathlib import Path
import sys,zipfile
red=sys.argv[1]=='red'
folder=Path('slice'+sys.argv[1])
src=Path('../../.working-fascia/build/flankplates.py').read_text()
src=src[src.index("r=open"):].replace("../render.py","../../.working-fascia/render.py")
src=src[:src.index("show('flankpack")] + ("""for x in (-50,0,50):
 show('kit/Short cap x3',(.92,.036,.028),.16).SetPosition(x-15,-6.375,0)
""" if red else """for name,y in zip(['Front left arm','Front right arm','Rear arm'],[-74,-3,72]):
 a=show('kit/'+name,(.245,.27,.296),.14)
 b=a.GetBounds();a.SetPosition(-(b[0]+b[1])/2,y-(b[2]+b[3])/2,0)
""") +src[src.index('cam=ren.GetActiveCamera()'):]
src=src.replace("'flankpack/H2S - '+side+' skirt.3mf'",repr('kit/H2S - '+('three red caps' if red else 'three black arms')+'.3mf')).replace('140,-310,660','60,-320,685' if red else '185,-300,735').replace('(0,0,3)','(0,0,1)' if red else '(0,0,13)').replace('Scale(202)','Scale(82)' if red else 'Scale(152)')
if sys.argv[1]=='test':
 src=src[:src.index('for name,y')] + """show('kit/T8 insert test',(.24,.27,.30)).SetPosition(-39,-14,0)
show('kit/Track and cap test',(.24,.27,.30)).SetPosition(13,-15,0)
""" + src[src.index('cam=ren.GetActiveCamera()'):]
 src=src.replace('Scale(152)','Scale(54)').replace('three black arms','two fit samples')
if sys.argv[1].startswith('V_'):
 name={'V_Max':'Reinforced','V_Lite':'Light','V_Mid':'Balanced','V_D':'Standard'}[sys.argv[1]]
 src=src.replace('three black arms',name+' arms')
exec(src)
