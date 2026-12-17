from PIL import Image
from pathlib import Path
for f in Path.cwd().glob('*-beauty.png'):
 im=Image.open(f);im.thumbnail((596,415));o=Image.new('RGB',im.size,'#EBF0F4');o.paste(im,mask=im.split()[3]);o.save(f.stem+'-p.png')
