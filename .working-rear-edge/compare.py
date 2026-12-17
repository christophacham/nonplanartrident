from pathlib import Path
from base64 import b64encode
import subprocess
s=['<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="1330" height="486"><rect width="1330" height="486" fill="white"/>']
for i,(n,ttl) in enumerate([('oldrim','Before'),('updatedrim','Revised rear grille')]):
 blob=b64encode(Path(n+'.png').read_bytes()).decode()
 s.append(f'<g transform="translate({670*i},0)"><image width="660" height="430" xlink:href="data:image/png;base64,{blob}"/><rect y="430" width="660" height="56" fill="#21262b"/><rect x="20" y="447" width="4" height="22" fill="{("#acb5bd" if not i else "#f03632")}"/><text x="37" y="466" fill="white" font-size="23" font-weight="bold" font-family="DejaVu Sans">{ttl}</text></g>')
s.append('</svg>')
subprocess.run(['rsvg-convert','-o','Direct/Rear edge comparison.png'],input=''.join(s).encode(),check=True)
