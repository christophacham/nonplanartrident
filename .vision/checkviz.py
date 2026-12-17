from playwright.sync_api import sync_playwright
from pathlib import Path
with sync_playwright() as app:
 b=app.chromium.launch(executable_path=str(next(Path.home().glob('.cache/ms-playwright/chromium_headless_shell-1255/*/chrome-headless-shell'))),args=['--no-sandbox'])
 for w,theme in [(736,'light'),(350,'dark')]:
  page=b.new_page(viewport={'width':w,'height':960},color_scheme=theme)
  page.on("pageerror",lambda x:print(x))
  page.goto(Path('wrapper.html').resolve().as_uri(),wait_until='domcontentloaded')
  fr=page.frame_locator('iframe');l=fr.locator('#r2cover');l.wait_for(timeout=5000);page.wait_for_timeout(350);l.screenshot(path='test%d.png'%w)
  print(l.inner_text())
  fr.locator('#r2case').select_option(index=2)
  for i in [0,1,2,5]:fr.locator('input').nth(i).uncheck()
  print(fr.locator('#r2result').inner_text())
  page.close()
 b.close()
