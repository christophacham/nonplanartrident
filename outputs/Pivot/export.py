from test import *
colors=dict(navy='#254463',steel='#c6d4dc',gold='#e89d3d',rust='#973e37',dark='#303a48',teal='#18988d',slate='#637385',alu='#acbac6')
def clr(s):return cq.Color(*[int(colors[s][i:i+2],16)/255 for i in (1,3,5)])
def printer(g):return move(g,(-195,155.8,-362.45)).rotate((0,0,0),(1,0,0),90)
def posed(L,a,d,level=LEVEL):
 r,o,z,s=[u[0] for u in solve(P,D,[a],[d])]
 o[2]+=level
 arr=[]
 for u,g,c in L[0]:arr.append(('Bed '+u,rotate3(g,r,o),c))
 for k in range(3):
  for u,g,c in L[k+1]:arr.append((LABELS[k]+' '+u,move(g,(0,0,z[k]+level)),c))
  for u,g,c in L[4]:arr.append((LABELS[k]+' '+u,rotate3(spin(g,D[k]),r,(*P[k],z[k]+level)),c))
 return arr
def assembly(arr,name,cnv=False):
 A=cq.Assembly(name=name)
 for i,(n,g,c) in enumerate(arr):
  A.add(printer(g) if cnv else g,name='%03d '%(i+1)+n,color=clr(c))
 A.export(name+'.step',mode='default',write_pcurves=False)
 print(name,len(arr),flush=True)
if __name__=='__main__':
 L=group()
 for i in range(3):print(i,'arm mass g',L[1+i][0][1].Volume()*.0027)
 for i,n in enumerate(['Ball stud','Guide block envelope']):cq.exporters.export(L[4][i][1],'Parts/'+n+'.step')
 cq.exporters.export(L[0][10][1],'Parts/Bed carrier.step')
 for j,s in enumerate(cap()):cq.exporters.export(s,'Parts/Keeper '+str(j+1)+'.step')
 for i in (0,2):cq.exporters.export(rail(i),'Parts/Guide %d.step'%(ENDS[i][1]-ENDS[i][0]))
 cq.exporters.export(move(pad(0),(120.,85.,-40)),'Parts/Standoff.step')
 assembly(posed(L,0,0),'Captured bed - level')
 assembly(posed(L,30,90),'Captured bed - 30 deg rear low')
 assembly(posed(L,15,330),'NP250 - Captured pivots',True)
