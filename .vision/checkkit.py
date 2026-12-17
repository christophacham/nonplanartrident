from pathlib import Path
import csv,io,os,subprocess,sys,yaml
from unittest.mock import patch
d=Path('../outputs/R2 250/70 Rear C - Radxa')
s=d/'Streaming'
sys.dont_write_bytecode=True
sys.path.insert(0,str(s))
import commission as c
cfg=yaml.safe_load((s/'go2rtc.example.yaml').read_text())
assert set(cfg['streams'])=={'cam_'+a for a in 'abcdef'}
assert all(cfg[k]['listen'].startswith('127.0.0.1:') for k in ['rtsp','webrtc','api'])
rows=c.read_map(s/'ports.example.txt')
def capture(args,**kwargs):
 return subprocess.CompletedProcess(args,0,stdout=f"frame={int(args[args.index('-framerate')+1])*int(args[args.index('-t')+1])}\nprogress=end\n",stderr='')
with patch.object(c.sp,'run',capture):
 assert all(c.test(item,10)[0] for item in rows.items())
with patch.object(c.sp,'run',lambda *a,**kw:subprocess.CompletedProcess(a,1,stdout='',stderr='No space left on device')):
 assert not c.test(('A',rows['A']),5)[0]
with patch.object(c.sp,'run',side_effect=subprocess.TimeoutExpired('ffmpeg',10)):
 assert not c.test(('C',rows['C']),5)[0]
print('configuration, paths, sample, underfeed and timeout logic checked')
with open(d.parent/'Internal cameras'/'Installed stations.csv') as f:r=list(csv.reader(f))
r[3]=['C',-124,386,-170,-102.78,366.00,-195.23,-.40617,-.91227,-.05291,96]
with open(d/'Stations.csv','w') as f:csv.writer(f).writerows(r)
import trimesh as tm
ss=list((d/'Print').glob('*.stl'));assert len(ss)==12
assert all(tm.load(p).is_volume for p in ss)
print('all',len(ss),'STLs pass volume validation')
