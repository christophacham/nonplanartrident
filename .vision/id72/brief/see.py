import re,urllib.request as u,concurrent.futures
from PIL import Image
def fetch(item):
 fn,url=item
 try:
  v=u.urlopen(url,timeout=13).read()
  open(fn,'wb').write(v)
  print(fn,len(v),Image.open(fn).size,flush=True)
 except Exception as e:print(fn,e)
jobs=[]
for tag in ['fun','piezo']:
 s=open(tag+'.html').read()
 for j,q in enumerate(list(dict.fromkeys(re.findall(r'https://ae01.alicdn.com/[^"\s<>]*?\.(?:png|jpg)',s)))[:5]):
  jobs.append((tag+str(j)+'.jpg',q))
with concurrent.futures.ThreadPoolExecutor(7)as ex:list(ex.map(fetch,jobs))
