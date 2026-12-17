from assets20 import *
from render import cad
from PIL import Image
from pathlib import Path
def render20(k,kind):
 f=Path('v20/'+kind+k+'.png')
 if f.exists():return
 allp=head(k)
 face=[(mesh20(i),'#'+col20(i))for i in allp if i in (ids20[k]+[mounted(k),front(k),'stock10']) or i.startswith(('stock32','stock33'))]
 if kind=='section':
  items=face;eye=(420,-84,39.5);tar=(0,8,39.5);w,h,sc=870,870,45
 elif kind=='front':
  items=[(mesh20(i),'#'+col20(i)) for i in allp];eye=(0,-500,38);tar=(0,0,38);w,h,sc=680,850,46
 elif kind=='side':
  items=[(mesh20(i),'#'+col20(i)) for i in ids20[k]];eye=(168,-400,31.5);tar=(0,0,31.5);w,h,sc=390,700,38
 v=Image.fromarray(cad(items,eye,tar,sc,w,h,True));v.save(f)
 print(k,kind,flush=True)
if __name__=='__main__':
 for style in sys.argv[1:]:
  for k in (codes20 if style!='front' else 'BPM'): render20(k,style)
