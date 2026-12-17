from pathlib import Path
import numpy as np, csv, sys,json,os
import matplotlib
matplotlib.use('Agg')
from matplotlib import pyplot as plt
sys.path.insert(0,'cfd')
from summary import case
out=Path('../outputs/R2 250/Integrated CPAP').resolve()
src=Path.cwd()
os.chdir('cfd')
def rec(n):
 z,ui=case(n,show=False)
 a=z['sectors']
 return z,[n,z['t'],round(z['dp'],3),round(z['ring'],3),round(min(a),3),round(a[6],3),round(a[2],3),round(z['L'],2),round(z['R'],2),round(z['net'],2)]+[round(t,4) for t in a]
if sys.argv[1]=='table':
 with open(out/'Design screen.csv','w') as f:
  w=csv.writer(f)
  w.writerow(['Case','Iteration','Pressure Pa','Ring mean mps','Weakest mps','Front mps','Rear mps','Left Lpm','Right Lpm','Net out Lpm','R','RR','Back','BL','L','FL','F','FR'])
  for n in ['../../.working-cpap/cfd/M110']+['K'+j for j in 'ABCDEFHLM']+['W'+j for j in 'NPRS WXY'.replace(' ','')]+['BS','BR','BW']:
   z,row=rec(n)
   if n.startswith('..'):row[0]='V8'
   print(row[:8],flush=True); w.writerow(row)
else:
 z8,u8=case('../../.working-cpap/cfd/M110',show=False)
 z9,u9=case('BR',show=False)
 for k in ['dp','ring','L','R']: print(k,z8[k],z9[k],(z9[k]/z8[k]-1)*100)
 for k in [6,2]: print(k,z8['sectors'][k],z9['sectors'][k],(z9['sectors'][k]/z8['sectors'][k]-1)*100)
 fig=plt.figure(figsize=(12.8,6.4),facecolor='#f4f6f8')
 plt.rcParams.update({'text.color':'#132b3b','font.size':11,'xtick.color':'#526575','ytick.color':'#304550'})
 fig.text(.05,.91,'Same inlet flow, less pressure at the head',weight='bold',fontsize=21)
 fig.text(.05,.85,'110 L/min   /   Bambu 0.4 mm   /   Flat bed   /   Air speed 0.55 mm above the surface   /   Rear is up',fontsize=11,color='#425565')
 x,y=np.meshgrid(np.linspace(-14,14,281),np.linspace(-14,14,281))
 for i,(n,z,u) in enumerate([('V8   External elbows',z8,u8),('V9   Integrated sides',z9,u9)]):
  a=fig.add_axes([.05+.304*i,.26,.27,.54])
  v=np.linalg.norm(u((x,y,np.full_like(x,-.29))),axis=2)
  im=a.imshow(v,origin='lower',extent=[-14.05,14.05]*2,cmap='magma',vmin=0,vmax=16)
  for r in [2,4]:a.add_patch(plt.Circle((0,0),r,fill=False,ec='white',lw=.84,ls='--'))
  a.add_patch(plt.Circle((0,0),.65,fc='#112636',ec='white',lw=.86))
  a.set_xticks([]);a.set_yticks([])
  for s in a.spines.values():s.set_visible(False)
  fig.text(.05+.304*i,.201,n,weight='bold',fontsize=13)
  fig.text(.05+.304*i,.155,'%.2f m/s mean   ·   %.0f Pa'%(z['ring'],z['dp']),fontsize=11)
 cax=fig.add_axes([.645,.26,.011,.54]);fig.colorbar(im,cax=cax,ticks=[0,4,8,12,16]).outline.set_visible(False)
 cax.set_title('m/s',fontsize=10)
 a=fig.add_axes([.775,.225,.19,.58]);names=['Front','Rear','Left','Right'];x0=[6,2,4,0];y0=np.arange(4)
 for i,z in enumerate([z8,z9]):
  vals=np.array(z['sectors'])[x0]
  bars=a.barh(y0+(i-.5)*.3,vals,height=.25,color=['#8c9bab','#00786e'][i])
  a.bar_label(bars,fmt='%.2f',padding=4,fontsize=10)
 a.set(xlim=(0,13.0),ylim=(3.5,-.55));a.set_yticks(y0,names);a.set_facecolor('#f4f6f8');a.set_xticks([]);a.tick_params(length=0)
 for s in a.spines.values():s.set_visible(False)
 fig.text(.764,.185,'V8',color='#74879a',weight='bold');fig.text(.811,.185,'V9',color='#00786e',weight='bold');fig.text(.862,.185,'Speed in m/s',fontsize=10)
 fig.text(.05,.06,'The dashed ring is 2–4 mm from the nozzle. Pressure is at the head inlet. OpenFOAM estimates exclude the hose, fan curve and heat transfer.',color='#536675',fontsize=10)
 fig.savefig(out/'Flow comparison.png',dpi=160);fig.savefig(src/'reviewflow.png',dpi=80)
