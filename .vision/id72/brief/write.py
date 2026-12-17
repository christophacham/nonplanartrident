from pathlib import Path
import base64,json
d=Path('../../../outputs/R2 250')
l=json.load(open('../sense/price.json'))['values']
s=Path('overview.html').read_text().replace('CAMDATA',base64.b64encode(Path('cams.webp').read_bytes()).decode()).replace('SENSDATA',base64.b64encode(Path('main.webp').read_bytes()).decode()).replace('LINKS',json.dumps({i:l[i][3] or l[i][4] for i in [0,1,2,6,7,9]}))
for p in (d/'Trident - Camera and sensor plan.html',Path('web/index.html')):p.write_text(s)
print(len(s))
