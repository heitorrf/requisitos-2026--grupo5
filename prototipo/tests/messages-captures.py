from pathlib import Path
from playwright.sync_api import sync_playwright
import sys
html=Path(sys.argv[1]).read_text()
with sync_playwright() as w:
 b=w.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']);p=b.new_page(viewport={'width':1440,'height':900});p.set_content('<html></html>');p.evaluate("Object.defineProperty(window,'localStorage',{value:{getItem(k){return this[k]||null},setItem(k,v){this[k]=v},removeItem(k){delete this[k]}}})");p.set_content(html);p.evaluate("startSession('ana');go('messages/oliver')");p.wait_for_timeout(250)
 print('clean counts',p.evaluate("({privatePairs:new Set(S.messages.map(m=>[m.from,m.to].sort().join(':'))).size,privateMessages:S.messages.length,classes:new Set(S.classMessages.map(m=>m.classId)).size,classMessages:S.classMessages.length,groups:new Set(S.groupMessages.map(m=>m.groupId)).size,groupMessages:S.groupMessages.length,teamChats:S.privateGroups.filter(g=>g.id.startsWith('team-')).length})"))
 p.screenshot(path='/mnt/data/UniShare-Etapa4-chat.png');p.evaluate("pref().appearance='dark';render()");p.wait_for_timeout(120);p.screenshot(path='/mnt/data/UniShare-Etapa4-escuro.png');p.evaluate("go('class-chat/c1')");p.wait_for_timeout(120);p.screenshot(path='/mnt/data/UniShare-Etapa4-turma.png');p.evaluate("go('messages/oliver')");p.wait_for_timeout(120);p.set_viewport_size({'width':390,'height':844});p.wait_for_timeout(200);p.screenshot(path='/mnt/data/UniShare-Etapa4-mobile.png');p.evaluate("go('messages')");p.wait_for_timeout(120);p.screenshot(path='/mnt/data/UniShare-Etapa4-lista-mobile.png');b.close()
