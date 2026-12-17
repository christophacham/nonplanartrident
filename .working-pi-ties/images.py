import base64,subprocess,shutil
from pathlib import Path
kit=Path('kit')
s=['''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="2148" height="480" viewBox="0 0 2148 480"><rect width="2148" height="480" fill="#172027"/>''']
for i,(fn,txt) in enumerate([('empty','Recessed slots'),('cutTie','Tie path  ·  Cutaway'),('fitted','Four leads  ·  Before tightening')]):
 data=base64.b64encode(Path(fn+'.png').read_bytes()).decode()
 s.append(f'''<g transform="translate({i*718},0)"><image width="712" height="397" preserveAspectRatio="xMidYMid slice" xlink:href="data:image/png;base64,{data}" />
 <rect y="397" width="712" height="5" fill="{['#ef4233','#23c8ac','#23c8ac'][i]}"/>
 <text x="356" y="452" text-anchor="middle" font-family="DejaVu Sans" font-size="32" font-weight="bold" fill="#f7f9fb">{txt}</text></g>''')
s.append('</svg>')
subprocess.run(['rsvg-convert','-o',str(kit/'Pi ties.png')],input=''.join(s).encode(),check=True)
shutil.copyfile('fitted.png',kit/'USB guide.png')
shutil.copyfile('cutTie.png',kit/'Tie section.png')
