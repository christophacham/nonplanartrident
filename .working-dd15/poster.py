import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from pathlib import Path
import os
for w in ['Bold','Regular']: fm.fontManager.addfont('/usr/share/fonts/noto/NotoSans-'+w+'.ttf')
plt.rcParams['font.family']='Noto Sans'
bg='#eff3f6';navy='#182e42'
fig=plt.figure(figsize=(10.2,7.2),facecolor=bg)
def label(x,y,s,sz,c=navy,wt='bold',ha='center'):
 fig.text(x,y,s,ha=ha,va='center',fontsize=sz,color=c,weight=wt)
for i in (0,1):
 mid=[.251,.749][i]
 label(mid,.946,['Original DownDraft 4010','Nonplanar V16'][i],18)
 label(mid,.897,['V4 StealthChanger reference','Revised cover and V13 ducts'][i],10.5,'#47637a','normal')
 ax=fig.add_axes([mid-.24,.102,.48,.766])
 ax.imshow(plt.imread(f'viewcomp{i}face.png'));ax.set_axis_off()
 label(mid,.068,['Deep arch and full lower corners','Shallow arch and exposed duct tips'][i],11.2)
fig.add_artist(mpl.lines.Line2D([.5,.5],[.047,.965],color='#c4d1dd',lw=1))
out=Path(os.environ['ROOT'])/'outputs'/'DownDraft comparison.png'
fig.savefig(out,dpi=172,facecolor=bg)
fig.savefig('previewdd.png',dpi=92,facecolor=bg)
