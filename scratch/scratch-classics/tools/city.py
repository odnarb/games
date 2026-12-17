"""Vector scenery and round mechanics for Road Hopper and Sky Shield."""
from copy import deepcopy
from random import Random

def svg(w,h,s):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{s}</svg>'
def rect(x,y,w,h,c,r=0,o=1):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{c}" opacity="{o}"/>'
def dot(x,y,r,c,o=1):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" opacity="{o}"/>'
def path(d,c='none',stroke='none',width=1,o=1):
    return f'<path d="{d}" fill="{c}" stroke="{stroke}" stroke-width="{width}" opacity="{o}"/>'
def gradient(id,*colors):
    return f'<linearGradient id="{id}" x1="0%" x2="0%" y1="0%" y2="100%">'+''.join(f'<stop offset="{int(100*i/(len(colors)-1))}%" stop-color="{c}"/>' for i,c in enumerate(colors))+'</linearGradient>'
def txt(x,y,s,sz,c):
    return f'<text x="{x}" y="{y}" text-anchor="middle" font-family="sans-serif" font-weight="bold" font-size="{sz}" fill="{c}">{s}</text>'

def ellipse(x,y,rx,ry,c,o=1):
    return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" opacity="{o}" fill="{c}"/>'

def glow(id,c,opacity=1):
    return f'<radialGradient id="{id}"><stop offset="0" stop-color="{c}" stop-opacity="{opacity}"/><stop offset="1" stop-color="{c}" stop-opacity="0"/></radialGradient>'

def parkway():
    rng=Random(924)
    road=gradient('paving','#2a3249','#42506a','#465670','#39445c','#242c44')
    s='<defs>'+road+gradient('lawn','#167d66','#85d956','#469151')+gradient('pond','#0b5470','#12b7c5','#8af1c0')+gradient('leaf','#c3ed45','#53be40','#0a764f')+gradient('curb','#f7e9c1','#cab9a5','#967977')+glow('sunray','#ffe7aa',.18)+'</defs>'
    s+=rect(0,0,480,360,'url(#lawn)')+rect(0,301,480,59,'url(#lawn)')
    for x in range(-20,481,72):
        s+=path(f'M{x} 301h38l-31 59h-38Z','#dcff80',o=.2)
    for i in range(110):
        x=rng.randrange(480); y=rng.randint(310,359)
        s+=path(f'M{x} {y}l-3 -6 4 3 3 -5 -1 8Z',rng.choice(('#c9ee82','#42894e')),o=.75)
    # Flowering lily ponds and deep layered hedge along the verge.
    for offset in (0,480):
        s+=f'<g transform="translate({offset},0) scale({-1 if offset else 1},1)">'
        s+=ellipse(67,363,94,36,'#37804d')+ellipse(67,367,92,36,'#ffe986')+ellipse(67,369,90,36,'url(#pond)')
        for i in range(13):
            s+=rect(rng.randrange(144),rng.randrange(341,360),rng.randrange(5,18),1.4,'#aefff3',.6,.68)
        for x,y,r in [(65,344,9),(74,355,7),(117,354,11),(132,347,6)]:
            s+=ellipse(x,y+2,r,r*.6,'#0b7367')+ellipse(x,y,r,r*.6,'#b3ed48')+path(f'M{x} {y}l7 -4 1 3Z','#31aeac')
        for i in range(-2,3):
            s+=f'<g transform="rotate({i*31} 117 352)">'+ellipse(117,348,2.4,5,'#ff75a5' if abs(i)>1 else '#fff6c5')+'</g>'
        s+=dot(117,351,2.3,'#ffb039')
        for x,y in [(0,323),(19,332),(35,346),(14,354),(0,350),(50,323),(173,360),(156,365),(194,365)]:
            s+=dot(x,y+4,16,'#123b39',.65)+dot(x,y,16,'#075241')
            for i in range(6):
                xx=x+rng.randrange(-10,11); yy=y+rng.randrange(-10,11)
                s+=dot(xx,yy,8,'#096446')+dot(xx-1,yy-2,7,'url(#leaf)')+dot(xx-3,yy-5,2,'#dcfc72',.72)
            for k in range(5):
                s+=f'<g transform="rotate({k*72} {x} {y})">'+ellipse(x,y-3,1.8,3,'#fffbd7')+'</g>'
            s+=dot(x,y,2,'#f88a39')
        s+='</g>'
    s+=rect(0,0,480,26,'#0e343b')+txt(388,18,'5 CROSSINGS',12,'#e5ffc1')
    for k in range(3):s+=path(f'M{294+k*9} 9l4 5 -4 5h4l4 -5 -4 -5Z','#aff674')
    for k in range(60):
        s+=rect(k*8,26,8,7,('#fffbd9','#17304c')[k%2])+rect(k*8,33,8,7,('#17304c','#fffbd9')[k%2])
    s+=rect(0,40,480,270,'#19253e')
    for row in range(6):
        y=49+42*row
        s+=rect(0,y,480,42,'url(#paving)')
        for track in (8,29):
            s+=rect(0,y+track,480,5,'#101c38',1,.15)
            for i in range(5):
                s+=rect(rng.randrange(480),y+track+2,rng.randrange(12,100),1,'#121c2e',.5,.24)
        for i in range(70):
            s+=rect(rng.randrange(480),y+rng.randint(3,38),rng.randint(1,5),1,rng.choice(('#dce6f4','#172039')),.4,.14)
        for x in (40,440):
            flip=-1 if row%2==0 else 1
            s+=f'<g transform="translate({x},{y+21}) scale({flip},1)">'+path('M-17 -3H0V-8L13 0 0 8V3H-17ZM8 -8L21 0 8 8H13L26 0 13 -8Z','#e0ebfc',o=.4)+'</g>'
        if row:
            for x in range(7,480,36):
                s+=rect(x,y-1,18,2.3,'#eaf0ff',.75,.82)+rect(x+25,y-1,3,2,'#cfe4ff',.5,.75)
    for y in (49,181):
        for k in range(7):
            s+=path(f'M194 {y+k*17}h92v9h-92Z','#e0e8ef',o=.17)
    s+=ellipse(265,130,245,180,'url(#sunray)')
    for y in (172,177):s+=rect(0,y,480,2,'#ffd76e')
    for i in range(0,480,24):
        s+=rect(i,174,6,3,'#97684c',1)+rect(i,174,6,1.6,'#ffed7d',.5)
    for y in (40,301):
        for i in range(24):
            s+=rect(i*20,y,19.4,8,'url(#curb)',1)
            s+=rect(i*20,y+1,19.4,4.5,('#fc5738','#ffffda')[i%2],1,.96)
        for x in (49,399):
            s+=rect(x,y,31,8,'#162036',1)
            for i in range(9):s+=rect(x+2+i*3.3,y+.5,1.7,6.8,'#62747a')
    for x in (178,290):
        for k in (0,7):s+=path(f'M{x} {331-k}l6 -5 6 5','none','#f1ffc8',3)
    return svg(480,360,s)

