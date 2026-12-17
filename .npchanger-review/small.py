from PIL import Image
from pathlib import Path
for f in list(Path('.').glob('*-beauty.png'))+list(Path('.').glob('sheet*.png')):
 if f.name.startswith('p-'):continue
 a=Image.open(f);a.thumbnail((690,500));b=Image.new('RGB',a.size,'#E9EEF0');b.paste(a,(0,0),a if a.mode=='RGBA' else None);b.save('p-'+f.name)
