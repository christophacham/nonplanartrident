from one import *
from show74 import show,cols,Image
from PIL import ImageDraw,ImageFont
def meshfix(m):
 m.merge_vertices(digits_vertex=5);m.update_faces(m.nondegenerate_faces(height=.0000001));m.update_faces(m.unique_faces());m.remove_unreferenced_vertices()
 if not m.is_volume:m.fill_holes()
 return m
if __name__=='__main__':
 page=Image.new('RGB',(1860,1030),'#f8f9f9');d=ImageDraw.Draw(page)
 def txt(x,y,s,f,b=0):d.text((x,y),s,font=ImageFont.truetype('/usr/share/fonts/TTF/OpenSans-'+('Bold'if b else 'SemiBold')+'.ttf',f),fill='#172f3e' if b else '#3f6471')
 txt(32,14,'DownDraft     /     One-piece socket trials',44,1)
 txt(34,81,'Same camera, original mounting holes and 35.5° downward aim. Viewed from the inside of the cover.',25)
 for i,k in enumerate('ABC'):
  x=30+i*605
  g=cq.Shape.importBrep('v76/red'+k+'.brep')
  m=meshfix(mesh(g));print(k,m.is_volume,m.body_count,flush=True)
  obj=mesh(cq.Shape.importBrep('v76/'+k+'.brep'))
  pickle.dump((m,obj),open('v76/'+k+'.pkl','wb'))
  cols['Plate']='e33a24'
  for j,(t,o,w)in enumerate([([0,-19,13],[37,90,-39],28),([0,-20,14],[61,83,35],28)]):
   p,_=show({'Plate':m},np.add(t,o),np.array(t),w,790,440,4)
   page.paste(p.resize((585,326),Image.Resampling.LANCZOS),(x,196+339*j))
  txt(x,143,['A    Bonded sleeve','B    Open saddle','C    Integral snap fit'][i],31,1)
  for j,s in enumerate([['Smooth closed barrel.','Feed the lead through first.','Removal requires releasing the bond.'],['Drop the camera in from above.','Wiring stays accessible.','Limited positive axial retention.'],['Lay the lead into the slot.','Spring fingers engage the lens collar.','Check flex and fit on a sample.']][i]):txt(x,886+39*j,s,23)
 page.save('v76/prototypes.jpg',quality=96);page.thumbnail((1020,650));page.save('v76/options.jpg',quality=93)
