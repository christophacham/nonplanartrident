from previewrender import *
print(tip,D,P,norm(P),norm(np.array([[0,1,0],[1,0,0]])))
for n,m in installed().items():
 if n in ['31_54','31_55','Red faceplate']:print(n,m.bounds)
eye=P-.055*D;T=tip+[0,-1,-.20]
d=norm(T-eye);u=norm(np.cross(d,[0,0,1]));v=np.cross(u,d);print(eye,T,d,u,v)
