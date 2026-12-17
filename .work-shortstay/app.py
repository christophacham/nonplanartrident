from pathlib import Path
p=Path('motion.js');s=Path('../.work-yharness/motion.js').read_text();src="""const h=s.dz[2],bed=s.map.bed,A=v(-253,282,-312).applyMatrix4(bed),V=v(-.095,1,0).normalize(),B=lin(v(-216.444,325,-375.5+h),v(1,.095,0).normalize(),-3.95),U=v(0,1,0).transformDirection(bed),W=B.clone().sub(A);W.x=0;
 let k=(W.length()-80)/40,dx=(B.x-A.x)/40,M=A.clone().lerp(B,.5).add(v(0,-1.017+1.108*k,-15.334+19.936*k+10.54*U.z)),t=W.normalize().multiplyScalar(20+2*k).add(v(5.665-7.211*k+7.134*dx,-24.066+3.945*k,-8.137-3.067*k));
 function arc(d,num){let m=M.clone();m.x-=d;return new T.CubicBezierCurve3(A,lin(A,U,25.894+1.276*k+3.017*U.z),lin(m,t,-1),m).getPoints(num).concat(new T.CubicBezierCurve3(m,lin(m,t,1),lin(B,V,-19.244-4.493*k-16.242*dx),B).getPoints(num).slice(1))}
 let lo=0,hi=100;for(let i=0;i<14;i++){let m=(lo+hi)/2;if(length(arc(m,24))<141)lo=m;else hi=m}
 let q=arc((lo+hi)/2,24),z=-295.25+h*.5;
 const connect=p=>{let a=q[q.length-1],n=Math.ceil(a.distanceTo(p)/5);for(let j=1;j<n;j++)q.push(a.clone().lerp(p,j/n));q.push(p)};
 q.push(...new T.CubicBezierCurve3(B,lin(B,V,19),v(-248,364.05,h-369),v(-248,364.05,h-344)).getPoints(24).slice(1));
 """
s=s[:s.index('const h=s.dz')]+src+s[s.index('connect(v(-248,364.05,z))'):]
p.write_text(s)
s=Path('../.work-yharness/view.js').read_text()
s=s.replace("saddle:'Saddle'","saddle:'Zip tie'").replace('The teal sleeve runs through the gold moving saddle.','The gold tie threads through the rear fork.').replace('The saddle follows the rear support','The tie moves with the fork').replace('as the saddle','as the rear fork').replace('and the saddle.','and the tie.')
s=s[:s.index("  joint:['")] + """  joint:['Fork tie',[-216,326,-372],[-.78,-.35,-1],81,123,'A single tie through the fork','The 2.5 mm tie is shown in gold. Hide the sleeve and zip tie to see the diagonal passage.'],
  stay:['Short stay',[-236,261,-319],[-.6,-.18,-1],112,143,'44.5 mm bed-side stay','The tapered print bolts directly to the extrusion with two M5 × 12 buttons. Both sleeve ties stay on the compact tip.'],
  screws:['Rear guide',[-221,378,-350],[-1,.25,-.17],95,122,'Four recessed M3 × 10 screws','The extended rear pad covers the second pair of holes. All four screw heads sit inside the printed block.'],
"""+s[s.index("  under:['"):]
s=s.replace('Purple shows the inherited probe route.','Purple shows the revised probe route.').replace("Probe path needs revision","Probe wires above the rail").replace('The two inherited purple leads intersect the rear extrusion and stay hardware. This view reveals the route through the frame.','Purple shows the two probe leads crossing above the extrusion. The frame is translucent here. Check the real clearance before running.')
s=s.replace("if(active==='joint'&&k==='structure'&&!q.name.startsWith('Rear'))","if(['joint','screws'].includes(active)&&k==='structure'&&q.userData.motion!=='z2')").replace("if(active==='joint'&&k==='terminals'", "if(active==='stay'&&k==='structure'&&!q.name.startsWith('Rear')&&!q.name.startsWith('Stay'))q.visible=false;\n  if(active==='joint'&&k==='terminals'")
s=s.replace("if(active==='joint')p.apply","if(['joint','screws'].includes(active))p.apply").replace("if(['wire','under'].includes(active))","if(['wire','under','stay'].includes(active))").replace("joint:['structure','saddle','flex','terminals']","joint:['structure','saddle','flex'],screws:['structure','saddle','flex'],stay:['terminals','structure','local','probe','flex']").replace('mm(z+252.5)','mm(z+266.75)').replace("view('full');$('load')","view('stay');$('load')").replace("reach').onclick=()=>{stop();apply(30,295,0);view('bend')","reach').onclick=()=>{stop();view('screws')").replace('Loom stay','Compact cable stay')
Path('view.js').write_text(s)
p=Path('index.html')
s=Path('../.work-yharness/index.html').read_text().replace('Bed wiring in motion','Compact cable stay').replace('Follow the moving bed, rear saddle and fixed return down to the electronics bay.','One short bed stay and one tie through the rear fork. Drag to inspect the new cable route.').replace('Two exposed screws','Integrated tie').replace('Probe interference','Probe route').replace('Longest sampled path','Four guide screws').replace('Geometry preview only. The mounting gap and old probe path still need correction. Cable bend life and electrical suitability are unverified.','Fit preview only. Confirm the tie fit, screw seating, cable slack and minimum bend radius with the actual harness.').replace('right:8px','right:8px')
p.write_text(s)
