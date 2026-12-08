#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
# Verify the public artifact boundary, master fidelity and usable navigation.
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit,unquote
import json,hashlib
R=Path(__file__).resolve().parents[1];O=R/'_site';p=json.loads((R/'site/product.json').read_text())
class Page(HTMLParser):
    def __init__(self):super().__init__();self.ids=[];self.links=[];self.h1=0;self.lang=None;self.assets=[]
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if 'id' in a:self.ids.append(a['id'])
        if tag=='h1':self.h1+=1
        if tag=='html':self.lang=a.get('lang')
        if tag=='a' and a.get('href'):self.links.append(a['href'])
        if tag in ['img','script'] and a.get('src'):self.assets.append(a['src'])
        if tag=='link' and a.get('rel') in ['stylesheet','icon','preload']:self.assets.append(a['href'])
a=Page();a.feed((O/'index.html').read_text());assert a.h1==1 and a.lang=='en';assert len(a.ids)==len(set(a.ids))
for link in a.links+a.assets:
 u=urlsplit(link)
 if u.scheme or u.netloc:continue
 path=O/unquote(u.path) if u.path else O/'index.html'
 assert path.is_file(),str(path)
 if u.fragment and path==O/'index.html':assert unquote(u.fragment) in a.ids,link
for asset in a.assets:assert not urlsplit(asset).scheme,'Runtime asset must be self-hosted: '+asset
for label,url in p['resources']:assert (R/url).is_file(),url
for f in O.rglob('*'):assert not f.is_symlink()
assert not (O/'.git').exists() and not (O/'.github').exists() and not (O/'site').exists()
if p['master']:
 assert (O/'master.html').read_bytes()==(R/p['master']).read_bytes(),'Canonical master changed in projection'
 m=Page();m.feed((O/'master.html').read_text());legacy=(O/'product-assets/legacy-fragments.js').read_text()
 for ident in m.ids:assert json.dumps(ident) in legacy,'Missing legacy anchor: '+ident
assert (O/'product-assets/LICENSE-APACHE-2.0.txt').read_bytes()==(R/'site/LICENSE').read_bytes()
assert (O/'product-assets/SITE-NOTICE.md').read_bytes()==(R/'site/NOTICE.md').read_bytes()
licenses=Page();licenses.feed((O/'site-licenses.html').read_text())
for link in licenses.links+licenses.assets:
 u=urlsplit(link)
 if not u.scheme and not u.netloc:assert (O/unquote(u.path)).is_file(),link
assert 'site-licenses.html' in a.links
assert 'https://creativecommons.org/licenses/by/4.0/legalcode.en' in licenses.links
for font in ['fraunces','inter','jetbrainsmono']:
 assert (O/('product-assets/'+font+'-OFL.txt')).read_bytes()==(R/('site/assets/'+font+'-OFL.txt')).read_bytes()
r=json.loads((O/'publication.json').read_text());assert r['landing_sha256']==hashlib.sha256((O/'index.html').read_bytes()).hexdigest()
print('PASS: artifact, source fidelity, local links, self-hosted assets and legacy anchors — '+p['repo'])
