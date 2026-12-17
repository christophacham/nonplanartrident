from insview import *
import insview
insview.rec=[a for a in rec if not a[0].startswith("C")]
D['kit']=fitmesh();ray.static['kit']=tri(*D['kit'])
positions=[cc[2][0],[-20,386,-200],[-370,386,-200],[-7,369,-196],[-383,369,-196],[-20,380,-220],[-60,358,-198],[-305,356,-198],[-115,362,-198],[-280,360,-198],[-228,370,-199],[-195,363,-191],[-23,340,-198],[-365,331,-198],[-56,357,-184],[-321,358,-185]]
def cam(p):return (p,[-195,155.8,-213.4],96)
if __name__=='__main__':
 init(np.array([125,125]))
 m=Image.new('RGB',(4*370,4*236),'#eeeeee');draw=ImageDraw.Draw(m)
 for j,p in enumerate(positions):
  x=(j%4)*370;y=j//4*236
  img=render(cam(p),360,202)
  m.paste(img,(x,y));draw.text((x,y+202),str(j)+'   '+str(np.round(p,1)),fill='black',font=font(16))
 m.save('options.jpg',quality=90)
