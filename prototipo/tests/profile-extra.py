from playwright.sync_api import sync_playwright
from pathlib import Path
from io import BytesIO
from PIL import Image
import sys
with sync_playwright() as w:
 b=w.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']);p=b.new_page(viewport={'width':1440,'height':900});p.set_default_timeout(3000);errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
 p.set_content('<html></html>');p.evaluate("Object.defineProperty(window,'localStorage',{value:{getItem(k){return this[k]||null},setItem(k,v){this[k]=v},removeItem(k){delete this[k]}}})");p.set_content(Path(sys.argv[1]).read_text())
 def go(r):
  p.evaluate('(r)=>go(r)',r);p.wait_for_timeout(100)
 def act(a):
  p.evaluate('(a)=>handleAction(a)',a);p.wait_for_timeout(80)
 p.evaluate("startSession('ana')");go('profile/ana');pid=p.evaluate("S.posts.find(x=>x.author==='ana'&&x.scope==='feed').id");act('p5-pin:'+pid);assert p.locator('.p5-post').first.locator('.p5-pin').count();act('p5-pin:'+pid);assert not p.locator('.p5-pin').count()
 go('edit-profile');act('p5-editor:appearance');img=BytesIO();Image.new('RGB',(300,100),'#6742ad').save(img,format='PNG');p.locator('[name=cover]').set_input_files({'name':'cover.png','mimeType':'image/png','buffer':img.getvalue()});p.wait_for_timeout(150);assert p.locator('#p5-image-preview img').count();p.locator('[data-form=p5-edit] button.btn').first.click();p.wait_for_timeout(200);assert p.evaluate("user('ana').cover.startsWith('data:image/webp')");assert p.locator('.p5-cover img').count();go('edit-profile');act('p5-editor:appearance');p.locator('[name=removeCover]').check();p.locator('[data-form=p5-edit] button.btn').first.click();p.wait_for_timeout(200);assert not p.locator('.p5-cover img').count()
 go('feed');assert p.locator('.p5-quick').count();p.locator('.p5-quick').first.click();p.wait_for_timeout(80);assert p.locator('.modal .p5-person').count();act('close-modal')
 go('profile/oliver');act('p5-tab:about');assert 'Idiomas e culturas' in p.locator('.p5-main').inner_text();
 for width in [320,390,768,1024,1440,1920]:
  p.set_viewport_size({'width':width,'height':900});p.wait_for_timeout(80);assert p.evaluate('document.documentElement.scrollWidth<=innerWidth'),width
 go('profile/ana');p.evaluate("user('ana').profile5.privacy.bio='private';user('ana').bio='PrivateBioUnique';persist();startSession('oliver')");go('people');assert 'PrivateBioUnique' not in p.locator('main').inner_text();go('buddy');assert 'PrivateBioUnique' not in p.locator('main').inner_text()
 assert not errors,errors;print('PASS pin, cover upload/removal, quick preview, six widths and privacy on discovery/Buddy');b.close()
