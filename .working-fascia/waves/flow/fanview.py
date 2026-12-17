from pathlib import Path
from base64 import b64encode
import subprocess
svg = ['''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="1416" height="725" font-family="Adwaita Sans, sans-serif" fill="#162533">
<rect width="1416" height="725" rx="12" fill="#f1f3f6"/>
<path d="M655 34V690" stroke="#cbd5df" stroke-width="2"/>
<text x="40" y="54" font-size="32" font-weight="bold">12032 blower · intake view</text>
<text x="40" y="89" font-size="21" fill="#465667">Outlet up · Three mounting holes per fan</text>
<text x="700" y="54" font-size="32" font-weight="bold">How each screw seats</text>
<text x="700" y="89" font-size="21" fill="#465667">Hardware from the build notes · Section through one hole</text>
<image x="0" y="112" width="640" height="592" xlink:href="data:image/png;base64,'''+b64encode(Path('mount.png').read_bytes()).decode()+'''"/>''']
for y,z in [(133.624,-316.6),(133.624,-421.4),(238.376,-421.4)]:
 x=320+4*(y-181);v=408-4*(z+369)
 svg.append(f'<circle cx="{x}" cy="{v}" r="17" fill="none" stroke="#ffc457" stroke-width="5.5"/><circle cx="{x}" cy="{v}" r="4" fill="#ffc457"/>')
svg.append('''<g transform="translate(0 12)">
<g fill="#586777"><path d="M790 216h450.8v68.2H790z M790 345.8h450.8V414H790z" /><path fill="#242d37" d="M1240.8 193h92.4v244h-92.4v-93.3h85.4v-57.4h-85.4z"/></g>
<path d="M762 266h28v26h-28z M762 338h28v26h-28z" fill="#2b8cac"/>
<path d="M1240.8 281h79.8v13h-79.8z M1240.8 336h79.8v13h-79.8z" fill="#edae39"/>
<path d="M762 273Q739 276 739 301V329Q739 354 762 357V336H1319L1322 333V297L1319 294H762Z" fill="#b5c1cd" stroke="#3a4d60" stroke-width="1.5"/>
<path d="M741 306h15v18h-15" fill="#647382"/>
<path d="M762 168V256M1322 168V185M762 181H1322" stroke="#54687d" fill="none" stroke-width="2"/>
<text x="1042" y="165" text-anchor="middle" font-size="23" font-weight="bold">M3 × 40 mm button-head screw</text>
<text x="1016" y="259" text-anchor="middle" font-size="23" fill="white" font-weight="bold">32.2 mm fan body</text>
<text x="1016" y="387" text-anchor="middle" font-size="20" fill="white">Ø4.4 mm through-hole</text>
<path d="M775 363V469H730 M1284 344V470H1140" fill="none" stroke-width="2.5" stroke="#738396"/>
<circle cx="775" cy="354" r="5" fill="#d2f4ff"/><circle cx="1284" cy="343" r="4" fill="#fff4d6"/>
<text x="712" y="505" font-weight="bold" font-size="22" fill="#156987">2 mm washer stack</text>
<text x="1100" y="505" font-weight="bold" font-size="22" fill="#895200">5.7 mm heat-set insert</text>
<rect x="694" y="540" width="682" height="132" rx="14" fill="#e1e7ed"/>
<g font-size="21"><text x="718" y="577" font-weight="bold">Printed duct · Ø4.10 × 6.1 mm blind hole</text>
<text x="718" y="612">5.8 mm screw projection leaves 0.3 mm to the hole floor.</text>
<text x="718" y="646">Check the actual fan, washers and insert before assembly.</text></g></g></svg>''')
Path('mount.svg').write_text(''.join(svg))
subprocess.run(['rsvg-convert','-o','pack/Fan mounting.png','mount.svg'],check=True)