def auto(index):
    hi,mid,lo=[('#fff9ad','#ffba23','#bb4a11'),('#ffb49b','#ff4d37','#941a3d'),('#aafcff','#119efa','#12268f'),('#ffc2ff','#c477fe','#622186'),('#b9fff7','#20db9a','#05766d'),('#ffffff','#f4ecdf','#737a9c')][index-1]
    s='<defs>'+gradient('body',hi,mid,mid,lo)+gradient('roof',hi,mid,mid)+gradient('glass','#b3edff','#3c7097','#142241','#355169')+'</defs>'
    s+=rect(2,7,61,32,'#091225',9,.74)+rect(1,5,62,31,'#0f192c',8)
    for x in (7,44):
        for y in (3,32):s+=rect(x,y,13,6,'#0b162b',2)+rect(x+1,y+1,10,1,'#52667c')
    s+=path('M3 10Q5 5 11 5L50 5Q62 6 62 17V24Q61 35 50 35H10Q2 35 2 29Z','url(#body)')
    s+=path('M6 9L47 7Q56 7 59 13M3 30Q13 34 52 32','none',hi,1.3,.88)
    s+=path('M44 14L56 12 57 28 44 26Z',lo,o=.48)+path('M47 15L55 14V26L47 25Z',mid)
    for y in (10,24):
        s+=rect(2,y,3,6,'#fb2040',1)+rect(2,y+1,1,4,'#ffba93',1)
    if index in (2,5):
        s+=rect(5,5,33,31,lo,3)+rect(4,4,32,30,'url(#body)',3)+rect(7,6,26,25,hi,3)
        if index==2:
            for y in (8,26):s+=rect(9,y,22,2,mid,.8)
            s+=path('M13 17L27 11L25 24Z','#faac32','#a24422',1.4)+path('M26 12L24 23','none','#ec672b',3)
            for x,y in ((18,17),(22,20),(23,15)):s+=dot(x,y,1.55,'#d33229')
        else:
            for y in range(8,31,4):s+=rect(8,y,23,2.8,mid,.9)
            s+=dot(20,18,8,'#117767')+path('M20 12Q28 18 20 24Q11 19 20 12Z','#e0ff8c')+path('M20 19V25','none',lo,1)
        s+=path('M41 9L51 11Q55 19 51 29L41 31Q47 19 41 9Z','url(#glass)','#142339',1.1)
        s+=path('M45 15L51 12V15L45 19Z','#a3effe',o=.7)
    else:
        s+=path('M12 10Q33 3 48 11Q54 20 48 29Q33 36 12 30Q6 21 12 10Z','url(#glass)','#142339',1)
        s+=path('M13 11L23 9 11 19 10 17ZM42 10L48 12 36 23 35 17ZM49 15L50 17 42 25 42 21Z','#b6efff',o=.57)
        s+=path('M14 7L24 14M48 7L34 14M15 32L24 27M48 32L34 26','none',mid,1.4)
        s+=rect(18,9,22,22,lo,5)+rect(17,9,23,21,'url(#roof)',5)+rect(21,10,14,1.5,hi,1)
        if index==1:
            for x in (20,34):
                for y in range(13,28,3):s+=rect(x+(y%2)*2,y,2.5,3,'#233144')
            s+=rect(25,12,7,16,'#132c44',2)+rect(26,14,5,12,'#fff8d2',1)
        if index in (3,4):
            for x,w in ((4,5),(17,23),(50,7)):
                for y in (15,22):s+=rect(x,y,w,3,'#e8feff',.5,.91)
            s+=rect(3,6,3.8,28,lo,2)+rect(3,7,1,25,hi,.5)
        if index==6:
            s+=rect(26,8,8,24,'#101f39',2)+rect(27,9,6,10,'#3873ff',2)+rect(27,21,6,10,'#f21f33',2)
            for y in (10,22):s+=rect(27,y,6,2.5,'#ffffff',1,.76)
    for y in (2,32):s+=rect(39,y,4.5,6,lo,2)+rect(39,y,4,4,hi,1.5)
    for y in (10,23):
        s+=rect(57,y,4,7,'#fffbc6',2)+rect(58,y+1,2,5,'#ffffff',1)
    s+=rect(60,17.5,2.5,5,'#23334b',1)
    for k in ('body','roof','glass'):s=s.replace(k,k+str(index))
    return svg(64,42,s)

