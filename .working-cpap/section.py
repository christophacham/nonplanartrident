from plots import *
fig,A=plt.subplots(2,3,figsize=(11,7))
for row in range(2):
 for j in range(3):
  ax=A[row,j]
  if row==0:
   z=[80,98,131][j]
   for k,col in [(56,'#8729dc'),(35,'#008888'),(34,'#80aabb'),(50,'r'),(4,'#004afa'),(44,'#df4920'),(str(old/'hot18/stock55'),'#000')]:
    slice(ax,M(k),2,z,0,1,col)
   sty(ax,(-45,45,-35,69));ax.set_title(str(z))
  else:
   z=[0,15,22][j]
   for k,col in [(56,'#8729dc'),(35,'#008888'),(50,'r'),(4,'#004afa'),(44,'#df4920'),(str(old/'hot18/stock55'),'#000')]:
    slice(ax,M(k),0,z,1,2,col)
   sty(ax,(-28,81,64,172));ax.set_title('X '+str(z))
plt.tight_layout();plt.savefig('cut.png',dpi=100)
