from pathlib import Path
s=Path('renderside.py').read_text()
a=s[:s.index('mode=sys.argv')];b=s[s.index('ren.SetBackground'):s.index('for i,(look,cen')];c=s[s.index(' cam=ren.GetActiveCamera()'):].replace("f'{mode}angle{i}.png'","f'view{i}.png'")
exec(a)
exec(b)
import trimesh as tr
for case in (2,3):
 src='directCAD'+str(case)
 ren.RemoveAllViewProps()
 show(src,(.31,.35,.39),.13)
 side=1 if case==3 else -1
 plane=-10 if case==3 else -380
 if case==3:
  for k in ['front','rear']:show('directCAD_Right 6020 spacer - '+k+' 1 mm',(.48,.62,.66),.19).SetPosition(-14,0,0)
 for j in ([2768,2769,2770,2771] if case==3 else [2773,2774,2777,2778]):
  p=show(f'directCAD_{j} 6020 cooling',(.19,.21,.24),.18)
  p.SetPosition(-side*(30 if case==3 else 25),0,0)
 show('directCADscrews'+str(case),(.125,.15,.18),.48).SetPosition(side*52,0,0)
 for i,(look,cen,scale,wh) in enumerate([((side*.68,-.21*side,.91),(plane,195,-559),87,(1610,742)),((side*.45,-.11*side,1.12),(plane+side*3,195,-555),84,(1600,858))]):
  exec('if True:\n'+c.replace('view{i}','stackD{case}v{i}'))
