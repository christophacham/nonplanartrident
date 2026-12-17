from pathlib import Path
p=Path('scene39.py');s=p.read_text().replace("'Upper plate and rib',cap(),'D98924'","'Original upper plate',cap(),'536579'").replace("(5,'CPAP lip section',refs.ref('duct'),'485865')","(5,'Original left duct section',cq.Shape.importBrep(str(here/'sideR.brep')),'475769'),(5,'Original crown section',cq.Shape.importBrep(str(here/'crown.brep')),'64778A')").replace('Diagonal slide','Slide with integral contact pad')
p.write_text(s)
p=Path('fgen.py');s=p.read_text().replace('min(13,x)','min(11,x)').replace('9,16,1,3,1,1','9,11,1,3,1,2')
p.write_text(s)
p=Path('envelope.py');s=p.read_text().replace("head['striker']=mesh(d[0][1])",'').replace('slide(13)','slide(11)').replace('addSpring(13)','addSpring(11)')
s=s[:s.index('for x in [0,2,6')].replace('[18,-.15,0],[231.5,250,0]','[15,-.15,0],[234.5,250,0]').replace('[-.5,30,0],[18.5,219.85,0]','[-.5,24,0],[15.5,225.85,0]')
p.write_text(s)
