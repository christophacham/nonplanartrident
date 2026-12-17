import matplotlib.pyplot as plt,numpy as np
from matplotlib.colors import LinearSegmentedColormap
fig=plt.figure(figsize=(12,7.5),facecolor='#f9fafb')
ink='#202a34'
fig.text(.053,.92,'Inside the rear bed arm',size=24,weight='bold',color=ink)
fig.text(.053,.86,'H2S    /    4 wall loops    /    0.20 mm layers    /    0% sparse infill    /    ASA',size=13,color='#536572')
m=np.load('M_pkg2_mat.npy',mmap_mode='r')
pal=LinearSegmentedColormap.from_list('a',['#f9fafb','#50657b','#1e2c39'])
for j,(i,desc) in enumerate([(46,'Lower rails and load paths around the lead screw'),(106,'Guide support and triangular webs')]):
 y=.495-j*.392
 a=fig.add_axes([.048,y,.74,.35])
 a.imshow(m[i-1],origin='lower',extent=(-127,51,-38,26),cmap=pal,vmin=0,vmax=205);a.axis('off')
 fig.text(.81,y+.225,f'Layer {i}',fontsize=14,fontweight='bold',color='#bc1c25')
 fig.text(.81,y+.185,'%.1f mm'%(i*.2),fontsize=12,color='#445466')
 fig.text(.81,y+.08,'Lower rails and\nlead-screw mount' if not j else 'Guide support and\ntriangular webs',size=12,color=ink)
fig.text(.05,.052,'Dark areas trace the deposited material in the final print project. Brims are omitted.',size=11,color='#50647a')
fig.savefig('kitM/Print layers.png',dpi=118)
