import requests,os,json,re,concurrent.futures as c
from html.parser import HTMLParser
class Tags(HTMLParser):
 def __init__(self):super().__init__();self.tags=[]
 def handle_starttag(self,tag,attrs):self.tags.append((tag,dict(attrs)))
urls={'rapido':'https://www.phaetus.com/products/rapido-plus-hotend-2','r2f':'https://www.phaetus.com/products/rapido-2f','rx':'https://www.phaetus.com/products/rapido-x','dhf':'https://www.phaetus.com/products/dragon-hotend-hf','goliath':'https://3dmellow.com/products/mellow-all-metal-goliath-air-water-v2-hotend','flux':'https://3dmellow.com/products/fluxheat-hotend','revo':'https://e3d-online.com/products/revo-voron-coldside-kits','ace':'https://www.trianglelab.net/products/dragon-ace%E2%84%A2-hotend','cht':'https://www.bondtech.se/product/bondtech-cht-bimetal-reprap-coated-nozzle/','chube':'https://www.lukeslabonline.com/','tz':'https://trianglelab.net/products/tz-v6-20-hotend','slice':'https://www.bondtech.se/product/mosquito-magnum-hotend/','sun':'https://3dmellow.com/products/mellow-nf-fluxheat-sunrise-v13-high-flow-direct-drive-extruder-40-mm%C2%B3-s-hotend-for-diy-fdm-3d-printer-parts'}
def get(k):
 try:
  root=k+'.html'
  if not os.path.exists(root):
   r=requests.get(urls[k],timeout=15)
   if r.status_code!=200:print(k,r.status_code,r.url,flush=True);return
   open(root,'wb').write(r.content)
  p=Tags();p.feed(open(root).read());tags=p.tags;meta={m.get('property',m.get('name')):m.get('content') for t,m in tags if t=='meta'}
  imgs=[(m.get('alt',''),m.get('src',m.get('data-src',''))) for t,m in tags if t=='img']
  links=[m.get('href','') for t,m in tags if t=='a']
  json.dump(dict(url=urls[k],images=imgs,meta=meta,links=links),open(k+'.json','w'))
  print(k,meta.get('og:title','')[:40],meta.get('og:image'),len(imgs),flush=True)
 except Exception as e:print(k,str(e)[:120])
if __name__=='__main__':
 with c.ThreadPoolExecutor(9) as t:list(t.map(get,urls))
