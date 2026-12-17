from pathlib import Path
p=Path('fgen.py');s=p.read_text().replace('[11,12,1,3,1,2]','[11,14,1,3,1,2]').replace("p[1] == -3.56 && p[3] == -17.575","p[1] == -3.95 && p[3] == -16.9").replace('p[1] == -3.56 && p[3] == -10.4','p[1] == -3.95 && p[3] == -10.4');p.write_text(s)
p=Path('viewm3.py');s=p.read_text().replace('b=button();k=slim_insert()','b=contactScrew();k=contactInsert()').replace('M3 × 20 button head · 2 mm hex','M3 × 20 socket head · 2.5 mm hex').replace('Ø4 × 4 mm brass insert · 12.45 mm exposed','M3×5×4 insert · 12.45 mm exposed').replace('33.56,27.20,94.45','33.95,26.70,94.45').replace('Top-down M3 contact screw','Top-down M3 screw with a Voron heat set');p.write_text(s)
p=Path('validate24.py');s=p.read_text().replace("if 'guide ' in n or 'stud' in n or 'pin clamp' in n:","if n in ['guide 1','guide 2','spring stud','moving stud']:").replace('1.17,54','1.46,54').replace("for h in [0.,5.5,11.]:","""for h in [0.,11.]:
 adj=ff+[(n,v.translate(tuple(slide(h))),co)for n,v,co in mm]
 tip=cyl((nx+h,cy,top+h+3.01),Z,1.47,64)
 print('axial drive',h,[n for n,v,c in adj if nearby(v,tip) and v.intersect(tip).Volume()>1.e-4])
for h in [0.,5.5,11.]:""")
p.write_text(s)
