from gap_estimate import estimate
import csv
with open('Magnet model.csv','w') as f:
 w=csv.writer(f); w.writerow(['Bar mm','Temp C','Gap mm','Slide inward mm','Br assumed T','Ideal sphere pull N'])
 for dim,br in [((80,10,3),1.30),((60,15,5),1.23)]:
  for temp in [20,70]:
   for dist in [2.65,2.9]:
    vals=[]
    for slide in [-11.39]+[x*.5 for x in range(-22,57)]:
     b=br*(1-.0012*(temp-20))
     n=estimate(dist,19.25+slide,dim,b)
     w.writerow(['x'.join(map(str,dim)),temp,dist,slide,round(b,5),round(float(n),5)])
     vals.append(n)
    print(dim[0],temp,dist,round(min(vals),3),round(max(vals),3))
