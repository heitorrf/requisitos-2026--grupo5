import os, sys
from playwright.sync_api import sync_playwright
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH') or None,args=['--no-sandbox']);p=b.new_page(viewport={'width':1440,'height':900});errs=[];p.on('pageerror',lambda e:errs.append(str(e)));p.on('console',lambda m:errs.append(m.text) if m.type=='error' else None)
 p.set_content('<html></html>');p.evaluate("Object.defineProperty(window,'localStorage',{value:{getItem(k){return this[k]||null},setItem(k,v){this[k]=v},removeItem(k){delete this[k]}}})");p.set_content(__import__('pathlib').Path(sys.argv[1] if len(sys.argv)>1 else 'UniShare-Etapa1-Final.html').read_text());p.evaluate("startSession('ana')");p.wait_for_timeout(150)
 print('session',p.evaluate('S.session'));p.locator('.foundation-collapse').click();p.wait_for_timeout(80);p.locator('[data-foundation-shortcuts=classes]').click();assert p.locator('.foundation-panel').is_visible();print('shortcut links',p.locator('.foundation-panel a').count());p.keyboard.press('Escape');assert not p.locator('.foundation-panel').count();assert p.locator('[data-foundation-shortcuts=classes]').evaluate('(e)=>e===document.activeElement');p.locator('.topbar [data-foundation-panel=account]').click();p.locator('[data-foundation-theme]').select_option('dark');assert p.locator('html').get_attribute('data-theme')=='dark';p.keyboard.press('Escape');p.locator('.topbar [data-foundation-panel=notifications]').click();assert p.locator('.foundation-panel').is_visible();p.locator('.foundation-panel a[href="#notifications"]').click();p.wait_for_timeout(80);assert p.evaluate('path()')=='notifications';
 for theme in ['dark','light']:
  p.evaluate('(t)=>{pref().appearance=t;persist();render()}',theme)
  for r in ['feed','discover','communities','events','guide','profile','settings','saved','notifications','campus','buddy','monitor','questions','messages']:
   p.evaluate('(r)=>go(r)',r);p.wait_for_timeout(35);assert p.locator('main').count()==1
  p.screenshot(path=f'UniShare-Etapa1-Final-{theme}.png')
 for width,height in [(320,640),(390,844),(430,932),(768,1024),(1024,768),(1440,900),(1920,1080)]:
  p.set_viewport_size({'width':width,'height':height});p.evaluate("go('feed')");p.wait_for_timeout(60);overflow=p.evaluate('document.documentElement.scrollWidth>innerWidth');print('feed',width,'overflow',overflow)
  p.evaluate("go('messages')");p.wait_for_timeout(50);print('chat',width,'overflow',p.evaluate('document.documentElement.scrollWidth>innerWidth'))
  if width<=720:
   p.locator('[data-chat-kind=private]:visible').first.click();p.wait_for_timeout(50);assert p.locator('.chat-main').is_visible();p.locator('.chat-back').click();p.wait_for_timeout(50)
  if width==390:p.screenshot(path='UniShare-Etapa1-Final-mobile.png')
 p.set_viewport_size({'width':1440,'height':900});print('errors',errs);b.close()
