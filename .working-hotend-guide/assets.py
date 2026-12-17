from check import *
import shutil
def fetch(k):
 f='product_'+k
 if os.path.exists(f):return
 try:
  r=requests.get(photos[k],timeout=12)
  if r.status_code==200 and r.headers.get('content-type','').startswith('image/'):
   open(f,'wb').write(r.content);print(k,len(r.content),flush=True)
  else:print(k,r.status_code)
 except Exception as e:print(k,e)
with c.ThreadPoolExecutor(6) as t:list(t.map(fetch,photos))
shutil.copyfile('../.working-dd15/hot18/Ddetail.png','product_dhf')
