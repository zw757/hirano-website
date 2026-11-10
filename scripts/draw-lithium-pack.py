"""Photo-based schematic of Hirano's lithium pack: guards, lifting brackets, terminal rail and harness."""
from pathlib import Path
from math import sin,cos,pi
parts=[]
def P(x,y,z):return (155+x-.9*y,96+.42*x+.4*y-z)
def xy(p):return ','.join(f'{v:.2f}' for v in p)
def poly(points,cls='top'):
 parts.append(f'<polygon class="{cls}" points="'+ ' '.join(xy(P(*p)) for p in points)+'"/>')
def line(points,cls='detail'):
 parts.append(f'<path class="{cls}" d="M'+ ' L'.join(xy(P(*p)) for p in points)+'"/>')
def box(x,y,z,w,d,h,cls=None):
 poly([(x,y,z+h),(x+w,y,z+h),(x+w,y+d,z+h),(x,y+d,z+h)],cls or 'top')
 poly([(x,y+d,z),(x+w,y+d,z),(x+w,y+d,z+h),(x,y+d,z+h)],cls or 'front')
 poly([(x,y,z),(x,y+d,z),(x,y+d,z+h),(x,y,z+h)],cls or 'side')
def bolt(x,y,z,r=1.5):
 cx,cy=P(x,y,z);parts.append(f'<ellipse cx="{cx:.2f}" cy="{cy:.2f}" rx="{r}" ry="{r*.45}" class="bolt"/>')
def cable(points):
 # Smooth cable sheath, then a narrow central highlight.
 projected=[P(*p) for p in points]
 d='M'+xy(projected[0])+' C'+' '.join(xy(p) for p in projected[1:])
 parts.append(f'<path d="{d}" class="cable"/><path d="{d}" class="cable-highlight"/>')
# Low chassis rails and enclosure, drawn back to front.
box(-3,-3,0,146,111,5)
box(0,0,5,140,105,60)
# Visible panels and the shallow inset on the long black side.
poly([(17,105.4,12),(120,105.4,12),(120,105.4,59),(17,105.4,59)],'inset')
for x in (26,32,110,116):line([(x,105.6,14),(x,105.6,57)])
# Blue protective end panel and upright corner brackets, corresponding to the orange parts in the photo.
poly([(-.7,9,10),(-.7,89,10),(-.7,89,62),(-.7,9,62)],'guard')
box(-1,8,62,11,82,4,'guard')
box(7,101,5,12,6,61,'guard')
box(123,101,5,12,6,61,'guard')
box(128,0,5,12,10,60,'guard')
# Top enclosure plate and perimeter screws.
box(0,0,65,140,105,3)
for x in (7,30,53,76,99,124,134):bolt(x,99,68.5)
for y in (7,28,50,72,92):bolt(5,y,68.5)
for x in (9,34,60,87,115,134):bolt(x,5,68.5)
# Reinforced rear terminal/control rail.
box(11,11,68,117,24,9)
line([(11,13,78),(128,13,78)])
for x in (20,39,58,77,96,115):
 box(x,12,77,4,5,3)
 bolt(x+2,14.5,81,1.8)
# Small control cover and its fixing bolts.
box(80,5,79,34,17,3,'guard')
for x,y in ((83,8),(110,8),(83,19),(110,19)):bolt(x,y,82.5,1.25)
# Electrical connectors along the front edge of the terminal rail.
for x in (23,35,48,77,88,100):
 box(x,32,70,6,7,6)
 bolt(x+3,36,77,1.7)
# Harness follows the rail, with separate loops into the pack.
cable([(15,16,83),(41,16,87),(90,16,86),(121,17,83)])
cable([(26,38,75),(22,53,80),(20,66,75),(43,67,71)])
cable([(37,38,75),(33,54,76),(37,63,74),(55,63,71)])
cable([(79,38,75),(81,53,77),(104,54,77),(111,40,74)])
cable([(91,38,75),(94,49,77),(116,50,76),(120,33,74)])
for x,y in ((44,66),(56,62),(111,40),(120,34)):box(x,y,69,5,5,4)
# Raised lifting/mounting bridges: feet, uprights, top plate, inner opening.
for x,y in ((26,73),(111,53)):
 box(x-3,y-3,68,8,16,3,'guard');box(x+20,y-3,68,8,16,3,'guard')
 box(x,y,71,4,10,8,'guard');box(x+20,y,71,4,10,8,'guard')
 box(x-2,y-2,79,28,14,3,'guard')
 for bx,by in ((x,y),(x+22,y+9)):bolt(bx,by,83,1.4)
# Guard fasteners on vertical faces and lower rail slots.
for x in (12,128):
 for z in (14,54):
  cx,cy=P(x,107.2,z);parts.append(f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="1.35" class="bolt"/>')
for x in (9,45,81,132):line([(x,108,3),(x+6,108,3)])
svg='''<svg xmlns="http://www.w3.org/2000/svg" viewBox="45 9 265 209" fill="none" stroke="#9a9d9f" stroke-width="1" stroke-linecap="round" stroke-linejoin="round" role="img" aria-labelledby="title"><title id="title">Hirano lithium battery pack with protective panels, mounting brackets and cable harness</title><style>polygon,path,ellipse,circle{vector-effect:non-scaling-stroke}.top{fill:#191b1c}.front{fill:#111314}.side{fill:#151819}.inset{fill:#121516;stroke:#737a7e}.guard{fill:#112936;stroke:#0077C5}.detail{stroke:#737a7e;stroke-width:.8}.bolt{fill:#1b2023;stroke:#a2a7aa;stroke-width:.8}.cable{stroke:#111314;stroke-width:4}.cable-highlight{stroke:#9a9d9f;stroke-width:1.15}</style>'''+''.join(parts)+'</svg>\n'
Path('dist/assets/illustration-lithium.svg').write_text(svg)
print('Redrew lithium pack from its product photograph.')
