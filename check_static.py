#!/usr/bin/env python3
"""Validate the public nonprofit page without network calls or dependencies."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit
import hashlib
import re
import shutil
import sys
import tempfile

ROOT = Path(__file__).parent
REGISTRY = 'https://or.justice.cz/ias/ui/rejstrik-firma.vysledky?subjektId=1103233&typ=PLATNY'
CANONICAL = 'https://horoklubbrandys.cz/'
ASSETS = {
    'logo-horoklub.png': '64af3222c03e96ead2edc27e2eef9d2685ddd7ea',
    'pozadi-portal-vysledku.png': '3d0dde1d6105c339b9849dcecde15ce53d85c6df',
    'favicon.png': 'fdf7a74abbf9328999744e9deb146aa1e561e818',
}
PLACEHOLDER = re.compile(r'připravujeme|připravovan|nedokončen|coming\s+soon|under\s+construction|lorem\s+ipsum', re.I)

class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.tags = []; self.ids = []; self.text = []; self.links = []; self.refs = []; self.meta = {}; self.title = []; self.in_title = False
    def handle_starttag(self, tag, attrs):
        d = dict(attrs); self.tags.append(tag)
        if 'id' in d: self.ids.append(d['id'])
        if tag == 'html': self.lang = d.get('lang')
        if tag == 'title': self.in_title = True
        if tag == 'meta': self.meta[d.get('name', d.get('charset', ''))] = d.get('content', '')
        if tag == 'a': self.links.append(d.get('href', ''))
        if tag == 'img':
            assert 'alt' in d, 'Image alt missing'
            self.refs.append(d.get('src', ''))
        if tag == 'link':
            if d.get('rel') == 'canonical': self.canonical = d.get('href')
            else: self.refs.append(d.get('href', ''))
            if d.get('rel') == 'icon': self.icon = d
    def handle_endtag(self, tag):
        if tag == 'title': self.in_title = False
    def handle_data(self, data):
        self.text.append(data)
        if self.in_title: self.title.append(data)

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
    html = (root/'index.html').read_text('utf-8-sig'); css = (root/'styles.css').read_text('utf-8-sig')
    p = Page(); p.feed(html)
    text = ' '.join(' '.join(p.text).split())
    assert p.lang == 'cs' and 'utf-8' in p.meta
    assert p.tags.count('h1') == 1 and p.tags.count('main') == 1, 'Heading/main count'
    assert not set(p.tags).intersection({'script','form','iframe','video','audio'}), 'Unauthorized active content'
    assert not re.search(r'\son\w+\s*=|document\.cookie|script.google.com|docs.google.com|AKfy', html, re.I)
    assert not PLACEHOLDER.search(html), 'Placeholder content'
    title = ''.join(p.title)
    assert title == 'Horoklub Brandýs nad Labem, z.s. | Lezeme spolu. Rosteme spolu.'
    assert 'neziskový' in p.meta.get('description', '').lower() and len(p.meta['description']) > 80
    assert p.meta.get('viewport') == 'width=device-width, initial-scale=1'
    assert p.canonical == CANONICAL
    for required in ['Horoklub Brandýs nad Labem, z.s.', '09666826', 'Karla Tájka 1501',
                     '250 01 Brandýs nad Labem-Stará Boleslav', 'Městský soud v Praze',
                     'Oddíl L, vložka 74063', '5. 12. 2020', 'Naše poslání', 'Co děláme',
                     'Kontakt a údaje spolku', 'Web horoklubbrandys.cz provozuje Horoklub',
                     'neziskový', 'Lezeme spolu.', 'Rosteme spolu.']:
        assert required in text, 'Missing identity/content: '+required
    assert p.links.count('mailto:horoklub@email.cz') == 2, 'Contact'
    assert p.links.count(REGISTRY) == 1, 'Official registry'
    assert len(set(p.ids)) == len(p.ids), 'Duplicate IDs'
    for ref in p.links + p.refs:
        assert ref, 'Empty reference'
        if ref.startswith('#'): assert ref[1:] in p.ids; continue
        if ref.startswith('mailto:'): assert ref == 'mailto:horoklub@email.cz'; continue
        if urlsplit(ref).scheme or ref.startswith('//'):
            assert ref == REGISTRY and ref in p.links, 'Unauthorized external address: '+ref
            continue
        target = (root/ref).resolve()
        assert target.is_relative_to(root.resolve()) and target.is_file(), 'Missing/unsafe local resource: '+ref
    assert p.icon == {'rel':'icon','type':'image/png','sizes':'48x48','href':'assets/favicon.png'}
    for name, expected in ASSETS.items():
        data = (root/'assets'/name).read_bytes()
        actual = hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()
        assert actual == expected, 'Asset drift: '+name
    assert (root/'CNAME').read_text('utf-8').strip() == 'horoklubbrandys.cz', 'Domain drift'
    check_css(css)
    return True

def negative_tests():
    mutations = {
        'placeholder': lambda s:s.replace('Lezeme spolu.<br>', 'Připravujeme pro vás<br>'),
        'title': lambda s:s.replace(' | Lezeme spolu. Rosteme spolu.</title>', '</title>'),
        'description': lambda s:re.sub(r'(<meta name="description" content=")[^"]*', r'\1', s),
        'duplicate_h1': lambda s:s.replace('</main>', '<h1>Druhý nadpis</h1></main>'),
        'ico': lambda s:s.replace('09666826','00000000'),
        'contact': lambda s:s.replace('mailto:horoklub@email.cz','mailto:jiny@example.com'),
        'foreign_url': lambda s:s.replace('</body>','<a href="https://example.com/">Cizí odkaz</a></body>'),
        'missing_asset': lambda s:s.replace('src="assets/logo-horoklub.png"','src="assets/missing.png"'),
        'script': lambda s:s.replace('</body>','<script src="tracker.js"></script></body>'),
        'canonical': lambda s:s.replace(CANONICAL,'https://example.com/'),
    }
    count = 0
    with tempfile.TemporaryDirectory(prefix='hk-public-negative-') as tmp:
        root = Path(tmp); shutil.copytree(ROOT/'assets',root/'assets')
        for file in ['index.html','styles.css','CNAME']: shutil.copyfile(ROOT/file,root/file)
        original = (root/'index.html').read_text('utf-8-sig')
        def rejected(label):
            try: validate(root)
            except (AssertionError, FileNotFoundError): return
            raise AssertionError('Mutation was not rejected: '+label)
        for label, mutation in mutations.items():
            changed = mutation(original); assert changed != original, label
            (root/'index.html').write_text(changed,encoding='utf-8'); rejected(label); count += 1
        (root/'index.html').write_text(original,encoding='utf-8')
        css = (root/'styles.css').read_text('utf-8-sig')
        for label, changed in [('css_brace',css+'{'),('css_empty_value',css+'\n.probe{font-size:;}')]:
            (root/'styles.css').write_text(changed,encoding='utf-8'); rejected(label); count += 1
        (root/'styles.css').write_text(css,encoding='utf-8')
        asset=root/'assets/favicon.png';asset.write_bytes(asset.read_bytes()+b'drift');rejected('asset_hash');count += 1
    print(f'NEGATIVE_CHECKS_PASS: {count} rejected mutations')

if __name__ == '__main__':
    validate(); print('STATIC_CHECKS_PASS')
    if '--self-test' in sys.argv: negative_tests()
