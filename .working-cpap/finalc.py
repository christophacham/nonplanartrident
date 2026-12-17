from pathlib import Path
s=Path('wire2.py').read_text().replace('  gg=M.T@w','''  gg=M.T@w
  if h>200:
   wq=W@curve(t)
   dz,iz=hosecloud.query(wq)
   err=np.maximum(0,14.05-dz)
   en+=255*err@err
   gg-=W.T@(510*(wq-p[iz])*(err/(dz+1.e-8))[:,None])
   dz,iz=headcloud.query(wq)
   err=np.maximum(0,4.5-dz)
   en+=235*err@err
   gg-=W.T@(470*(wq-headcloud.data[iz])*(err/(dz+1.e-8))[:,None])''').replace('215,320','390,390').replace("prev=np.load('wires.npz')","prev=np.load('finalwire.npz')").replace("(st[:,2]<.65)|(np.arange(121)==7)","(st[:,2]<.65)").replace("np.savez('finalwire.npz'","np.savez('bundled.npz'")
Path('wire3.py').write_text(s)
