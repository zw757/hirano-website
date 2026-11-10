from pathlib import Path
import re
p=Path('dist/JoinUs.html');s=p.read_text()
if 'careers-gallery-heading' not in s:
 s=re.sub(r'(<section class="careers-team wrap"[^>]*>)(<h2[^>]*>.*?</h2>)',r'\1<div class="careers-gallery-heading">\2<button type="button" class="gallery-motion" aria-pressed="false">Pause slideshow</button></div>',s,count=1)
if 'src="careers-gallery.js' not in s:s=s.replace('</body>','<script src="careers-gallery.js"></script></body>')
p.write_text(s)
p=Path('scripts/recruitment-pages.py');s=p.read_text();hook="exec(Path('scripts/enhance-careers-gallery.py').read_text())"
if hook not in s:s+='\n'+hook+'\n'
p.write_text(s)
