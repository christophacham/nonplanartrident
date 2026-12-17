import numpy as np,subprocess
s=['<svg xmlns="http://www.w3.org/2000/svg" width="1422" height="558" viewBox="0 0 474 186">']
for j,p in enumerate([
'M-56 -60 H56 L64 -52 V52 L56 60 H-56 L-64 52 V-52Z',
'M-52 -60 H52 Q55 -60 57 -56 L61 -48 V-35 L55 -26 Q51 -19 51 -13 V13 Q51 19 55 26 L63 38 V52 Q63 60 55 60 H-55 Q-63 60 -63 52 V38 L-55 26 Q-51 19 -51 13 V-13 Q-51 -19 -55 -26 L-61 -35 V-48 L-57 -56 Q-55 -60 -52 -60Z',
'M-52 -60 H52 L64 -48 V-26 L59 -21 V21 L64 26 V52 L56 60 H-56 L-64 52 V26 L-59 21 V-21 L-64 -26 V-48Z']):
 s.append(f'<g transform="translate({79+j*158},112)"><rect x="-73" y="-112" width="146" height="186" fill="#303338"/><rect x="-66.2" y="-60.8" width="132.4" height="121.6" fill="#16181c"/><path fill="#212328" d="M-55 -60H65V1Q65 24 52 40L65 45V60H43L36 50Q0 71 -35 45 L-45 60H-55V32L-46 30Q-67 0 -38 -36L-55 -48Z"/><path d="{p}" fill="#e91819" stroke="#a20003" stroke-width="0.8"/><circle r="42" fill="#191b1f" stroke="#c80505" stroke-width="1.3"/><circle r="38" fill="#0f1115"/><circle r="24" fill="#25292d"/>')
 for x,y in [(-47.376,-52.4),(-47.376,52.4),(57.376,52.4)]:
  s.append(f'<circle cx="{x}" cy="{y}" r="3" fill="#202329" stroke="black" stroke-width="0.3"/>')
 for i in range(4):
  y=-77-i*7.08
  s.append(f'<path d="M-17.7 {y} C-12 {y} -8 {y-6.5} 0 {y-6.5} S12 {y} 17.7 {y}" stroke="#121416" stroke-width="2.6" stroke-linecap="round" fill="none"/>')
 s.append('</g>')
s.append('</svg>')
subprocess.run(['rsvg-convert','-o','options.png'],input=''.join(s).encode(),check=True)
