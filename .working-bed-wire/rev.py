from pathlib import Path
p=Path('base.py');s=p.read_text().replace('(-234,282,-313.8),(-248,287,-310.2),(-263,287,-309.5),(-274,277.55,-308.2)','(-233,282,-314.45),(-246,281,-322.9),(-264,279,-322.9),(-272,277.55,-320.5),(-278,277.55,-308.2)')
p.write_text(s)
p=Path('build.py');s=p.read_text().replace('(-272.34,373.10),(-269.62,375.15),(-269.40,371.73)','(-269.40,371.73),(-269.62,375.15),(-272.34,373.10)').replace("  p=box((x-7.05,359.1,z-1.25),(x+7.05,back,z+1.25),3.8)","  p=cq.Workplane(obj=box((x-6.96,358.9,z-1.25),(x+6.96,back,z+1.25))).edges('|Z and <Y').fillet(3.8).edges('|Z and >Y').fillet(.5).val()").replace("  u=box((x-6.15,359.95,z-2),(x+6.15,back-.85,z+2),2.95)","  u=cq.Workplane(obj=box((x-6.11,359.75,z-2),(x+6.11,back-.85,z+2))).edges('|Z and <Y').fillet(2.95).edges('|Z and >Y').fillet(.2).val()")
s=s.replace('364.15','364.05').replace('335.65','335.55')
p.write_text(s)
