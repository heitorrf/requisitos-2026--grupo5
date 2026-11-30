from playwright.sync_api import sync_playwright
from pathlib import Path
import sys
with sync_playwright() as w:
 b=w.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']);p=b.new_page(viewport={'width':1440,'height':900});p.set_default_timeout(2500);errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
 p.set_content('<html></html>');p.evaluate("Object.defineProperty(window,'localStorage',{value:{getItem(k){return this[k]||null},setItem(k,v){this[k]=v},removeItem(k){delete this[k]}}})");p.set_content(Path(sys.argv[1]).read_text())
 def go(r):
  p.evaluate('(r)=>go(r)',r);p.wait_for_timeout(100)
 p.evaluate("startSession('ana')");go('messages/oliver')
 assert p.locator('.m4-campus-links a[href="#communities/classes"]').count();assert p.locator('.m4-campus-links a[href="#buddy"]').count()
 p.locator('.m4-context-icon').click();p.wait_for_timeout(120);assert p.evaluate('path()')=='profile'
 go('class-chat/c1');assert p.locator('.m4-context-icon[href="#class/c1"]').count();p.locator('.m4-context-icon').click();p.wait_for_timeout(120);assert p.evaluate('path()')=='class'
 for route in ['feed','people','discover','communities','communities/classes','guide','place/dragao','campus','buddy','events','monitor','questions','journey','saved','notifications','settings','profile/ana']:
  go(route);assert p.locator('main').inner_text().strip(),route;assert not p.locator('.m4-layout').count(),route
  print('route OK',route)
 go('messages/oliver');mid=p.evaluate("S.messages.find(m=>m.link==='place/dragao'&&m.from==='ana').id");p.evaluate('(id)=>handleAction("m4-forward:"+id)',mid);p.wait_for_timeout(80);p.evaluate('(id)=>handleAction("m4-forward-send:"+id+":messages/lucas")',mid);assert p.evaluate("S.messages.at(-1).link==='place/dragao' && S.messages.at(-1).to==='lucas'")
 p.evaluate("startSession('bia')");go('messages');assert not p.locator('.m4-campus-links a[href="#communities/classes"]').count();assert p.locator('.m4-campus-links a[href="#discover/courses"]').count();go('class-chat/c1');assert not p.locator('.m4-history').count()
 assert not errors,errors; print('PASS cross-area routes, contextual links, typed forward, visitor permissions');b.close()
