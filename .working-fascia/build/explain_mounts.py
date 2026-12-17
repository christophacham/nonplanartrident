from pathlib import Path
from base64 import b64encode
import subprocess
data=['<svg width="1940" height="743" xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink"><rect width="1940" height="743" fill="white"/>']
for i,(n,k,t,u) in enumerate([('view0','01','Previous clamp mount','Separate mesh, three clamps and two spacers'),('stackD3v0','02','Direct mount','Mesh built in, four black M3 screws per fan')]):
 raw=b64encode(Path(n+'.png').read_bytes()).decode()
 data.append(f'<g transform="translate({i*980} 0)"><rect width="960" height="525" fill="#f5f7fa"/><image width="960" height="525" preserveAspectRatio="xMidYMid meet" xlink:href="data:image/png;base64,{raw}"/><rect y="525" width="960" height="218" fill="#1c2127"/><rect x="38" y="563" width="47" height="6" fill="{("#8295a4" if i==0 else "#ff422e")}"/><text x="104" y="574" font-family="Adwaita Sans" font-size="23" font-weight="bold" fill="#ccdae0">RIGHT INTAKE   /   {("7" if i==0 else "3")} PRINTED PARTS</text><text x="36" y="636" font-family="Adwaita Sans" font-size="42" font-weight="bold" fill="white">{t}</text><text x="38" y="693" font-family="Adwaita Sans" font-size="30" fill="#e3e9ee">{u}</text></g>')
data.append('</svg>')
subprocess.run(['rsvg-convert','-o','Direct/Right mount comparison.png'],input=''.join(data).encode(),check=True)
