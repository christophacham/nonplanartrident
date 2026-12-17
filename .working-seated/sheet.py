from pathlib import Path
import numpy as np,json,sys,csv,shutil,math,subprocess,base64,gzip
lib=Path('../.working-wire-sources');base=Path('kit');src=base/'Source'
info=json.load(open(src/'Controls.json'));planned=json.load(open(src/'view.json'))
wires={o['id']:o for o in info['routes']};rows=planned+json.load(open(lib/'extra.json'));allrows={o['id']:o for o in rows}
active=[];ties=[];route=[];legs=[];guide=[];gaplist=[];reg={k:[] for k in allrows}
def writecsv(name,header,rows):
 with (base/name).open('w',encoding='utf-8-sig',newline='')as f:
  c=csv.writer(f);c.writerow(header);c.writerows(rows)
def lin(k):
 p=np.array(allrows[k]['points']);s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))];return p,s
def at(k,d):
 p,s=lin(k);return np.array([np.interp(d,s,col) for col in p.T]).T
def follow(k,axis,val):
 p,s=lin(k);pos=np.nonzero((p[1:,axis]-val)*(p[:-1,axis]-val)<=0)[0][0]
 a,b=p[pos:pos+2,axis];return float(s[pos]+(val-a)/(b-a)*(s[pos+1]-s[pos]))
T={}
for q in info['ties']:
 i=q['i'];x,y,angle=info['webs'][i][:3]
 T['HX%03d'%i]=('Deck hex',[-195-x,195+y,-504.3],q['w'],'Thread through both sides of the same web before mounting electronics.',2.8)
for k,y in [('TD130',130),('TD276',276),('TLF1',246),('TLF2',158)]:
 keys=(['D01','D02','D03','D04','D12']+(['C01','C02']if y==276 else []))if k.startswith('TD')else ['FL1','FL2']+(['FL3','FL4']if y==158 else [])
 T[k]=('Deck bridge',[-203 if k.startswith('TD')else -342,y,-510],{b:follow(b,1,y) for b in keys},'Thread under the molded bridge.',3.5)
