from pathlib import Path
import re,base64,mimetypes
p=Path(__file__).resolve().parent
s=(p/'index.html').read_text()
s=re.sub(r'<link rel="stylesheet" href="([^"]+)">',lambda m:'<style>'+ (p/m[1]).read_text()+'</style>',s)
s=re.sub(r'<script src="([^"]+)"></script>',lambda m:'<script>'+ (p/m[1]).read_text().replace('</script>','<\\/script>')+'</script>',s)
for a in (p/'assets').glob('*'):
 if a.is_file(): s=s.replace('assets/'+a.name,'data:'+mimetypes.guess_type(a.name)[0]+';base64,'+base64.b64encode(a.read_bytes()).decode())
avatars={a.stem.removeprefix('avatar-'):'data:image/svg+xml;base64,'+base64.b64encode(a.read_bytes()).decode() for a in (p/'assets').glob('avatar-*.svg')}
import json
s=s.replace('assets/avatar-${u.id}.svg','${('+json.dumps(avatars)+')[u.id]}'.replace(chr(34),chr(39)))
artmap={a.stem:'data:image/svg+xml;base64,'+base64.b64encode(a.read_bytes()).decode() for a in (p/'assets').glob('*.svg')}
for expr in ['E(p.art)','E(v.art)','E(x.art)']:
 s=s.replace('assets/${'+expr+'}.svg','${('+json.dumps(artmap)+')['+expr+']}')
Path(__import__('sys').argv[1]).write_text(s)
