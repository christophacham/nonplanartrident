from pathlib import Path
s=Path('../demo-tests.cjs').read_text().replace('await val(),641','await val(),731').replace('>372','>365')
s=s.replace(" await btn('Show full printer')", """ await btn('Show peak tilt').click();assert.equal(await val(),381);
 const stamp=p.getByText('35.0° tilt',{exact:false}).first();
 await stamp.waitFor();await p.screenshot({path:'peak.png'});
 const shape=name=>p.getByRole('group',{name:'Choose a print'}).getByRole('button',{name});
 await shape(/Wave tube/).click();await btn('Show peak tilt').click();await p.getByText('25.5° tilt',{exact:false}).first().waitFor();assert(p.url().includes('model=tube'));
 await btn('Show finished sculpture').click();assert.equal(await val(),641);
 await shape(/Twist bloom/).click();await btn('Show finished sculpture').click();assert.equal(await val(),731);assert(p.url().includes('model=bloom'));
 await p.waitForTimeout(240);await p.screenshot({path:'complete.png'});
 await btn('Show full printer')""")
s=s.replace('const r=input.parentElement.parentElement;',"""const r=input.parentElement.parentElement;
  const cards=document.querySelector('[aria-label="Choose a print"]');
  if(box(cards).width+1<cards.scrollWidth)console.log('cards overflow');
  const clip=document.querySelector('[aria-label="Jump to print stage"]');
  if(clip&&box(clip).left<box(clip.previousElementSibling).right)console.log('bar collision');""")
s=s.replace("if(result.overlap", """if(width===320||width===390||width===859)await p.screenshot({path:'width'+width+'.png'});
  if(result.overlap""")
s=s.replace("console.log('browser issues'", """await btn('Show peak tilt').click();
 await btn('Play print').click();await p.waitForTimeout(230);await shape(/Wave tube/).click();await p.waitForTimeout(280);assert((await val())>372);await btn('Pause print').click();
 console.log('browser issues'""")
Path('web.cjs').write_text(s)
