from reportlab.pdfgen import canvas
from reportlab.lib.utils import ImageReader
from pathlib import Path
p=canvas.Canvas('refs.pdf',pagesize=(1120,1400))
for i,f in enumerate(sorted(Path('.').glob('product_*'))):
 x=224*(i%5);y=1400-285*(i//5)
 p.drawImage(ImageReader(str(f)),x+5,y-230,212,212,preserveAspectRatio=True,mask='auto')
 p.drawString(x+34,y-254,str(f)[8:])
p.showPage();p.save()
