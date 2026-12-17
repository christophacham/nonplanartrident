from pathlib import Path
import numpy as np,shutil, csv,os
dst=Path('../outputs/R2 250/MultiHead Zero')
root=dst/'Source'
for f in Path('output').glob('*'):shutil.copyfile(f,dst/f.name)
# Keep the mechanical source standalone.
for f in ['geo.py','basecheck.py','exportm.py','armfinal','finalfit4','lastrecord4','wagolog']:shutil.copyfile(f,root/f)
for file in ['record','release.py','ties.py','lay.py','opt.py','checkmm.py','finalreach.py','tip.py','verify.py']:(root/file).unlink(missing_ok=True)
s=Path('verify.py').read_text()
a='from geo import *\n'+s[s.index('def zipband'):s.index('def aswire')]+"""
def rebuild():
 out=Path('Rebuilt')
 out.mkdir(exist_ok=True)
 a=list(assembly())+added()
 export(a,'29M MultiHead Zero',out/'29M MultiHead Zero.step')
 for n,g in [('G rail adapter',side().rotate((0,0,0),(0,1,0),90)),('Twin lead stay',support())]:
  g=g.translate(tuple(-bounds(g).mean(0)*[1,1,0]-bounds(g)[0]*[0,0,1]))
  g.exportStl(str(out/(n+'.stl')),.009,.1,relative=False)
if __name__=='__main__':rebuild()
"""
(root/'rebuild.py').write_text(a)
gg=np.minimum(np.load('mmgaps.npy'),np.load('keyed.npy'))
print('final',gg.min(),gg[5371],gg[6751],gg.argmin())
np.savetxt(dst/'Rear arm gaps.csv',np.c_[np.r_[0,np.repeat(np.arange(1,31),360)],np.r_[0,np.tile(np.arange(360),30)],gg],delimiter=',',header='Tilt deg,Heading deg,Conservative rear gap mm',fmt='%.4f',comments='')
