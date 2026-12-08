#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
# Build a static product projection; canonical master source stays at repository root.
from pathlib import Path
from html import escape
from html.parser import HTMLParser
from string import Template
import hashlib,json,shutil,subprocess
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'_site'
SITE=ROOT/'site'
class Ids(HTMLParser):
    def __init__(self):super().__init__();self.ids=set()
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if a.get('id'):self.ids.add(a['id'])
        if tag=='a' and a.get('name'):self.ids.add(a['name'])
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def esc(s):return escape(str(s),quote=True)
p=json.loads((SITE/'product.json').read_text())
family=json.loads((SITE/'family.json').read_text())
if OUT.exists():shutil.rmtree(OUT)
OUT.mkdir()
tracked=subprocess.check_output(['git','ls-files','-z'],cwd=ROOT).decode().split('\0')
for rel in tracked:
    if not rel or rel.split('/')[0] in ['site','tests','.github'] or any(x.startswith('.') for x in Path(rel).parts):continue
    source=ROOT/rel
    if not source.is_file() or source.is_symlink():continue
    target=OUT/('master.html' if rel=='index.html' else rel)
    target.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(source,target)
shutil.copytree(SITE/'assets',OUT/'product-assets')
shutil.copy2(SITE/'LICENSE',OUT/'product-assets/LICENSE-APACHE-2.0.txt')
shutil.copy2(SITE/'NOTICE.md',OUT/'product-assets/SITE-NOTICE.md')
ids=Ids()
if p['master']:ids.feed((ROOT/p['master']).read_text())
legacy='const masterIds='+json.dumps(sorted(ids.ids))+';\n'
legacy+='try { const id=decodeURIComponent(location.hash.slice(1)); if(id && masterIds.includes(id) && !document.getElementById(id)) location.replace("master.html"+location.hash); } catch (_) {}\n'
(OUT/'product-assets/legacy-fragments.js').write_text(legacy)
v={k:esc(p[k]) for k in ['description','site_url','kind','lead','primary_url','primary_label','secondary_url','secondary_label','technical_name','status','status_detail','purpose','purpose_body','diagram_title','diagram_note','source_url']}
v.update(title=esc(p['name']),number=str(next(i for i,x in enumerate(family,1) if x['repo']==p['repo'])).zfill(2),headline='<br>'.join(esc(s) for s in p['headline'].split('\n')))
v['no_script']=''  # Primary/footer master links also work without JavaScript.
v['diagram']=''.join(f'<li><span class="num">{esc(n)}</span><div><strong>{esc(t)}</strong><p>{esc(d)}</p></div></li>' for n,t,d in p['diagram'])
v['features']=''.join(f'<article class="feature"><span class="micro">{i:02d}</span><h3>{esc(t)}</h3><p>{esc(d)}</p></article>' for i,(t,d) in enumerate(p['features'],1))
v['steps']=''.join(f'<li><span class="micro">{i:02d}</span><h3>{esc(t)}</h3><p>{esc(d)}</p></li>' for i,(t,d) in enumerate(p['steps'],1))
v['resources']=''.join(f'<a href="{esc(p["source_url"]+"/blob/main/"+url)}">{esc(label)} ↗</a>' for label,url in p['resources'])
v['faqs']=''.join(f'<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q,a in p['faqs'])
v['family']=''.join(f'<a class="family-link" href="{esc(x["site_url"])}"><span><strong>{esc(x["name"])}</strong><small>{esc(x["kind"])}</small></span><span class="arrow" aria-hidden="true">↗</span></a>' for x in family if x['repo']!=p['repo'])
v['docs_url']='master.html' if p['master'] else p['source_url']+'/blob/main/README.md';v['docs_label']='Technical master' if p['master'] else 'Technical documentation';v['openness_url']=p['source_url']+'/blob/main/OPENNESS.md'
(OUT/'index.html').write_text(Template((SITE/'template.html').read_text()).substitute(v))
(OUT/'site-licenses.html').write_text(Template((SITE/'licenses.html').read_text()).substitute(v))
record={'repository':p['source_url'],'revision':subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip(),'site_url':p['site_url'],'product_content_sha256':sha(SITE/'product.json'),'landing_sha256':sha(OUT/'index.html'),'canonical_master_source':p['master'],'published_master_sha256':sha(OUT/'master.html') if p['master'] else None}
(OUT/'publication.json').write_text(json.dumps(record,indent=2)+'\n')
(OUT/'robots.txt').write_text('User-agent: *\nAllow: /\nSitemap: '+p['site_url']+'sitemap.xml\n')
urls=[p['site_url']]+([p['site_url']+'master.html'] if p['master'] else [])
(OUT/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join('<url><loc>'+esc(u)+'</loc></url>' for u in urls)+'</urlset>\n')
(OUT/'.nojekyll').write_text('')
print('Built '+p['name']+'; canonical master preserved' if p['master'] else 'Built '+p['name'])
