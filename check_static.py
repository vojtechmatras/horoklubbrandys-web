#!/usr/bin/env python3
"""Dependency-free checks for all six public documents; no network or data writes."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote
import hashlib, re, shutil, sys, tempfile

ROOT = Path(__file__).parent
CANONICAL = 'https://horoklubbrandys.cz'
REGISTRY = 'https://or.justice.cz/ias/ui/rejstrik-firma.vysledky?subjektId=1103233&typ=PLATNY'
COLLECTION = 'https://or.justice.cz/ias/ui/vypis-sl-firma?subjektId=1103233'
ARES = 'https://ares.gov.cz/ekonomicke-subjekty/res/09666826'
EXTERNAL = {REGISTRY, COLLECTION, ARES}
PAGES = ['index.html','o-nas/index.html','krouzky/index.html','aktivity/index.html','kontakt/index.html','dokumenty/index.html']
URLS = ['/', '/o-nas/', '/krouzky/', '/aktivity/', '/kontakt/', '/dokumenty/']
ASSETS = {
 'logo-horoklub.png':'64af3222c03e96ead2edc27e2eef9d2685ddd7ea',
 'pozadi-portal-vysledku.png':'3d0dde1d6105c339b9849dcecde15ce53d85c6df',
 'favicon.png':'fdf7a74abbf9328999744e9deb146aa1e561e818',
}
PLACEHOLDER = re.compile(r'připravujeme|připravovan|nedokončen|coming\s+soon|under\s+construction|lorem\s+ipsum', re.I)
VOID = {'area','base','br','col','embed','hr','img','input','link','meta','param','source','track','wbr'}

class Page(HTMLParser):
 def __init__(self):
  super().__init__(convert_charrefs=True)
  self.tags=[];self.ids=[];self.text=[];self.links=[];self.refs=[];self.meta={};self.title=[];self.h1=[];self.nav=[];self.current=[];self.stack=[];self.lang=None;self.canonical=None;self.icon=None
 def handle_starttag(self,tag,attrs):
  d=dict(attrs);self.tags.append(tag)
  assert len(d)==len(attrs), 'Duplicate attribute'
  assert not any(k.startswith('on') or k in {'style','srcset','srcdoc'} for k in d), 'Active/inline attribute'
  if tag not in VOID:self.stack.append(tag)
  if 'id' in d:self.ids.append(d['id'])
  if tag=='html':self.lang=d.get('lang')
  if tag=='meta':
   key=d.get('name',d.get('charset',''));assert key not in self.meta,'Duplicate meta'
   self.meta[key]=d.get('content','')
  if tag=='a':
   self.links.append(d.get('href',''))
   if 'nav' in self.stack:self.nav.append(d)
   if 'aria-current' in d:self.current.append(d)
  if tag=='img':
   assert 'alt' in d,'Image alt missing'
   self.refs.append(d.get('src',''))
  if tag=='link':
   if d.get('rel')=='canonical':assert self.canonical is None;self.canonical=d.get('href')
   else:self.refs.append(d.get('href',''))
   if d.get('rel')=='icon':self.icon=d
 def handle_endtag(self,tag):
  assert self.stack and self.stack.pop()==tag,'Unbalanced HTML: '+tag
 def handle_data(self,data):
  self.text.append(data)
  if 'title' in self.stack:self.title.append(data)
  if 'h1' in self.stack:self.h1.append(data)

def check_css(css):
    assert not re.search(r'@import|https?://|url\s*\(', css, re.I), 'Unexpected CSS dependency'
    clean = re.sub(r'/\*.*?\*/', '', css, flags=re.S)
    stack = []; quote = None; escaped = False
    for c in clean:
        if escaped: escaped = False; continue
        if c == '\\': escaped = True; continue
        if quote:
            if c == quote: quote = None
            continue
        if c in '\"\'': quote = c
        elif c in '{([': stack.append(c)
        elif c in '})]':
            assert stack and stack.pop() == {'}':'{', ')':'(', ']':'['}[c], 'Unbalanced CSS'
    assert not stack and not quote, 'Unclosed CSS'
    for body in re.findall(r'\{([^{}]*)\}', clean):
        for declaration in body.split(';'):
            if declaration.strip():
                assert ':' in declaration and declaration.split(':', 1)[1].strip(), 'Empty CSS declaration'
    assert '@media' in css and ':focus-visible' in css, 'Responsive/focus rules missing'

def validate(root=ROOT):
 root=root.resolve();css=(root/'styles.css').read_text('utf-8-sig');parsed={};titles=[];descriptions=[];headings=[];all_external=set()
 for file,url in zip(PAGES,URLS):
  html=(root/file).read_text('utf-8-sig');p=Page();p.feed(html);assert not p.stack,'Unclosed HTML'
  parsed[file]=p;text=' '.join(' '.join(p.text).split())
  assert p.lang=='cs' and 'utf-8' in p.meta,'Language/encoding'
  assert p.tags.count('h1')==1 and p.tags.count('main')==1 and p.tags.count('nav')==1,'Heading/main/nav count'
  assert p.tags.count('title')==1 and p.tags.count('footer')==1,'Title/footer count'
  assert not set(p.tags).intersection({'script','form','iframe','video','audio','object','embed','base','style','input'}),'Unauthorized active content'
  assert not re.search(r'document\.cookie|script.google.com|docs.google.com|AKfy',html,re.I),'Private/active URL'
  assert not PLACEHOLDER.search(html),'Placeholder content'
  title=''.join(p.title);description=p.meta.get('description','');heading=''.join(p.h1)
  assert 'Horoklub Brandýs nad Labem, z.s.' in title and len(title)>38,'Title'
  assert 80<=len(description)<=220,'Description'
  assert heading.strip(),'Empty H1'
  titles.append(title);descriptions.append(description);headings.append(heading)
  assert p.meta.get('viewport')=='width=device-width, initial-scale=1'
  assert p.canonical==CANONICAL+url,'Canonical'
  for required in ['Horoklub Brandýs nad Labem, z.s.','09666826','Karla Tájka 1501','250 01 Brandýs nad Labem-Stará Boleslav','Městský soud v Praze','Oddíl L, vložka 74063','5. 12. 2020','Web horoklubbrandys.cz provozuje Horoklub','neziskový']:
   assert required in text,'Missing identity: '+file+':'+required
  assert len(text.split())>=180,'Insufficient content'
  assert p.links.count('mailto:horoklub@email.cz')>=2,'Contact'
  assert REGISTRY in p.links,'Registry'
  assert len(set(p.ids))==len(p.ids),'Duplicate IDs'
  assert len(p.nav)==6 and [a.get('href') for a in p.nav]==URLS,'Complete navigation'
  assert len(p.current)==1 and p.current[0] in p.nav and p.current[0].get('href')==url and p.current[0].get('aria-current')=='page','Current navigation'
  assert p.icon=={'rel':'icon','type':'image/png','sizes':'48x48','href':'/assets/favicon.png'},'Favicon reference'
  assert p.refs.count('/styles.css')==1,'Shared stylesheet'
 assert len(set(titles))==len(PAGES) and len(set(descriptions))==len(PAGES) and len(set(headings))==len(PAGES),'Duplicate page metadata/H1'
 for file,p in parsed.items():
  for ref in p.links+p.refs:
   assert ref,'Empty reference'
   u=urlsplit(ref)
   if u.scheme or ref.startswith('//'):
    if u.scheme=='mailto':assert ref=='mailto:horoklub@email.cz' and ref in p.links,'Unauthorized contact'
    else:
     assert ref in EXTERNAL and ref in p.links,'Unauthorized external address: '+ref
     all_external.add(ref)
    continue
   assert not u.query and not re.search(r'%2f|%5c|\\',ref,re.I),'Unexpected internal query/path'
   target=(root/u.path.lstrip('/') if u.path.startswith('/') else (root/file).parent/u.path).resolve()
   if not u.path:target=root/file
   if target.is_dir():target=target/'index.html'
   assert target.is_relative_to(root) and target.is_file(),'Missing/unsafe local resource: '+file+':'+ref
   if u.fragment:
    key=target.relative_to(root).as_posix();assert key in parsed and unquote(u.fragment) in parsed[key].ids,'Broken anchor'
 assert all_external==EXTERNAL,'Public sources missing'
 assert COLLECTION in parsed['dokumenty/index.html'].links and ARES in parsed['dokumenty/index.html'].links
 for name,expected in ASSETS.items():
  data=(root/'assets'/name).read_bytes();actual=hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()
  assert actual==expected,'Asset drift: '+name
 assert (root/'CNAME').read_text('utf-8').strip()=='horoklubbrandys.cz','Domain drift'
 check_css(css)
 return True

def negative_tests():
 mutations={
 'placeholder':lambda s:s.replace('Lezeme spolu.<br>','Připravujeme pro vás<br>'),
 'title':lambda s:s.replace('Úvod | Horoklub Brandýs nad Labem, z.s.','Úvod'),
 'description':lambda s:re.sub(r'(<meta name="description" content=")[^"]*',r'\1',s),
 'duplicate_h1':lambda s:s.replace('</main>','<h1>Druhý</h1></main>'),
 'ico':lambda s:s.replace('09666826','00000000'),
 'contact':lambda s:s.replace('mailto:horoklub@email.cz','mailto:jiny@example.com'),
 'foreign_url':lambda s:s.replace('</body>','<a href="https://example.com/">Cizí</a></body>'),
 'missing_asset':lambda s:s.replace('src="/assets/logo-horoklub.png"','src="/assets/missing.png"'),
 'script':lambda s:s.replace('</body>','<script src="tracker.js"></script></body>'),
 'canonical':lambda s:s.replace(CANONICAL,'https://example.com'),
 'current':lambda s:s.replace('aria-current="page"','aria-current="step"'),
 'missing_current':lambda s:s.replace(' aria-current="page"',''),
 'navigation':lambda s:s.replace('href="/krouzky/"','href="/absent/"'),
 'broken_anchor':lambda s:s.replace('#hlavni-obsah','#absent'),
 'cross_page_anchor':lambda s:s.replace('href="/o-nas/"','href="/o-nas/#absent"'),
 'inline_handler':lambda s:s.replace('<body ','<body onclick="alert(1)" '),
 'external_image':lambda s:s.replace('src="/assets/logo-horoklub.png"','src="https://example.com/logo.png"'),
 'unbalanced_html':lambda s:s.replace('</main>','</article>'),
 'missing_identity':lambda s:s.replace('Karla Tájka 1501','Jiná adresa'),
 }
 count=0
 with tempfile.TemporaryDirectory(prefix='hk-public-negative-') as tmp:
  root=Path(tmp)
  for file in PAGES+['styles.css','CNAME']+[str(Path('assets')/n) for n in ASSETS]:
   target=root/file;target.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(ROOT/file,target)
  original=(root/'index.html').read_text('utf-8-sig')
  def rejected(label):
   try:validate(root)
   except (AssertionError,FileNotFoundError):return
   raise AssertionError('Mutation was not rejected: '+label)
  for label,mutation in mutations.items():
   changed=mutation(original);assert changed!=original,label
   (root/'index.html').write_text(changed,encoding='utf-8');rejected(label);count+=1
  (root/'index.html').write_text(original,encoding='utf-8')
  missing=root/'kontakt/index.html';backup=missing.read_bytes();missing.unlink();rejected('missing_page');count+=1;missing.write_bytes(backup)
  sub=root/'o-nas/index.html';original_sub=sub.read_text('utf-8');home_desc=re.search(r'<meta name="description" content="([^"]+)"',original)[1]
  sub.write_text(re.sub(r'(<meta name="description" content=")[^"]*',lambda m:m[1]+home_desc,original_sub),encoding='utf-8');rejected('duplicate_description');count+=1;sub.write_text(original_sub,encoding='utf-8')
  css=(root/'styles.css').read_text('utf-8-sig')
  for label,changed in [('css_brace',css+'{'),('css_empty_value',css+'\n.probe{font-size:;}'),('css_external',css+'\n.probe{background:url(https://example.com/x)}')]:
   (root/'styles.css').write_text(changed,encoding='utf-8');rejected(label);count+=1
  (root/'styles.css').write_text(css,encoding='utf-8')
  asset=root/'assets/favicon.png';asset.write_bytes(asset.read_bytes()+b'drift');rejected('asset_hash');count+=1
 print(f'NEGATIVE_CHECKS_PASS: {count} rejected mutations')

if __name__=='__main__':
 validate();print('STATIC_CHECKS_PASS: six pages, navigation, references, metadata, assets, CSS')
 if '--self-test' in sys.argv:negative_tests()
