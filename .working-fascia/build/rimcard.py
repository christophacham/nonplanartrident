from facespan import *
from pathlib import Path
import subprocess
a=rim('backlive');b=rim('rimlive')
assert (a-b).area<.01 and b.bounds==a.bounds
print(round(a.area,2),round(b.area,2),(b.area/a.area-1)*100)
def draw(o,color):
 r=[]
 for p in sh.get_parts(o.simplify(.025)):
  if p.area<.08:continue
  for path in [p.exterior,*p.interiors]:
   r.append('M'+' L'.join(f'{660-x*3.55:.2f},{111-(z+520)*3.55:.2f}' for x,z in path.coords)+' Z')
 return f'<path fill="{color}" fill-rule="evenodd" d="{" ".join(r)}"/>'
s=f'''<svg width="1320" height="403" viewBox="0 0 1320 403" xmlns="http://www.w3.org/2000/svg">
<rect width="1320" height="403" fill="#f5f7fa"/><g font-family="Adwaita Sans, sans-serif">
<text x="49" y="62" font-size="34" font-weight="700" fill="#1e2730">Bed contact</text>
<rect x="329" y="42" width="20" height="20" fill="#293540"/><text x="364" y="61" font-size="24" fill="#1e2730">Original rim</text>
<rect x="579" y="42" width="20" height="20" fill="#e8382c"/><text x="614" y="61" font-size="24" fill="#1e2730">Added width</text>
<text x="1269" y="62" text-anchor="end" font-size="33" font-weight="700" fill="#1e2730">+{(b.area/a.area-1)*100:.1f}%</text>
{draw(b,'#e8382c')}{draw(a,'#293540')}
<text x="661" y="166" text-anchor="middle" font-size="22" fill="#283444">+2 mm</text><text x="661" y="311" text-anchor="middle" font-size="22" fill="#283444">+1.6 mm</text>
<text x="77" y="385" font-size="21" fill="#405264">Rear face</text><text x="1244" y="385" text-anchor="end" font-size="21" fill="#405264">4,882 mm² → 6,128 mm²</text>
</g></svg>'''
subprocess.run(['rsvg-convert','-o','rimpack/Bed contact.png'],input=s.encode(),check=True)
