from pathlib import Path
from PIL import Image
for s in Path('.').glob('*beauty.png'):
 if s.name.startswith('thumb'):continue
 i=Image.open(s);i.thumbnail((610,455));g=Image.new('RGB',i.size,'#eef1f4');g.paste(i,mask=i.split()[-1]);g.save('thumb-'+s.name)
