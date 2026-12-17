import urllib.request as req,urllib.parse as p,json,zipfile,concurrent.futures
from pathlib import Path
def get(args):
 repo,name=args
 z=json.load(open(repo.split('/')[-1]+'.json'))
 path=next(v['path']for v in z['tree']if v['path'].endswith('Toolchanger.step.zip') and v['path'].startswith('CAD/'))
 url='https://raw.githubusercontent.com/'+repo+'/'+z['sha']+'/'+p.quote(path)
 print(url)
 b=req.urlopen(url).read()
 out=name+'.zip';Path(out).write_bytes(b)
 with zipfile.ZipFile(out)as i:
  print(i.namelist()[:6],flush=True)
  for info in i.infolist():
   if not info.filename.startswith('__') and info.filename.lower().endswith(('step','stp')):
    Path(name+'.step').write_bytes(i.read(info))
with concurrent.futures.ThreadPoolExecutor(2)as pool:list(pool.map(get,[('rilmar/chimera-toolchanger','chimera')]))
