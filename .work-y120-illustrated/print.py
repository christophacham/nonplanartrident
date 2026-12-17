from lxml import etree as et
import zipfile,json,os,copy
from pathlib import Path
path=os.environ['FILE']
with zipfile.ZipFile(path)as z:data={x:z.read(x)for x in z.namelist()}
def xml(x):return et.tostring(x,encoding='UTF-8',xml_declaration=True)
styles=et.fromstring(data['xl/styles.xml']);fx=styles.find('{*}cellXfs');new={}
for i in range(1,9):
 key=f'xl/worksheets/sheet{i}.xml';x=et.fromstring(data[key])
 page=x.find('{*}pageSetup');page.set('paperSize','9')
 if i!=2:page.set('fitToHeight','1')
 for c in x.findall('.//{*}c'):
    q=c.get('r');num=int(q[1:])
    if (i in (4,5,6,7) and q[0]=='E' and num>=({4:44,5:30,6:33,7:39}[i])) or (i==1 and q in ['D6','F6']) or (i==8 and q[0]=='F' and 8<=num<=14):
        orig=c.get('s')
        if orig not in new:
            z=copy.deepcopy(fx[int(orig)]);a=z.find('{*}alignment');a.set('indent','1');a.set('horizontal','left');new[orig]=str(len(fx));fx.append(z)
        c.set('s',new[orig])
 data[key]=xml(x)
fx.set('count',str(len(fx)));data['xl/styles.xml']=xml(styles)
with zipfile.ZipFile(path,'w',zipfile.ZIP_DEFLATED)as z:
 for k,v in data.items():z.writestr(k,v)
