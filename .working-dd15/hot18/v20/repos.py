import sys,os
sys.path.insert(0,'..')
from get import *
from concurrent.futures import ThreadPoolExecutor
def scan(n):
 try:
  p=n.replace('/','-')+'.json'
  if not Path(p).exists():dl('https://api.github.com/repos/'+n+'/git/trees/HEAD?recursive=1',p)
  a=json.loads(Path(p).read_text())
  txt='\n'.join(z['path']+' '+str(z.get('size')) for z in a['tree'] if z['path'].lower().endswith(('.stp','.step','.zip','.stl','.f3d','.rar','.7z','.pdf','.3mf','.sldprt','.sldasm','.x_t','.stpz')))
  Path(p+'.txt').write_text(txt);print(n,len(txt),flush=True)
 except Exception as e:print(n,e,flush=True)
if __name__=='__main__':
 with ThreadPoolExecutor(6) as T:list(T.map(scan,sys.argv[1:]))
