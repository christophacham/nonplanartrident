from kit79 import html,dst,work
from playwright.sync_api import sync_playwright
html()
with sync_playwright()as pw:
 b=pw.chromium.launch(headless=True,args=['--enable-unsafe-swiftshader','--no-sandbox'])
 p=b.new_page(viewport={'width':1160,'height':820});p.on('pageerror',lambda x:print('ERR',x,flush=True));p.on('console',lambda msg:print(msg.text[:115])if msg.type=='error' else None)
 p.goto((dst/'Inspect 79.html').resolve().as_uri())
 p.locator('#status').wait_for(state='detached',timeout=17000)
 for x in ['mfront','mlens','hDual 4010','mback','mprint','mrun','mexpl','mcut']:
  p.locator(f'[data-{x[0]}="{x[1:]}"]').click()
  print(x,p.locator('#label').inner_text(),p.locator('output').inner_text(),flush=True)
  if x in ['mfront','mexpl','mcut','mlens']:p.screenshot(path=str(work/(x+'.jpg')))
 p.set_viewport_size({'width':385,'height':798});p.locator('#spread').focus();p.keyboard.press('End');p.screenshot(path=str(work/'phone.jpg'))
 p.keyboard.press('Home');print('slider',p.locator('#num').inner_text());b.close()
