from pathlib import Path
from playwright.sync_api import sync_playwright
import sys
html=Path(sys.argv[1]).read_text()
with sync_playwright() as w:
 b=w.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']); p=b.new_page(viewport={'width':1440,'height':900});p.set_default_timeout(5000);err=[];p.on('pageerror',lambda e:err.append(str(e)));p.on('console',lambda m:print('CONSOLE',m.text[:500]) if m.type=='error' else None)
 p.set_content('<html></html>');p.evaluate("Object.defineProperty(window,'localStorage',{value:{getItem(k){return this[k]||null},setItem(k,v){this[k]=v},removeItem(k){delete this[k]}}})");p.set_content(html)
 def go(r):p.evaluate('(r)=>go(r)',r);p.wait_for_timeout(180)
 def act(a):p.evaluate('(a)=>handleAction(a)',a);p.wait_for_timeout(180)
 def session(i):p.evaluate('(i)=>startSession(i)',i);p.wait_for_timeout(180)
 session('ana');go('discover'); print('index',p.evaluate('D6.index().length'));assert p.locator('.d6-quick-grid .d6-tile').count()==6; p.screenshot(path='/mnt/data/UniShare-Etapa6-descobrir.png');
 p.locator('.top-search input').click();p.wait_for_timeout(300);assert p.locator('.d6-searchform').count();assert p.locator('.d6-tile').count()==12;p.screenshot(path='/mnt/data/UniShare-Etapa6-pesquisa.png');
 p.locator('.d6-searchform input').fill('Oliver Martin');p.wait_for_timeout(300);assert p.locator('.d6-suggestion').count();p.locator('.d6-searchform button.btn').click();p.wait_for_timeout(200);assert p.locator('.d6-card-title').first.inner_text()=='Oliver Martin';
 assert p.evaluate("D6.search('dragao do mar').some(x=>x.id==='dragao')") or p.evaluate("D6.search('dragao do mar').some(x=>x.type==='places')");assert p.evaluate("D6.search('games').some(x=>x.type==='groups')");assert p.evaluate("D6.search('programacao').length>0");print('search OK');
 p.locator('[data-action="d6-kind:people"]').first.click();p.wait_for_timeout(100);p.locator('[name=role]').select_option('exchange');p.locator('[data-form=d6-filter] button.btn').first.click();p.wait_for_timeout(180);assert p.evaluate("[...document.querySelectorAll('.d6-card')].every(x=>x.dataset.d6Key==='people:oliver')");
 go('discover/places');p.locator('[data-d6-key] .d6-icon').first.click();p.wait_for_timeout(100);go('saved/discover');assert p.locator('.d6-card').count()>0;
 go('discover');p.screenshot(path='/mnt/data/UniShare-Etapa6-descobrir.png');
 for width in [320,390,768,1024,1440,1920]:
  p.set_viewport_size({'width':width,'height':844});p.wait_for_timeout(120);assert p.evaluate('document.documentElement.scrollWidth<=innerWidth'),width
 p.set_viewport_size({'width':390,'height':844});p.screenshot(path='/mnt/data/UniShare-Etapa6-mobile.png');
 p.set_viewport_size({'width':1440,'height':900});act('theme');go('search');act('d6-open-search');p.screenshot(path='/mnt/data/UniShare-Etapa6-escuro.png');
 session('bia');go('discover');assert p.locator('.d6-quick-grid .d6-tile').count()==6;assert not p.evaluate("D6.index().some(x=>['classes','groups','languages'].includes(x.type))");assert p.evaluate("!(pref().d6?.recent||[]).includes('Oliver Martin')");
 session('ana');p.evaluate("user('oliver').profile5.privacy.interests='private'");assert p.evaluate("!D6.index().find(x=>x.key==='people:oliver').interests");p.evaluate("S.blocks.push({from:'ana',to:'oliver'})");assert not p.evaluate("D6.index().some(x=>x.u?.id==='oliver')");
 for r in ['feed','messages','profile/ana','people/network','communities','classes','guide','campus','buddy','events','monitor','questions','journey','saved','notifications','settings','discover']:
  go(r);assert p.locator('#main').count() or r=='messages',r
 assert not err,err;print('PASS discovery, search suggestions, filters, aliases, saving, privacy, responsive, navigation');b.close()
