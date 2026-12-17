"""Native Scratch stages, game art and logic for the two puzzles."""
from copy import deepcopy
from itertools import count
import random, math

def svg(w,h,body):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{body}</svg>'
def r(x,y,w,h,c,rad=0,a=1):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rad}" fill="{c}" opacity="{a}"/>'
def circle(x,y,rad,c,a=1):
    return f'<circle cx="{x}" cy="{y}" r="{rad}" fill="{c}" opacity="{a}"/>'
def path(d,c,a=1):
    return f'<path d="{d}" fill="{c}" opacity="{a}"/>'
def line(d,c,w=1,a=1):
    return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" opacity="{a}" stroke-linejoin="round" stroke-linecap="round"/>'
def txt(x,y,t,s,c='#ffffff'):
    return f'<text x="{x}" y="{y}" fill="{c}" font-family="Arial, sans-serif" font-size="{s}" text-anchor="middle" font-weight="bold">{t}</text>'
def grad(name,*colors):
    stops=''.join(f'<stop offset="{j/(len(colors)-1):.3f}" stop-color="{c}"/>' for j,c in enumerate(colors))
    return f'<defs><linearGradient id="{name}" x1="0" x2="0" y1="0" y2="1">{stops}</linearGradient></defs>'

def place(body,x,y,scale=1,angle=0,flip=1):
    return f'<g transform="translate({x} {y}) rotate({angle}) scale({scale*flip} {scale})">{body}</g>'

def ring(x,y,rad,c,w=1,a=1):
    return f'<circle cx="{x}" cy="{y}" r="{rad}" fill="none" stroke="{c}" stroke-width="{w}" opacity="{a}"/>'

def glow(x,y,span,c):
    return ''.join(circle(x,y,round(span*s,2),c,o) for s,o in [(1,.055),(.7,.085),(.47,.115),(.28,.2)])

def halo(x,y,sp,c):
    return glow(x,y,sp,c)+path(f'M{x} {y-sp}l1 {sp-1} {sp*.75} 1 -{sp*.75} 1 -1 {sp-1} -1 -{sp-1} -{sp*.75} -1 {sp*.75} -1Z',c)+circle(x,y,1,'#ffffff')

def bubble(x,y,rad):
    return place(circle(0,0,5,'#6cfaef',.11)+ring(0,0,4.7,'#91f6ff',.6,.7)+path('M-4 0Q-3 -5 1 -4Q-1 -3 -4 0','#fff')+line('M1 3Q3 2 3 1','#76f7ff',.85)+circle(-2,-2,1.1,'#fff'),x,y,rad*.2)

def fish(species):
    # Small reef fish in side profile. Tails and fins sit behind the body.
    c,h,d=[('#ff8838','#ffde76','#bd345a'),('#ffd643','#fff7b0','#f67535'),('#28cfff','#adfff4','#3750db')][species]
    a=path('M-10 0 Q-14 -6 -20 -7 Q-17 0 -20 7 Q-14 6 -10 1 M-7 -5 Q-6 -11 3 -11 L8 -5 M-6 4 Q-4 11 5 9 L7 5',d)+path('M-11 0 L-19 -5 Q-17 0 -19 5Z M-7 -5Q-2 -10 5 -8L9 -3',c)
    a+=path('M-13 0 C-6 -11 10 -10 16 -1 L15 0 L16 1 C8 10 -4 10 -13 0Z',d)
    a+=path('M-13 0C-6 -11 10 -10 16 -1L14 0L16 1Q4 10 -13 0',c)+path('M-10 -2 Q3 -13 14 -3Q4 -6 -10 -2',h)
    if species==0:
        for x in [-7,4]:
            a+=place(path('M0 -6Q-3 0 0 6L5 7Q2 1 5 -7Z','#3b2341')+path('M0 -6 Q-1.8 0 1 6 L4 6 Q1 0 4 -7Z','#fff7cd'),x,0,.7 if x<0 else 1)
    if species==1:
        a+=path('M0 -7 Q5 0 -1 7 L-6 5 Q-1 0 -5 -6Z M7 -7 Q12 0 7 6 L5 6Q8 0 4 -7Z','#152757')
    if species==2:
        a+=path('M-11 0Q-2 -8 10 -3Q0 -2 -3 5Z','#243785')+path('M-19 -5L-10 0L-19 6Q-16 0 -19 -5 M1 1Q-8 -2 -5 5Q2 4 1 1','#ffe241')
    a+=circle(10,-1,2.5,'#fffce0')+circle(10.5,-1,1.75,'#112959')+circle(11,-1.6,.65,'#fff')+line('M12 2q1 1 2 0','#42315b',.8)
    return a

def coral(seed,x,y,size,turn,col):
    randomizer=random.Random(seed)
    stem,tip,light=col
    a=''
    def branch(px,py,ln,angle,w,depth):
        nonlocal a
        dx=round(ln*math.sin(angle),1); dy=-round(ln*math.cos(angle),1)
        endx=round(px+dx,1);endy=round(py+dy,1)
        c=stem if depth>1 else tip
        a+=line(f'M{px} {py}q{dx*.16:.1f} {dy*.72:.1f} {dx} {dy}',c,w)+line(f'M{px-.9:.1f} {py-1:.1f}l{dx} {dy}',light,w*.24,.54)
        if depth:
            branch(endx,endy,ln*.79,angle*.57-.49+randomizer.uniform(-.4,.2),w*.72,depth-1)
            branch(endx,endy,ln*.89,angle*.66+.44+randomizer.uniform(-.25,.32),w*.78,depth-1)
        else:a+=circle(endx,endy,w*.58,light)
    branch(0,0,22,0,9,4)
    return place(a,x,y,size,turn)

