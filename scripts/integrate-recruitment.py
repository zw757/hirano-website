from pathlib import Path
import re
R=Path('dist');p=R/'JoinUs.html';s=p.read_text()
if 'id="campus-panel"' not in s:
 def content(file):
  page=(R/file).read_text();body=page[page.index('<section class="recruitment-heading"'):page.index('</main>')]
  return body.replace('<h1 ', '<h2 ').replace('</h1>','</h2>').replace('href="CampusRecruitment.html"','href="#campus-recruitment"').replace('href="JoinUs.html"','href="#top"')
 campus=content('CampusRecruitment.html');social=content('SocialRecruitment.html')
 labels=[('campus','Campus recruitment','校园招聘'),('social','Experienced professionals','社会招聘')]
 tabs='<div class="recruitment-tabs" role="tablist" aria-label="Recruitment">'
 for key,en,zh in labels:
  tabs+=f'<button type="button" role="tab" id="{key}-recruitment" aria-controls="{key}-panel" aria-selected="{str(key=="campus").lower()}" tabindex="{0 if key=="campus" else -1}" data-recruitment-tab="{key}"><span data-zh="{zh}">{en}</span></button>'
 tabs+='</div>'
 section='<section class="careers-opportunities wrap recruitment-inline" id="opportunities">'+tabs+f'<div id="campus-panel" role="tabpanel" aria-labelledby="campus-recruitment">{campus}</div><div id="social-panel" role="tabpanel" aria-labelledby="social-recruitment" hidden>{social}</div></section>'
 s=re.sub(r'<section class="careers-opportunities wrap"[\s\S]*?</section>',section,s)
 s=s.replace('</head>','<link rel="stylesheet" href="recruitment.css"></head>').replace('</body>','<script src="recruitment.js"></script></body>')
 p.write_text(s)
# Existing links resolve to the integrated recruitment content.
for file,key in [('CampusRecruitment.html','campus'),('SocialRecruitment.html','social')]:
 (R/file).write_text(f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Recruitment | Hirano</title><link rel="canonical" href="JoinUs.html#{key}-recruitment"><meta http-equiv="refresh" content="0; url=JoinUs.html#{key}-recruitment"></head><body><a href="JoinUs.html#{key}-recruitment">Recruitment at Hirano</a></body></html>')
print('Recruitment panels integrated into Join us; old URLs forward to the matching tab.')
