import json,urllib.request as u, urllib.parse,concurrent.futures
def fetch(q):
 repo,sub,out=q
 try:
  url='https://raw.githubusercontent.com/3DPrintingMods/VoronTrident-'+repo+'/HEAD/'+urllib.parse.quote(sub)
  v=u.urlopen(url,timeout=32).read()
  open(out,'wb').write(v);print(out,len(v),flush=True)
 except Exception as e:print(out,e)
D=['Sidepack','BeltedZ','AluminumG'];tasks=[]
for r in D:
 f=json.load(open('VoronTrident-'+r+'.json'))
 for a in f['tree']:
  p=a['path']
  if p=='README.md':tasks.append([r,p,r+'.md'])
  if p=='images/bed.png':tasks.append([r,p,'bed.png'])
  if p.startswith('CAD/') and r!='AluminumG':
   print(r,p,a['size'])
   if p.endswith(('step','zip')):tasks.append([r,p,r+'.'+p.split('.')[-1]])
with concurrent.futures.ThreadPoolExecutor(6)as e:list(e.map(fetch,tasks))