def ocean():
    rng=random.Random(1704)
    a=grad('reefSea','#8afbec','#18c3de','#028ac3','#075da2','#0f3f87','#081856','#030f36')+r(0,0,480,360,'url(#reefSea)')
    # Irregular shafts of light and rippled caustics near the surface.
    for x in [0,30,45,88,120,161,343,379,402,416,435,476]:
        w=rng.randrange(4,33)
        skew=110 if x>240 else -138
        a+=path(f'M{x} 0H{x+w}l{-skew+w} 300Z','#c5ffed',.105)
        a+=path(f'M{x+2} 0H{x+5}l{-skew} 230Z','#e4fff1',.092)
    for _ in range(70):
        x=rng.randrange(-23,470);y=rng.randrange(0,35)
        a+=path(f'M{x} {y}q22 6 34 -1q22 -4 36 1q-15 -1 -33 3q-16 4 -37 -3Z','#e9ffff',rng.choice([.19,.35,.47]))
    for _ in range(145):
        x=rng.randint(0,82)
        if rng.random()>.5:x=480-x
        a+=circle(x,rng.randint(30,318),rng.choice([.5,.8,1.2]),'#cbfff7',rng.uniform(.12,.5))
    for x,y in [(12,92),(35,95),(19,106),(42,108),(58,98),(61,118),(472,60),(446,68),(459,54),(438,50),(431,60)]:
        a+=place(path('M-9 0L-14 -5L-14 5ZM-10 0Q-2 -6 7 0Q-2 6 -10 0','#034678',.44),x,y,.77,-15,1 if x<100 else -1)
    for x,y,z,angle,k,side in [(38,61,1.37,4,0,1),(67,83,.74,-18,0,1),(27,168,.87,-8,2,1),(56,148,1.14,-16,2,1),(50,196,.55,-24,2,1),(445,112,1.55,-9,1,-1),(417,82,.72,-12,1,-1),(461,76,.62,4,1,-1),(423,177,.79,3,0,-1),(460,196,1.04,15,0,-1)]:
        a+=place(fish(k),x,y,z,angle,side)
    for x in [0,480]:
        l=1 if not x else -1
        for j in range(20):
            bx=rng.randint(0,83);h=rng.randint(50,130)
            a+=place(path(f'M0 0Q-20 -50 8 -{h}Q-7 -60 11 0',rng.choice(['#00699f','#074b8c','#074b87'])),x+l*bx,328,1,rng.randrange(-10,10),l)
        a+=place(path('M0 225Q17 220 34 243L36 270L64 284L93 326L105 360H0Z','#0d2c66')+path('M0 232L35 245L24 253L10 245L0 264Z','#205ca3'),x,0,1,0,l)
        for j in range(16):
            bx=rng.randint(3,75)
            a+=place(path('M0 0Q-27 -18 -9 -57Q8 -29 0 0','#03b3a9')+path('M0 0Q-10 -9 -9 -57Q8 -29 0 0','#0673a4')+line('M0 0L-9 -50','#69f5c8',1.6),x+l*bx,315,rng.uniform(.62,1.38),rng.randint(-40,40),l)
    for x,y,size,ang,variant in [(11,282,.98,-2,0),(64,314,.74,-18,1),(464,290,1,-15,1),(416,283,.76,24,0),(12,336,.67,17,1),(457,350,.92,12,0)]:
        a+=coral(x,x,y,size,ang,[('#dc3466','#ff6a68','#ffcd90'),('#8d3caa','#ee6ede','#ffccfa')][variant])
    for x in [0,480]:
        for i in range(35):
            bx=rng.randint(1,89)
            a+=circle(x+(-bx if x else bx),rng.randint(320,370),rng.randrange(11,23),rng.choice(['#071d50','#041332','#122660']))
        for j in range(12):
            p=rng.randint(7,72);y=rng.randint(283,348)
            a+=place(r(-6,0,12,29,'#ff9449',5)+r(-3,0,7,27,'#de505d',3)+f'<ellipse cx="0" cy="1" rx="7" ry="4" fill="#ffdc73"/><ellipse cx="0" cy="1" rx="4.5" ry="2.7" fill="#a73963"/>',x+(-p if x else p),y,rng.uniform(.65,1.3),rng.randint(-22,22))
    for x,y,s in [(18,72,2),(68,38,4),(33,121,3),(21,194,6),(49,218,3),(422,147,6),(454,158,2),(462,55,4),(431,218,2)]:
        a+=bubble(x,y,s)
    # Sealed brass and enamel bezel with inset screws.
    a+=grad('reefMetal','#fff5bc','#ba773c','#673558','#ed9854','#f6ba69','#874450')+r(80,21,320,320,'#021938',12)+r(82,22,316,316,'url(#reefMetal)',10)+r(84,24,312,312,'#083755',9)+r(87,27,306,306,'#020f29',6)
    for xx in (87,393):
        for yy in (27,333):
            a+=circle(xx,yy,4.3,'#1f2231')+circle(xx,yy,3.4,'#f9b86e')+line(f'M{xx-1.5} {yy+1.5}l3 -3','#533545',1.6)
        for y in range(54,309,50):a+=r(xx-1.5,y-7,3,15,'#73ffef',1.5)
    a+=r(270,3,125,19,'#082344',5)+txt(332,16,'S O N A R   /   6  MINES',10,'#a2fff5')
    a+=r(85,340,310,20,'#031634',5)+txt(240,354,'CLICK  Reveal       •       Hover + F  Flag or unflag',11,'#e9fffd')
    return svg(480,360,a)

