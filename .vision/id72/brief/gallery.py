exec(open('see.py').read().split('jobs=[]')[0])
jobs=[]
for tag in ['fun','piezo']:
 s=open(tag+'.html').read()
 for j,q in enumerate(list(dict.fromkeys(re.findall(r'//ueeshop.ly200-cdn.com/[^"\s<>]*?products/[^"\s<>]*?\.jpg',s)))[:8]):
  if ('2411/25' in q or '2510/10' in q):jobs.append(('gallery'+tag+str(j)+'.jpg','https:'+q))
with concurrent.futures.ThreadPoolExecutor(6)as ex:list(ex.map(fetch,jobs))
