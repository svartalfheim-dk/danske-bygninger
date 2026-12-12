"""Åbn alle modeller og følg rundvisninger, fortællinger, ståsteder og kort."""
import sys,os
from pathlib import Path
from playwright.sync_api import sync_playwright
base=sys.argv[1]
out=Path(sys.argv[2] if len(sys.argv)>2 else 'prøver')
out.mkdir(parents=True,exist_ok=True)
with sync_playwright() as pw:
 br=pw.chromium.launch(executable_path=os.environ.get('CHROMIUM') or None,headless=True,args=['--no-sandbox','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
 def start(url,width,height):
  global errors,page
  errors=[]
  page=br.new_page(viewport=dict(width=width,height=height),reduced_motion='reduce',is_mobile=width<500,has_touch=width<500)
  page.set_default_timeout(14500)
  page.on('pageerror',lambda e: errors.append(str(e)))
  page.on('console',lambda m:errors.append(str(m.text)) if m.type=='error' else None)
  page.goto(url)
  page.wait_for_function('!!window.HOUSES')
  page.evaluate('document.fonts.ready')
 def shot(name):
  page.mouse.move(1,1);page.wait_for_timeout(144)
  page.screenshot(path=str(out/(name+'.png')))
 def click(sel):page.locator(sel).first.click()
 def route(hash):
  page.evaluate('h=>location.hash=h',hash)
  page.wait_for_function('h=>location.hash===h && lastRoute===h',arg=hash)
 def view(expr='true'):
  page.locator('#viewer iframe').wait_for()
  f=page.frames[1]
  f.wait_for_function('!!window.modelStatus && !modelStatus().flight && ('+expr+')')
  f.evaluate('new Promise(done=>requestAnimationFrame(()=>requestAnimationFrame(()=>done(true))))')
  assert f.evaluate('modelStatus().triangles>0'),page.url
  assert not errors,errors[:2]
  return f
 def leave(f):
  f.click('#tilbage')
  page.wait_for_selector('#site')
  assert not errors,errors[:2]
 def fits():assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+1'),(page.url,page.viewport_size)
 def checkpins(w):
  route('#kort')
  page.wait_for_timeout(200)
  pins=page.evaluate("""[...document.querySelectorAll('.pin span')].map(e=>[e.textContent,...['x','y','right','bottom'].map(k=>e.getBoundingClientRect()[k])])""")
  for i,(name,x,y,r,b) in enumerate(pins):
   assert x>=0 and r<=w,('Afskåret',name,w)
   for label,l,t,q,u in pins[i+1:]:
    assert l>=r or x>=q or t>=b or y>=u,('Overlap',name,label,w)
 for w,h in [(320,640),(390,844),(540,800),(750,880),(800,650),(1024,760),(1440,940)]:
  start(base,w,h);checkpins(w);fits()
  if w in [320,390,800,1440]:shot('Danmark'+str(w))
  for k in page.evaluate('HOUSES.map(b=>b.id)'):
   route('#bygning/'+k);fits()
  assert not errors,errors[:2]
  page.close()
 start(base,1366,850)
 data=page.evaluate('HOUSES.map(({id,parts,stories,places})=>({id,parts:parts.map(p=>p.key),places,stories:stories.map(s=>[s.id,s.quiz[2],s.part,!!s.inside])}))')
 assert len(data)>=10
 route('#tidslinje')
 assert page.locator('.years li').count()==len(data)
 shot('Tidslinje')
 route('#kort')
 for city,n in [('København',3),('Aarhus',2),('Sønderborg',1)]:
  click('[data-city=\"'+city+'\"]')
  page.wait_for_selector('.maplist h2:text-is(\"'+city+'\")')
  assert page.locator('.maplist article').count()==n
 for item in data:
  k=item['id']
  route('#bygning/'+k)
  assert page.locator('.chapters details').count()==len(item['parts'])
  click('[data-plan]')
  page.wait_for_function("document.querySelector('#plan img').naturalWidth>0")
  page.keyboard.press('Escape')
  click('.record .primary')
  f=view()
  shot('Model-'+k)
  if item['places']:
   state=f.evaluate('modelStatus()')
   assert all(x in state['parts'] for x in item['parts'])
   f.click('#explode')
   f=view("modelStatus().e===1")
   assert all(any(v!=0 for v in b['offset']) for tag,b in f.evaluate('modelStatus().parts').items() if tag!='sokkel')
   shot('Adskilt-'+k)
   f.locator('#pins .pin:visible').first.click()
   view("!!modelStatus().focus")
   f.click('[data-act=isolate]')
   view("!!modelStatus().solo")
   state=f.evaluate("modelStatus()")
   assert sum(p['visible'] for p in state['parts'].values())==1
   f.focus('#model')
   page.keyboard.press('ArrowRight')
   assert f.evaluate('modelStatus().eye')!=state['eye']
   f.click('#plus')
   assert f.evaluate('modelStatus().distance')<state['distance']
   f.click('[data-act=isolate]')
   view("!modelStatus().solo")
   f.click('[data-act=close]')
   view('!modelStatus().focus')
   f.click('#explode');view('modelStatus().e===0')
   f.click('#roof');view('modelStatus().cutaway')
   shot('Snit-'+k)
   f.click('#roof');view('!modelStatus().cutaway')
   f.click('#browse');f.click('[data-act=tour]')
   seen=set()
   for ix in range(len(item['parts'])):
    view("!!modelStatus().focus")
    seen.add(f.evaluate('modelStatus().solo'))
    assert str(ix+1)+' / '+str(len(item['parts'])) in f.locator('.bottom').inner_text(),(k,ix)
    f.click('[data-act=next]')
   view('!modelStatus().focus')
   assert seen==set(item['parts'])
   for key in item['places']:
    f.click('#rooms')
    f.click('[data-room="'+key+'"]')
    view('modelStatus().inside')
    shot('Sted-'+k+'-'+key)
    f.click('#nextpoint')
    assert f.evaluate('modelStatus().point')==1
    shot('Andet-'+k+'-'+key)
    f.click('#return',timeout=2000) if f.locator('#return').is_visible() else f.press('body','Escape')
    f.click('#brand')
    view('!modelStatus().inside')
  leave(f)
  for s,a,part,inside in item['stories']:
   route('#fortaelling/'+s);fits()
   click('[data-option="'+str(a)+'"]')
   assert 'Rigtigt' in page.inner_text('#answer')
   assert page.locator('.notice a').get_attribute('href')=='#model/'+k+'/'+part+('/inde' if inside else '')
  print(k,'ok',len(item['parts']),len(item['stories']),flush=True)
 page.close()
 if len(sys.argv)>3:
  start(Path(sys.argv[3]).resolve().as_uri(),390,844)
  for item in data:
   k=item['id']
   route('#bygninger')
   click('[data-house="'+k+'"] .apart')
   click('[data-house="'+k+'"] .primary')
   f=view('modelStatus().e===1')
   shot('Mobil-'+k)
   assert f.evaluate('document.documentElement.scrollWidth<=innerWidth+1'),k
   leave(f)
   assert page.locator('[data-house="'+k+'"] .apart').inner_text()=='Saml'
   print('Lokal fil på mobil',k,'ok',flush=True)
  page.close()
 br.close()
