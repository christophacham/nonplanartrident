from pathlib import Path
o=Path('../outputs/R2 250')
s=(o/'39F Fixed stop/39F.py').read_text()
s=s.replace('seat=4.65','seat=5.0').replace('2.75,13','1.7,13').replace('5.2,7','3.3,7').replace('5.2,5.68','3.3,3.78').replace('3.10,2.75','2.05,1.70').replace('4.75,2.75','2.75,3.0').replace('fillet(1.88)','fillet(.17)').replace('6/sqrt','5/sqrt').replace('seat-10,z,2.50','seat-10,z,1.49')
s=s[:s.index(' profile=')]+""" return cq.Shape.importBrep(str(out/'R2-M3.brep')).translate((195.000299855,-275.8,233.35)).rotate((0,0,0),(0,1,0),90).rotate((0,0,0),(1,0,0),90).translate((0,0,z))
"""+s[s.index('def components'):]
s=s.replace('39F B','39F M3').replace('M5 x 10 BHCS','M3 x 10 SHCS').replace('M5 slot 6 nut reference','M3 drop-in T-nut slot 6')
Path('hook/39F.py').write_text(s)
s=Path('../.work-braid/make.py').read_text().replace("out=Path('../outputs/R2 250/42B Braided umbilical')","out=Path('../.work-m3/saddle')").replace('2.7,10,(17','1.70,10,(17').replace('2.45,10,(-140','1.49,10,(-140').replace('4.65,2.75,(-140.6,368.25','2.75,3,(-140.6,368').replace('3.4641','2.88675').replace('M5 x 10 BHCS','M3 x 10 SHCS')
s=s[:s.index('nut=cq.')]+"""nut=cq.Shape.importBrep('../.working-bed-frame/r7328.brep').translate((195.000299855,-275.8,233.35)).rotate((0,0,0),(0,0,1),90).rotate((0,0,0),(1,0,0),90).translate((-140.6,376,-160))
add('03 M3 slot 6 drop-in T-nut',nut,'919aa2')
"""+s[s.index('for j,deg'):]
Path('saddle/make.py').write_text(s.replace("g.exportBrep(str(i)+'.brep')","g.exportBrep(str(out/(str(i)+'.brep')))"))
