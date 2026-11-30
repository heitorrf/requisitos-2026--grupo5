from pathlib import Path
from playwright.sync_api import sync_playwright
import sys
html=Path(sys.argv[1]).read_text()
with sync_playwright() as w:
 b=w.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']);p=b.new_page(viewport={'width':1440,'height':900});p.set_default_timeout(4500);errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
 p.set_content('<html></html>');p.evaluate("Object.defineProperty(window,'localStorage',{value:{getItem(k){return this[k]||null},setItem(k,v){this[k]=v},removeItem(k){delete this[k]}}})");p.set_content(html)
 def go(r):p.evaluate('(r)=>go(r)',r);p.wait_for_timeout(160)
 def act(a):p.evaluate('(a)=>handleAction(a)',a);p.wait_for_timeout(160)
 def session(id):p.evaluate('(id)=>startSession(id)',id);p.wait_for_timeout(160)
 for id in ['ana','oliver','bia','lucas','alex']:
  session(id);go('discover');assert p.locator('.d6-hero').count();assert p.locator('.d6-quick-grid .d6-tile').count()==6;print(id,p.evaluate('D6.index().length'))
 session('ana');go('discover');assert p.evaluate("D6.search('programcao').length>0") or p.evaluate("D6.search('fotografa').length>0");assert p.evaluate("D6.search('ADS','courses').some(x=>x.id==='ADS')")
 # Ensure search returning from profile preserves category and role filter.
 act('d6-open-search');p.locator('.d6-searchform input').fill('Oliver Martin');p.locator('.d6-searchform button.btn').click();p.wait_for_timeout(150);act('d6-kind:people');p.locator('[name=role]').select_option('exchange');p.locator('[data-form=d6-filter] button.btn').first.click();p.wait_for_timeout(150);p.locator('.d6-card-title').first.click();p.wait_for_timeout(180);assert p.evaluate('path()')=='profile';p.go_back();p.wait_for_timeout(200);assert p.locator('[data-action="d6-kind:people"][aria-selected=true]').count();assert p.locator('[name=role]').input_value()=='exchange';p.screenshot(path='/mnt/data/UniShare-Etapa6-resultados.png')
 act('d6-open-search');assert 'Oliver Martin' in p.locator('.d6-recent').inner_text();act('d6-clear-history');assert not p.evaluate('pref().d6.recent.length');
 go('discover/people');a=p.locator('[data-action^="d6-dismiss:"]').first;id=a.get_attribute('data-action').split(':')[1];a.click();p.wait_for_timeout(100);assert not p.locator('[data-d6-key="people:'+id+'"]').count();act('d6-restore');assert p.locator('[data-d6-key="people:'+id+'"]').count();
 # Search index reflects project insertion, privacy and deletion immediately.
 p.evaluate("user('ana').profile5.projects.push({id:'stage6test',name:'Oceanografia criativa',desc:'Projeto de pesquisa',skills:'Design',status:'active',collaborators:[]})");assert p.evaluate("D6.search('Oceanografia criativa','projects').some(x=>x.id==='ana~stage6test')");go('d6-project/ana/stage6test');assert p.locator('.d6-detail h1').inner_text()=='Oceanografia criativa';p.evaluate("user('ana').profile5.privacy.projects='private'");session('oliver');assert not p.evaluate("D6.search('Oceanografia criativa','projects').length");go('d6-project/ana/stage6test');assert not p.locator('.d6-detail').count();session('ana');p.evaluate("user('ana').profile5.projects=user('ana').profile5.projects.filter(x=>x.id!=='stage6test')");assert not p.evaluate("D6.search('Oceanografia criativa','projects').length")
 go('d6-resource/res1');assert p.locator('.d6-detail h1').inner_text()=='MDN Web Docs';assert p.locator('a[href="https://developer.mozilla.org/"]').count();
 q=p.evaluate("D6.index().find(x=>x.type==='questions')?.route");assert q;go(q);assert p.locator('.d6-detail h1').count();
 # Verify no private classes are indexed for a visitor.
 session('bia');assert not p.evaluate("D6.search('Engenharia de Requisitos','classes').length");go('discover/classes');assert not p.locator('.d6-page').count();
 session('ana');go('discover');assert p.evaluate("[...document.querySelectorAll('.d6-page img')].filter(i=>i.complete).every(i=>i.naturalWidth>0)");
 p.evaluate("S.lang='en';pref().lang='en';render()");assert p.locator('.d6-heading h1').inner_text()=='Discover';go('search');assert p.locator('.d6-heading h1').inner_text()=='Search';
 assert not errors,errors;print('PASS roles, history, dismiss/restore, filtered return, project authorization, resource/question details, language');b.close()
