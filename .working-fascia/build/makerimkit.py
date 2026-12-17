from pathlib import Path
s=Path('rearfinish.py').read_text().replace('rearpack','rimpack').replace('rearcheck','rimcheck').replace('afterwing','rimwing').replace('platefront','rimplatefront').replace("'routing',","'rimrouting',").replace('backlive-','rimlive-').replace('10 h 37 min, 202 g','10 h 39 min, 203 g').replace('251145','252738').replace('before-rear-down','before-wider-rim').replace('readyrear.zip','finishedrim.zip')
s=s.replace('![New opening behind', '''The flat rim extends 2 mm into the opening along the top, sides and lower wings. The center of the lower rail grows 1.6 mm to preserve access to the screen screws. Its bed contact width increases from 2.6 to 4.2 mm. The USB rest and outer profile stay in place. The two Onshape exports show a combined contact area increase from 4,882 to 6,128 mm², or 25.5%, before the brim. Actual adhesion has yet to be tested.

![Red marks the extra bed contact area](Bed%20contact.png)

![New opening behind''')
s=s.replace('The functions rearFaceDown','The function printRim controls the extra width on the print face. The functions rearFaceDown')
s=s.replace('The four 5 mm cable models cleared the exported skirt at every 0.5 mm step over 48.5 mm of rearward travel.', 'All four 5 mm lead models clear the new rim. The closest jacket lies 0.12 mm above its intended rest.')
s=s.replace('This checks access for the cable jackets. ','')
s=s[:s.index('for obsolete in ')] + s[s.index('for src in stage.iterdir():shutil.copyfile(src,out/src.name)'):]
s=s[:s.index('index=out.parent')] +s[s.index('with zipfile.ZipFile(fp) as z:'):]
Path('rimfinish.py').write_text(s)
