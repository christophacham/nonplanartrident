from PIL import Image
import base64,io
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
def task(n):
 im=Image.open(n+'-beauty.png')
 im.thumbnail((1240,785),Image.Resampling.LANCZOS)
 o=io.BytesIO();im.save(o,format="WEBP",quality=88,method=4)
 return n,base64.b64encode(o.getvalue()).decode()
s=Path("gallery.txt").read_text()
with ThreadPoolExecutor(5) as ex:
 for n,t in ex.map(task,'system dc grip proto engaged paused cxdrive hg sherpaarm protoback'.split()):s=s.replace('DATA_'+n.upper()+'\'',t+'\'').replace('DATA_'+n.upper()+'"',t+'"')
assert 'DATA_' not in s and len(s)<1000000
Path('/home/redbull/.codex/visualizations/2026/12/15/01a279a0-f1d2-76b2-bcc2-075ad2a19128/v25-extruder.html').write_text(s);print('bytes',len(s))
