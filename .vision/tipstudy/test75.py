from playwright.sync_api import sync_playwright
from pathlib import Path
with sync_playwright()as pw:
 b=pw.chromium.launch(headless=True,args=['--enable-unsafe-swiftshader','--no-sandbox'])
 p=b.new_page(viewport={'width':1050,'height':760});p.on('pageerror',lambda x:print('ERR',x,flush=True));p.on('console',lambda msg: print(msg.text[:250],flush=True)if msg.type=='error' else None)
 p.goto((Path('../../outputs/R2 250/75 Integrated faceplate - concept/Rotate the faceplate.html').resolve()).as_uri())
 p.locator('#error').wait_for(state='detached',timeout=16000)
 p.screenshot(path='preview75/open.jpg')
 for i in ['dual','front','lip','wire','module','explode']:
  p.locator(f'[data-mode="{i}"],[data-head="{i}"]').click()
  print(i,p.locator('#desc').inner_text()[:33],p.locator('output').inner_text(),flush=True)
  if i=='explode':p.screenshot(path='preview75/opened.jpg')
 p.locator('#slide').focus();p.keyboard.press('Home');print('slide',p.locator('output').inner_text(),flush=True)
 p.set_viewport_size({'width':390,'height':820});p.locator('[data-mode="lens"]').click()
 p.screenshot(path='preview75/mobi.jpg')
 b.close()
