from pathlib import Path
from base64 import b64encode
import subprocess
a=['<svg width="1876" height="428" xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink"><rect width="1876" height="428" fill="#ffffff"/>']
for idx,(n,t) in enumerate([('ClosedBare','Before'),('OpenBare','Open back'),('OpenEntry','Four 5 mm leads')]):
 x=idx*628
 raw=b64encode(Path(n+'.png').read_bytes()).decode()
 a.append(f'<g transform="translate({x} 0)"><image width="620" height="350" xlink:href="data:image/png;base64,{raw}"/><rect y="350" width="620" height="78" fill="#20242a"/><rect x="24" y="373" width="5" height="32" fill="{("#9099a2" if not idx else "#ef2a30")}"/><text x="48" y="400" font-family="Adwaita Sans" font-size="32" font-weight="bold" fill="white">{t}</text></g>')
a.append('</svg>')
subprocess.run(['rsvg-convert','-o','openpack/USB routing.png'],input=''.join(a).encode(),check=True)
