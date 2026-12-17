from pathlib import Path
import base64,subprocess,shutil
kit=Path('kit')
root=Path('../outputs/R2 250')
shutil.copy2(root/'Source/Voron LICENSE',kit/'Voron LICENSE')
shutil.copy2('Heat-set deck - installed.step',kit)
shutil.copy2('deckall.png',kit/'Insert map.png')
svg=['''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="2100" height="437" viewBox="0 0 2100 437">
<rect width="2100" height="437" fill="#151c23"/>''']
for i,(file,label,color) in enumerate((('nut','V19  ·  Hex nuts','#8f9caa'),('bore','Main  ·  Heat-set seats','#f13d33'),('fit','M3 inserts fitted  ·  Preview','#d9a957'))):
    data=base64.b64encode(Path(file+'.png').read_bytes()).decode()
    svg.append(f'''<g transform="translate({i*702} 0)"><image xlink:href="data:image/png;base64,{data}" x="0" y="0" width="696" height="344" preserveAspectRatio="xMidYMid slice" />
    <rect x="0" y="344" width="696" height="6" fill="{color}"/>
    <text x="348" y="405" text-anchor="middle" font-family="DejaVu Sans" font-weight="bold" font-size="34" fill="#f7f8f9">{label}</text></g>''')
svg.append('</svg>')
subprocess.run(['rsvg-convert','-o',str(kit/'Deck joints.png')],input=''.join(svg).encode(),check=True)
