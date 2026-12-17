p=open('duo.py').read().replace('if mode==4: q=np.load(\'clips/\'+str(k)+\'_0.npz\')[\'q\']',"""if mode>=5: q=np.load('clips/'+str(k)+'_'+str({5:4,6:5,7:1,8:0,9:6}.get(mode,4))+'.npz')['q']""")
p=p.replace('118.,210.','120.44,212.44').replace('j==4','j==5')
p=p.replace('1.5,28.,245.','2.,100.,1980.').replace('2.,28.,365.','3.,88.,3050.').replace('6,63,390','6,85,1130').replace('9.9 if k!=-1 else 14.', '8 if k!=-1 else 18.').replace('190,260,430','145,260,520').replace('R+6.','R+3.').replace('R=30','R=28.5').replace('high[-10:,1]=399','high[-10:,1]=399; high[-40:-10,1]=385; low[:,0]=-386.').replace('  # Crossbow','''  for dim,sign,where in [(0,1,-380),(1,-1,380)]:
   d0=np.maximum((p[:,dim]-where)*sign,0)
   dz=np.maximum(-p[:,2]-40,0)
   rr0=np.sqrt(d0*d0+dz*dz+1.e-8);er0=np.minimum(0,rr0-5.7)
   if dim==1:er0[-7:]=0.
   e+=w2*er0@er0;gp[:,dim]+=2*w2*er0/rr0*d0*sign;gp[:,2]-=2*w2*er0/rr0*dz
  # Crossbow''')
p=p.replace('  e+=w2*outz@outz;dp[:,2]+=2*w2*outz','''  e+=w2*outz@outz;dp[:,2]+=2*w2*outz
  for dim,sign,where in [(0,1,-380),(1,-1,380)]:
   d0=np.maximum((cp[:,dim]-where)*sign,0)
   dz=np.maximum(-cp[:,2]-40,0)
   rr0=np.sqrt(d0*d0+dz*dz+1.e-8);er0=np.minimum(0,rr0-8.0)
   e+=w2*er0@er0;dp[:,dim]+=2*w2*er0/rr0*d0*sign;dp[:,2]-=2*w2*er0/rr0*dz
  v0=cp-np.minimum([-380,400,0],np.maximum([-400,380,-300],cp))
  d0=np.sqrt((v0*v0).sum(1)+1e-8)
  e0=np.minimum(0,d0-8.0);e+=w2*e0@e0;dp+=2*w2*v0*(e0/d0)[:,None]''')
open('match.py','w').write(p)
