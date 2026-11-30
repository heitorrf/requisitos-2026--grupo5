from pathlib import Path
from playwright.sync_api import sync_playwright
import sys
with sync_playwright() as w:
 b=w.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']);p=b.new_page(viewport={'width':1440,'height':900});p.set_default_timeout(5000)
 p.goto(Path(sys.argv[1]).resolve().as_uri(),wait_until='domcontentloaded');p.wait_for_timeout(350)
 assert p.evaluate("typeof D6!=='undefined'")
 p.evaluate("startSession('ana')");p.wait_for_timeout(200);p.evaluate("handleAction('d6-open-search')");p.wait_for_timeout(200);p.locator('.d6-searchform input').fill('Fotografia');p.locator('.d6-searchform button.btn').click();p.wait_for_timeout(200)
 assert p.evaluate("pref().d6.recent.includes('Fotografia')");p.reload(wait_until='domcontentloaded');p.wait_for_timeout(350);assert p.evaluate("S.session==='ana' && pref().d6.recent.includes('Fotografia')");print('PASS native localStorage across real file reload');b.close()