def tile(style):
    if style in ('hidden','flag'):
        uid='reef'+style
        cols=('#bcffff','#3edfe6','#1a98c3','#0f668c') if style=='hidden' else ('#ffeba4','#f9845a','#cf3259','#7a264f')
        a=grad(uid,*cols)+r(.3,.2,47.4,47.6,'#092d4c',8)+r(.6,.3,46.8,46.1,cols[-1],7)+r(.6,.3,46.8,43.2,cols[0],7)+r(1.6,2,44.8,41.7,f'url(#{uid})',6)
        a+=path('M3 8Q3 3 8 3H39L22 21Q14 22 3 28Z','#fff',.18)+path('M6 40L38 9L42 13L14 41Z','#fff',.07)
        a+=line('M5 13V8Q5 5 9 5H22','#fff',2,.84)+line('M6 40Q7 41 12 41H37Q44 41 44 33','#fff',1,.45)+line('M5 43Q20 48 41 44','#001029',1,.35)
        if style=='flag':
            a+=line('M12 37H33M17 35V9','#482441',5)+line('M13 35H32M17 35V9','#ffeca7',2.6)+path('M18 9Q24 6 29 10Q33 13 40 10L36 18L39 25Q34 28 28 24Q22 21 18 24Z','#721941')+path('M18 9Q24 6 29 10Q33 13 40 10L36 16L39 22Q34 25 28 21Q22 18 18 21Z','#fff9d4')+path('M28 10Q27 18 29 21Q24 18 22 19L23 9Z','#ffd57a')+circle(17,8,2.5,'#ffffe9')
        else:
            a+=ring(24,23,11,'#08749a',1.1,.44)+ring(24,23,6,'#08749a',1,.48)+line('M24 11V35M12 23H36','#0e6185',.8,.45)
            a+=path('M24 23L29 13Q35 16 35 22Z','#b7fff4',.65)+circle(26,20,1.6,'#bffff6')+circle(19,27,1.2,'#74e9ee')
    elif style=='mine':
        a=grad('reefAlert','#ffdc6a','#ff554d','#ba1b58')+r(0,0,48,48,'url(#reefAlert)',7)+circle(24,24,19,'#ffaf51',.8)
        for j in range(8):a+=place(r(-2,-18,4,10,'#201942',1)+r(-3,-19,6,4,'#3b2a54',1),24,24,1,j*45)
        a+=grad('reefOrb','#554272','#201842','#0d092d')+circle(24,24,13.6,'url(#reefOrb)')+line('M14 23Q16 14 24 14','#d6a2ff',2)+circle(24,24,5,'#0e0720')+circle(24,24,3.6,'#ff4367')+circle(23,23,1.7,'#ffffab')
    else:
        i=int(style)
        a=r(0,0,48,48,'#10355b',5)+r(1,1,46,46,'#072344',5)+line('M5 45H43','#0877a4',1,.36)
        if i:
            c=['','#72f1ff','#71ffb2','#ffda68','#ff8391','#d6a7ff','#ebfaff'][i]
            a+=glow(24,24,20,c)+txt(24,37,i,33,'#00102a')+txt(24,35,i,33,c)
        else:a+=circle(24,24,1.6,'#224564')
    return svg(48,48,a)
def neon(d,c,w=1):
    return line(d,c,w+6,.08)+line(d,c,w+3,.22)+line(d,c,w)+line(d,'#fffcfb',w*.46,.9)

