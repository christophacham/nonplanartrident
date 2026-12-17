from pathlib import Path
from base64 import b64encode
import json,subprocess,sys
out=Path('../../outputs/R2 250/Front skirt options')
out.mkdir(exist_ok=True)
shots={p.stem:'data:image/png;base64,'+b64encode(p.read_bytes()).decode() for p in Path('final').glob('*.png')}
def overview(view,scale):
 w,h=1536,630 if view=='a' else 521
 g=20
 height=h*3+g*2
 d=[f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{w}" height="{height}"><rect width="{w}" height="{height}" fill="white"/>']
 for i,(k,name) in enumerate(zip('ABC',['Tapered sides','Honeycomb','Floating bezel'])):
  d.append(f'<g transform="translate(0 {i*(h+g)})"><image width="{w}" height="{h}" xlink:href="{shots[k+view]}"/>')
  if view=='a':
   d.append(f'<path fill="#ae141e" d="M38,31h58l-8,58h-58Z"/><text x="63" y="74" text-anchor="middle" style="font: bold 40px Adwaita Sans" fill="white">{k}</text><text x="113" y="73" style="font: bold 38px Adwaita Sans" letter-spacing="-.8" fill="#181d23">{name}</text>')
  d.append('</g>')
 d.append('</svg>')
 name='Three designs' if view=='a' else 'Straight on'
 for w2,file in [(1536,out/(name+'.png')),(780,Path('review'+view+'.png'))]:
  subprocess.run(['rsvg-convert','-w',str(w2),'-o',str(file)],input=''.join(d).encode(),check=True)
overview('a',1)
assert len(shots)==12
h=Path('compare.html').read_text().replace('IMAGES_HERE',json.dumps(shots,separators=(',',':')))
(out/'Compare the skirts.html').write_text(h)
Path('app.js').write_text(h.split('<script>')[1].split('</script>')[0])
print(len(shots),len(h))
panels=['O','A','B','C']
rows=['Current skirt','A    Tapered sides','B    Honeycomb','C    Floating bezel']
sheets=['<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="2420" height="1772"><rect width="2420" height="1772" fill="#ffffff"/>']
for j,name in enumerate(panels):
 left=1220*(j%2);top=895*(j//2)
 sheets.append(f'<g transform="translate({left} {top})"><image width="1200" height="792" xlink:href="{shots[name+"d"]}"/><rect x="0" y="792" width="1200" height="85" fill="#1d2126"/><rect x="0" y="792" width="10" height="85" fill="{("#929a9f" if j==0 else "#e81b28")}"/><text x="35" y="847" style="font: bold 34px Adwaita Sans" fill="white">{rows[j]}</text></g>')
sheets.append('</svg>')
for width,fp in [(2048,out/'USB side.png'),(900,Path('reviewd.png'))]:
 subprocess.run(['rsvg-convert','-w',str(width),'-o',str(fp)],input=''.join(sheets).encode(),check=True)
