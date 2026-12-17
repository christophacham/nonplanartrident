from pathlib import Path
from PIL import Image
import json,io,base64
raw=Path('frames.json').read_text();idx,data=json.loads(raw)
print(idx,len(data))
for f in data:
 im=Image.open(io.BytesIO(base64.b64decode(f)));assert im.size==(1500,856);im.verify()
html=Path('panel.html').read_text().replace('FRAMES_DATA',raw)
root=Path('../outputs/R2 250/Passive Crossbow prototype')
(root/'Explore the motion.html').write_text(html)
Path('jscheck.js').write_text(html.split('<script>')[1].split('</script>')[0])