def tower(rng,x,y,w,c,kind=0):
    a=''
    if kind==1:
        a+=line(f'M{x} {y+20}v-50','#543074',2)+halo(x,y-30,6,'#ffb9aa')
        for j in range(4):
            cw=w*(.24+.2*j)
            a+=r(x-cw/2,y-16+j*6,cw,16,'#29165c')+r(x-cw/2,y-16+j*6,cw,1.5,c)
        a+=line(f'M{x-7} {y+6}v-22M{x+7} {y+6}v-22','#4c216a',1.5)
    elif kind==2:
        a+=path(f'M{x-w*.5} {y}L{x-w*.5} {y-33}L{x+w*.5} {y}Z','#1a1444')
        a+=neon(f'M{x-w*.5} {y-33}l{w} 33',c)
        for j in range(3):
            a+=r(x-w*.5+j*4,y-30+j*6,1,30-j*6,c)
    else:
        a+=r(x-w*.34,y-6,w*.68,9,'#301567')
        if w>17:
            a+=line(f'M{x+w*.1} {y}v-15','#301567',1.4)+circle(x+w*.1,y-15,1.6,c)
    a+=r(x-w*.5,y,w,289-y,'#130f3c')+r(x-w*.5,y,w*.67,289-y,'#2a1860')
    a+=r(x-w*.5,y,2,289-y,c,0,.74)+r(x-w*.5+2,y,2,289-y,c,0,.17)
    if kind in (1,2):
        a+=neon(f'M{x+w*.17} {y+5}V269',c,1.25)
        a+=r(x-w*.5,y,w,2,c)
    for j in range(y+5,276,5):
        if rng.random()<.65:
            a+=r(x-w*.5+4,j,rng.choice([w*.5-2,w*.4-2]),1.8,rng.choice([c,'#fb84ff','#9a69ff']),0,rng.choice([.3,.6,1]))
        if rng.random()<.58:a+=r(x+w*.23,j,w*.15,1.4,c,0,.56)
    return a

def sunset():
    rng=random.Random(21)
    a=grad('stackDusk','#08062a','#1c105c','#6928ad','#d343a4','#ff7369','#fcac5d','#a553dc','#2b174c')+r(0,0,480,360,'url(#stackDusk)')
    for _ in range(140):
        x,y=rng.randrange(480),rng.randrange(154)
        a+=circle(x,y,rng.choice([.4,.6,1]),'#fff6cd',rng.choice([.45,.68,.95]))
    for x,y in [(12,37),(91,107),(353,21),(442,128),(387,7),(83,29),(24,138)]:a+=halo(x,y,4,'#ffd9e7')
    for x,y in [(104,19),(460,6),(73,116)]:
        a+=line(f'M{x} {y}l-35 21','#e6a4f8',1,.4)+line(f'M{x-23} {y+14}l-12 7','#fff',1,.8)+glow(x-35,y+21,4,'#ffe2bc')
    # Segmented setting sun sits behind both layers of mountains.
    a+=glow(416,181,113,'#ffbd54')+grad('stackSun','#fffdce','#fff899','#ffae56','#ff4a72')+circle(416,181,49,'url(#stackSun)')
    for j,y in enumerate([171,178,185,192,199,206,213,220]):
        u=math.sqrt(49**2-(y-181)**2)
        a+=r(416-u-1,y,2*u+2,1+j*.56,'#ee437c')
    for j in range(25):
        x=rng.randrange(480);y=rng.randrange(134,222)
        a+=path(f'M{x} {y}l{rng.randrange(25,95)} -1 -29 2z','#ffb789',.66)
    for j,col in enumerate(['#ad3c89','#722d83','#49226e']):
        a+=path('M0 287'+''.join(f'L{x} {rng.randrange(180+j*18,221+j*16)}' for x in range(0,510,20))+'V287Z',col)
    for x in list(range(0,133,7))+list(range(344,482,7)):
        y=rng.randint(221,262)
        a+=r(x,y,8,282-y,'#392476')+r(x,y,8,2,'#f8c5f3')
        for j in range(y+3,277,4):a+=r(x+1,j,4,1,rng.choice(['#ed8dcf','#886deb','#543eb2']))
    for data in [(4,197,21,'#d057fc'),(28,224,25,'#ff928a'),(54,169,28,'#40f7ff',1),(85,197,20,'#ff6db8',2),(118,208,23,'#fb80cc'),(369,207,22,'#35fdfb',2),(399,231,21,'#ff52b5'),(429,249,22,'#ac73ff'),(451,228,18,'#ffad5e',1),(476,194,25,'#ff60a9',2)]:
        a+=tower(rng,*data)
    for x,y,u in [(43,243,'#ff56c5'),(81,234,'#f4678b'),(116,252,'#2bd6ff'),(352,248,'#ff745d'),(455,251,'#8f8cff'),(479,237,'#f351ab')]:
        a+=tower(rng,x,y,29,u)
    # Harbor ripples and light trails align with the tall buildings.
    a+=grad('stackHarbor','#66328c','#331e78','#13134e','#08082c')+r(0,272,480,88,'url(#stackHarbor)')
    for x,c in [(6,'#fa619b'),(25,'#e264b4'),(47,'#44dfff'),(77,'#fd4b9b'),(108,'#ae65ff'),(370,'#39f3ff'),(398,'#eb64ff'),(425,'#ff7a6e'),(448,'#ffb168'),(472,'#9a79ff')]:
        for yy in range(273,357,3):
            w=rng.randint(1,20)
            a+=r(x+rng.randrange(-7,7)-w/2,yy,w,rng.choice([1,2]),c,.4,round((360-yy)*.009,3))
    a+=r(0,271,480,1,'#ffdfb6')
    # Elevated maglev bridge in silhouette.
    for x in [12,105,370,463]:
        a+=path(f'M{x-12} 317h23l-9 11v32h-6v-32Z','#080625')
    a+=r(0,314,480,7,'#080727')+neon('M0 314H480','#f05afa',1.4)+r(0,318,480,1,'#5752af')
    for x in [0,344]:
        for j in range(0,140,15):a+=r(x+j,315,1.6,5,'#151044')
    # Chrome cabinet, enamel rails and a dark glass well.
    a+=grad('stackChrome','#fffbd0','#be9bff','#774bde','#3e2e9a','#ff93ce','#ffe292','#8942cd')
    a+=grad('stackGrid','#0a0b26','#12113b','#1e184d','#261444')
    a+=r(128,7,224,346,'#090826',12)+r(130,9,220,342,'url(#stackChrome)',10)+r(132,11,216,338,'#2d1e60',8)+r(136,15,208,330,'#040621',6)
    a+=r(140,20,200,320,'url(#stackGrid)')
    for x in range(140,341,20):a+=r(x,20,.75,320,'#92adff',0,.19)
    for y in range(20,341,20):a+=r(140,y,200,.75,'#92adff',0,.19)
    for x in range(160,340,20):
        for y in range(40,340,20):a+=r(x-.45,y-.45,1.6,1.6,'#c9a1f8',0,.24)
    for xx in [134,346]:
        for y in range(30,340,40):
            a+=r(xx-2.6,y-4,5.2,22,'#0f0e39',2)
            a+=neon(f'M{xx} {y}v13','#65fbff' if y>80 else '#ff5ea0',2.1)
        for yy in [16,344]:a+=circle(xx,yy,2.8,'#f0cdff')+circle(xx,yy,1.6,'#361c71')
    a+=neon('M145 14H335','#fc61b6',1.2)+neon('M145 346H335','#6ee8ff',1.2)
    for x in [162,294]:
        for j in range(4):a+=path(f'M{x+j*7} 344l3 -5h3l-3 5z','#ffe8c6')
    a+=r(357,23,114,98,'url(#stackChrome)',10)+r(359,25,110,94,'#14103a',9)+r(365,54,98,60,'#392075',6)+r(367,56,94,56,'#0a0a27',5)
    a+=txt(414,45,'N E X T',13,'#ffeba2')+neon('M366 41H381M447 41H462','#fe69b6',1.2)
    a+=r(7,40,112,92,'url(#stackChrome)',9)+r(9,42,108,88,'#14103a',7)
    for j,(t,k) in enumerate([('MOVE',''),('TURN','UP'),('DROP','DOWN')]):
        y=63+27*j
        a+=r(16,y-15,46,21,'#5e33a4',4)+r(16,y-16,46,20,'#392776',4)+line(f'M21 {y-16}H57','#9a83f6',1)
        a+=txt(39,y-2,k,11,'#ffde86') if j else line('M31 53l-4 4 4 4M27 57H36M46 53l4 4 -4 4M42 57H50','#ffde86',1.8)
        a+=txt(88,y-2,t,11,'#eeeaff')
    return svg(480,360,a)