def frog(mode=0):
    s=ellipse(22,31,15 if mode!=1 else 10,9,'#0a1f2c',.54)
    s+='<defs>'+gradient('lime'+str(mode),'#f4ff92','#a0ee35','#25a153')+'</defs>'
    for flip in (1,-1):
        s+=f'<g transform="translate(22 0) scale({flip} 1)">'
        legs='M6 28Q12 24 14 29L12 36L17 41L8 39Z' if mode==1 else 'M7 25Q16 20 18 29L16 33L19 37L10 36Z'
        s+=path(legs,'#78d232','#152639',2)+path('M11 22L17 18L20 20L17 25Z','#dcff59','#102f37',2)+'</g>'
    s+=f'<g transform="translate(0 {-3 if mode==1 else 0})">'
    s+=dot(22,25,13,'#113539')+dot(22,25,11,'#72db3d')+dot(22,27,9,'#fff9ad')
    s+=rect(5,9,34,20,'#132e3b',10)+rect(6.5,10,31,17,'url(#lime'+str(mode)+')',9)
    for x in (13,31):
        s+=dot(x,12,8,'#132e3b')+dot(x,12,6.6,'#e9ff95')+dot(x,12,5.3,'#ffffff')
        if mode==2:s+=path(f'M{x-3} 9l6 6m0 -6l-6 6','none','#122135',2)
        else:s+=dot(x,11,4.2,'#101e37')+dot(x+1,10,1.5,'#ffffff')+dot(x-1.4,13,.7,'#a2f2ff')
        s+=rect(x-2,20,5,2.6,'#ff8375',1)
    s+=path('M17 20Q22 28 27 20Z' if mode!=2 else 'M17 23Q22 18 27 23','#782841','#173638',1.5)
    return svg(44,44,s+'</g>')

