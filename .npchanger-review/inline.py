from PIL import Image
from pathlib import Path
import io,base64
f=Path('/home/redbull/.codex/visualizations/2026/12/15/01a279a0-f1d2-76b2-bcc2-075ad2a19128/r2-toolchanger.html')
s=Path('template.txt').read_text().replace("DATA_PICKUP","DATA_HANDLIFT").replace("DATA_SLIDEIN","DATA_HANDTRAY")
for name in ['away','together','loom','upLift','upTray','handLift','handTray','two']:
 b=io.BytesIO();im=Image.open(name+'-beauty.png');im.thumbnail((1176,850),Image.Resampling.LANCZOS);im.save(b,format="WEBP",quality=84,method=6)
 print(name,len(b.getvalue()))
 s=s.replace("DATA_"+name.upper(),base64.b64encode(b.getvalue()).decode())
assert 'DATA_' not in s
f.write_text(s);print(f.stat().st_size)