PAL=[('#f3bcff','#bc5fff','#6922b9'),('#fffbb1','#ffd129','#dd650d'),('#c1ffff','#1aebff','#1474c1'),('#adffb7','#27ee92','#03806c'),('#ffbfc1','#ff406d','#b20d55'),('#becfff','#5d88ff','#372ec5'),('#ffe39c','#ff8837','#d63e30')]
def jewel(i):
    # Inset, faceted glass blocks. No paint servers so groups can be reused freely.
    a,b,c=PAL[i]
    art=path('M4 .3H16L19.7 4V16L16 19.7H4L.3 16V4Z',c)
    art+=path('M4 .3H16L19.7 4L15.5 6H5L.3 4Z',a)+path('M.3 4L5 6V14L.3 16Z',b)
    art+=path('M4 19.5L6 15H14L16 19.5Z',b,.6)+path('M16 19.5L14 15L19.6 13V16Z',a,.7)
    art+=path('M5 4H15L17 6V14L15 16H5L3 14V6Z',b)+path('M5 4H15L3 14V6Z',a,.62)
    art+=path('M17 9V14L15 16H8Z',c,.36)+line('M2 6L6 2H12','#fff',1.1,.95)+line('M7 17H14L16 15',a,.8)
    art+=path('M5 2L6 5L9 6L6 7L5 10L4.5 7L2 6L4.5 5Z','#fff',.85)
    return art

# Emit regular, editable Scratch blocks. Operands are copied per use.
def op(code,inputs=None,fields=None,**meta):
    return dict(opcode=code,inputs=inputs or {},fields=fields or {},**meta)
def logic(kind,a,b):
    return op('operator_'+kind,{'OPERAND1':a,'OPERAND2':b})
def eq(a,b):return logic('equals',a,b)
def both(a,b):return logic('and',a,b)
def either(a,b):return logic('or',a,b)
def assign(v,val,d=False):
    return op('data_changevariableby' if d else 'data_setvariableto',{'VALUE':val},{'VARIABLE':v[1:]})
def iff(cond,yes,no=None):
    return op('control_if_else' if no else 'control_if',dict(CONDITION=cond,SUBSTACK=yes,**({'SUBSTACK2':no} if no else {})))
def switch(which):
    return op('looks_switchcostumeto',{'COSTUME':which})
def rnd(hi,lo=1):
    return op('operator_random',{'FROM':lo,'TO':hi})
def item(lst,index):
    return op('data_itemoflist',{'INDEX':index},{'LIST':lst})
