import json,sys,urllib.request as req,urllib.parse as par
from pathlib import Path
def dl(url,dest):
 if not Path(dest).exists():
  r=req.urlopen(req.Request(url,headers={'User-Agent':'CADmodels'}),timeout=25)
  d=r.read()
  if len(d)<50: raise IOError(str(d[:50]))
  Path(dest).write_bytes(d)
 return Path(dest).read_bytes()
def tree(n):
 data=json.loads(dl('https://api.github.com/repos/'+n+'/git/trees/main?recursive=1',n.replace('/','-')+'.json'))
 for a in data['tree']:
  if a['path'].lower().endswith(('.stp','.step','.stl','.zip','.rar','.x_t','.7z','.pdf')):print(n,a['path'],a.get('size'))
def f(n,k,d):
 a=json.loads(Path(n.replace('/','-')+'.json').read_text())
 url='https://raw.githubusercontent.com/'+n+'/'+a['sha']+'/'+par.quote(k)
 print(n, k, len(dl(url,d)),url,flush=True)
if __name__=='__main__':
 for n in sys.argv[1:]:
  try:tree(n)
  except Exception as e:print(e)
