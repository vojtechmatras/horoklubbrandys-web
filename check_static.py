#!/usr/bin/env python3
from pathlib import Path
from html.parser import HTMLParser
import re
root=Path(__file__).parent
class P(HTMLParser):
 def __init__(self):super().__init__();self.refs=[];self.links=[];self.scripts=0
 def handle_starttag(self,tag,attrs):
  d=dict(attrs)
  if tag=='script':self.scripts+=1
  if tag=='img':self.refs.append(d.get('src'))
  if tag=='link' and d.get('rel') in ('icon','apple-touch-icon','stylesheet'):self.refs.append(d.get('href'))
  if tag=='a':self.links.append(d.get('href'))
html=(root/'index.html').read_text('utf-8')
css=(root/'styles.css').read_text('utf-8')
p=P();p.feed(html)
assert 'horoklubbrandys.cz' in html and 'horoclub.cz' not in html and 'horoklub.cz' not in html
assert html.count('<h1>')==1 and 'Připravujeme pro vás' in html
assert 'Lezení, pohyb, dobrodružství a radost ze společných zážitků.' in html
assert 'mailto:horoklub@email.cz' in p.links and not p.scripts
assert not re.search(r'https?://',html+css)
for f in p.refs:assert f and (root/f).is_file(),f
assert '@media' in css and css.count('{')==css.count('}')
print('STATIC_CHECKS_PASS')
