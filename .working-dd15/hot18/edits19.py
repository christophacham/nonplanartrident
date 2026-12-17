from pathlib import Path
s=Path('sheet.py').read_text().replace('DownDraft18','DownDraft19').replace('V18','V19').replace('DD18 - Hotend comparison.pdf','DD19 - Installed clearance.pdf').replace('Four hotends','Installed nozzle clearance').replace('Same V17 carriage, rounded cover, low heatsink fan and DD13 ducts. Each hotend sits on its own mounting face.','Each teal guide is centered on the installed nozzle. The V17 carriage, front cover, low fan and DD13 ducts stay fixed.')
s=s.replace("k+'front'","k+'fr19'").replace("k+'side'","k+'rt19'")
s=s[:s.index(" img(k+'seats'")]+""" img(k+'cone19',cx,160.3,76)
 t(cx,239.2,'INSTALLED CLEARANCE    /    VIEW FROM BELOW',2.65,'B',mute,'center')
 rect(x,243,w,44,bg);h=39.2;cc=x+46.4
 img(k+'tip19',cc,245,h)
 ang=rpm[k][0][0];bare=rpm[k][1][0]
"""+s[s.index(" t(x+94,250"):]
s=s.replace('≈ ','').replace('Voron specifies a fan center 20 higher. Straight','The high front lifts the fan 20 mm. Straight').replace('The rear-facing sock overlaps the plate by 1.13.','The reversed sock overlaps the plate by 1.13 mm.')
s=s[:s.index(" ('Reading the nozzle detail'")]+""" ('Reading the guide',['Teal spokes trace the limiting slope from horizontal, measured','from a 0.75 mm radius at the nozzle tip to a 38 mm ring radius.','Read the center of each line. The visible stroke has thickness.','These static limits need a margin for actual motion.']),
 ('What stayed fixed',['The mounting frame stays fixed. Each ring follows its own tip,','including the 0.64 mm drop on Bambu. The outlet heights use','the lowest duct lips. The Rapido needs a high front for a build.','This comparison keeps the same low fan on all four heads.']),
"""+s[s.index(" ('Scope and sources'"):]
s=s.replace('See the fit notes for assumptions. No flow or thermal test.','No airflow, heat or physical clearance tests were performed.')
Path('sheet19.py').write_text(s)
Path('preview19.py').write_text(s[:s.index('logo();t(40')].replace("file=out/'DD19 - Installed clearance.pdf'","file=Path('tmp/pdfs/compact19.pdf')").replace('W,Y=594,420','W,Y=320,231')+"""
logo();t(40,17,'DownDraft 4010    /    Installed clearance',6.6,'B');t(40,24,'Static all-direction slope with the silicone sock fitted',3.7,'M',mute);t(306,18,'V19',5.2,'B',sea,'right')
for j,(k,title) in enumerate(zip('BDCR',['Bambu','Dragon HF','Chube Compact','Rapido UHF'])):
 x=13+(j%2)*150;y=31+(j//2)*98
 rect(x,y,144,93,bg)
 img(k+'cone19',x+72,y+15,80)
 t(x+6,y+10,title,5.0,'B')
 t(x+138,y+10,'%.2f°'%rpm[k][0][0],5.6,'B',sea,'right')
p.showPage();p.save()
""")