for j in range(6):
 k='R'+str(j+1);z=-226.973-(j//2)*120
 keys=['M01','REFS37'] if j%2==0 else ['M02']
 T[k]=('Frame slot',[-370.3 if j%2==0 else -19.7,390.1,z],{b:follow(b,2,z) for b in keys},'Rear post through-slot. Check the return at the bottom.',2.5)
T['TU2']=('Pi rest',[-300.5,-1.65,-577.85],{'REFS52':follow('REFS52',1,-1.65)},'Use the inner 51C channel for the active USB jacket.',3.6)
for k,(g,pt,assigned,note,w) in T.items():
 for a,t in assigned.items():reg[a].append((float(t),k))
 ties.append([k,g,*np.round(pt,2),w,' '.join(assigned),note])
 label=g+' · '+' '.join(assigned)
 r=allrows[k];r['label']=label;r['group']=g
 active.append(dict(r,group='Through existing fixtures',color='#008274',marker=True,note=note+' '+str(w)+' mm strap.'))
writecsv('Tie positions.csv',['Tie ID','Feature','X mm','Y mm','Z mm','Width mm','Routes','Installation'],ties)
for k,r in allrows.items():
 if 'yellow identification' in r['label']or k in T:continue
 R=wires.get(k);p,s=lin(k)
 turns=[]
 if R:
  a=np.array(R['points']);v=np.diff(a,axis=0);D=np.linalg.norm(v,axis=1);v/=D[:,None]
  for i in range(len(v)-1):
   b=np.arccos(np.clip(-v[i]@v[i+1],-1,1))
   if .01<b<math.pi-.002:turns.append(min(R['bend'],min(D[i]*(.97 if i==0 else .43),D[i+1]*(.97 if i+2==len(v)else .43))*math.tan(b/2)))
 anchors=sorted(reg[k])
 route.append([k,r['group'],r['label'],r['color'],r['diameter'],round(s[-1],1),round(min(turns),2)if turns else '',*p[0],*p[-1],' '.join(v for _,v in anchors),'Route study' if R else 'Existing reference'])
 if R:
  for j,x in enumerate(R['points']):guide.append([k,j+1,*np.round(x,3),R['bend'],R['diameter'],r['color']])
 active.append(dict(r,group='Cable paths',color='#52647A',note=str(round(s[-1]))+' mm centerline. '+('Ties '+' · '.join(n for _,n in anchors) if anchors else 'No assigned through-tie in this revision.')))
# Continuous hand-offs across the deck plane and USB sleeve. Stop at the CAN breakout.
chains=[['M01','Z0'],['M02','Z1'],['M03','S01'],['M04','K01'],['M06','F00'],['M07','F01'],['M08','F02'],['REFS52','PU1','PU2']]
ignore={a for chain in chains for a in chain}
chains+=[[k]for k in wires if k not in ignore and not k.startswith('H')and k!='P05']
for chain in chains:
 knots=[];offset=0;pts=[];S=[];rr=[]
 for k in chain:
  p,s=lin(k)
  if len(pts):assert np.linalg.norm(p[0]-pts[-1][-1])<.1
  pts.append(p);S.append(s+offset);rr.extend([allrows[k]['diameter']/2]*len(p));knots.extend((a+offset,b)for a,b in reg[k]);offset+=s[-1]
 p=np.vstack(pts);s=np.concatenate(S);knots=sorted(knots)
 def point(t):return np.array([np.interp(t,s,q) for q in p.T]).T
 for (a,u),(b,v) in zip([(0,'Start')]+knots,knots+[(offset,'End')]):
  key=' + '.join(chain);gap=b-a
  g=point(np.linspace(a,b,1+int(np.ceil(gap))))
  typ='Between ties' if u!='Start' and v!='End' else ('No assigned tie' if not knots else 'End to tie')
  legs.append([key,u,v,round(gap,1),typ,*point((a+b)/2).round(1)])
  if gap<125 and knots:continue
  msg=f'{gap:.0f} mm along {key} from {u} to {v}. '
  zone='Rear returns' if len(chain)>1 and chain[0].startswith('M') and u in ('R5','R6','Start') and v not in ('R1','R2','R3','R4','R5','R6') else 'Other long spans'
  if not knots:zone='Untied leads';msg+='No tie assigned between the two endpoints. Check the actual terminal positions.'
  elif zone=='Rear returns': msg+='Check strain relief where this run changes sides of the deck.'
  elif 'PU1' in chain:msg+='Check both sides of the 5 V enclosure and the transition under the Octopus.'
  elif key.startswith('A'):msg+='Keep the power run independent. Confirm protection and access before routing.'
  else:msg+='Check retention along this span and at changes in direction.'
  q=point(np.linspace(a,b,max(3,round(gap/.85))))
  gaplist.append(dict(group=zone,id='G%02d'%(1+len(gaplist)),label=key+' · %d mm'%round(gap),length=round(gap,1),diameter=3.15,points=q.round(3).tolist(),color='#9b46c3' if not knots else '#db4b2b' if zone=='Rear returns' else '#df8a09',note=msg))
writecsv('Support spans.csv',['Runs','From','To','Arc length mm','Span type','Midpoint X','Midpoint Y','Midpoint Z'],sorted(legs,key=lambda v:-v[3]))
writecsv('Route schedule.csv',['ID','Circuit','Routing reference','Color','OD mm','Path mm','Min modeled bend mm','Start X','Start Y','Start Z','End X','End Y','End Z','Assigned ties','Status'],route)
writecsv('Routing points.csv',['ID','Order','X mm','Y mm','Z mm','Requested bend mm','OD mm','CAD color'],guide)
print('ties',len(ties),'routes',len(route),'review',len(gaplist),'spans',len(legs))
print('   '.join(n['label']for n in gaplist))
(src/'Inspection paths.json').write_text(json.dumps(rows))
active=sorted(active+gaplist,key=lambda o:['Rear returns','Other long spans','Untied leads','Through existing fixtures','Cable paths'].index(o['group']))
Path('review13.json').write_text(json.dumps(active))
