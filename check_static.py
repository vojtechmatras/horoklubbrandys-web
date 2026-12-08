#!/usr/bin/env python3
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlparse
import hashlib, re
root=Path(__file__).parent
ICON='https://vojtechmatras.github.io/horoklub-public-assets/favicon-32.png'
EXTERNAL={ICON,'https://developers.google.com/terms/api-services-user-data-policy','https://myaccount.google.com/connections','https://uoou.gov.cz/'}
class P(HTMLParser):
 def __init__(self): super().__init__();self.refs=[];self.links=[];self.scripts=0;self.forms=0;self.icons=[]
 def handle_starttag(self,tag,attrs):
  d=dict(attrs)
  if tag=='script':self.scripts+=1
  if tag=='form':self.forms+=1
  if tag=='img':self.refs.append(d.get('src'))
  if tag=='link' and d.get('rel') in ('icon','apple-touch-icon','stylesheet'):self.refs.append(d.get('href'))
  if tag=='link' and d.get('rel')=='icon':self.icons.append(d)
  if tag=='a':self.links.append(d.get('href'))
for relative in ['index.html','ochrana-osobnich-udaju/index.html']:
 path=root/relative;html=path.read_text('utf-8');p=P();p.feed(html)
 assert html.count('<h1>')==1 and not p.scripts and not p.forms
 assert p.icons==[{'rel':'icon','type':'image/png','sizes':'32x32','href':ICON}]
 assert not re.search(r'AKfy|apps-script|script.google.com|docs.google.com|client_secret|[0-9]+-[A-Za-z0-9_-]+.apps.googleusercontent.com',html)
 for ref in p.refs+p.links:
  assert ref
  if ref.startswith('mailto:'):assert ref=='mailto:horoklub@email.cz';continue
  if urlparse(ref).scheme:assert ref in EXTERNAL,ref;continue
  dest=(root/ref.lstrip('/')) if ref.startswith('/') else path.parent/ref
  if ref.endswith('/'):dest=dest/'index.html'
  assert dest.is_file(),ref
home=(root/'index.html').read_text('utf-8');privacy=(root/'ochrana-osobnich-udaju/index.html').read_text('utf-8');css=(root/'styles.css').read_text('utf-8')
assert 'Připravujeme pro vás' in home and 'Lezení, pohyb, dobrodružství a radost ze společných zážitků.' in home
assert 'href="/ochrana-osobnich-udaju/"' in home and 'id="aplikace"' in home
assert 'Pracovní návrh ke schválení' in privacy and 'noindex' in privacy
assert all('id="zasady-'+str(i)+'"' in privacy for i in range(1,10))
assert 'Limited Use' in privacy and 'K doplnění před zveřejněním' in privacy
assert css.count('{')==css.count('}') and '@media' in css
for asset,expected in [('logo-horoklub.png','64af3222c03e96ead2edc27e2eef9d2685ddd7ea'),('pozadi-portal-vysledku.png','3d0dde1d6105c339b9849dcecde15ce53d85c6df')]:
 data=(root/'assets'/asset).read_bytes();assert hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()==expected
print('STATIC_CHECKS_PASS: 2 pages, links, draft/legal markers, canonical favicon, unchanged original assets')
