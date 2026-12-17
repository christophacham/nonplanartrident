s=open('baseline.cpp').read().replace('box(p,g,{-402,380,-300},{-380,402,0},gap,K);','box(p,g,{-402,380,-300},{-380,402,0},gap+1.15,K);').replace('double target=L-(k==0?.104:(k==1?.128:.107));','double target=L;').replace('double angle=max(0.,vn*R-ll);','double angle=max(0.,vn*R-ll);')
s=s.replace('  for(int i=0;i<N;i++){\n   double err', '''  for(int j=0;j<=N;j+=4){
   Basis &m=M[j];V vel=m.get(a.cp,m.d),acc=m.get(a.cp,m.dd);
   double speed=vel.len(); V e=vel.dir(); V b=acc-e*e.dot(acc);
   double amp=b.len(),rho=R;
   double mis=(rho*amp-speed*speed)/(speed*D);
   if(mis<=0)continue;
   E+=BW*mis*mis*.76;
   double f=1.52*BW*mis/(speed*D);V da=b.dir()*(rho*f);
   V dv=e*(-f*(2*speed+mis*D))-da*(e.dot(acc)/speed);
   m.put(a.cg,m.d,dv);m.put(a.cg,m.dd,da);
  }
  for(int i=0;i<N;i++){
   double err''')
s=s.replace('double R=k==1?15.6:14.8;', 'double R=k==1?15.6:14.8;')
s=s.replace('   if(i==3){', '''   // Keep the captured line inside the short bearing even when the cable bends right at the mouth
   for(int sign:{-1,1}){
    double d0=k==1?3.12:2.5;Sample st; st.at(r+k,x[o]*.05+sign*d0/s.d.len());
    V dp=st.p-s.p,df=dp-h.t*h.t.dot(dp);
    double err=max(0.,df.len()-(k==1?.125:.26));
    double w2=min(K*30.,w*4.);
    E+=w2*err*err;
    V dg=df.dir()*(2*w2*err);st.g+=dg;s.g-=dg;h.f-=dg*(h.t.dot(dp));
    double sg=st.back();gx[o]+=sg*.05;
    badd:;s.b.put(r[k].cg,s.b.d,s.t*(-sg*sign*d0/s.d.sq()));
   }
   if(i==3){''').replace('gx[o]=s.back()*.05','gx[o]+=s.back()*.05').replace('   for(int sign:{-1,1}){','   gx[o]=0.; for(int sign:{-1,1}){').replace('badd:;','')
open('refine.cpp','w').write(s)
