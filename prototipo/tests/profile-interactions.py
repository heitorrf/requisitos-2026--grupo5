from playwright.sync_api import sync_playwright
from pathlib import Path
import sys
with sync_playwright() as w:
 b=w.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']);p=b.new_page(viewport={'width':1440,'height':900});p.set_default_timeout(3000);errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
 p.set_content('<html></html>');p.evaluate("Object.defineProperty(window,'localStorage',{value:{getItem(k){return this[k]||null},setItem(k,v){this[k]=v},removeItem(k){delete this[k]}}})");p.set_content(Path(sys.argv[1]).read_text())
 def go(r):
  p.evaluate('(r)=>go(r)',r);p.wait_for_timeout(100)
 def action(a):
  p.evaluate('(a)=>handleAction(a)',a);p.wait_for_timeout(80)
 p.evaluate("startSession('ana')");go('profile/lucas');assert p.locator('.p5-intro h1').inner_text()=='Lucas Almeida';assert 'Turmas em comum' in p.locator('.p5-aside').inner_text()
 go('profile/ana');p.screenshot(path='/mnt/data/UniShare-Etapa5-perfil.png');action('p5-tab:projects');action('p5-project-new');p.locator('[data-form=p5-project] [name=name]').fill('Projeto de teste');p.locator('[data-form=p5-project] [name=desc]').fill('Descrição de teste');p.locator('[data-form=p5-project] button.btn').click();p.wait_for_timeout(150);assert 'Projeto de teste' in p.locator('.p5-main').inner_text()
 go('edit-profile');p.locator('[name=bio]').fill('Biografia de teste');p.locator('[data-form=p5-edit] button.btn').first.click();p.wait_for_timeout(150);assert p.evaluate("user('ana').bio")=='Biografia de teste';go('edit-profile');action('p5-editor:privacy');p.locator('[name=privacy_bio]').select_option('private');p.locator('[data-form=p5-edit] button.btn').first.click();p.wait_for_timeout(150);action('p5-preview');action('p5-preview-set:public');assert not p.locator('.p5-bio').count();action('p5-preview-close');assert p.locator('.p5-bio').count()
 p.evaluate("startSession('oliver')");go('profile/ana');assert not p.locator('.p5-bio').count();go('profile/oliver');assert 'Intercambista' in p.locator('.p5-role').inner_text();go('profile/lucas');assert 'Monitor' in p.locator('.p5-role').inner_text();go('profile/alex');assert 'Professor' in p.locator('.p5-role').inner_text();p.evaluate("startSession('bia')");go('profile/bia');assert 'Cursos de interesse' in p.locator('.p5-aside').inner_text();go('profile/ana');assert not p.locator('.p5-bio').count();assert not p.locator('a[href^="#class/"]').count()
 p.evaluate("startSession('ana')");go('profile/oliver');p.screenshot(path='/mnt/data/UniShare-Etapa5-intercambista.png');p.set_viewport_size({'width':390,'height':844});p.wait_for_timeout(100);p.screenshot(path='/mnt/data/UniShare-Etapa5-mobile.png');assert p.evaluate('document.documentElement.scrollWidth<=innerWidth');
 for r in ['feed','messages/oliver','discover','communities','guide','campus','buddy','events','monitor','questions','settings']:
  go(r);assert p.locator('main').inner_text().strip(),r
 assert not errors,errors; print('PASS profile, project, editing, privacy, five roles, mobile, navigation');b.close()
