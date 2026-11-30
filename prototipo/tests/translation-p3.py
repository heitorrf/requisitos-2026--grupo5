from pathlib import Path
from playwright.sync_api import sync_playwright
import sys
html=Path(sys.argv[1]).read_text()
with sync_playwright() as w:
 b=w.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']);p=b.new_page(viewport={'width':1440,'height':900});p.set_default_timeout(4000);errs=[];p.on('pageerror',lambda e:errs.append(str(e)))
 p.set_content('<html></html>');p.evaluate("Object.defineProperty(window,'localStorage',{value:{getItem(k){return this[k]||null},setItem(k,v){this[k]=v},removeItem(k){delete this[k]}}})");p.set_content(html)
 def go(r):p.evaluate('(r)=>go(r)',r);p.wait_for_timeout(100)
 def session(u):p.evaluate('(u)=>startSession(u)',u);p.wait_for_timeout(100)
 def translate(text,target,expected):
  e=p.locator('.uni-tr').filter(has=p.locator('button.uni-tr-toggle')).all(); found=next((x for x in e if x.get_attribute('data-text')==text),None);assert found is not None,text
  found.locator('.uni-tr-toggle').click();found.locator('[data-uni-target='+target+']').click();assert expected in found.locator('.uni-tr-result').inner_text(),found.locator('.uni-tr-result').inner_text();return found
 session('ana');go('entry-post/f3p1');translate('Anyone up for exploring Fortaleza this weekend? I am still learning Portuguese!','pt','Alguém anima explorar Fortaleza')
 p.evaluate("handleAction('comments:f3p1')");p.wait_for_timeout(100);translate('I would love to go too!','pt','Eu adoraria ir também!')
 session('oliver');go('entry-post/p2');translate('Bem-vindos a Fortaleza! O Dragão do Mar é um ótimo lugar para começar a conhecer a cultura local. Quem anima um passeio?','en','Welcome to Fortaleza!')
 session('ana');go('messages/oliver');translate('Can we invite Maya too?','pt','Podemos convidar a Maya também?')
 # Arbitrary text via mocked provider tests data flow and consent, not service availability
 p.evaluate("S.posts.push(basePost('trans-new','oliver','I need a new translation today.',null,'en'));go('entry-post/trans-new')");p.wait_for_timeout(100)
 p.evaluate("Object.defineProperty(window,'Translator',{configurable:true,value:undefined});window.fetch=async u=>({ok:true,json:async()=>({responseStatus:200,responseData:{translatedText:'Preciso de uma nova tradução hoje.'}})});")
 q=p.locator('.uni-tr').first;q.locator('.uni-tr-toggle').click();q.locator('.uni-tr-external').wait_for();p.once('dialog',lambda d:d.accept());q.locator('.uni-tr-external').click();p.wait_for_timeout(200);assert 'Preciso de uma nova tradução hoje.' in q.locator('.uni-tr-result').inner_text()
 for r in ['feed','profile/oliver','discover','search','classes','class/c1','group/ggame','guide','place/dragao','campus','buddy','events','event/e1','course/ADS','questions','monitor','resources','saved','settings']:
  go(r);assert not errs,(r,errs)
 print('PASS bidirectional demo posts, comments, chat, external mock and route regression');b.close()