def ctx(s):
    v={name:[12,name,k] for k,(name,_) in s['variables'].items()}
    bc={name:[name,k] for k,name in s['broadcasts'].items()}
    lists={name:[name,k] for k,(name,_) in s['lists'].items()}
    return v,bc,lists
def event(bc):
    return op('event_whenbroadcastreceived',fields={'BROADCAST_OPTION':bc})
def send(bc,wait=False):
    return op('event_broadcastandwait' if wait else 'event_broadcast', {'BROADCAST_INPUT':[11,*bc]})
class Scripts:
    def __init__(self,t):
        self.t=t
        self.b=t['blocks']
        self.keys=count()
        self.col=0
    def put(self,model,parent=None,top=False):
        k=f"puz_{self.t['name']}_{next(self.keys)}"
        b=self.b[k]=dict(next=None,parent=parent,topLevel=top,shadow=False,**model)
        b['inputs']={}
        if top:
            b.update(x=self.col*840,y=24)
            self.col+=1
        for name,val in model['inputs'].items():
            if name.startswith('SUBSTACK'):b['inputs'][name]=[2,self.chain(val,k)]
            elif isinstance(val,(int,float)):b['inputs'][name]=[1,[4,str(val)]]
            elif isinstance(val,str):b['inputs'][name]=[1,[10,val]]
            elif isinstance(val,list) and val[0]==11:b['inputs'][name]=[1,val]
            else:
                node=self.put(val,k) if isinstance(val,dict) else val
                if name=='CONDITION' or model['opcode'] in ['operator_and','operator_or']:b['inputs'][name]=[2,node]
                elif name=='TOUCHINGOBJECTMENU':
                    b['inputs'][name]=[1,node]
                    self.b[node]['shadow']=True
                elif name=='COSTUME':
                    menu=self.put(op('looks_costume',fields={'COSTUME':[self.t['costumes'][0]['name'],None]}),k)
                    self.b[menu]['shadow']=True
                    b['inputs'][name]=[3,node,menu]
                else:b['inputs'][name]=[3,node,[10,'']]
        return k
    def chain(self,models,parent=None):
        prev=parent
        for i,m in enumerate(models):
            key=self.put(m,prev,not prev)
            if not i:head=key
            else:self.b[prev]['next']=key
            prev=key
        return head
    def after(self,id,*models):
        k=self.b[id]['next']
        new=self.chain(models,id)
        self.b[id]['next']=new
        while self.b[new]['next']:new=self.b[new]['next']
        self.b[new]['next']=k
        if k:self.b[k]['parent']=new
        return new
    def warp(self,first,last,name,offset):
        m=dict(tagName='mutation',children=[],proccode=name,argumentids='[]',warp='true')
        df=self.put(op('procedures_definition'),top=True)
        self.b[df].update(x=offset,y=-890)
        proto=self.put(op('procedures_prototype',mutation={**m,'argumentnames':'[]','argumentdefaults':'[]'}),df)
        self.b[proto]['shadow']=True
        self.b[df].update(inputs={'custom_block':[1,proto]},next=first)
        old=self.b[first]['parent']
        new=self.put(op('procedures_call',mutation=m),old)
        self.b[old]['next']=new
        self.b[first]['parent']=df
        nxt=self.b[last]['next']
        self.b[last]['next']=None
        self.b[new]['next']=nxt
        if nxt:self.b[nxt]['parent']=new

