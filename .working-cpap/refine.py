from pathlib import Path
s=Path('wire.py').read_text().split("if __name__")[0]
s=s.replace(" tree=cKDTree(cloud)"," tree=cKDTree(cloud)\n headcloud=cKDTree(np.load('bound.npy')+origin)\n hosecloud=cKDTree(p)")
s=s.replace('  lo=np.tile','''  for tt,mind in [(headcloud,5.),(hosecloud,14.55)]:
   dd,jj=tt.query(q)
   m=np.maximum(0,mind-dd)
   en+=h*(m@m);w-=2*h*(q-tt.data[jj])*(m/(dd+1e-8))[:,None]
  lo=np.tile''')
s=s.replace('135,210','215,320')
s+="""
if __name__=='__main__':
 prev=np.load('wires.npz')
 ctrl=prev['ctrl'].copy()
 st=prev['st'].copy()
 for k in np.where((st[:,2]<.65)|(np.arange(121)==7))[0]:
  ctrl[k],st[k]=run((a['xy'][k],a['ctrl'][k]))
  print(k,st[k],flush=True)
 np.savez('finalwire.npz',xy=a['xy'],ctrl=ctrl,st=st)
 print(st.min(0),st.max(0))
"""
Path('wire2.py').write_text(s)
