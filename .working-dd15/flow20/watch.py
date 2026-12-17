from footprint import *
import subprocess,time
done=set()
for _ in range(600):
 for path in list(Path('.').glob('??/flow.log')):
  n=path.parent.name
  if n in done:continue
  f=path.read_text()
  if 'End\n' in f:
   done.add(n);continue
  times=re.findall('^Time = ([0-9]+)',f,re.M)
  if not times:continue
  curr=int(times[-1])
  if curr<91:continue
  t=30*((curr-1)//30)
  if t not in (90,120) or curr>t+8:continue
  a=Case(n,t);b=Case(n,t-30)
  u=a.ring();v=b.ring()
  good=abs(u.mean()/v.mean()-1)<.005 and abs(u-v).max()<.07 and abs(a.error)<.0003 and abs(a.q.sum()/b.q.sum()-1)<.002
  if good:
   print(n,t,'stable',round(u.mean(),3),round(u[6],3),np.round(u-v,3),flush=True)
   done.add(n)
   subprocess.run(['podman','exec','dd20-fan-test','python','-c',f'from schedule import *;[os.kill(p,signal.SIGTERM) for n,p in tasks() if n=={n!r}]'])
 if Path('stopwatch').exists():break
 time.sleep(2)
