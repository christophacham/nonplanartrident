from photo import *
def gallery(q,keys,pt,size=64,n=3):
 imgs=[]
 for j,e in enumerate(keys):
  im=R.view(q,e,np.array(pt)+offset,size,(406,365),1)
  imgs.append(im)
 montage=Image.new('RGB',(406*n,365*((len(imgs)+n-1)//n)))
 for j,im in enumerate(imgs):montage.paste(im,((j%n)*406,(j//n)*365))
 return montage
under=[[.45,-.62,-1.65],[1,.25,-1.15],[-.44,1,-1.85],[1,-.8,.5],[.6,1,.34],[-.55,1,-.69]]
def sample(pre):
 for n,k,z in [('full',None,0),('bracket',[0,8,11,14],0),('park',None,13)]:
  q=combine(z,mode='solo')
  if k:q={kk:v for kk,v in q.items() if int(kk[0])in k}
  gallery(q,under,[18,10,97],58).save(folder/(pre+n+'.png'))
if __name__=='__main__':sample('old')
