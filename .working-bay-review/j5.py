from render import *
import csv
draws[:]=[l for l in draws if l[1]!="mock"]
for t in csv.DictReader(open('../.working-full/kit/68 R2 channels.csv')):
 if t['Class']!='Mock' or not t['ID'].startswith('J5'):continue
 a=np.array([float(t[k]) for k in ['X','Y','Z']]);b=np.array([float(t[k]) for k in ['Radius','Y2','Z2']])
 m=tr.creation.box(b-a).apply_translation((a+b)*.5);draws.append([t['ID'],'mock','b086f7',m.vertices,m.faces.astype('int32')])
draws[:]=[[n,g,('b086f7' if g=='fanctl' else c),v,f]for n,g,c,v,f in draws]
draws[:]=[[n,g,c,v,f]for n,g,c,v,f in draws if g not in ['skirt','iec','wire','ties','shell','display','motors'] or (g=='wire' and n in ['A10','A20','A11','A12','A22','A21','A02','A04','A03','A33','A34','A35','A36','A31'])]
view('conflict',1110,784,[-299,329,-521],198,kind=8)
