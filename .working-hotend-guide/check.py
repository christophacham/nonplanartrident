from info import *
urls['chube']='https://www.lukeslabonline.com/products/chube-compact';urls['belt']='https://e3d-online.com/products/revo-belt-nozzles'
photos={"rapido":"https://www.phaetus.com/cdn/shop/files/phaetus-store-hotend-rapido-hotend-2-plus-1203166802.jpg?v=1762424050&width=1780","rx":"https://www.phaetus.com/cdn/shop/files/phaetus-store-rapido-x-hotend-with-liber-high-flow-module-1257826914.jpg?v=1789370830&width=1780","r2f":"https://www.phaetus.com/cdn/shop/files/phaetus-store-hotend-uhf-black-1-75mm-rapido-2f-1203166803.jpg?v=1762424644&width=1780","revo":"https://e3d-online.com/cdn/shop/files/REVO-VORON-COLD.jpg?v=1709127385&width=1445","belt":"https://e3d-online.com/cdn/shop/files/0400_SF_Brass_Belt.53.png?v=1710170908&width=416"}
for k in ['flux','ace','cht','tz','goliath','slice','sun']:photos[k]=json.load(open(k+'.json'))['meta']['og:image']
photos['chube']='https:'+json.load(open('chube.json'))['images'][12][1]
def head(k):
 try:
  a=requests.head(photos[k],allow_redirects=True,timeout=8)
  print(k,a.status_code,a.headers.get('content-type'),a.headers.get('content-length'),a.headers.get('cross-origin-resource-policy'),flush=True)
 except Exception as e: print(e)
if __name__=='__main__':
 json.dump(dict(photos=photos,links=urls),open('metadata.json','w'))
 with c.ThreadPoolExecutor(7) as t:list(t.map(head,photos))
