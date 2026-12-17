from pview import *
def frontView():
 img=Image.new('RGB',(1878,1390),'#f1f5f6');d=ImageDraw.Draw(img)
 put(d,43,19,'When the part gets taller',47,True)
 put(d,44,91,'Rear camera 73    /    CPAP     /     120 × 120 × 100 mm test block     /     77° horizontal field',25)
 movebed(-92.4,True,False)
 exec(Path("renderprint.py").read_text().split('vv=[];ff=[];off=0')[1].split('ray.D=D')[0].replace('for axis,','vv=[];ff=[];off=0\nfor axis,'),globals())
 ss=src.replace('213.4','305.8').replace('  diff=np.maximum','  if k=="object":\n   rgb[(abs(pts[:,2]+205.8)>.01)&((pts[:,2]+305.8)%10<.55)]*=.81\n  diff=np.maximum')
 exec('def render('+ss,vars(ray))
 for i,(k,xy,title) in enumerate([('73',[125,125],'73   /   Rear face and nozzle'),('73',[250,250],'73   /   Near-right limit outside this frame'),('E',[125,125],'E   /   Existing low front view'),('F',[125,125],'F   /   Existing overview')]):
  ray.init(np.array(xy));ray.scene.pop('moving')
  x=43+i%2*914;y=155+i//2*568
  c=lens() if k=='73' else cam(*setup[k])
  img.paste(shot(c,880,495), (x,y));put(d,x+2,y+502,title,25,True)
 put(d,44,1286,'73 is a layer inspection camera. A tall print can extend below its frame. Use F for shape and overall progress.',23)
 put(d,44,1326,'Synthetic views of a simple block. Actual focus, distortion, motion blur and glare will affect fine detail.',22)
 save(img,'Print comparison.jpg','pblock')
proof();study();frontView()
