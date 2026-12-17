from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
out=Path('../../outputs/R2 250/81 Screwless DownDraft')
paper='#fafbf9'
im=Image.new('RGB',(2050,1770),paper);d=ImageDraw.Draw(im)
def txt(x,y,text,size=30,b=True,c=None,a='la'):
 d.text((x,y),text,font=ImageFont.truetype('/usr/share/fonts/TTF/OpenSans-'+('Bold'if b else 'SemiBold')+'.ttf',size),fill=c or ('#142c3b'if b else '#40596a'),anchor=a)
def pic(i,x,y,w,h):
 img=Image.open('v81/hero%d.png'%i)
 im.paste(img.resize((w,h),Image.Resampling.LANCZOS),(x,y))
txt(40,23,'DownDraft   /   Screwless camera clip',52)
txt(2008,44,'81     /     PROTOTYPE',26,True,'#b23728','ra')
txt(42,110,'One printed faceplate. Two curved arms catch the camera neck just behind the LED ring.',29,False)
pic(3,43,186,663,804)
pic(0,735,186,1270,918)
txt(43,1008,'Front   /   CPAP',28)
txt(43,1058,'Existing cover screws stay in place.',25,False)
for i,x,a,s in [(1,43,'01    Open seat','The arms are part of the red print.'),(2,705,'02    Press in','Align the neck with the curved tips.'),(4,1367,'03    Installed   /   Dual 4010','Spread the tips to release the barrel.')]:
 pic(i,x,1142,638,466 if i!=4 else 422)
 txt(x,1627,a,29)
 txt(x,1673,s,25,False)
txt(43,1730,'CAD prototype    /    Estimated barrel geometry    /    Clip strength, heat resistance and high-speed retention are untested.',22,False)
im.save(out/'Integral clip.jpg',quality=97,subsampling=0)
im.thumbnail((950,900));im.save('v81/sheet.jpg',quality=96)
