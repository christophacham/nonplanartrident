from concurrent.futures import ThreadPoolExecutor
import urllib.request as u,json,re
def tree(name):
 try:
  data=json.load(u.urlopen('https://api.github.com/repos/3DPrintingMods/'+name+'/git/trees/HEAD?recursive=1',timeout=15));json.dump(data,open(name+'.json','w'))
  paths=[x['path'] for x in data['tree'] if re.search(r'kinem|bed|plate|trident|dxf|\.st[e]?p$|\.f3d',x['path'],re.I)]
  print(name,len(data['tree']),[(x['path'],x.get('size'))for x in data['tree']if 'bed' in x['path'].lower() or 'kinem' in x['path'].lower()][:24],paths[:12],flush=True)
 except Exception as e: print(name,e)
with ThreadPoolExecutor(6) as pool:list(pool.map(tree,['Voron','VoronAluminumX','VoronTrident-AluminumG','VoronTrident-BeltedZ','VoronTrident-Sidepack']))
