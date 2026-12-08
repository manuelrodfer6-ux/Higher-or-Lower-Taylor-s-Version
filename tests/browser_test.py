from pathlib import Path
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[1]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']);page=b.new_page(viewport={'width':1280,'height':800},reduced_motion='reduce');errors=[];page.on('pageerror',lambda e: errors.append(str(e)));page.goto('http://127.0.0.1:8765/');page.locator('.mode').first.wait_for();assert page.locator('.mode').count()==3
 page.screenshot(path='/mnt/data/taylor_menu_preview.png')
 for i in range(3):
  page.locator('.mode').nth(i).click();assert page.locator('#right .unknown').count()==1
  a=page.locator('#left h2').inner_text(); c=page.locator('#right h2').inner_text(); vals=page.evaluate('([a,c,i])=>{let f=Object.values(CONFIG.modes)[i].field;return [a,c].map(t=>SONG_DATA.find(s=>s.title===t)[f])}',[a,c,i]);correct='higher' if vals[1]>vals[0] else 'lower';page.locator('#'+correct).click();page.wait_for_timeout(200);assert page.locator('#score').inner_text()=='1';assert page.locator('#left h2').inner_text()==c
  a=page.locator('#left h2').inner_text(); c=page.locator('#right h2').inner_text(); vals=page.evaluate('([a,c,i])=>{let f=Object.values(CONFIG.modes)[i].field;return [a,c].map(t=>SONG_DATA.find(s=>s.title===t)[f])}',[a,c,i]);page.locator('#'+('lower' if vals[1]>vals[0] else 'higher')).click();page.locator('#result').wait_for();assert page.locator('#finalScore').inner_text()=='1';page.locator('#return').click()
 page.reload();assert page.evaluate('Object.keys(CONFIG.modes).every(m=>Records.get(m).best===1&&Records.get(m).hits===1&&Records.get(m).games===1)')
 for w,h in [(390,844),(768,1024),(320,568)]:
  page.set_viewport_size({'width':w,'height':h});page.locator('.mode').first.click();assert page.evaluate('document.documentElement.scrollWidth <= innerWidth');assert page.locator('#higher').is_visible();
  if w==390: page.screenshot(path='/mnt/data/taylor_game_preview.png')
  page.locator('#back').click()
 assert not errors,errors;print('PASS: local HTTP (file:// blocked by browser policy); all modes; win/loss; reload persistence; responsive widths 320,390,768,1280; no JS errors');b.close()
