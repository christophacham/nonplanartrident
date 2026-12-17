from pathlib import Path
import base64,subprocess
svg=['''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="1686" height="618" viewBox="0 0 1686 618">
<rect width="1686" height="618" fill="#151c23"/>''']
for i,(file,label,color) in enumerate((('leftDetail','Left exhaust  ·  Integral bridge','#f13d33'),('demoDetail','Center  ·  3.6 mm tie preview','#33c5ae'))):
    data=base64.b64encode(Path(file+'.png').read_bytes()).decode()
    svg.append(f'''<g transform="translate({i*846} 0)"><image xlink:href="data:image/png;base64,{data}" width="840" height="535" />
    <rect x="0" y="535" width="840" height="5" fill="{color}"/>
    <text x="420" y="590" text-anchor="middle" font-family="DejaVu Sans" font-weight="bold" font-size="33" fill="#f7f8f9">{label}</text></g>''')
svg.append('</svg>')
subprocess.run(['rsvg-convert','-o','kit/Cable bridges.png'],input=''.join(svg).encode(),check=True)
