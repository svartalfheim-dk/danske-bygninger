"""Gem visninger af de eksisterende SolidCraft-eksporter fra webviseren."""
import os,base64,sys,re
from pathlib import Path
from playwright.sync_api import sync_playwright
base=sys.argv[1].rstrip('/')+'/'
name=sys.argv[2]
if not re.fullmatch('[a-z0-9-]+',name):
 raise ValueError('Ugyldig bygningsnøgle')
d=Path(sys.argv[3] if len(sys.argv)>3 else 'udsnit')
d.mkdir(parents=True,exist_ok=True)
with sync_playwright() as pw:
 br=pw.chromium.launch(executable_path=os.environ.get('CHROMIUM'),args=['--no-sandbox','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'],headless=True)
 def render(id,stories):
  page=br.new_page(viewport={'width':1830,'height':1210},reduced_motion='reduce')
  page.route('**/favicon.ico',lambda route:route.fulfill(status=204))
  page.on('pageerror',lambda e: print(e,flush=True))
  page.on('console',lambda m: print(m.text[:220],flush=True) if m.type=='error' else None)
  page.goto(base+'models/'+id+'.html')
  page.wait_for_function('!!window.modelStatus')
  page.add_style_tag(content='body.show,body.show.index{--right:0px;--bottom:0px}aside{visibility:hidden!important}')
  def wait():
   page.wait_for_function('!modelStatus().flight')
   page.evaluate('new Promise(done=>requestAnimationFrame(()=>requestAnimationFrame(()=>done(true))))')
  def send(button):
   page.evaluate('k=>document.querySelector(k).click()',button);wait()
  def capture(name):
   wait()
   data=page.evaluate("document.getElementById('model').toDataURL('image/webp',.94).split(',')[1]")
   (d/(name+'.webp')).write_bytes(base64.b64decode(data))
   print(name,len(data),flush=True)
  def show(key,inside=False,zoom=0):
   send('#brand')
   send('#browse')
   send('[data-part="'+key+'"]')
   if inside:send('[data-act=enter]')
   elif not page.evaluate('!!modelStatus().solo'):send('[data-act=isolate]')
   if zoom:page.evaluate('n=>{for(let i=0;i<n;i++)document.querySelector("#plus").click()}',zoom)
  send('#labels');capture(id)
  page.set_viewport_size({'width':1360,'height':900})
  send('#explode');capture('dele-'+id)
  if id=='christiansborg':
   show('ridder',True);capture('ridder')
   show('salen',True);capture('sal')
   show('taarn');capture('spir')
   send('#brand');send('#views');send('#cameras button:nth-child(2)');send('#plus');capture('ridebane')
  elif id=='aarhus-raadhus':
   show('hal',True);capture('hal')
   show('raad',True);capture('raad')
   show('sydur',False);capture('ur')
   show('trappe',True);capture('trappe')
  else:
   for s in stories:
    if not re.fullmatch('[a-z0-9-]+',s['cover']):
     raise ValueError('Ugyldigt billednavn')
    show(s['part'],s.get('inside',False))
    capture(s['cover'])
  page.close()
 index=br.new_page()
 index.goto(base,wait_until='domcontentloaded')
 stories=index.evaluate("key=>window.HOUSES.find(b=>b.id===key)?.stories",name)
 index.close()
 if stories is None:raise ValueError('Bygningen mangler i bygninger.js')
 render(name,stories)
 br.close()
