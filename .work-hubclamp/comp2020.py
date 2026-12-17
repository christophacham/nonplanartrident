from pathlib import Path
import os,json,base64,csv,math,shutil,subprocess
o=Path('options2020');d=Path(os.environ['R'])/'Y-frame hub alternatives';d.mkdir(exist_ok=True)
s=['<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="1512" height="668" viewBox="0 0 1512 668"><rect width="1512" height="668" fill="white"/>']
def txt(x,y,z,label,b=0,color='#17303f',anchor='start'):
 s.append(f'<text x="{x}" y="{y}" font-weight="{700 if b else 400}" font-size="{z}" font-family="Noto Sans" text-anchor="{anchor}" fill="{color}">{label}</text>')
def rec(x,y,w,h,c,r=0):s.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}" rx="{r}"/>')
h=Path(os.environ['HC'])
txt(40,41,17,'TRIDENT R2 250     /     CENTRE JOINT     •     20 × 20 MM EXTRUSIONS',1,'#00675c')
txt(40,93,39,'Three ways to join the same Y-frame',1)
txt(1472,89,20,'Arm angles    109.38°  /  125.31°  /  125.31°',1,'#506977','end')
items=[('Clamp','Side clamp','Machined body   ·   9 × M5','177 g','1.14 mm'),('Round90','Round blank','Ø90 × 10 mm   ·   6 × M5','168 g','2.70 mm'),('Bar','Flat bar','100 × 85 × 10 mm   ·   6 × M5','226 g','1.64 mm')]
with (d/'Model comparison.csv').open('w',newline='') as out:
 w=csv.writer(out);w.writerow(['Hub','Approximate bare mass','Clearance to rear holder','Mesh mm','External work N mm','Equivalent movement mm','Volume-weighted 99th percentile von Mises MPa','Peak von Mises MPa','Number of tetrahedra'])
 for i,(key,name,about,mass,gap) in enumerate(items):
    x=40+486*i;c='#936115' if i==0 else '#006b61' if i==1 else '#435b6a'
    rec(x,127,460,4,c)
    txt(x,171,29,name,1,c);txt(x,204,21,about)
    img=base64.b64encode((o/'Views'/(key+'.png')).read_bytes()).decode()
    rec(x,223,460,268,'#f0f4f6',4)
    s.append(f'<image x="{x}" y="227" width="460" height="260" xlink:href="data:image/png;base64,{img}"/>')
    txt(x,531,22,mass+'  bare',1);txt(x+460,531,20,gap+'  holder gap',0,'#435b6a','end')
    for a in (1.2,.95):
        ref=h/'Checks'/f'hubB-base-{a}.json' if i==0 else o/'Checks'/f'{key}-base-{a}.json'
        b=json.loads(ref.read_text())
        w.writerow([name,mass,gap,a,b['work_Nmm'],b['work_Nmm']/100,b['vm99_MPa'],b['peak_MPa'],b['tets']])
    if i:
        shutil.copy(o/'Checks'/(key+'.step'),d/(name+' - concept.step'))
rec(40,557,1432,2,'#cddcde')
txt(40,599,21,'The two blue plates use standard stock and six custom clearance holes. The gold hub also locates the sides of the extrusions.',0)
txt(40,636,19,'Views show shortened profiles. The holder gap is the nominal distance to the rear wiring holder in the level model.',0,'#435b6a')
s.append('</svg>')
(o/'compare.svg').write_text(''.join(s))
subprocess.run(['rsvg-convert',str(o/'compare.svg'),'-o',str(d/'Hub comparison.png')],check=True)
with (d/'Drill coordinates.csv').open('w',newline='') as out:
 w=csv.writer(out);w.writerow(['Concept','Datum','Arm','Distance from original hub centre mm','X right mm','Y rear mm','Nominal clearance bore mm'])
 for key,arr in [('Round blank',[(25,39)]*3),('Flat bar',[(26,53),(26,53),(25,39)])]:
    for name,theta,pair in zip(['Front left','Front right','Rear'],[215.31121344,324.68878656,90],arr):
        for r in pair:
            theta2=math.radians(theta); x,y=r*math.cos(theta2),r*math.sin(theta2)
            w.writerow([key,'Disc centre' if key=='Round blank' else 'Front left corner of plate',name,r,round(x if key=='Round blank' else x+50,4),round(y if key=='Round blank' else y+40,4),5.5])
