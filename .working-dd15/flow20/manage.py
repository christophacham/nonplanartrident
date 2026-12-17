from schedule import *
def stage(n):
 f=Path(n)/'flow.log'
 if not f.exists():return 0
 d=f.read_text()
 if 'End\n' in d:return 200
 import re
 steps=re.findall(r'^Time = (\d+)',d,re.M)
 return int(steps[-1]) if steps else 0
ordered=['FB','FU','FH','BB','FR','FA','FZ','FD','FC','FE','FP','FG','FS','FT']
while True:
 live=sorted(list(tasks()),key=lambda x: ordered.index(x[0]) if x[0] in ordered else 100)
 if not live:break
 for j,(tag,pid) in enumerate(live):
  try:os.kill(pid,signal.SIGCONT if j<4 else signal.SIGSTOP)
  except ProcessLookupError:pass
 s=' '.join('%s:%d'%(t,stage(t)) for t,p in live)
 print(time.strftime("%T"),s,flush=True)
 time.sleep(4)
