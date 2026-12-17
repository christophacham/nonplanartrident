exec(open('illum/clipstudy/compare.py').read().split('rows=[]\nfor head in')[0])
keys=['front','left','right','lowsL200','lowsR200','lowsL350','lowsR350','tailL','tailR']
ls,ns=qbars(keys,9,2)
rows=[]
for head in ('cpap','4010'):
 calc(head,1)
 h=np.load('illum/clipstudy/compare1'+head+'.npz');v=h['stats'];n=h['n']
 for name,ix in [('Upper only',[0,1,2]),('Upper + 200 mm',[0,1,2,3,4]),('Upper + 350 mm',[0,1,2,5,6]),('Upper + 200 mm + rear pair',[0,1,2,3,4,7,8]),('Upper + 350 mm + rear pair',[0,1,2,5,6,7,8])]:
  w=v[:,ix];b=(w>.00001).sum(1)
  rear=n[:,1]>.9
  row=[head,name,round(100*(b>=2).mean(),2),round(100*(b[:,rear]>=2).mean(),2),round(100*((b[:,rear]>0).mean()),2)]
  print(*row,flush=True);rows.append(row)
with open('illum/clipstudy/block.csv','w') as f:
 w=csv.writer(f);w.writerow(['Head','Configuration','All five faces two or more %','Rear two or more %','Rear one or more %']);w.writerows(rows)
