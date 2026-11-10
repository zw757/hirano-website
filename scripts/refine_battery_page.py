"""Battery-specific layout refinements, also applied after page generation."""
from pathlib import Path
import re,shutil

def refine():
 root=Path('dist');page=root/'battery.html';s=page.read_text()
 s=s.replace('class="interior product-detail"','class="interior product-detail battery-detail"')
 s=re.sub(r'<div class="detail-facts wrap">[\s\S]*?</div></div>','',s,count=1)
 # The fact strip has three nested divs; match it exactly up to the next section.
 if '<div class="detail-facts wrap">' in s:
  s=re.sub(r'<div class="detail-facts wrap">[\s\S]*?(?=<section)','',s,count=1)
 s=re.sub(r'<section class="detail-enquiry wrap">[\s\S]*?</section>','',s,count=1)
 if 'class="detail-capabilities"' not in s:
  features=next(m for m in re.finditer(r'<section class="detail-section wrap">[\s\S]*?</section>',s) if 'detail-feature-grid' in m.group())
  block=features.group().replace('class="detail-section wrap"','class="detail-capabilities"',1)
  s=s[:features.start()]+s[features.end():]
  hero=re.search(r'<section class="detail-hero wrap">[\s\S]*?</section>',s)
  s=s[:hero.end()-len('</section>')]+block+s[hero.end()-len('</section>'):]
 for model in ['LB-48456-003-A0','FB25P-LB48420-MY-B80','8FBN25-48560W433-HNN-D2']:
  target=root/'assets'/('model-'+model+'.png')
  source=Path('../reference')/(model+'.png')
  if source.exists():shutil.copyfile(source,target)
  old=f'<th scope="row">{model}</th>'
  s=s.replace(old,f'<th scope="row"><div class="model-identity"><img src="assets/{target.name}" alt="{model}" loading="lazy"><span>{model}</span></div></th>')
 page.write_text(s)
 assert 'detail-facts' not in s
 assert 'detail-enquiry' not in s
 assert s.count('class="detail-capabilities"')==1
 assert s.count('class="model-identity"')==3

if __name__=='__main__':
 refine()
 print('Refined battery hero, removed repeated sections, and added 3 model photos')
