import os,csv,json,zipfile
from pathlib import Path
from lxml import etree as e
from decimal import Decimal
with zipfile.ZipFile(os.environ['FILE'])as z:
 assert z.testzip()==None
 sheets=e.fromstring(z.read('xl/workbook.xml')).find('{*}sheets')
 names=[a.get('name') for a in sheets]
 src=list(csv.reader(open(Path(os.environ['AR'])/'Y120 AliExpress - trial revision.csv',encoding='utf-8-sig')))[1:]
 expected=json.load(open('links.json'))
 links=[];images=0;codes=[]
 for i,name in enumerate(names,1):
    sheet=e.fromstring(z.read(f'xl/worksheets/sheet{i}.xml'))
    rel=e.fromstring(z.read(f'xl/worksheets/_rels/sheet{i}.xml.rels'))
    targets={a.get('Id'):a.get('Target')for a in rel}
    for h in sheet.findall('.//{*}hyperlink'):
        loc=h.get('location')
        if loc:assert loc.split('!')[0].strip("'")in names
        url='#'+loc if loc else targets[h.get('{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id')]
        links.append([i,h.get('ref'),url])
    if i<8:
        dr=e.fromstring(z.read(f'xl/drawings/drawing{i}.xml'))
        assert len(dr)==[1,22,9,2,1,1,2][i-1]
        images+=len(dr)
    assert not sheet.xpath('//*[local-name()="c" and @t="e"]')
    if i==2:
        for j,r in enumerate(src,9):
            def cell(col):return sheet.find('.//{*}c[@r="'+col+str(j)+'"]')
            def amt(col):return Decimal(cell(col).findtext('{*}v'))
            assert amt('I')==Decimal(r[5])and amt('H')==Decimal(r[4])and abs(amt('J')-Decimal(r[6]))<Decimal('.0001')
            assert [2,'M'+str(j),r[7]]in links
    if i in [2,3]:
        assert sheet.find('.//{*}pane').get('ySplit')=='8'
        assert sheet.find('.//{*}dataValidation') is not None
 assert sorted(links)==sorted(expected)
 print(len(names),'tabs',len(links),'verified links',images,'drawings',len(src),'verified purchase lines')
 print('External supplier links',sum('aliexpress.com' in url for i,c,url in links))
