from pathlib import Path
import os,sys,base64,json
from playwright.sync_api import sync_playwright
def preview(k):
 d=Path('arbejde')/k
 page=br.new_page(viewport=dict(width=1830,height=1210),reduced_motion='reduce')
 page.set_default_timeout(14500)
 page.on('pageerror',lambda e: print(k,str(e)[:330],flush=True))
 page.on('console',lambda m:print(k,'error',m.text[:680],flush=True) if m.type=='error' else None)
 page.goto((d/(k+'.html')).resolve().as_uri())
 page.wait_for_function('!!window.modelStatus')
 page.add_style_tag(content='body.show,body.show.index{--right:0px;--bottom:0px}aside{visibility:hidden!important}')
 def wait():
  page.wait_for_function('!modelStatus().flight')
  page.evaluate('new Promise(done=>requestAnimationFrame(()=>requestAnimationFrame(()=>done(true))))')
 def press(sel):
  page.evaluate('s=>document.querySelector(s).click()',sel)
  wait()
 def capture(n):
  wait()
  a=page.evaluate("document.getElementById('model').toDataURL('image/webp',.94).split(',')[1]")
  (d/(n+'.webp')).write_bytes(base64.b64decode(a))
 press('#labels');capture(k)
 page.set_viewport_size(dict(width=1360,height=900));press('#explode');capture('dele-'+k)
 assert page.evaluate('modelStatus().e===1')
 press('#brand');press('#roof');capture('snit-'+k)
 if (d/'formidling.json').exists():
  for s in json.loads((d/'formidling.json').read_text())['stories']:
   press('#brand');press('#browse');press('[data-part="'+s['part']+'"]')
   if not page.evaluate('!!modelStatus().solo'):press('[data-act=isolate]')
   if s.get('inside'):press('[data-act=enter]')
   capture(s['cover'])
 page.close();print(k,'ok',flush=True)
with sync_playwright() as pw:
 br=pw.chromium.launch(executable_path=os.environ.get('CHROMIUM') or None,headless=True,args=['--no-sandbox','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
 for k in sys.argv[1:]:preview(k)
 br.close()
