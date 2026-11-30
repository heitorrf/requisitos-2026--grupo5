from pathlib import Path
from playwright.sync_api import sync_playwright
import sys
html=Path(sys.argv[1]).read_text()
with sync_playwright() as w:
 b=w.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']);p=b.new_page(viewport={'width':1440,'height':900});p.set_default_timeout(4000);errors=[];p.on('pageerror',lambda e:errors.append(str(e)));p.on('console',lambda m: errors.append(m.text[:400]) if m.type=='error' and 'Failed to load resource' not in m.text else None)
 p.set_content('<html></html>');p.evaluate("Object.defineProperty(window,'localStorage',{value:{getItem(k){return this[k]||null},setItem(k,v){this[k]=v},removeItem(k){delete this[k]}}})");p.set_content(html)
 def go(r):
  p.evaluate('(r)=>go(r)',r);p.wait_for_timeout(100)
 def session(u):
  p.evaluate('(u)=>startSession(u)',u);p.wait_for_timeout(100)
 def act(a):
  p.evaluate('(a)=>handleAction(a)',a);p.wait_for_timeout(100)
 session('ana')
 for r in ['feed','messages','profile/ana','discover','search','classes','enrollment','class/c1','communities','groups/all','group/ggame','guide','place/dragao','campus','place/biblioteca','buddy','events','event/e1','course/ADS','questions','monitor','resources','journey','saved','notifications','settings']:
  go(r); print(r,p.locator('h1').first.inner_text() if p.locator('h1').count() else '(no h1)');assert p.locator('#main').count() or r=='messages',r
  assert not errors,(r,errors)
  if r in ['classes','communities','guide','campus','buddy','events']:
   assert p.locator('.final-page').count(),r
   p.screenshot(path='/mnt/data/UniShare-Completa-'+r+'.png')
   assert p.evaluate("[...document.querySelectorAll('.final-page img')].filter(i=>i.complete&&!i.naturalWidth).length===0"),r
 go('enrollment');p.locator('input[name=class][value=c2]').check();p.locator('input[name=class][value=c3]').uncheck();p.locator('[data-form=final-enrollment] button').click();p.wait_for_timeout(180);assert p.evaluate("classAccess(cls('c2'))&&!classAccess(cls('c3'))");go('class-chat/c2');assert p.locator('.m4-chat,.m4-history').count();go('class/c3');assert not p.locator('.final-page').count()
 go('buddy');target=p.evaluate("availablePeople().find(u=>['exchange','student'].includes(u.role)&&profileFieldVisible(u,'languages')&&!S.buddies.some(b=>[b.from,b.to].includes(u.id)&&[b.from,b.to].includes(S.session)))?.id");assert target;act('buddy-invite:'+target);assert p.evaluate('(id)=>S.buddies.some(b=>b.from===S.session&&b.to===id&&b.status===\'pending\')',target);session(target);go('buddy/invites');act('buddy-accept:ana');assert p.evaluate("S.buddies.some(b=>b.from==='ana'&&b.to===S.session&&b.status==='accepted')");act('final-buddy-end:ana');assert not p.evaluate("S.buddies.some(b=>b.from==='ana'&&b.to===S.session&&b.status==='accepted')")
 session('bia');go('classes');assert not p.locator('.final-page').count();go('enrollment');assert not p.locator('.final-choice').count();go('events');assert p.locator('.final-page').count();go('course/ADS');assert p.locator('.final-page').count()
 session('alex');go('classes');assert p.locator('a[href="#create-class"]').count();go('monitor');assert p.locator('[data-form=monitor-slot]').count()
 session('admin');go('admin');assert p.locator('.final-page').count();session('ana');go('admin');assert not p.locator('.final-page').count()
 for width in [320,390,768,1024,1440]:
  p.set_viewport_size({'width':width,'height':844});
  for r in ['classes','communities','guide','campus','buddy','events','enrollment','monitor']:
   go(r);assert p.evaluate('document.documentElement.scrollWidth<=innerWidth'),(width,r,p.evaluate('document.documentElement.scrollWidth'))
 assert not errors,errors;print('PASS complete routes, enrollment, Buddy, permissions, responsive');b.close()
