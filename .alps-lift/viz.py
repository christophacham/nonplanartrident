from PIL import Image
from pathlib import Path
import io,base64
from concurrent.futures import ThreadPoolExecutor
f=Path('/home/redbull/.codex/visualizations/2026/12/15/01a279a0-f1d2-76b2-bcc2-075ad2a19128/heatcore-alps-lift.html')
s=Path('liftview.txt').read_text()
def generate(name):
 b=io.BytesIO();im=Image.open(name+'-beauty.png');im.thumbnail((1030,740),Image.Resampling.LANCZOS);im.save(b,format="WEBP",quality=83,method=4)
 print(name,len(b.getvalue()),flush=True)
 return name,base64.b64encode(b.getvalue()).decode()
with ThreadPoolExecutor(5) as pool:
 for name,u in pool.map(generate,['grade20','grade24','park','low','remove','seat','unit','wire','detail','probe','looprest','loopdraw']):s=s.replace("DATA_"+name.upper(),u)
assert 'DATA_' not in s and len(s)<1000000 and '\\n' not in s and '\\"' not in s
f.write_text(s);print(f.stat().st_size)
