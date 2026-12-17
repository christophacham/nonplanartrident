from pathlib import Path
s=Path('renderside.py').read_text()
a=s[:s.index('mode=sys.argv')];b=s[s.index('ren.SetBackground'):s.index('for i,(look,cen')];c=s[s.index(' cam=ren.GetActiveCamera()'):].replace("f'{mode}angle{i}.png'","f'view{i}.png'")
exec(a)
exec(b)
show('liveV_Right honeycomb - concealed mounts',(.32,.35,.38),.12)
for j in ['front','center','rear']:
 p=show(f'liveV_Right 6020 clamp - {j}',(.73,.078,.065),.18)
 p.SetPosition(-33,0,0)
for j in ['front','rear']:
 p=show('liveV_Right 6020 spacer - '+j+' 1 mm',(.52,.64,.68),.12)
 p.SetPosition(-14,0,0)
for j in [2768,2769,2770,2771]:
 p=show(f'liveV_{j} 6020 cooling',(.18,.2,.23),.2)
 p.SetPosition(-21,0,0)
p=show('liveV_Right side mesh - 0.8 mm',(.34,.45,.53),.10);p.SetPosition(-7,0,0)
for f in Path('.').glob('liveV_M3 x 30*.stl'):
 import trimesh as tr
 o=tr.load(f)
 if o.bounds[0,0]>-150:
  p=show(f.stem,(.55,.60,.67),.38);p.SetPosition(-47,0,0)
for i,(look,cen,scale,wh) in enumerate([((-.62,-.49,.74),(-44,195,-552),87,(1430,782)),((-.69,-.37,.76),(-49,195,-552),55,(1150,721))]):
 exec('if True:\n'+c)
