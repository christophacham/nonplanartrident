from pathlib import Path
import numpy as np,sys,os,csv
import matplotlib
matplotlib.use('Agg')
from matplotlib import pyplot as plt
home=Path.cwd()
sys.path.insert(0,'cfd')
from summary import case
target=home.parent/'outputs/R2 250/Integrated CPAP'
plt.rcParams.update({'font.family':'DejaVu Sans','text.color':'#142c3c','xtick.color':'#395365','ytick.color':'#395365'})
def comparison(k):
 fig=plt.figure(figsize=(11.6,7.45),facecolor='#e2e9f0')
 for j,n in enumerate(['OldAcross','NewAcross','NewAngle']):
  m=plt.imread(home/'HQ'/(k+n+'.png'))
  ax=fig.add_axes([.032+j*.321,.118,.302,.716]);ax.imshow(m);ax.set_axis_off()
  fig.text(.032+j*.321,.068,['V8   /   External elbows','V9   /   Integrated sides','V9   /   Front and shoulder'][j],fontsize=12,weight='bold')
 fig.text(.036,.923,'DownDraft  /  CPAP side redesign',fontsize=23,weight='bold')
 fig.text(.036,.87,'Same inlet position, cutter, Bambu mount and 2510 fan. The dark side walls now form the air channels.',fontsize=11.5,color='#3b5468')
 fig.savefig(target/'Full side comparison.png',dpi=165)
 fig.savefig('review.png',dpi=85)
 plt.close(fig)
if __name__=='__main__':comparison(sys.argv[1])