def vicinity(i):
    return {j for j in range(36) if i!=j and abs(i//6-j//6)<=1 and abs(i%6-j%6)<=1}
def fields():
    # Save boards that a player can solve using only elementary forced moves.
    rng=random.Random(8403)
    near=[vicinity(i) for i in range(36)]
    boards=[]
    for variant in range(12):
        for i in range(36):
            while True:
                mines=set(rng.sample(sorted(set(range(36))-{i}-near[i]),6))
                clues=[len(ns&mines) if j not in mines else 9 for j,ns in enumerate(near)]
                encoded=''.join(map(str,clues))
                if encoded in boards:continue
                opened={i}
                flagged=set()
                while True:
                    before=(len(opened),len(flagged))
                    for j in tuple(opened):
                        left=near[j]-opened-flagged
                        need=clues[j]-len(near[j]&flagged)
                        if need==0:opened.update(left)
                        elif len(left)==need:flagged.update(left)
                    if before==(len(opened),len(flagged)):break
                if len(opened)==30 and any(clues[j] and not any(clues[k]==0 for k in near[j]) for j in opened):
                    boards.append(encoded)
                    break
    return boards

def mines(p,api):
    stage=p['targets'][0]
    api.costume(stage,1,ocean())
    stage['variables'].update(sonar=['Field',''],wave=['Expanding',0],busy=['Sweeping',0])
    stage['lists']['boards']=['Charts',fields()]
    stage['broadcasts'].update(scan='Scan',expand='Open region')
    v,bc,ls=ctx(stage)
    live=v['playing']
    board=v['Field']
    busy=v['Sweeping']
    expanding=v['Expanding']
    left=v['Safe Left']
    stage_script=Scripts(stage)
    start=next(k for k,b in stage['blocks'].items() if b['opcode']=='data_showvariable')
    stage_script.after(start,assign(board,''),assign(busy,0))
    expander=stage_script.chain([event(bc['Open region']),
        op('control_repeat_until',{'CONDITION':eq(expanding,0),'SUBSTACK':[assign(expanding,0),send(bc['Scan'],True)]}),
        iff(eq(left,0),[assign(live,0),send(bc['WIN'])]),assign(busy,0)])
    stage['blocks'][expander].update(x=620,y=70)
    api.sound(stage,expander,'tap')
    for i,t in enumerate(p['targets'][1:37]):
        t['costumes']=t['costumes'][:2]
        for j,name in enumerate(['hidden','flag']):api.costume(t,j,tile(name))
        for name in ['mine',*range(7)]:
            api.addcostume(t,'mine' if name=='mine' else 'open'+str(name),tile(name),24,24)
        t['blocks']={}
        ts=Scripts(t)
        cell=v['cell'+str(i+1)]
        clue=op('operator_letter_of',{'LETTER':i+1,'STRING':board})
        layout=op('operator_add',{'NUM1':i+1,'NUM2':op('operator_multiply',{'NUM1':rnd(11,0),'NUM2':36})})
        ts.chain([op('event_whenflagclicked'),op('looks_hide')])
        ts.chain([event(bc['START']),assign(cell,0),switch(1),op('motion_gotoxy',{'X':t['x'],'Y':t['y']}),op('looks_show')])
        reveal=[assign(cell,1),switch(op('operator_add',{'NUM1':4,'NUM2':clue})),assign(left,-1,True),iff(eq(clue,0),[assign(cell,3),assign(expanding,1)])]
        states=[eq(v[f'cell{j+1}'],3) for j in sorted(vicinity(i))]
        while len(states)>1:states=[either(states[j],states[j+1]) if j+1<len(states) else states[j] for j in range(0,len(states),2)]
        ts.chain([event(bc['Scan']),iff(both(eq(cell,0),states[0]),reveal)])
        can=both(eq(live,1),eq(busy,0))
        ts.chain([op('event_whenthisspriteclicked'),iff(both(can,eq(cell,0)),[
            assign(busy,1),iff(eq(board,''),[assign(board,item(ls['Charts'],layout))]),
            iff(eq(clue,9),[assign(live,0),assign(busy,0),send(bc['LOSE'])],[
                assign(expanding,0),*reveal,send(bc['Open region'])])])])
        hover=op('sensing_touchingobject',{'TOUCHINGOBJECTMENU':op('sensing_touchingobjectmenu',fields={'TOUCHINGOBJECTMENU':['_mouse_',None]})})
        ts.chain([op('event_whenkeypressed',fields={'KEY_OPTION':['f',None]}),iff(both(can,hover),[iff(eq(cell,0),[assign(cell,2),switch(2)],[iff(eq(cell,2),[assign(cell,0),switch(1)])])])])
        ts.chain([event(bc['LOSE']),iff(eq(clue,9),[switch(3)])])
        ts.chain([event(bc['WIN']),iff(eq(clue,9),[switch(2)])])
        for key,b in list(t['blocks'].items()):
            if b['opcode']=='looks_switchcostumeto':
                dest=b['inputs']['COSTUME'][1]
                if dest==[4,'2'] and t['blocks'][b['parent']]['opcode']=='data_setvariableto':
                    api.sound(t,key,'coin')

def stack(p,api):
    stage,game=p['targets'][:2]
    api.costume(stage,1,sunset())
    stage['variables']['upcoming']=['Next shape',1]
    stage['broadcasts']['placed']='Refresh board'
    v,bc,ls=ctx(stage)
    sc=Scripts(game)
    b=sc.b
    keys={int(k.split('_')[1]):k for k in b}
    # Save the shape number in each settled cell so all seven colors survive a line clear.
    for idx,block in b.items():
        if block['opcode']=='operator_equals':
            ref=block['inputs']['OPERAND1'][1]
            if isinstance(ref,str) and b[ref]['fields'].get('LIST')==ls['Board']:
                block['opcode']='operator_gt'
                block['inputs']['OPERAND2']=[1,[4,'0']]
    for n in [288,306,324,342]:b[keys[n]]['inputs']['ITEM']=[3,v['Type'],[10,'']]
    nextv=v['Next shape']
    sc.after(keys[41],assign(nextv,rnd(7)),send(bc['Refresh board']))
    del b[keys[401]]
    b[keys[400]]['inputs']['VALUE']=[3,nextv,[10,'']]
    sc.after(keys[404],assign(nextv,rnd(7)),send(bc['Refresh board']))
    # Avoid a 160-frame startup and a several-second pause per lock in Scratch.
    sc.warp(keys[34],keys[35],'Reset grid',-450)
    sc.warp(keys[360],keys[361],'Clear completed rows',180)
    sc.after(keys[342],assign(v['Score'],4,True))
    api.sound(game,keys[342],'tap')
    api.sound(game,keys[398],'coin')
    # Each position updates once on spawn or lock, instead of 160 permanent polling loops.
    tilelist=[svg(20,20,jewel(j)) for j in range(7)]
    for t in p['targets'][2:166]:
        api.costume(t,0,tilelist[0])
        for j in range(1,7):api.addcostume(t,'shade'+str(j+1),tilelist[j],10,10)
        if t['name'].startswith('Cell'):
            t['blocks']={}
            cell=Scripts(t)
            val=item(ls['Board'],int(t['name'][4:]))
            cell.chain([op('event_whenflagclicked'),op('looks_hide')])
            cell.chain([event(bc['Refresh board']),iff(logic('gt',val,0),[switch(val),op('looks_show')],[op('looks_hide')])])
        else:
            act=Scripts(t)
            for key,block in list(act.b.items()):
                if block['opcode']=='looks_show':
                    act.after(key,switch(v['Type']))
                if block['opcode']=='looks_sayforsecs':
                    act.b[block['parent']]['next']=None
                    del act.b[key]
            act.chain([event(bc['Refresh board']),switch(v['Type'])])
    new=deepcopy(p['targets'][-1])
    new.update(name='Up next',x=174,y=93,costumes=[],blocks={},sounds=[],layerOrder=max(t['layerOrder'] for t in p['targets'])+1)
    p['targets'].append(new)
    ox,oy=[stage['lists'][ls[a][1]][1] for a in ['OX','OY']]
    for i in range(7):
        pieces=list(zip(ox[16*i:16*i+4],oy[16*i:16*i+4]))
        w,h=(max(axis)+1 for axis in zip(*pieces))
        art=''.join(f'<g transform="translate({40-8*w+16*x} {24-8*h+16*(h-1-y)}) scale(.8)">{jewel(i)}</g>' for x,y in pieces)
        api.addcostume(new,'shape'+str(i+1),svg(80,48,art),40,24)
    preview=Scripts(new)
    preview.chain([op('event_whenflagclicked'),op('looks_hide')])
    preview.chain([event(bc['Refresh board']),switch(nextv),op('looks_show')])
    preview.chain([event(bc['LOSE']),op('looks_hide')])

def ambience(p,api,name,x,y,width,height,frames,delay):
    """Animation sprites occupy the side margins only. The board remains clickable."""
    stage=p['targets'][0]
    _,bc,_=ctx(stage)
    t=dict(isStage=False,name=name,x=x-240,y=180-y,variables={},lists={},broadcasts={},blocks={},sounds=[],costumes=[],currentCostume=0,comments={},volume=100,direction=90,size=100,visible=False,draggable=False,rotationStyle="don't rotate",layerOrder=1+max(q['layerOrder'] for q in p['targets']))
    p['targets'].append(t)
    for i,frame in enumerate(frames):
        api.addcostume(t,f'Frame {i+1}',svg(width,height,frame),width/2,height/2)
    sc=Scripts(t)
    sc.chain([op('event_whenflagclicked'),op('looks_hide')])
    sc.chain([event(bc['START']),switch(1),op('looks_show'),op('control_forever',{'SUBSTACK':[op('control_wait',{'DURATION':delay}),op('looks_nextcostume')]})])
    for k in ['WIN','LOSE']:
        if k in bc:sc.chain([event(bc[k]),op('looks_hide')])

def air(i):
    a=''
    for j in range(7):
        phase=((i+7*j)%30)/30
        size=[2,3,4,3.6,5,5.4,2.6][j]*min(1,phase*9,(1-phase)*9)
        if size<.5:continue
        x=round(19+7*math.sin(phase*6.28+j)+6*math.cos(3*j),2)
        a+=bubble(x,round(132-126*phase,2),round(size,1))
    return a

def train(i):
    # A passing train is visible on each side as it crosses behind the well.
    a=''
    start=i*12-120
    x=max(start,0);end=min(start+110,126)
    def stripe(pos,y,w,h,c):
        left=max(0,start+pos)
        width=min(start+pos+w,126)-left
        return r(left,y,width,h,c) if width>0 else ''
    a+=stripe(0,4,105,10,'#c5f7ff')+stripe(0,6,105,4,'#20285b')+stripe(0,11,105,2,'#7178de')
    for j in range(13):
        a+=stripe(2+8*j,6,5,3,'#64f6ff')
    a+=stripe(35,4,2,10,'#2e2058')+stripe(72,4,2,10,'#2e2058')
    a+=stripe(103,6,4,8,'#c5f7ff')+stripe(107,9,3,5,'#c5f7ff')+stripe(105,8,2,2,'#472578')
    if 5<end<121 and end>x:a+=glow(end-1,12,5,'#fffabf')+circle(end-1,12,1.5,'#fffce0')
    for pos in [22,93]:
        if 0<start+pos<126:a+=stripe(pos,2,9,2,'#393677')
    return a+circle(124,17,1,'#ff9982',.2)

def upgrade(n,p,z,api):
    if n==3:
        mines(p,api)
        bubbles=[air(i) for i in range(30)]
        ambience(p,api,'Pearls west',23,149,40,140,bubbles,.11)
        ambience(p,api,'Pearls east',445,137,40,140,bubbles[12:]+bubbles[:12],.13)
    if n==4:
        stack(p,api)
        seq=[train(i) for i in range(20)]
        dark=circle(124,17,1,'#ff9982',.2)
        ambience(p,api,'Metro west',63,305,126,18,seq+[dark]*30,.08)
        ambience(p,api,'Metro east',417,305,126,18,[dark]*29+seq+[dark],.08)
