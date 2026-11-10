from pathlib import Path
import re
p=Path('dist/JoinUs.html');s=p.read_text()
hero=re.search(r'<section class="careers-hero wrap">[\s\S]*?</section>',s)
benefits=re.search(r'<section class="careers-benefits wrap">[\s\S]*?</section>',s)
if benefits:
 block=benefits.group()
 heading=re.search(r'<h2[\s\S]*?</h2>',block).group().replace('<h2 ','<h2 class="careers-benefits-title" ',1)
 grid=block[block.index('<div class="careers-benefit-grid">'):].removesuffix('</section>')
 h=hero.group();h=re.sub(r'<p\b[\s\S]*?</p>','',h)
 a=h.index('</h1>')+len('</h1>');h=h[:a]+heading+grid+h[a:]
 s=s[:benefits.start()]+s[benefits.end():]
 s=s.replace(hero.group(),h)
 p.write_text(s)
assert 'careers-benefits wrap' not in s
assert 'careers-lead' not in s
assert s.count('class="careers-benefit-grid"')==1
