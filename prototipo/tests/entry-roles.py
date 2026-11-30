from playwright.sync_api import sync_playwright
from pathlib import Path
import json
HTML=Path(str(Path(__import__('sys').argv[1]).resolve())).read_text()
with sync_playwright() as w:
 b=w.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']);p=b.new_page(viewport={'width':1440,'height':900});errors=[];p.on('pageerror',lambda e:errors.append(str(e)));p.set_content('<html></html>');p.evaluate("Object.defineProperty(window,'localStorage',{value:{getItem(k){return this[k]||null},setItem(k,v){this[k]=v},removeItem(k){delete this[k]}}})");p.set_content(HTML);p.wait_for_timeout(100)
 def go(r):p.evaluate('(r)=>go(r)',r);p.wait_for_timeout(75)
 def submit():p.locator('button[type=submit]').click();p.wait_for_timeout(80)
 def register(role,name,course='ADS'):
  go('register/'+role);p.locator('[name=name]').fill(name);p.locator('[name=email]').fill(name+'@unifor.demo');p.locator('[name=pin]').fill('access123');p.locator('.entry-check input').check();submit();assert p.evaluate('path()')=='verify';p.locator('[name=code]').fill('123456');submit();assert p.evaluate('path()')=='entry-affiliation';assert p.evaluate('me().role')=='visitor';p.locator('.entry-role-choice').filter(has=p.locator('[value='+role+']')).click();p.locator('[name=course]').select_option(course);submit()
 def confirm():
  assert p.evaluate('path()')=='entry-academic';p.locator('[name=academic]').fill('test@unifor.demo');p.locator('[name=code]').fill('123456');submit();assert p.evaluate('path()')=='entry-personalize'
 def logout():p.evaluate('stopSession()');p.wait_for_timeout(100)
 def login(name,pin='access123'):
  go('login');p.locator('[name=email]').fill(name+'@unifor.demo');p.locator('[name=pin]').fill(pin);submit()
 def skip():p.locator('[data-action="entry-finish"]').click();p.wait_for_timeout(90);assert p.evaluate('me().entryComplete')
 # privacy: anonymous feed excludes non-public posts and event list excludes all unmarked/false
 go('public-feed');assert p.locator('.entry-post').count()==p.evaluate('S.posts.filter(p=>p.scope==="feed"&&p.visibility==="public").length');go('public-events');assert p.locator('.entry-course').count()==2
 go('welcome');p.locator('button[data-entry-theme]').click();assert p.locator('.entry-public').get_attribute('data-entry-theme')=='dark';p.screenshot(path='UniShare-Etapa2-escuro.png');go('login');assert p.locator('.entry-auth').get_attribute('data-entry-theme')=='dark';p.locator('button[data-entry-theme]').click();assert p.locator('.entry-auth').get_attribute('data-entry-theme')=='light'
 register('visitor','visitor');assert p.evaluate('path()')=='entry-personalize';skip();go('classes');assert p.locator('main').inner_text().lower().find('turma')>=0 or p.locator('main').inner_text().lower().find('acesso')>=0;assert p.evaluate('isVisitor()&& !classAccess(cls("c1"))');logout();login('visitor');assert p.evaluate('path()')=='feed';logout()
 register('exchange','exchange');confirm();assert p.evaluate('me().role')=='exchange';p.locator('[name=photo]').set_input_files(str(Path(__file__).resolve().parents[1]/'assets/logo.png'));submit();assert p.evaluate('me().photo.startsWith("data:image/jpeg")');assert p.evaluate('path()')=='entry-welcome';logout()
 register('candidate','teacher');confirm();assert p.evaluate('me().role')=='visitor';assert p.evaluate('S.teacherRequests.some(r=>r.user===me().id&&r.status==="pending")');teacher=p.evaluate('me().id');skip();logout();go('login/demo');p.locator('details.entry-admin-demo summary').click();p.locator('[data-action="demo-login:admin"]').click();p.wait_for_timeout(100);assert p.evaluate('isAdmin()');request=p.evaluate('(id)=>S.teacherRequests.find(r=>r.user===id).id',teacher);p.evaluate('(id)=>handleAction("teacher-approve:"+id)',request);assert p.evaluate('(id)=>user(id).role',teacher)=='teacher';logout();login('teacher');assert p.evaluate('me().role')=='teacher';logout()
 go('recover');p.locator('[name=email]').fill('visitor@unifor.demo');p.locator('[name=verification]').fill('123456');p.locator('[name=pin]').fill('renew123');submit();assert p.evaluate('path()')=='login';login('visitor','renew123');assert p.evaluate('me().role')=='visitor';logout()
 # language coverage and controls
 go('welcome');p.locator('#lang').select_option('en');go('public-courses');assert 'Software Development' in p.locator('main').inner_text();go('public-campus');assert 'Library' in p.locator('main').inner_text();go('public-events');assert 'Campus coffee meetup' in p.locator('main').inner_text();go('register');assert 'Display name' in p.locator('main').inner_text();go('login');assert 'Forgot access code' in p.locator('main').inner_text();go('welcome');p.locator('#lang').select_option('pt');
 print('All role, permission, recovery, language, dark theme and photo tests passed.',errors);assert not errors;b.close()
