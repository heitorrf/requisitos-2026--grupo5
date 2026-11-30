from pathlib import Path
from playwright.sync_api import sync_playwright
from io import BytesIO
from PIL import Image
import sys
html=Path(sys.argv[1]).read_text()
with sync_playwright() as w:
 b=w.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']);p=b.new_page(viewport={'width':1440,'height':900});p.set_default_timeout(4000);errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
 p.set_content('<html></html>');p.evaluate("Object.defineProperty(window,'localStorage',{value:{getItem(k){return this[k]||null},setItem(k,v){this[k]=v},removeItem(k){delete this[k]}}})");p.set_content(html)
 def go(r):
  p.evaluate('(r)=>go(r)',r);p.wait_for_timeout(120)
 def act(a):
  p.evaluate('(a)=>handleAction(a)',a);p.wait_for_timeout(100)
 def session(id):
  p.evaluate('(id)=>startSession(id)',id);p.wait_for_timeout(100)
 def save(form):
  p.locator(form+' button.btn').first.click();p.wait_for_timeout(250)
 session('ana');go('profile/oliver');assert p.locator('.p5-affinity-full a[href^="#class/"]').count();assert p.locator('.p5-affinity-full a[href="#buddy"]').count();assert 'pode ajudar' in p.locator('.p5-affinity-full').inner_text() or 'Você pode ajudar' in p.locator('.p5-affinity-full').inner_text()
 go('edit-profile');act('p5-editor:interests');p.locator('[data-picker=interests] input[value=Jogos]').check();p.locator('[name=favorite_games]').fill('Outer Wilds');save('[data-form=p5-edit]');assert 'Jogos' in p.evaluate("user('ana').interests");assert p.evaluate("user('ana').profile5.favorites.games")=='Outer Wilds'
 go('edit-profile');act('p5-editor:experiences');first=p.locator('[name=experience]').first;chosen=first.get_attribute('value');first.check();save('[data-form=p5-edit]');assert chosen in p.evaluate("user('ana').profile5.experiences");act('p5-tab:about');assert 'Experiências que compartilho' in p.locator('.p5-main').inner_text()
 go('profile/ana');act('p5-tab:projects');act('p5-project-new');form=p.locator('[data-form=p5-project]');form.locator('[name=name]').fill('Aplicativo comunitário');form.locator('[name=desc]').fill('Projeto de colaboração.');form.locator('[name=status]').select_option('idea');form.locator('[name=collaborator][value=oliver]').check();im=BytesIO();Image.new('RGB',(800,450),'#6940b8').save(im,format='PNG');form.locator('[name=projectImage]').set_input_files({'name':'projeto.png','mimeType':'image/png','buffer':im.getvalue()});p.wait_for_timeout(180);assert p.locator('#p5-project-preview img').count();save('[data-form=p5-project]');assert p.locator('.p5-project-image').count();pid=p.evaluate("user('ana').profile5.projects.find(x=>x.name==='Aplicativo comunitário').id");assert p.evaluate("user('ana').profile5.projects.find(x=>x.name==='Aplicativo comunitário').collaborators[0].status")=='pending'
 session('oliver');go('profile/oliver');act('p5-tab:projects');assert 'Convite de colaboração' in p.locator('.p5-main').inner_text();act('p5-collab-accept:ana:'+pid);assert p.evaluate("user('ana').profile5.projects.find(x=>x.name==='Aplicativo comunitário').collaborators[0].status")=='accepted';go('profile/ana');act('p5-tab:projects');assert p.locator('.p5-project a[href="#profile/oliver"]').count()
 session('ana');go('edit-profile');act('p5-editor:privacy');p.locator('[name=privacy_experiences]').select_option('private');save('[data-form=p5-edit]');act('p5-preview');act('p5-preview-set:public');act('p5-tab:about');assert 'Experiências que compartilho' not in p.locator('.p5-main').inner_text();act('p5-preview-close');session('oliver');go('profile/ana');act('p5-tab:about');assert 'Experiências que compartilho' not in p.locator('.p5-main').inner_text()
 session('ana');go('profile/oliver');p.set_viewport_size({'width':390,'height':844});p.wait_for_timeout(180);assert p.locator('.p5-affinity-mobile').is_visible();assert not p.locator('.p5-affinity-mobile').get_attribute('open');assert p.locator('.p5-main').bounding_box()['y']<844;assert p.evaluate('document.documentElement.scrollWidth<=innerWidth');p.locator('.p5-affinity-mobile summary').click();assert p.locator('.p5-affinity-mobile').get_attribute('open') is not None
 assert not errors,errors;print('PASS actionable affinities, interests, favorites, public experience selection, project photo/status, collaborator consent, privacy, mobile content');b.close()
