from pathlib import Path
from base64 import b64encode
import json,subprocess,shutil,struct
out=Path('../../outputs/R2 250/Front skirt proposal')
out.mkdir(exist_ok=True,parents=True)
keys=['refL','refR']+[a+b for a in ['new','old'] for b in ['joint','view','face']]
def name(k):return Path('final',k+'.png')
shots={}
for k in keys:
 blob=name(k).read_bytes()
 w,h=struct.unpack('>II',blob[16:24])
 print(k,w,h)
 assert w==(1040 if k.startswith('ref') else 1720)
 shots[k]='data:image/png;base64,'+b64encode(blob).decode()
def board(filename,keys,labels,height):
 width=1040
 gap=12
 h=height+82
 d=[f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{width*2+gap}" height="{h}"><rect width="100%" height="100%" fill="#fafafa"/>']
 for j,(key,label) in enumerate(zip(keys,labels)):
  fill='#e22427' if key.startswith('new') else '#7f8993'
  d.append(f'<g transform="translate({j*(gap+width)} 0)"><image width="{width}" height="{height}" preserveAspectRatio="xMidYMid slice" xlink:href="{shots[key]}"/><rect y="{height}" width="{width}" height="82" fill="#191d21"/><rect x="28" y="{height+25}" width="7" height="32" fill="{fill}"/><text x="58" y="{height+53}" font-family="Adwaita Sans" font-weight="bold" font-size="34" fill="white">{label}</text></g>')
 d.append('</svg>')
 for res,p in [(2092,out/(filename+'.png')),(950,Path('proof'+keys[0]+'.png'))]:
  subprocess.run(['rsvg-convert','-w',str(res),'-o',str(p)],input=''.join(d).encode(),check=True)
board('Corners',['oldjoint','newjoint'],['Current front corner','Selected front corner'],692)
board('Side references',['refL','refR'],['Existing left skirt','Existing right skirt'],728)
for k,title in [('newview','New front'),('newface','Straight on')]:
 shutil.copyfile(name(k),out/(title+'.png'))
html=Path('study.html').read_text().replace('RENDER_DATA',json.dumps(shots,separators=(',',':')))
(out/'Compare.html').write_text(html)
