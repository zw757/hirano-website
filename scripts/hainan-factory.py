"""Draw the Hainan factory in the site's existing isometric line style."""
from pathlib import Path
from xml.etree import ElementTree as ET
out=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="15 10 410 225" fill="none" stroke="#9a9d9f" stroke-width="1" stroke-linecap="round" stroke-linejoin="round"><style>path,polygon{vector-effect:non-scaling-stroke}.roof{fill:#191b1c}.front{fill:#111314}.side{fill:#151819}.glass{fill:#10212c;stroke:#0077C5}.blue{stroke:#0077C5}</style>']
def pt(x,y,z):return 34+.94*x+.50*y,146+.23*x-.38*y-z
def poly(v,cls=''):
 out.append('<polygon points="'+' '.join(f'{a:.2f},{b:.2f}' for a,b in [pt(*p) for p in v])+f'" class="{cls}"/>')
def line(v,cls=''):
 out.append('<path d="'+' '.join(('M' if i==0 else 'L')+f'{a:.2f},{b:.2f}' for i,(a,b) in enumerate([pt(*p) for p in v]))+f'" class="{cls}"/>')
def box(x,y,z,w,d,h):
 poly([(x,y,z+h),(x+w,y,z+h),(x+w,y+d,z+h),(x,y+d,z+h)],'roof')
 poly([(x,y,z),(x+w,y,z),(x+w,y,z+h),(x,y,z+h)],'front')
 poly([(x+w,y,z),(x+w,y+d,z),(x+w,y+d,z+h),(x+w,y,z+h)],'side')
def ribbon(x,y,z,w,h=10):
 poly([(x,y,z),(x+w,y,z),(x+w,y,z+h),(x,y,z+h)],'glass')
 for dx in range(12,int(w),12):line([(x+dx,y-.2,z),(x+dx,y-.2,z+h)])
box(-7,-8,-4,335,132,4)
# Lower administration wing joins the main, much wider production hall.
box(0,16,0,87,101,48)
ribbon(4,15.7,27,78,11)
ribbon(4,15.7,3,78,13)
for x in [2,28,55,82]:line([(x,15.4,0),(x,15.4,47)])
box(87,24,0,232,93,83)
# Broad roof, high clerestory band and ground-floor glazing follow the photo.
ribbon(91,23.7,57,224,12)
ribbon(92,23.7,2,219,19)
for x in range(93,317,28):line([(x,23.4,23),(x,23.4,54)])
line([(87,23.3,49),(319,23.3,49)])
line([(87,23.3,76),(319,23.3,76)])
for y in range(31,111,13):
 poly([(319.2,y,57),(319.2,y+11,57),(319.2,y+11,69),(319.2,y,69)],'glass')
for y in [50,81,111]:line([(319.3,y,0),(319.3,y,81)])
line([(319.3,24,23),(319.3,117,23)])
# Projecting entrance canopy with fine structural columns and blue fascia.
box(136,-1,36,98,37,4)
poly([(136,-1.3,36),(234,-1.3,36),(234,-1.3,40),(136,-1.3,40)],'glass')
for x in [140,230]:
 box(x,1,0,2,3,36)
 line([(x+1,2,34),(x+1,22,18)])
ribbon(166,23.2,0,38,26)
line([(185,23,0),(185,23,26)])
for x in [152,170,188,206,224]:line([(x,2,36),(x,31,36)])
# Roof seams and low ventilation strips add detail without heavy shading.
for x in range(106,309,26):line([(x,30,83),(x,111,83)])
box(102,84,83,58,13,3)
for x in range(109,156,9):line([(x,85,86),(x,96,86)])
line([(151,-7,.4),(219,-7,.4)],'blue')
for x in [14,43,268,298]:line([(x,-5,.2),(x,-14,.2)])
out.append('</svg>')
svg=''.join(out)
ET.fromstring(svg)
Path('dist/assets/illustration-hainan-building.svg').write_text(svg)
print('Updated reference-inspired Hainan factory SVG')
