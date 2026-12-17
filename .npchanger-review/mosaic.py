from PIL import Image
from pathlib import Path
for v in ['Lift','Tray']:
 l=sorted(Path('.').glob('frame'+v+'*.png'),key=lambda a:int(a.stem.split(v)[-1]))
 o=Image.new('RGB',(4*325,2*200),'white')
 for j,f in enumerate(l):
  im=Image.open(f);im.thumbnail((323,198));o.paste(im,((j%4)*325,(j//4)*200))
 o.save('check'+v+'.png')
