#!/usr/bin/env python3
"""Validate generated production HTML and sitemap using only the standard library."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlparse, unquote
import json
import re
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
BASE = 'https://www.greatvision.net'

class Document(HTMLParser):
    def __init__(self, text):
        super().__init__(convert_charrefs=True)
        self.title = ''
        self.h1 = 0
        self.ids = []
        self.refs = []
        self.meta = {}
        self.canonical = []
        self.graphs = []
        self.in_title = False
        self.in_json = False
        self.json_text = ''
        self.in_script = False
        self.visible = []
        self.feed(text)
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if 'id' in a: self.ids.append(a['id'])
        if tag == 'h1': self.h1 += 1
        if tag == 'title': self.in_title = True
        if tag == 'script':
            self.in_script = True
            self.in_json = a.get('type') == 'application/ld+json'
        if tag == 'meta': self.meta[a.get('name',a.get('property',''))] = a.get('content','')
        if tag == 'link' and a.get('rel') == 'canonical': self.canonical.append(a.get('href'))
        for attr in ('href','src'):
            if attr in a: self.refs.append(a[attr])
    def handle_endtag(self, tag):
        if tag == 'title': self.in_title = False
        if tag == 'script':
            if self.in_json:
                self.graphs.append(json.loads(self.json_text))
                self.json_text = ''
            self.in_script = self.in_json = False
    def handle_data(self, data):
        if self.in_title: self.title += data
        if self.in_json: self.json_text += data
        if not self.in_script: self.visible.append(data)

manifest = json.loads((ROOT/'scripts/page_manifest.json').read_text())
assert len(manifest) == 16
pages = {name:Document((ROOT/name).read_text()) for name in manifest}
assert len({doc.title for doc in pages.values()}) == len(pages), 'Duplicate titles'
assert len({doc.meta['description'] for doc in pages.values()}) == len(pages), 'Duplicate descriptions'
supported = ('Claude', 'Gemini', 'DeepSeek', 'Kimi', 'Seedance')
for name in pages:
    text = (ROOT/name).read_text()
    assert not re.search(r'\b(Qwen|Doubao|Hunyuan|MiniMax)\b', text, re.I), f'{name}: removed model remains'
for name in ('index.html', 'token-supply.html', 'faq.html', 'contact.html'):
    for model in supported:
        assert model in ' '.join(pages[name].visible), f'{name}: missing supported model {model}'
checks = 0
for name,doc in pages.items():
    assert doc.h1 == 1, f'{name}: expected exactly one H1'
    assert len(doc.ids) == len(set(doc.ids)), f'{name}: duplicate IDs'
    assert doc.canonical == [manifest[name]['url']], f'{name}: canonical mismatch'
    assert doc.meta['robots'].startswith('index'), f'{name}: unexpected noindex'
    for key in ('description','og:title','og:description','og:image','og:url','twitter:card','twitter:image'):
        assert doc.meta.get(key), f'{name}: missing {key}'
    assert doc.meta['og:url'] == doc.canonical[0]
    assert doc.graphs and doc.graphs[0]['@context'] == 'https://schema.org'
    assert not re.search(r'\b(GPU|H100|A100|RTX\s*4090)\b',' '.join(doc.visible),re.I), f'{name}: retired service copy'
    for ref in doc.refs + [doc.meta['og:image'],doc.meta['twitter:image']]:
        u = urlparse(ref)
        if u.scheme in ('mailto','data','tel'): continue
        if u.netloc and u.netloc != 'www.greatvision.net': continue
        path = unquote(u.path).lstrip('/')
        target = name if not path else ('index.html' if path == '/' else path)
        if u.netloc and not path: target = 'index.html'
        assert (ROOT/target).is_file(), f'{name}: broken local reference {ref}'
        if u.fragment:
            other = pages.get(target)
            if other: assert unquote(u.fragment) in other.ids, f'{name}: broken anchor {ref}'
        checks += 1
    for node in doc.graphs[0]['@graph']:
        if node['@type'] == 'Organization': assert 'sameAs' not in node
        if node['@type'] == 'FAQPage':
            visible = ' '.join(' '.join(doc.visible).split())
            for q in node['mainEntity']:
                assert q['name'] in visible and q['acceptedAnswer']['text'] in visible, 'FAQ schema must match visible text'
    print('PASS',name)
ns={'s':'http://www.sitemaps.org/schemas/sitemap/0.9'}
tree=ET.parse(ROOT/'sitemap.xml')
locs=[x.text for x in tree.findall('.//s:loc',ns)]
assert set(locs)=={p['url'] for p in manifest.values()}
assert len(locs)==len(set(locs))
for x in tree.findall('.//s:lastmod',ns): assert re.fullmatch(r'\d{4}-\d{2}-\d{2}',x.text)
for retired in ('gpu-rental.html','blog-h100-vs-a100.html'): assert not (ROOT/retired).exists()
notfound=Document((ROOT/'404.html').read_text())
assert notfound.meta['robots'].startswith('noindex')
assert (ROOT/'googlef1fe757020d8fa08.html').read_text().strip()=='google-site-verification: googlef1fe757020d8fa08.html'
assert (ROOT/'CNAME').read_text().strip()=='www.greatvision.net'
assert BASE+'/sitemap.xml' in (ROOT/'robots.txt').read_text()
print(f'PASS: {len(pages)} indexed pages; {checks} references; valid sitemap/JSON-LD; retained verification/CNAME; retired URLs removed.')
