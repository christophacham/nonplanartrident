import numpy as np,matplotlib.pyplot as plt
from pathlib import Path
import sys
def draw(tag):
 f,axs=plt.subplots(4,2,figsize=(13,8.2),gridspec_kw={'width_ratios':[2.1,1]})
 m=np.load(tag+'2_mat.npy')[:180]
 def offset(x):return int((x+127)*5)
 for i,x in enumerate([-90,-60,-15,20]):
  ax=axs[i,1]
  ax.imshow(m[:,:,offset(x)],extent=(-33,23,-31,5),origin='lower',cmap='gray_r');ax.set_title('x = '+str(x),fontsize=8)
  ax=axs[i,0]
  if i<3:
   h=[-27,-15,-6][i]
   ax.imshow(m[(h+31)*5,:,:],extent=(-127,51,-33,23),origin='lower',cmap='gray_r')
  else:
   ax.imshow(m[:,170,:],extent=(-127,51,-31,5),origin='lower',cmap='gray_r')
  ax.set_xlim(-125,50)
 for ax in axs.flat:ax.tick_params(labelsize=7)
 f.tight_layout()
 plt.savefig(tag+'view.png')
if __name__=='__main__':
 for tag in sys.argv[1:]:draw(tag)
