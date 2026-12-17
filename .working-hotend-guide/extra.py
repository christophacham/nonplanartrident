import requests,urllib.parse as u,json,concurrent.futures as cf
urls={f'ldo{n}':u.parse_qs(u.urlsplit(b).query)['url'][0].split('?')[0] for n,(a,b) in enumerate(json.load(open('ldo.json'))['images']) if n in (3,4,5,6)}
urls.update({f'cht{n}':b for n,(a,b) in enumerate(json.load(open('cht.json'))['images']) if 'cht' in b.lower() and '5147' not in b.lower() and '600-A' in b and '150x' not in b and '300x' not in b})
print(urls)
def get(k):
 r=requests.get(urls[k],timeout=10)
 if r.status_code==200 and r.headers.get('content-type','').startswith('image/'):open('product_'+k,'wb').write(r.content)
json.dump(urls,open('otherimages.json','w'))
with cf.ThreadPoolExecutor(6) as t:list(t.map(get,list(urls)[:7]))
