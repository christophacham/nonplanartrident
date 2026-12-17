from playwright.sync_api import sync_playwright
from pathlib import Path
with sync_playwright() as p:
 b=p.chromium.launch(args=['--no-sandbox','--enable-unsafe-swiftshader']);a=b.new_page();a.on('pageerror',lambda e:print(e));a.goto((Path('../outputs/R2 250/Daylight/Explore.html').resolve()).as_uri());print(a.locator('#note').inner_text());a.screenshot(path='view.png');a.select_option('#loc','4');print(a.locator('#note').inner_text());b.close()
