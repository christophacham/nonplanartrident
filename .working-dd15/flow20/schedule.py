import os,signal,sys,time
from pathlib import Path
def tasks():
 for p in Path('/proc').glob('[0-9]*'):
  try:
   if (p/'comm').read_text().strip()=='simpleFoam':
    f=(p/'cwd').resolve()
    if f.parent==Path.cwd():yield f.name,int(p.name)
  except (OSError,PermissionError):pass
if __name__=='__main__':
 for tag,pid in list(tasks()):
  print(tag,pid)
  os.kill(pid,signal.SIGCONT if tag in sys.argv[1:] or len(sys.argv)==1 else signal.SIGSTOP)
