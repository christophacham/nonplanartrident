from pathlib import Path
import os
p=Path(os.environ['OUT'])/'Source'/'cover.py'
s=p.read_text().replace('low,high=-493.,-183.','low,high=-497.,-187.').replace('[-191.,-486.]','[-195.,-490.]').replace('-479.5','-483.5').replace('-481<t.Center()','-485<t.Center()').replace('8*i,-204','8*i,-207').replace('-330.','-326.').replace('[-337.,-349.]','[-332.,-341.]')
p.write_text(s)
for f in ['channel.py','fastc.py']:
 p=Path(f)
 s=p.read_text().replace('z=-288+h/2.','z=-281+h/2.').replace('-349+h','-344+h').replace('end=-349.+h','end=-344.+h').replace('344.15+20*np.sin(u),end-20*np.cos(u)','335.65+28.5*np.sin(u),end-28.5*np.cos(u)').replace('arc[0]-[13,18,0]','arc[0]-[0,24,0]').replace('target=154','target=161')
 p.write_text(s)
p=Path('renders.py');p.write_text(p.read_text().replace('-337+h','-332+h').replace('-349+h','-341+h'))
