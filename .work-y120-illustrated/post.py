from lxml import etree as et
import zipfile,json,os
from pathlib import Path
from collections import defaultdict
main='http://schemas.openxmlformats.org/spreadsheetml/2006/main'
r='http://schemas.openxmlformats.org/officeDocument/2006/relationships'
p='http://schemas.openxmlformats.org/package/2006/relationships'
def xml(a):return et.tostring(a,encoding='UTF-8',xml_declaration=True)
src=zipfile.ZipFile('base.xlsx'); data={x:src.read(x)for x in src.namelist()};src.close()
links=json.loads(Path('links.json').read_text())
for i in range(1,9):
 key=f'xl/worksheets/sheet{i}.xml'
 doc=et.fromstring(data[key]);rk=f'xl/worksheets/_rels/sheet{i}.xml.rels'
 rel=et.fromstring(data[rk]) if rk in data else et.Element('{%s}Relationships'%p,nsmap={None:p})
 href=et.Element('{%s}hyperlinks'%main,nsmap={'r':r})
 for j,(idx,ref,url)in enumerate(links):
    if idx!=i:continue
    elem=et.SubElement(href,'{%s}hyperlink'%main,ref=ref)
    if url.startswith('#'):elem.set('location',url[1:])
    else:
        uid='rIdSource'+str(j)
        elem.set('{%s}id'%r,uid);et.SubElement(rel,'{%s}Relationship'%p,Id=uid,Type=r+'/hyperlink',Target=url,TargetMode='External')
 if len(href):doc.insert(doc.index(doc.find('{*}pageMargins')),href)
 if len(rel):data[rk]=xml(rel)
 for a in doc.findall('.//{*}col'):
    if int(a.get('min'))>1:a.set('width',str(round(float(a.get('width'))*1.215,3)))
 if i in (2,3):
    pane=doc.find('.//{*}pane');pane.set('xSplit','4');pane.set('topLeftCell','E9');pane.set('activePane','bottomRight')
 data[key]=xml(doc)
with zipfile.ZipFile(os.environ['FILE'],'w',zipfile.ZIP_DEFLATED)as f:
 for k,b in data.items():f.writestr(k,b)
