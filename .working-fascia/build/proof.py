from pathlib import Path
from base64 import b64encode
import subprocess
a=['<svg width="1110" height="548" xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink"><rect width="1110" height="548" fill="#fafafa"/>']
for idx,(n,t) in enumerate([('why5','Before'),('whyfix0','Fixed in Onshape')]):
 x=idx*560
 raw=b64encode(Path(n+'.png').read_bytes()).decode()
 a.append(f'<g transform="translate({x} 0)"><image width="550" height="485" xlink:href="data:image/png;base64,{raw}"/><rect y="485" width="550" height="63" fill="#1b2025"/><rect x="20" y="503" width="5" height="27" fill="{("#9099a2" if not idx else "#ef2a30")}"/><text x="42" y="525" font-family="Adwaita Sans" font-size="24" font-weight="bold" fill="white">{t}</text></g>')
a.append('</svg>')
subprocess.run(['rsvg-convert','-o','fixpack/Inside corner.png'],input=''.join(a).encode(),check=True)
