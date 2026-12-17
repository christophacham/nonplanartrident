exec(open('checksl16.py').read().split('  if d.get')[0].replace('if k>71','if k>80')+'''
  if d.get('E',-1)>0 and (X!=x or Y!=y) and min(abs(x-194),abs(X-194))<7:
   for side in (-1,1):
    if min(abs(Y-160-13.2*side),abs(y-160-13.2*side))<7:
     feats[(k,side)][f]+=1;paths[k,side].append((X,Y,x,y,w,f))
  x,y=X,Y
''')
import matplotlib.pyplot as pl
from matplotlib.patches import Circle,Rectangle
fig,axs=pl.subplots(2,4,figsize=(12,5.5),layout='constrained')
for (k,s),a in zip([(k,s) for s in [-1,1] for k in [56,60,61,62]],axs.flat):
 for x,y,X,Y,w,f in paths[k,s]:
  a.plot([x,X],[y,Y],lw=w*17,color='#358084' if 'Support' in f else '#d85d33',solid_capstyle='round')
 x=193.567;y=160+13.2*s-.03
 a.set(aspect='equal',ylim=[y-4.5,y+4.5],xlim=[x-4.5,x+4.5],title=str(k))
 a.add_patch(Circle((x,160+16.23*s-.03),3,fill=False,lw=1,edgecolor='navy'))
 a.add_patch(Rectangle((x-.59,160+10.673*s-.03-2.3),5,4.6,fill=False,lw=1,edgecolor='navy'))
fig.savefig('upslice.png',dpi=95)
