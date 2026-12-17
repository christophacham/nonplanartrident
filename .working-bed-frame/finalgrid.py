from travel import *
def numeric():
 arms,stat,head=sets()
 obj=wrap(tm.util.concatenate([mesh(g)for n,g,c in material()if 'stud' not in n]))
 A=[wrap(m)for m in arms]
 for j,a in enumerate(A):
  gaps=[]
  for i in range(len(R)):
   pose1(obj,R[i],O[i]-[0.,0.,HH[i,j]])
   gaps.append(dist(obj,a)[0])
  np.save('final'+str(j)+'.npy',gaps)
  print(j,min(gaps),flush=True)
 q=np.stack([np.load('final%d.npy'%j) for j in range(3)],axis=1)
 np.savetxt(out/'Arm sweep.csv',np.c_[raw[:,:4],ceilbeam,q],header='Tilt deg,Heading deg,Minimum centre lift by carriage,Maximum centre lift by carriage,Parked beam height bound,Left arm gap,Right arm gap,Rear arm gap',delimiter=',',comments='',fmt='%.4f')
if __name__=='__main__':numeric()
