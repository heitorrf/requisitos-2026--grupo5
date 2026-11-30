from pathlib import Path
from playwright.sync_api import sync_playwright
import sys
html=Path(sys.argv[1]).read_text(); out=Path(sys.argv[2]) if len(sys.argv)>2 else Path('/mnt/data');out.mkdir(parents=True,exist_ok=True)
with sync_playwright() as w:
 b=w.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']);p=b.new_page(viewport={'width':1440,'height':900});p.set_content('<html></html>');p.evaluate("Object.defineProperty(window,'localStorage',{value:{getItem(k){return this[k]||null},setItem(k,v){this[k]=v},removeItem(k){delete this[k]}}})");p.set_content(html)
 def take(name):
  p.wait_for_timeout(200);p.screenshot(path=str(out/f'UniShare-Etapa5-{name}.png'))
 p.evaluate("startSession('ana');go('profile/ana')");take('perfil')
 p.evaluate("go('profile/oliver')");take('intercambista');p.evaluate("pref().appearance='dark';render()");take('escuro');p.evaluate("pref().appearance='light';render()");p.set_viewport_size({'width':390,'height':844});take('mobile');p.set_viewport_size({'width':1440,'height':900});p.evaluate("go('edit-profile')");take('edicao');p.evaluate("startSession('bia');go('profile/bia')");take('visitante');b.close()
