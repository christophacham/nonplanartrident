import csv,json,ast
from pathlib import Path
import numpy as np
s=Path('report.py').read_text().replace("'poses.npz'","'corr.npz'").replace("'Travel.csv'","'data.csv'").replace('13,16,17','13,16,17,18,19,20,25,26')
s=s.replace("extra=np.loadtxt", """d[0][16]='Nominal PTFE guide clearance estimate or close-case mesh check'
for row in Path('../gapguide.log').read_text().splitlines()[1:]:
 k,ls=row.split(' ',1)
 d[2+int(k)][16]=min(a[0] for a in ast.literal_eval(ls))
extra=np.loadtxt""")
s=s.replace('el(\'home\').onclick',"""el('home').onclick""")
s=s.replace('Umbilical</span>', 'Umbilical</span><span><i style="background:#c51e2e"></i>Snap guides</span>').replace("path(data[j][n],col,w*(side?1.42:2.22))}", """path(data[j][n],col,w*(side?1.42:2.22));
for(let i=0;i<2;i++){const a=data[1][n][Math.round([120.44,212.44][i]/rows[n][14]*127)], b=data[0][n][Math.round(rows[n][21+i]/rows[n][3]*127)];path([a,b],'#c11d31',11);
const c=tr(b);g.strokeStyle='#c11d31';g.lineWidth=5;g.beginPath();g.arc(...c,6,0,2*Math.PI);g.stroke()}}""")
s=s.replace("['Flush lid',-22-r[5]]","['Tube to flush lid',-22-r[5]],['Clips to flush lid',r[19]],['Wire deflection at clips',r[23]]")
s=s.replace('The red dot marks the smallest lid gap.', 'The red dot marks the smallest tube-to-lid gap.').replace('The closest modeled approach to a flush lid is under 1 mm.', 'Two red guides rotate around the hose. The free loop length varies by up to 1.8 mm across these estimates. The closest approach to a flush lid is under 1 mm.').replace('Keep the tube free beside the hose and let the umbilical slide in its saddles.', 'Snap the tube into both red guides. It needs to slide through them freely. Allow about 2 mm of lateral give in the black cable.')
s=s.replace('min(...r.slice(11,14))','min(...r.slice(11,14))')
import os
os.chdir('snap');exec(s)
