"""Brugerprøver af galleriet og overgangen til begge 3D-visninger i Chromium."""
import os,sys,pathlib
from playwright.sync_api import sync_playwright
base=sys.argv[1]
out=pathlib.Path(sys.argv[2] if len(sys.argv)>2 else 'prøver')
out.mkdir(exist_ok=True)
with sync_playwright() as pw:
 br=pw.chromium.launch(executable_path=os.environ.get('CHROMIUM') or None,headless=True,args=['--no-sandbox','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
 def start(url,w,h,weak=False):
  global p,errors,connections
  p=br.new_page(viewport={'width':w,'height':h},has_touch=w<=430,is_mobile=w<=430,reduced_motion='reduce')
  p.set_default_timeout(12000)
  errors=[];connections=[]
  p.on('pageerror',lambda e: errors.append(str(e)))
  p.on('console',lambda m:errors.append(str(m.text)) if m.type=='error' else None)
  p.on('request',lambda r:connections.append(r.url) if r.url.startswith('http') else None)
  if weak:p.add_init_script("HTMLCanvasElement.prototype.getContext=()=>null")
  p.goto(url)
  p.wait_for_function('!!window.HOUSES')
  p.evaluate('document.fonts.ready')
 def shot(name):
  p.mouse.move(3,3)
  p.wait_for_timeout(175);p.screenshot(path=str(out/(name+'.png')))
 def click(q):p.locator(q).first.click()
 def route(hash):
  p.evaluate('h=>location.hash=h',hash)
  p.wait_for_function("h=>location.hash===h&&lastRoute===h",arg=hash)
 def model(key='',e=0,inside=False):
  global frame
  p.locator('#viewer iframe').wait_for()
  frame=p.frames[1]
  frame.wait_for_function("q=>!!window.modelStatus&&!modelStatus().flight&&modelStatus().e===q.e&&modelStatus().inside===q.inside&&modelStatus().focus===q.key",arg=dict(key=key,e=e,inside=inside))
  assert frame.evaluate("modelStatus().triangles>0")
 def close():
  assert not errors,errors[:2]
  assert not [s for s in connections if not s.startswith(base.split('#')[0])],connections[:4]
  p.close()
 def fits():
  assert p.evaluate("document.documentElement.scrollWidth<=innerWidth+1"),(p.url,p.viewport_size)
 def two(url,w,h,name):
  start(url,w,h)
  assert p.locator('.building').count()==p.evaluate('HOUSES.length')
  fits()
  shot('Galleri-'+name)
  assert not [c for c in connections if '/models/' in c]
  click('[data-house=aarhus-raadhus] .apart')
  click('[data-house=aarhus-raadhus] .primary')
  model('',1)
  frame.click('#tilbage')
  p.wait_for_selector('.separated')
  assert p.locator('[data-house=aarhus-raadhus] .apart').inner_text()=='Saml'
  p.go_forward()
  model('',1)
  p.go_back()
  click('a[href="#kort"]')
  fits()
  shot('Kort-'+name)
  click('[data-city="Aarhus"]')
  p.wait_for_selector('.maplist h2:text-is("Aarhus")')
  assert p.locator('.maplist article').count()==2
  click('.maplist .little')
  model()
  frame.click('#tilbage')
  p.wait_for_selector('.mapview')
  click('.quick .searchbutton')
  p.fill('#query','klokkespil')
  assert p.locator('#hits a').first.get_attribute('href').endswith('/spil')
  p.keyboard.press('Enter')
  model('spil')
  frame.click('#tilbage')
  p.wait_for_selector('.mapview')
  p.keyboard.press('/')
  p.fill('#query','ZZZZZZZ');assert 'Ingen match' in p.inner_text('#hits')
  p.fill('#query','Riddersalen');assert p.locator('#hits a').count()>0
  p.keyboard.press('Escape')
  route('#fortaelling/byen-paa-gulvet')
  click('[data-option="0"]');assert 'Prøv igen' in p.inner_text('#answer')
  click('[data-option="2"]');assert 'Rigtigt' in p.inner_text('#answer')
  click('.notice .primary');model('raad',0,True)
  shot('Raad-'+name)
  frame.click('#tilbage')
  p.wait_for_selector('fieldset')
  route('#bygning/christiansborg')
  assert p.locator('.chapters details').count()==24
  click('[data-plan]')
  p.wait_for_function("document.querySelector('#plan img').naturalWidth>0")
  p.keyboard.press('Escape')
  click('#del-salen summary');click('#del-salen .read')
  model('salen',0,True)
  frame.click('#tilbage')
  p.wait_for_selector('#del-salen[open]')
  print('Valg, historik, kort, søgning, 3D og rum ok',name,flush=True)
  close()
 two(base,1440,940,'stor')
 if len(sys.argv)>3:two(pathlib.Path(sys.argv[3]).resolve().as_uri(),390,844,'mobil')
 start(base+'#model/christiansborg/taarn',1280,800)
 model('taarn')
 p.reload()
 model('taarn')
 frame.click('#tilbage')
 p.wait_for_selector('.cards')
 close()
 start(base,980,650,True)
 click('.blue .primary')
 click('.fallback .primary')
 assert p.locator('.chapters details').count()==24
 print('Alternativ uden WebGL ok',flush=True)
 p.close()
 for w,h in [(320,640),(390,844),(744,960),(810,640),(1024,760),(1366,768)]:
  start(base,w,h)
  fits()
  if w==320:shot('Smal')
  for key in ['kort','tidslinje','fortaellinger','fortaelling/tre-kroner','bygning/christiansborg','bygning/aarhus-raadhus','om']:
   route('#'+key);fits()
   if key=='tidslinje':
    assert p.locator('.years li').count()==p.evaluate('HOUSES.length')
    assert p.locator('.years h2').first.inner_text()=='Østerlars Rundkirke'
    if w==1366:shot('Tidslinje')
   if w==1366 and key=='fortaellinger':shot('Historier')
   if w==390 and key=='bygning/aarhus-raadhus':shot('Bygning-mobil')
  close()
 print('Seks bredder ok',flush=True)
 br.close()
