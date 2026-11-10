"""Build local, multilingual search from the actual page sections and FAQ source."""
from pathlib import Path
from html.parser import HTMLParser
import json,re,html
R=Path('dist');T=json.loads((R/'translations.js').read_text().removeprefix('const translations = ').strip().rstrip(';'))
langs=('en','zh','ja','es')
class Node:
 def __init__(self,tag='',attrs=()): self.tag=tag;self.attrs=dict(attrs);self.children=[]
 def walk(self):
  yield self
  for c in self.children:
   if isinstance(c,Node):yield from c.walk()
class Parser(HTMLParser):
 def __init__(self,s):
  super().__init__(convert_charrefs=True);self.root=Node();self.stack=[self.root];self.feed(s)
 def handle_starttag(self,tag,attrs):
  n=Node(tag,attrs);self.stack[-1].children.append(n)
  if tag not in {'area','base','br','col','embed','hr','img','input','link','meta','param','source','track','wbr'}:self.stack.append(n)
 def handle_endtag(self,tag):
  for i in range(len(self.stack)-1,0,-1):
   if self.stack[i].tag==tag:self.stack=self.stack[:i];break
 def handle_data(self,d):self.stack[-1].children.append(d)
def clean(s):return re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]*>',' ',s))).strip()
def text(n,lang):
 if isinstance(n,str):return n
 if n.tag in {'script','style','svg'} or n.attrs.get('aria-hidden')=='true':return ''
 en=' '.join(text(c,'en') for c in n.children)
 if 'data-zh' in n.attrs:
  zh=n.attrs['data-zh'];key=n.attrs.get('data-copy-key',zh)
  if lang=='zh':return clean(zh)
  if lang!='en':return clean(T.get(key,{}).get(lang,en))
 return ' '.join(text(c,lang) for c in n.children)
pages={
 'index.html':('Home','首页','ホーム','Inicio'),
 'about.html':('About Hirano','关于平野','Hiranoについて','Acerca de Hirano'),
 'products.html':('Our products','我们的产品','製品一覧','Nuestros productos'),
 'JoinUs.html':('Join us','加入我们','採用情報','Únete a nosotros'),
 'contact.html':('Contact','联系我们','お問い合わせ','Contacto'),
 'battery.html':('Lithium battery packs','动力锂电池包','リチウムバッテリーパック','Baterías de litio'),
 'chargers.html':('Fast chargers','高频快速充电机','急速充電器','Cargadores rápidos'),
 'EnergyStorage.html':('Energy storage','储能系统','蓄電システム','Almacenamiento de energía'),
 'NewTechnology.html':('Battery technology','新一代电池技术','バッテリー技術','Tecnología de baterías')}
entries=[]
for file,names in pages.items():
 p=R/file;s=p.read_text();i=0
 def anchor(m):
  global i
  i+=1
  return m.group() if re.search(r'\bid=',m.group()) else m.group()[:-1]+f' id="search-section-{i}">'
 s=re.sub(r'<section\b[^>]*>',anchor,s)
 if 'src="search-index.js' not in s:s=re.sub(r'(<script src="app.js[^>]*>)',r'<script src="search-index.js"></script>\1',s)
 p.write_text(s);root=Parser(s).root
 containers=[n for n in root.walk() if n.tag=='main']
 if not containers:continue
 main=containers[0]
 # Page results cover the complete main content; section results jump directly to each heading.
 entries.append({'url':file,'page':dict(zip(langs,names)),'title':dict(zip(langs,names)),'text':{l:clean(text(main,l)) for l in langs},'primary':True})
 for n in main.walk():
  if n.tag!='section' or 'id' not in n.attrs:continue
  headings=[c for c in n.walk() if c.tag in {'h1','h2'}]
  if not headings:continue
  if 'recruitment-jobs' in n.attrs.get('class',''):continue
  entries.append({'url':file+'#'+n.attrs['id'],'page':dict(zip(langs,names)),'title':{l:clean(text(headings[0],l)) for l in langs},'text':{l:clean(text(n,l)) for l in langs}})
# FAQ answers are hydrated in React, so index their actual translated source as well.
source=Path('src/faq-entry.tsx').read_text();q=json.JSONDecoder().raw_decode(source.split('const questions = ',1)[1])[0]
for key,file in [('products','products.html'),('contact','contact.html')]:
 for item in q[key]:
  entries.append({'url':file+'#faq','page':dict(zip(langs,pages[file])),'title':{l:item[l][0] for l in langs},'text':{l:item[l][1] for l in langs}})
(R/'search-index.js').write_text('window.hiranoSearchIndex = '+json.dumps(entries,ensure_ascii=False,separators=(',',':'))+';\n')
print(f'Indexed {len(entries)} pages, sections, and FAQ answers in four languages.')
