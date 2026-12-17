import sys,numpy as np,trimesh as tr
from pathlib import Path
from base64 import b64encode
import subprocess
r=open('renderside.py').read().split('mode=sys.argv')[0]
lamp=open('renderside.py').read().split('ren.SetBackground')[1].split('for i,(look,cen')[0]
shot=open('renderside.py').read().split(' cam=ren.GetActiveCamera()')[1]
for mode in ['srcSide3','sideLive3','stack']:
 exec(r)
 exec('ren.SetBackground'+lamp)
 if mode!='stack':
  m=tr.load(mode+'.stl')
  plane=np.max(abs(m.triangles[:,:,0]+10.0006),axis=1)<.00025
  for name,tf,color in [('face',plane,(1,.56,.08)),('base',~plane,(.305,.34,.37))]:
   tr.Trimesh(m.vertices,m.faces[tf],process=False).export('flat'+name+'.stl')
   a=show('flat'+name,color,.11)
   if name=='face':a.GetProperty().SetAmbient(.66);a.GetProperty().SetDiffuse(.48)
  look=(-.84,-.22,.77);cen=(-9,157.875,-532);scale=23;wh=(920,470)
 else:
  show('sideLive3',(.31,.345,.39),.14)
  show('spacer0',(.95,.38,.06),.15).SetPosition(-10,0,0)
  show('spacer1',(.95,.38,.06),.15).SetPosition(-10,0,0)
  for j in range(4):show('sidefan'+str(j),(.18,.21,.24),.14).SetPosition(-22,0,0)
  look=(-.54,-.77,.61);cen=(-22,195,-552);scale=76;wh=(1320,730)
 exec('cam=ren.GetActiveCamera()'+shot.replace('\n ','\n').replace('{mode}angle{i}.png','{mode}-fanview.png'))
 win.Finalize()
s=['<svg width="1854" height="560" xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink"><rect width="1854" height="560" fill="#fff"/>']
for i,(img,title) in enumerate([('srcSide3','Before  ·  1 mm proud'),('sideLive3','After  ·  Flush with the grille')]):
 raw=b64encode(Path(img+'-fanview.png').read_bytes()).decode()
 s.append(f'<g transform="translate({i*934} 0)"><image width="920" height="470" xlink:href="data:image/png;base64,{raw}"/><rect y="470" width="920" height="90" fill="#20252b"/><rect x="32" y="496" width="6" height="38" fill="#ffad25"/><text x="62" y="526" font-family="Adwaita Sans" font-size="33" font-weight="bold" fill="white">{title}</text></g>')
s.append('</svg>')
subprocess.run(['rsvg-convert','-o','flankpack/Flush mounts.png'],input=''.join(s).encode(),check=True)
