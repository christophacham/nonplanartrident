from zoptic import *
from PIL import Image,ImageDraw
init(np.array([125,125]))
im=Image.new('RGB',(1820,1190),'#eef2f5');d=ImageDraw.Draw(im)
def text(x,y,t,n=26,b=False):
 d.text((x,y),t,font=font(n,'Bold'if b else 'SemiBold'),fill='#123045' if b else '#3c566a')
text(37,16,'ZEMNIO    /    1080p USB-C',44,True)
text(39,78,'C + E + F     •     2.4 mm manual focus     /     Short housing reference     •     Cable and retaining tape omitted',26)
cams0=[([-172,279,-205],[-109,377,-186],44),([-262,84,-208],[-365,8,-213],44),([-125,71,-210],[-25,7,-213],44)]
for j,cam in enumerate(cams0):
 shot=ray.render(cam,1152,822).resize((568,405),Image.Resampling.LANCZOS)
 x=35+j*591;im.paste(shot,(x,138));text(x,553,['C    Rear crossrail','E    Front left','F    Front right'][j],29,True)
 text(x,600,['Focus at 230 mm','Focus at 210 mm','Focus at 210 mm'][j],23)
# isolated camera and cradle on a clean background
key='C';p,R=frame(key)
allnew=pickle.load(open('zem.pkl','rb'))
def solo(records,eye,target,fov):
 insview.rec=records
 D['kit']=fitmesh();ray.scene={'kit':tri(*D['kit'])}
 return ray.render((eye,target,fov),1184,802).resize((568,385),Image.Resampling.LANCZOS)
a=[q for q in allnew if q[0].startswith('C ')]
b=[q for q in a if q[0].split()[1] not in ['Mount','Keeper','M3x8','Slot']]
im.paste(solo(b,p+R@np.array([38,22,-44]),p+R@np.array([0,0,11]),33),(35,665))
im.paste(solo([q for q in a if q[0]!='C Keeper'],p+R@np.array([-46,38,-83]),p+R@np.array([11,9,17]),41),(626,665))
a=[(k,v+R@np.array([10,0,0]) if k=='C Keeper' else v,f,c) for k,v,f,c in a]
im.paste(solo(a,p+R@np.array([42,3,97]),p+R@np.array([5,7,20]),37),(1217,665))
for j,(title,caption) in enumerate([('Camera reference','15 × 15 mm body, nominal 22 mm depth'),('Printed cradle','The lens ring stays accessible.'),('Slide-in retainer','Partially withdrawn to show the cable slot.')]):
 x=35+591*j;text(x,1066,title,29,True);text(x,1115,caption,22)
im.save(out/'Mounts.jpg',quality=96)
im.thumbnail((1060,760));im.save('zm.jpg',quality=93)
