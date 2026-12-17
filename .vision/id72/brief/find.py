import concurrent.futures as cf,urllib.request as u,urllib.parse as up,json
def go(topic):
 url='https://api.github.com/search/repositories?q='+up.quote(topic)
 try:
  rr=json.load(u.urlopen(url,timeout=9))
  print(topic,rr['total_count'],[r['full_name']for r in rr['items']][:14],flush=True)
 except Exception as e:print(e)
with cf.ThreadPoolExecutor(5)as t:list(t.map(go,['voron trident kinematic','trident bed plate voron','DoubleT voron','trident bed frame voron','trident funssor','Trident loadcell Voron']))
