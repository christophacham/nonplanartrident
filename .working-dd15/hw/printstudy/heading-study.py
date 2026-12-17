from validate import *
import validate,csv
path=Path(os.environ['ROOT'])/'outputs'/'Trident R2 NP - Wave tube'
with (path/'Tilt study.csv').open('w') as f:
 w=csv.writer(f)
 w.writerow(['Heading downhill deg from +X toward rear','Centered Bambu at 0.3 mm - first hit deg','Contact pair','Centered Bambu at 25 mm - first hit deg','Contact pair','Mid stroke without part - first hit deg','Contact pair'])
 for d in range(0,360,1):
  row=[d]
  for z in [.3,25,None]:
   validate.plateH=45.7+(z or 0)
   scan=hits if z is None else printat
   a,b=0.,41.
   for t in np.arange(13 if z==.3 else 22 if z==25 else 30,41.1,0.5):
    if scan(t,d):
     a,b=t-.5,t
     break
   for _ in range(12):
    m=(a+b)/2
    if scan(m,d):b=m
    else:a=m
   hit=scan(b,d)
   row.extend([round(b,2) if hit else '', ' + '.join([dict(plate0='Heater and front left holder',plate1='Heater and front right holder',plate2='Plate and rear holder',ball2='Rear ball and holder',post0='Front left post and holder',post1='Front right post and holder',post2='Rear post and holder',tool='DownDraft and bed').get(a,a.replace('bed-beam','Plate and X beam')) for a in hit])])
  w.writerow(row)
print('complete')
