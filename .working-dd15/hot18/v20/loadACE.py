from repos import *
def getace(t):
 i,k=t
 for url in ['https://drive.usercontent.google.com/download?id='+i+'&export=download&confirm=t','https://drive.google.com/uc?export=download&id='+i]:
  try:
   a=dl(url,k+'.tmp')
   if a.startswith(b'ISO-10303'):Path(k+'.tmp').rename(k+'.step');print(k,len(a));return
   print(k,len(a),a[:32]);Path(k+'.tmp').unlink()
  except Exception as e:print(k,e)
with ThreadPoolExecutor(2) as T:list(T.map(getace,[('1SoXEW3PIMSx0L2-f9MUIYrNKb2-kvsgk','Ace'),('18-ZbJOLwxf86sFhlrJMJhUCrqMlBXYUV','Mze')]))
