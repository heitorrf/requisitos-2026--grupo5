from playwright.sync_api import sync_playwright
from pathlib import Path
import sys
with sync_playwright() as w:
 b=w.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']);p=b.new_page(viewport={'width':1440,'height':900});errors=[];p.on('pageerror',lambda e:errors.append(str(e)));p.on('console',lambda m:errors.append(m.text) if m.type=='error' else None)
 p.set_content('<html></html>');p.evaluate("Object.defineProperty(window,'localStorage',{value:{getItem(k){return this[k]||null},setItem(k,v){this[k]=v},removeItem(k){delete this[k]}}})");p.set_content(Path(sys.argv[1]).read_text());p.evaluate("startSession('ana')");p.wait_for_timeout(200);assert p.locator('.f3-timeline').count()==1,errors
 print('counts',p.evaluate('[S.users.length,S.posts.length,S.posts.reduce((n,p)=>n+p.comments.length,0)]'));p.screenshot(path='test-feed.png')
 p.locator('[data-action="f3-compose:text"]').click();p.locator('.f3-form textarea[name=text]').fill('Teste de publicação');p.locator('.f3-form button[type=submit]').click();p.wait_for_timeout(100);id=p.evaluate('S.posts.at(-1).id');assert p.locator('#post-'+id).count()==1
 p.locator(f'[data-action="like:{id}"]').click();assert p.evaluate(f'findPost("{id}").likes.includes("ana")');p.locator(f'[data-action="save-post:{id}"]').click();assert p.evaluate(f'pref().posts.includes("{id}")');p.locator(f'[data-action="comments:{id}"]').click();p.locator(f'form[data-form="f3-comment"][data-id="{id}"] input').fill('Comentário teste');p.locator(f'form[data-form="f3-comment"][data-id="{id}"] button').click();assert p.evaluate(f'findPost("{id}").comments.length')==1
 p.evaluate("handleAction('f3-compose:poll')");p.locator('.f3-form textarea[name=text]').fill('Enquete teste');p.locator('[name=pollOption]').nth(0).fill('A');p.locator('[name=pollOption]').nth(1).fill('B');p.locator('.f3-form button[type=submit]').click();p.wait_for_timeout(80);poll=p.evaluate('S.posts.at(-1).id');p.locator(f'[data-action="vote:{poll}:0"]').click();assert p.evaluate(f'findPost("{poll}").votes.ana')==0
 p.evaluate("startSession('oliver')");p.wait_for_timeout(100);p.evaluate(f'handleAction("vote:{poll}:1")');assert p.evaluate(f'Object.keys(findPost("{poll}").votes).length')==2
 p.evaluate("startSession('bia')");p.wait_for_timeout(100);assert not p.evaluate(f'canReadPost(findPost("{id}"))');assert p.evaluate('canReadPost(findPost("f3p0"))');p.evaluate("startSession('ana')");p.wait_for_timeout(80)
 for width in [320,390,768,1024,1440]:
  p.set_viewport_size({'width':width,'height':844});p.wait_for_timeout(50);assert p.evaluate('document.documentElement.scrollWidth<=innerWidth'),width
  if width==390:p.screenshot(path='test-feed-mobile.png')
 for r in ['discover','communities','events','guide','profile','settings','saved','notifications','campus','buddy','monitor','questions','messages']:
  p.evaluate('(r)=>go(r)',r);p.wait_for_timeout(50);assert p.locator('main').count()==1,r
 print('errors',errors);assert not errors;print('PASS');b.close()
