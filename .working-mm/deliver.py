from geo import *
import csv,shutil
from scipy.interpolate import CubicSpline
dest=Path('../outputs/R2 250/MultiHead Zero')
dest.mkdir(exist_ok=True)
for f in Path('output').glob('*'):shutil.copyfile(f,dest/f.name)
src=dest/'Source'
shutil.copytree(R2/'T-frame/Source',src,dirs_exist_ok=True)
for f in ['geo.py','cores.npy','basecheck.py','record','ftest','reachfinal','tiplog','bay.json','verifylog','verify.py','release.py','opt.py','checkmm.py','finalreach.py','tip.py','lay.py','ties.py','exportm.py']:
 shutil.copyfile(f,src/f)
shutil.copyfile(R2/'Source/Voron LICENSE',dest/'Voron LICENSE')
shutil.copyfile('../.working-bed-electrical/pack.npy',src/'reference-pack.npy')
# Save the analytic moving harness and its two entry points.
s=Path('../.working-bed-electrical/plan.py').read_text()
from build import lead
import build
def unit(v):return v/np.linalg.norm(v)
pack=np.load('cores.npy');pack=np.concatenate([np.load('Source-feeder.npy') if Path('Source-feeder.npy').exists()else np.load('../.working-bed-electrical/pack.npy'),pack],axis=1)
exec('def frames('+s.split('def frames(')[1].split('def sample')[0])
def pos(a,d,l):return placed(a,d,l)
with open(dest/'Probe route.csv','w',newline='')as f:
 wr=csv.writer(f);wr.writerow(['Frame','ID','Index','X mm','Y mm','Z mm','Source'])
 for j,q in enumerate(leadpts()):
  for i,pt in enumerate(q):wr.writerow(['Plate','MZ'+str(j+1),i,*pt,'Mellow to boot'])
 for j in [5,6]:
  for i,pt in enumerate(pack[:,j]):wr.writerow(['Sleeve section','MZ'+str(j-4),i,*pt.round(6),0,'Normalised length in tenths'])
 for name,a,d,l in [('Saved',15,330,0),('Level',0,0,0),('Top approach',18,270,16.64)]:
  p,v,L=frames(*pos(a,d,l))
  for j in [5,6]:
   for i,pt in enumerate(v[:,j,:]):wr.writerow([name,'MZ'+str(j-4),i,*pt.round(6),'Inside moving loom'])
   print(name,j,np.linalg.norm(np.diff(v[:,j,:],axis=0),axis=1).sum(),v[0,j].round(2),v[-1,j].round(2),flush=True)
gg=np.load('mmgaps.npy')
np.savetxt(dest/'Rear arm gaps.csv',np.c_[np.r_[0,np.repeat(np.arange(1,31),360)],np.r_[0,np.tile(np.arange(360),30)],gg],delimiter=',',header='Tilt deg,Heading deg,Gap mm',fmt='%.4f',comments='')
p=np.array([[-169.4,296.5,-267.]])
for a,d,l in [(15,330,0),(18,270,16.64),(0,0,0)]:
 r,o,h=placed(a,d,l);print(a,(p@r.T+o).round(4))