def city():
    rng=Random(1984)
    s='<defs>'+gradient('night','#050933','#152061','#523c99','#cd5a9a','#ffb57e','#ffd59c')
    s+=gradient('giant','#fff8ba','#fbae8d','#ec78a7','#9a5cb1','#453b84')+gradient('water','#2f3081','#191958','#0a1134')+gradient('tower','#342f6c','#111b46')
    s+=glow('dust','#64c2ff',.38)+glow('dusk','#ffab60',.85)+glow('citylight','#0affff',.63)+glow('starlight','#dffbff',.8)+glow('ringlight','#ffa9bf',.46)+glow('dawn','#fff296',.9)+'</defs>'
    s+=rect(0,0,480,286,'url(#night)')+ellipse(152,245,212,109,'url(#dusk)')
    for x,y,angle in [(88,112,-26),(122,68,-26),(414,90,23)]:
        s+=f'<g transform="rotate({angle} {x} {y})">'+ellipse(x,y,147,33,'url(#dust)',.46)+'</g>'
    # Star field, a paired satellite, and a luminous, raked ring system.
    for i in range(240):
        x=rng.randrange(480);y=rng.randrange(208)
        s+=dot(x,y,rng.choice((.35,.45,.6,1)),rng.choice(('#fff','#d4fff6','#b1c9ff')),rng.choice((.28,.58,.87)))
        if i%24==0:s+=dot(x,y,5,'url(#starlight)')+path(f'M{x-3} {y}h6m-3 -3v6','none','#ecffff',.8)
    s+=path('M62 95l66 -37 -61 38Z M116 132l30 -17 -27 17Z','#ffe8cd',o=.52)
    s+=dot(65,95,6,'url(#starlight)')+dot(65,95,1.4,'white')
    s+=dot(345,104,97,'url(#ringlight)')+dot(345,104,62,'#fca7af',.14)
    s+='<g transform="translate(345 104) rotate(-19)">'
    def ring(rx,ry,w,c,o):
        return f'<ellipse cx="0" cy="0" rx="{rx}" ry="{ry}" stroke="{c}" stroke-width="{w}" opacity="{o}" fill="none"/>'
    s+=ring(86,14,6,'#f993a1',.45)+ring(82,13,2,'#ffc2ba',.72)+ring(96,17,1,'#ffcea9',.8)
    s+=dot(0,0,56,'url(#giant)')+path('M-54 -11Q-46 -57 5 -56Q-33 -53 -54 -11Z','#fffdd7')
    s+=path('M-41 -38Q-2 -24 44 -34L49 -27Q-5 -16 -46 -32Z','#ffe4ab',o=.44)
    s+=path('M-51 -22Q-8 -9 53 -16L55 -10Q-11 -5 -53 -17Z','#b8498c',o=.37)
    s+=path('M-54 -14Q-5 -2 55 -8L55 -5Q-9 3 -55 -11Z','#fff3de',o=.45)
    s+=path('M-55 7Q25 22 55 3Q38 71 -22 51Q-50 37 -55 7Z','#6b3885',o=.33)
    s+=path('M-45 31Q-11 41 45 33Q5 79 -45 31Z','#222771',o=.34)
    for rr,y,w,c in [(81,13,4,'#ffae92'),(78,12,1,'#fc9692'),(85,14,1.7,'#fff6cf'),(88,15,2,'#efb2a7'),(96,17,1,'#fbe0ce')]:
        s+=path(f'M{-rr} 0A{rr} {y} 0 0 0 {rr} 0','none',c,w)
    s+='</g>'+dot(246,86,12,'#f6c2c6')+dot(248,88,11,'#8c64ba')+dot(242,78,1.5,'#ffedcb')
    s+=dot(420,130,6,'#fbcaab')+dot(421,131,5,'#6f599c')
    # An ember sun setting behind layered cloud banks.
    s+=dot(159,220,89,'url(#dawn)')+dot(159,220,29,'#fff7bb')+rect(126,203,64,1,'#ffcd89',0,.65)+rect(126,208,68,2,'#ffcb84',0,.72)
    for i in range(17):
        x=rng.randrange(-40,510);y=rng.randrange(155,236);w=rng.uniform(.3,1.2)
        s+=f'<g transform="translate({x} {y}) scale({w:.2f} .8)">'
        s+=path('M-75 0L-54 -2L-32 -3L-24 -7L-10 -5L0 -11L12 -10L29 -4L50 -2L81 0Z','#ffb99f',o=.37)
        s+=path('M-72 0L-26 -4L-12 -3L8 -6L36 -1L64 0Z','#ac5596',o=.51)+rect(-34,1,52,1,'#ffc499',0,.55)+'</g>'
    for k,c in enumerate(('#a55490','#603d83','#38336b')):
        x=-10;y=215+k*14
        ridge=f'M-12 291V{y}'
        while x<490:
            x+=rng.randrange(9,30);yy=y+rng.randint(-12,8)
            ridge+=f'L{x} {yy}'
        s+=path(ridge+'V291Z',c)
    for x in range(0,480,6):
        y=rng.randrange(227,265)
        s+=rect(x,y,rng.randrange(4,12),293-y,'#443977')+rect(x,y,1,277-y,'#e479b8',0,.52)
    # Layered towers, illuminated edges, penthouses and aerials.
    def tower(x,y,w,kind):
        q=''
        accent=['#ff99b9','#74f9ff','#ffc698','#9aa3ff'][kind]
        if kind==0:
            q+=rect(x+3,y-7,w-6,10,'#282351')+rect(x+w//2,y-25,1,22,'#1d2248')
            q+=dot(x+w//2,y-25,4,'url(#ringlight)')+dot(x+w//2,y-25,1.4,'#ffe0bd')
        if kind==1:
            q+=path(f'M{x} {y}l{w} -12v16h-{w}Z','#12244a')+path(f'M{x} {y}l{w} -12','none',accent,1)
        if kind==2:q+=rect(x+2,y-5,w-4,7,'#39366c')+rect(x+2,y-5,w-4,1.2,accent)
        q+=rect(x,y,w,292-y,'url(#tower)')+rect(x+w-4,y,4,292-y,'#0b163e')
        q+=rect(x+1,y,1.2,292-y,accent,0,.69)+rect(x+2,y,w-3,1.6,accent,0,.83)
        for yy in range(y+5,288,5):
            if kind==1:
                q+=rect(x+3,yy,w-8,1.3,accent,0,rng.choice((.28,.5,.8)))
            else:
                for xx in range(x+3,x+w-5,4):
                    if rng.random()>.4:q+=rect(xx,yy,2,2.3,rng.choice((accent,'#918afd','#ffe4b7')),0,rng.choice((.46,.7,.94)))
        return q
    for pos in [(2,217,23,0),(24,200,17,1),(45,212,25,2),(77,233,18,3),(113,223,13,0),(127,237,17,1),(199,229,14,2),(225,205,24,0),(249,222,15,3),(269,217,22,1),(342,214,16,0),(360,231,13,2),(391,215,12,0),(423,190,21,1),(446,199,27,0),(470,213,17,3)]:
        s+=tower(*pos)
    # Cable bridge across the bright gap, and a floating observation deck.
    for x in (106,200):
        s+=rect(x-2,215,4,77,'#111936')+rect(x-1,216,1,70,'#ffe2bc')+dot(x,215,2,'#fff9bc')
        for dx in range(-42,43,8):
            s+=path(f'M{x} 219l{dx} 35','none','#503774',.8)
    s+=rect(52,253,178,6,'#241b51')+rect(52,253,178,1.5,'#ffbf8b')
    for x in range(60,224,9):s+=dot(x,256,1.1,'#fffac0')
    s+=path('M298 284L315 213L320 155L324 214L337 284Z','#16204c')
    s+=path('M303 280L317 214L320 172L320 224L313 284Z','#6b6ccd')
    s+=ellipse(320,213,18,9,'#1a2140')+ellipse(320,206,13,7,'#383375')+ellipse(320,210,23,4,'#60f2ff')+ellipse(320,208,24,4,'#171c4a')
    s+=dot(320,166,7,'url(#citylight)')+dot(320,166,1.6,'#bbffff')
    for x in range(0,480,16):
        s+=tower(x,rng.randint(257,277),rng.randint(12,20),rng.randrange(4))
    s+=rect(0,287,480,73,'url(#water)')
    for x in range(4,480,10):
        c=rng.choice(('#7f83f5','#ff7aaf','#eeb9ff','#45ebff')) if not 124<x<200 else '#ffc896'
        for j in range(rng.randint(5,18)):
            s+=rect(x+rng.randint(-5,5),288+3*j,rng.randint(2,11),rng.choice((.7,1.5,2)),c,.4,max(.11,.6-j*.037))
    s+=rect(0,286,480,2,'#71cafb')+rect(0,325,480,4,'#0c1945')
    s+=rect(0,0,480,26,'#071332',0,.85)+txt(395,18,'GOAL   600',12,'#a6ffff')
    s+=txt(240,349,'CLICK  /  F     •     SHIELD PULSE',11,'#bcf1ff')
    return svg(480,360,s)

def barrier(count):
    s='<defs>'+glow('energydome'+str(count),'#0affff',.63)+'</defs><g transform="translate(0 -280)">'
    for x in range(0,480,80):
        if x//80>=count:
            s+=rect(x+5,324,70,2,'#702d51',1)+rect(x+32,322,16,6,'#142559',2)+dot(x+40,324,5,'#9d3c5c')+dot(x+40,324,2.5,'#ff9069')
            s+=path(f'M{x+36} 310l8 8m0 -8l-8 8','none','#ff998b',2)
            continue
        s+=ellipse(x+40,317,48,37,'url(#energydome'+str(count)+')',.59)
        s+=path(f'M{x} 325q40 -57 80 0Z','#36f7ff','#7effff',2,.25)+path(f'M{x} 325q40 -57 80 0','none','#abfffe',1.35)
        for w in (18,30):
            s+=path(f'M{x+40-w} 325q{w} -57 {w*2} 0','none','#92ffff',.6,.7)
        s+=path(f'M{x+8} 315q32 -7 64 0','none','#92ffff',1,.6)
        for u in (18,30,44,56):
            s+=dot(x+u,317,1.1,'#d7fffd',.86)
        s+=rect(x+4,324,72,2,'#94ffff',1)+rect(x+32,322,16,6,'#142559',2)+dot(x+40,324,5,'#4cd6ff')+dot(x+40,324,2.5,'white')
    return svg(480,80,s+'</g>')

def fireball(index=0,frame=0):
    name=f'core{index}_{frame}'
    s='<defs>'+gradient(name,'#df3562','#ff6233','#ffcf49')+'</defs>'
    tail=['M1 31L3 14 5 20 7 0 10 13 13 8 12 21 15 16 15 32Z','M1 31L1 11 4 15 7 5 8 12 11 0 11 18 14 12 15 32Z','M1 31L2 18 5 22 5 0 8 10 10 5 9 17 14 9 15 31Z'][frame]
    s+=path(tail,'url(#'+name+')','#ba3427',.75)+dot(8,32,8,'#ae3032')+dot(8,32,7.1,'#ff5c32')+dot(8,32,6.4,'#ffba34')
    s+=path(f'M3 31L{5+frame} 18 7 24 10 13 11 27 13 22 13 31Z','#fff481')+dot(8,32,5.2,'#fff481')+dot(8,32,3.8,'#fff')
    for i in range(3):s+=dot((2+11*i+frame*4)%14+1,4+i*4,1,'#ffc64c')
    return svg(16,40,s)

def pulse():
    s='<defs>'+glow('shieldcore','#fff',.9)+'</defs>'+dot(36,36,35,'#75faff',.22)+dot(36,36,22,'url(#shieldcore)')
    for r,c,w in [(34,'#70eeff',3),(30,'#fff',1.5),(19,'#84fbff',1.5)]:
        s+=f'<circle cx="36" cy="36" r="{r}" fill="none" stroke="{c}" stroke-width="{w}"/>'
    for i in range(12):
        s+=f'<g transform="rotate({i*30} 36 36)">'+path('M34 7L36 13L38 7Z','#ecffff')+dot(36,3,1.6,'#fff')+'</g>'
    s+=path('M36 12L39 33L58 36L39 39L36 60L33 39L14 36L33 33Z','#e3ffff')
    return svg(72,72,s)

def cursor():
    s='<circle cx="28" cy="28" r="16" fill="none" stroke="#203651" stroke-width="4"/><circle cx="28" cy="28" r="16" fill="none" stroke="#92faff" stroke-width="2"/>'
    for i in range(4):s+=f'<g transform="rotate({90*i} 28 28)">'+rect(26,4,4,10,'#121936',2)+rect(27,4,2,10,'#fffde5',1)+'</g>'
    return svg(56,56,s+dot(28,28,2,'white'))

def card(n,success):
    accent=('#b7f770' if n==9 else '#67f8ef') if success else '#ff9671'
    line=('CROSSING COMPLETE' if n==9 else 'SKY SECURED') if success else ('OUT OF LIVES' if n==9 else 'CITIES LOST')
    key=f'end{n}{"win" if success else "lose"}'
    s='<defs>'+gradient(key,'#192b4f','#0c1331','#08122b')+glow(key+'badge',accent,.44)+'</defs>'
    s+=rect(0,0,480,360,'#030821',0,.68)
    s+=path('M78 98H402L422 118V244L402 264H78L58 244V118Z','#040a21')
    s+=path('M78 94H402L422 114V240L402 260H78L58 240V114Z','url(#'+key+')',accent,2)
    s+=path('M79 101H401L415 115V239L401 253H79L65 239V115Z','none',accent,1,.35)
    for x in (0,480):
        s+=f'<g transform="translate({x} 0) scale({1 if x==0 else -1} 1)">'
        s+=path('M72 126V116L82 106H123M72 229V238L82 248H123','none',accent,2)
        for i in range(3):s+=path(f'M{93+i*11} 209h7l-9 16h-7Z',accent,o=.25+.3*i)
        s+='</g>'
    s+=dot(240,94,65,'url(#'+key+'badge)')+dot(240,94,30,'#101934')+dot(240,94,27,accent)+dot(240,94,24,'#172449')
    if success:
        s+=path('M240 74L246 87L260 89L249 99L252 113L240 106L228 113L231 99L220 89L234 87Z',accent)
        s+=path('M240 74L240 97L220 89L234 87Z','#fff',o=.74)
    else:
        s+=path('M229 83L251 105M229 105L251 83','none',accent,6)
    for i in range(20):
        x=78+((i*67)%324)
        if abs(x-240)<42:continue
        y=94-(i*17)%34
        s+=path(f'M{x} {y-4}l1 3 3 1 -3 1 -1 3 -1 -3 -3 -1 3 -1Z',accent if i%2 else '#fff',o=.5+.2*(i%3))
    s+=txt(240,146,('ROAD HOPPER' if n==9 else 'SKY SHIELD'),12,accent)+txt(240,181,line,24,'#fff')
    s+=rect(140,203,200,30,'#030720',8)+rect(140,200,200,30,accent,8)+txt(240,220,'SPACE    /    PLAY AGAIN',12,'#0d2334')
    return svg(480,360,s)

def upgrade(n,p,z,api):
    if n not in (9,10):return
    stage,*actors=p['targets']
    A=api.append
    B=api.block
    num=lambda x:[1,[4,str(x)]]
    var={v[0]:[v[0],k] for k,v in stage['variables'].items()}
    val=lambda v:[3,[12,*var[v]],[10,'']]
    def cond(t,parent,name='playing',value=1,op='equals'):
        return [2,B(t,'operator_'+op,parent,{'OPERAND1':val(name),'OPERAND2':num(value)})]
    def ids(t,op):
        return [k for k,b in t['blocks'].items() if b['opcode']==op]
    def wrap(t,head,expression):
        b=t['blocks']; child=b[head]['next']
        guard=A(t,head,'control_if')
        b[guard].update(next=None,inputs={'CONDITION':expression(guard),'SUBSTACK':[2,child]})
        return guard
    def speed(t,field,slope):
        b=t['blocks'];k=ids(t,'motion_movesteps' if n==9 else 'motion_changeyby')[0]
        v=b[k]['inputs'][field]
        plus=B(t,'operator_add',k)
        mul=B(t,'operator_multiply',plus,{'NUM1':val('Score'),'NUM2':num(slope)})
        b[plus]['inputs']={'NUM1':v,'NUM2':[3,mul,[4,'0']]}
        b[k]['inputs'][field]=[3,plus,[4,'0']]
    def switch(t,after,costume):
        choose=A(t,after,'looks_switchcostumeto')
        menu=B(t,'looks_costume',choose,fields={'COSTUME':[costume,None]},shadow=True)
        t['blocks'][choose]['inputs']={'COSTUME':[1,menu]}
        return choose
    def popup():
        result=deepcopy(actors[0]); result.update(name='Finish',x=0,y=0,size=100,layerOrder=len(p['targets']),blocks={},costumes=[],sounds=[],visible=False,currentCostume=0)
        p['targets'].append(result)
        for success in (True,False):
            api.addcostume(result,'Clear' if success else 'Fail',card(n,success),240,180)
        flag=B(result,'event_whenflagclicked');A(result,flag,'looks_hide')
        start=B(result,'event_whenbroadcastreceived',fields={'BROADCAST_OPTION':['START',next(iter(stage['broadcasts']))]},x=330,y=30)
        hide=A(result,start,'looks_hide')
        wait=A(result,hide,'control_wait_until')
        b=result['blocks']
        check=B(result,'operator_or',wait)
        life='Lives' if n==9 else 'Cities'
        amount=5 if n==9 else 600
        b[check]['inputs']={'OPERAND1':cond(result,check,life,1,'lt'),'OPERAND2':cond(result,check,'Score',amount-1,'gt')}
        b[wait]['inputs']={'CONDITION':[2,check]}
        end=A(result,wait,'data_setvariableto',{'VALUE':num(0)},{'VARIABLE':var['playing']})
        switch=A(result,end,'control_if_else')
        b[switch]['inputs']={'CONDITION':cond(result,switch,life,0,'gt')}
        for branch,display,noise in [('SUBSTACK','Clear','win'),('SUBSTACK2','Fail','lose')]:
            pick=B(result,'looks_switchcostumeto',switch)
            menu=B(result,'looks_costume',pick,fields={'COSTUME':[display,None]},shadow=True)
            b[pick]['inputs']={'COSTUME':[1,menu]}
            b[switch]['inputs'][branch]=[2,pick]
            api.sound(result,pick,noise)
        front=A(result,switch,'looks_gotofrontback',fields={'FRONT_BACK':['front',None]})
        A(result,front,'looks_show')
    if n==9:
        api.costume(stage,1,parkway())
        hopper,*cars=actors
        api.costume(hopper,0,frog())
        api.addcostume(hopper,'Leap',frog(1),22,22)
        api.addcostume(hopper,'Dazed',frog(2),22,22)
        idle=hopper['costumes'][0]['name']
        switch(hopper,ids(hopper,'event_whenbroadcastreceived')[0],idle)
        # Re-triggerable hop animation keeps input responsive between frames.
        stage['broadcasts']['hop_frame']='Hop'
        hop=B(hopper,'event_whenbroadcastreceived',fields={'BROADCAST_OPTION':['Hop','hop_frame']},x=900,y=765)
        jumping=switch(hopper,hop,'Leap')
        switch(hopper,A(hopper,jumping,'control_wait',{'DURATION':num(.075)}),idle)
        crash=ids(hopper,'control_wait')[0]
        switch(hopper,hopper['blocks'][crash]['parent'],'Dazed')
        switch(hopper,crash,idle)
        for i,car in enumerate(cars,1):
            api.costume(car,0,auto(i))
            # Wrap at the curb, always following the painted traffic arrows.
            b=car['blocks']; edge=ids(car,'motion_ifonedgebounce')[0]
            right=car['direction']>0
            comp=B(car,'operator_gt' if right else 'operator_lt',edge)
            pos=B(car,'motion_xposition',comp)
            b[comp]['inputs']={'OPERAND1':[3,pos,[10,'']],'OPERAND2':num(243 if right else -243)}
            reset=B(car,'motion_setx',edge,{'X':num(-243 if right else 243)})
            b[edge].update(opcode='control_if',inputs={'CONDITION':[2,comp],'SUBSTACK':[2,reset]})
            speed(car,'STEPS',.45)
        b=hopper['blocks']
        # Seven hops to the checkered line. Guard the lower sidewalk and sides.
        for k in ids(hopper,'motion_gotoxy'):b[k]['inputs']['Y']=num(-142)
        for k in ids(hopper,'event_whenkeypressed'):
            key=b[k]['fields']['KEY_OPTION'][0]
            move=b[k]['next']
            del b[b[move]['next']];b[move]['next']=None
            api.sound(hopper,move,'jump')
            A(hopper,move,'event_broadcast',{'BROADCAST_INPUT':[1,[11,'Hop','hop_frame']]})
            guard=wrap(hopper,k,lambda parent:cond(hopper,parent))
            if key!='up arrow':
                direction,limit,axis={'down arrow':('gt',-141,'y'),'left arrow':('gt',-209,'x'),'right arrow':('lt',209,'x')}[key]
                both=B(hopper,'operator_and',guard)
                on=b[guard]['inputs']['CONDITION']
                b[on[1]]['parent']=both
                border=B(hopper,'operator_'+direction,both)
                pos=B(hopper,'motion_'+axis+'position',border)
                b[border]['inputs']={'OPERAND1':[3,pos,[10,'']],'OPERAND2':num(limit)}
                b[both]['inputs']={'OPERAND1':on,'OPERAND2':[2,border]}
                b[guard]['inputs']['CONDITION']=[2,both]
        for k in ids(hopper,'data_changevariableby'):
            api.sound(hopper,k,'coin' if b[k]['fields']['VARIABLE'][0]=='Score' else 'hit')
    else:
        api.costume(stage,1,city())
        pointer,shield,*rocks=actors
        api.costume(pointer,0,cursor())
        api.costume(shield,0,pulse())
        # Each lost city extinguishes one of the six animated shoreline domes.
        dome=deepcopy(pointer)
        dome.update(name='City barriers',x=0,y=-140,size=100,layerOrder=8,blocks={},costumes=[],sounds=[],visible=False,currentCostume=6)
        p['targets'].append(dome)
        for count in range(7):
            api.addcostume(dome,'Cities '+str(count),barrier(count),240,40)
        flag=B(dome,'event_whenflagclicked')
        A(dome,flag,'looks_hide')
        start=B(dome,'event_whenbroadcastreceived',fields={'BROADCAST_OPTION':['START',next(iter(stage['broadcasts']))]},x=350,y=20)
        show=A(dome,start,'looks_show')
        track=A(dome,show,'control_forever')
        pick=B(dome,'looks_switchcostumeto',track)
        dome['blocks'][track]['inputs']={'SUBSTACK':[2,pick]}
        menu=B(dome,'looks_costume',pick,fields={'COSTUME':['Cities 6',None]},shadow=True)
        index=B(dome,'operator_add',pick,{'NUM1':val('Cities'),'NUM2':num(1)})
        dome['blocks'][pick]['inputs']={'COSTUME':[3,index,menu]}
        for i,rock in enumerate(rocks):
            rock.update(rotationStyle="don't rotate",direction=90,name=f'Comet {i+1}')
            api.costume(rock,0,fireball(i))
            for frame in (1,2):api.addcostume(rock,'Plume '+str(frame),fireball(i,frame),8,20)
            for frame in (0,1):
                c=('#fffbd6','#ffb356')[frame]
                burst=dot(24,24,9+frame*8,c,.27)+dot(24,24,7-frame*4,'white')
                for angle in range(0,360,30):
                    h=(8 if angle%60 else 12)+frame*8
                    burst+=f'<g transform="rotate({angle} 24 24)">'+path(f'M22 {24-h}l2 -4 2 4 -2 6Z',c)+'</g>'
                api.addcostume(rock,'Spark '+str(frame),svg(48,48,burst),24,24)
            rock['costumes'][0]['name']='comet'
            b=rock['blocks']
            speed(rock,'DY',-.0018)
            # Stagger first arrivals so there is time to learn the controls.
            start=ids(rock,'event_whenbroadcastreceived')[0]
            hidden=A(rock,start,'looks_hide')
            ready=switch(rock,hidden,'comet')
            if i:A(rock,ready,'control_wait',{'DURATION':num(i*.48)})
            # Animate the three plumes during flight and reserve sparks for impacts.
            moved=ids(rock,'motion_changeyby')[0]
            flicker=A(rock,moved,'control_if_else')
            check=B(rock,'operator_equals',flicker)
            number=B(rock,'looks_costumenumbername',check,fields={'NUMBER_NAME':['number',None]})
            b[check]['inputs']={'OPERAND1':[3,number,[10,'']],'OPERAND2':num(3)}
            cycle=B(rock,'looks_switchcostumeto',flicker)
            menu=B(rock,'looks_costume',cycle,fields={'COSTUME':['comet',None]},shadow=True)
            b[cycle]['inputs']={'COSTUME':[1,menu]}
            onward=B(rock,'looks_nextcostume',flicker)
            b[flicker]['inputs']={'CONDITION':[2,check],'SUBSTACK':[2,cycle],'SUBSTACK2':[2,onward]}
            for k in ids(rock,'motion_gotoxy'):
                b[k]['inputs']['Y']=num(138)
            for k in ids(rock,'operator_lt'):b[k]['inputs']['OPERAND2']=num(-128)
            for k in ids(rock,'data_changevariableby'):
                won=b[k]['fields']['VARIABLE'][0]=='Score'
                fx=api.sound(rock,k,'coin' if won else 'hit')
                for frame in (0,1):
                    spark=switch(rock,fx,'Spark '+str(frame))
                    fx=A(rock,spark,'control_wait',{'DURATION':num(.03)})
                switch(rock,fx,'comet')
                if not won:
                    # Bound simultaneous losses at zero.
                    parent=b[k]['parent']
                    guard=B(rock,'control_if',parent)
                    b[guard]['inputs']={'CONDITION':cond(rock,guard,'Cities',0,'gt'),'SUBSTACK':[2,k]}
                    b[k]['parent']=guard
                    b[parent]['inputs']['SUBSTACK']=[2,guard]
        # The pulse expands briefly, then releases before the next click.
        b=shield['blocks']
        f=ids(shield,'event_whenkeypressed')[0]
        launch=ids(shield,'motion_goto')[0]
        b[launch]['opcode']='motion_gotoxy'
        del b[b[launch]['inputs']['TO'][1]]
        b[launch]['inputs']={axis:[3,B(shield,'sensing_mouse'+axis.lower(),launch),[4,'0']] for axis in ('X','Y')}
        api.sound(shield,launch,'zap')
        show=ids(shield,'looks_show')[0]
        change=A(shield,show,'looks_setsizeto',{'SIZE':num(45)})
        ring=A(shield,change,'control_repeat',{'TIMES':num(5)})
        grow=B(shield,'looks_changesizeby',ring,{'CHANGE':num(15)})
        b[ring]['inputs']['SUBSTACK']=[2,grow]
        b[ids(shield,'control_wait')[0]]['inputs']['DURATION']=num(.09)
        # Send both controls through one event, so rapid taps restart cleanly.
        message='ac_pulse'
        stage['broadcasts'][message]='Pulse'
        b[f].update(opcode='event_whenbroadcastreceived',fields={'BROADCAST_OPTION':['Pulse',message]})
        def trigger(parent):
            return A(shield,parent,'event_broadcast',{'BROADCAST_INPUT':[1,[11,'Pulse',message]]})
        key=B(shield,'event_whenkeypressed',fields={'KEY_OPTION':['f',None]},x=800,y=30)
        trigger(key)
        flag=B(shield,'event_whenflagclicked',x=800,y=200)
        loop=B(shield,'control_forever',flag)
        b[flag]['next']=loop
        wait=B(shield,'control_wait_until',loop)
        b[loop]['inputs']={'SUBSTACK':[2,wait]}
        b[wait]['inputs']={'CONDITION':[2,B(shield,'sensing_mousedown',wait)]}
        release=A(shield,trigger(wait),'control_wait_until')
        inv=B(shield,'operator_not',release)
        b[inv]['inputs']={'OPERAND':[2,B(shield,'sensing_mousedown',inv)]}
        b[release]['inputs']={'CONDITION':[2,inv]}
    for actor in actors:
        for k in ids(actor,'control_forever'):
            if actor['name']=='Blast':continue
            block=actor['blocks'][k];block['opcode']='control_repeat_until'
            block['inputs']['CONDITION']=cond(actor,k,'playing',0)
    popup()
