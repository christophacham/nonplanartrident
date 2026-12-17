from render import *
dest=Path('studio7')
dest.mkdir(exist_ok=True)
def installed(k):
 dc=meshes('r7',k)
 name,v,f,c=pickle.load(open(Path('r7')/(k+'rail.pkl'),'rb'))
 m=tm.Trimesh(v,f);m.vcolor='525b64';dc[k+name]=m
 return dc
def look(k):
 return {'C':np.array([.38,-1,.28]),'G':np.array([-.31,-1,.19]),'E':np.array([1,.22,.28]),'F':np.array([-1,.24,.32])}[k]
def portrait(k,W=635,H=495,spp=8):
 return snap(installed(k),look(k),W,H,spp,1.17)
def groups():
 im=Image.new('RGB',(1270,990))
 for j,k in enumerate('CEFG'):
  px=portrait(k)
  im.paste(px,(635*(j%2),495*(j//2)));im.save('studio7/install.png')
if __name__=='__main__':
 if len(sys.argv)==1:groups()
 else:
  for k in 'CEFG':
   px=portrait(k,1440,1100,64);px.save(dest/(k+'m.png'))
   px=see('r7',k,'a',.14,.49,1420,1000,64);px.save(dest/(k+'a.png'))
