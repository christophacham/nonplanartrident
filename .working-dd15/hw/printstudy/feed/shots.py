s=open('test.cjs').read().split(' await p.goto')[0]
s+="""
 await p.goto('http://127.0.0.1:4185/hardware/?view=print&feed=1&model=tube');
 await shot('tube-spool');
 await slider.press('Home');await shot('tube-home');
 await btn('Show peak tilt').click();await shot('tube-peak');
 await slider.press('End');await shot('tube-end');
 await p.getByRole('group',{name:'Choose a print'}).getByRole('button',{name:/Twist bloom/}).click();
 await btn('Show peak tilt').click();await shot('flower-peak');
 await slider.press('End'); await shot('flower-end');
 await btn('Show finished sculpture').click();await shot('flower-fin');
 await btn('Show full printer').click();await shot('normal-full');
 await btn('Tilt').click();await shot('normal-tilt');
 await btn('Print').click();await btn('Spool').click();
 for(const w of [890,390,335]){await p.setViewportSize({width:w,height:855});await shot('bed'+w);}
 }finally{await b.close()}
})()
"""
open('normal.cjs','w').write(s)
