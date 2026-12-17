"""Star Swarm and Neon Rally. Hand-authored SVG graphics and native Scratch scripts."""
import math
from random import Random


def svg(w,h,art):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{art}</svg>'


def grad(name,*colors,x=0,y=1,rad=False):
    tag='radialGradient' if rad else 'linearGradient'
    attrs='' if rad else f' x1="0%" y1="0%" x2="{x*100}%" y2="{y*100}%"'
    return f'<{tag} id="{name}"{attrs}>'+''.join(f'<stop offset="{round(i*100/(len(colors)-1),2)}%" stop-color="{c[:7]}" stop-opacity="{c[8:] or 1}"/>' for i,c in enumerate(colors))+f'</{tag}>'


def rect(x,y,w,h,c,o=1,r=0):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{c}" opacity="{o}"/>'


def oval(x,y,w,h,c,o=1):
    return f'<ellipse cx="{x}" cy="{y}" rx="{w}" ry="{h}" fill="{c}" opacity="{o}"/>'


def path(d,c,o=1):
    return f'<path d="{d}" fill="{c}" opacity="{o}"/>'


def line(d,c,w=1,o=1):
    return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" opacity="{o}" stroke-linejoin="round" stroke-linecap="round"/>'


def glow(id,c):
    return grad(id,c,c+' .42',c+' .11',c+' 0',rad=True)


def stars(r,count,limit):
    s=''
    for _ in range(count):
        x,y=r.randrange(480),r.randrange(limit)
        col=r.choice(['#95beff','#eefaff','#ffb4c2'])
        radius=r.choice([.4,.5,.55,.65,.7])
        s+=oval(x,y,radius,radius,col,r.choice([.35,.45,.8]))
        if r.random()<.05:
            s+=oval(x,y,10,10,'url(#shine)',.55)
            s+=path(f'M{x} {y-3.5}l.65 3 2.8.5-2.8.5-.65 3-.65-3-2.8-.5 2.8-.5Z','#e6f9ff')
    return s


def sky():
    r=Random(485)
    s='<defs>'+grad('sky','#060e27','#161545','#251956','#722d75','#ff7678')+glow('cyan','#1daaff')+glow('pink','#ff507b')+glow('shine','#69c9ff')
    s+=grad('planet','#96e4ff','#5065ad','#353170','#20163d',x=.5)+grad('edge','#77faff','#9978f6','#f794ca',x=1,y=0)
    s+=grad('block','#25316d','#201f4b','#120f2f')+grad('windows','#5085dc','#c167b8','#ff8d8c')+'</defs>'
    s+=rect(0,0,480,360,'url(#sky)')+oval(28,153,302,171,'url(#cyan)',.37)+oval(375,272,217,101,'url(#pink)',.54)
    # Streaks of haze, a luminous crescent and two narrow rings.
    s+='<g transform="rotate(-14 240 145)">'
    for i in range(28):
        s+=oval(r.randint(0,480),r.randint(114,185),r.randint(35,139),r.randint(12,46),'url(#cyan)' if i%2 else 'url(#pink)',.075)
    s+='</g>'+stars(r,223,250)
    s+='<g transform="translate(382 216) rotate(-18)">'
    s+=oval(0,0,106,106,'url(#cyan)',.62)+oval(0,0,64,64,'#bbfaff')+oval(.7,1.7,63.7,63.7,'url(#planet)')
    s+=path('M-62-9Q-21-25 61-14L63-8Q5-17-63-3ZM-49-40Q-17-49 50-36L55-29Q-3-41-53-35ZM-55 32Q-18 16 59 23L52 39Q-30 31-45 46Z','#d3aaff',.22)
    s+=path('M-61 18A64 64 0 0 0 45 46Q70 18 60-15Q-31-65-61 18','#100c36',.58)
    for w,a,c in [(8,.22,'#bb8fff'),(3,.74,'url(#edge)'),(.8,.92,'#e9f9ff')]:
        s+=line('M-62-13C-171-10-145 17 0 17S171-10 62-13',c,w,a)
    s+=line('M-63-16C-198-10-161 23 0 23S198-10 63-16','#ffb5ca',.9,.52)
    s+='</g>'+oval(91,215,24,24,'url(#cyan)',.74)+oval(91,215,12,12,'#acebff')+oval(92,216,11.8,11.8,'#314086')
    for x,y in [(228,45),(109,218),(437,52)]:
        s+=line(f'M{x} {y}l32 -11','#b5e8ff',.9,.39)+oval(x,y,2,1,'#fff')
    # Perspective across three depths of the city. Tall towers frame the pilot.
    for depth in range(3):
        x=-6
        while x<480:
            w=r.randint(7,17)+depth*4
            top=r.randint(250,291)+depth*28-int(abs(x-240)/240*26)
            if depth==0:
                s+=rect(x,top,w,360-top,'#482569',.8)
                s+=rect(x,top,w,2,'#fd7f9a',.6)
                if r.random()<.4:s+=rect(x+2,top-10,w-5,10,'#623373')
            else:
                bright=r.choice(['#52d9fa','#c279ff','#ff6f96','#ffb36f'])
                fill='url(#block)' if depth==1 else '#0c1030'
                edge='#161337' if depth==1 else '#070b23'
                if x<54 or x>429:top-=r.randint(5,32)
                if r.random()<.65:
                    s+=rect(x+3,top-7,w-7,9,edge)+rect(x+4,top-r.randint(15,24),1,20,edge)
                    s+=oval(x+4,top-19,5,5,'url(#pink)',.7)+oval(x+4,top-19,1,1,'#ffccaf')
                s+=rect(x,top,w,360-top,fill)+rect(x,top,w//3,360-top,edge)
                s+=rect(x+1,top,w-2,1.5,bright,.7)+rect(x,top,1.5,360-top,bright,.51)
                if r.random()<.54:
                    s+=rect(x+3,top+3,1.8,23,bright,.84)+oval(x+4,top+12,10,21,'url(#cyan)',.28)
                for y in range(top+5,358,5):
                    if r.random()<.3:continue
                    s+=rect(x+w//3+2,y,r.choice([3,w//2-1]),r.choice([1.25,2]),bright,r.choice([.22,.46,.67]))
                    if r.random()<.36:s+=rect(x+w-3,y,1,1.5,'#ffeeb2',.64)
            x+=w+1
        if depth<2:s+=oval(226,297+depth*22,313,47,'url(#pink)',.55-depth*.3)
    s+=path('M0 344L110 354 370 354 480 344V360H0Z','#040d23')
    s+=line('M0 344L110 354H370L480 344','#448aba',1.3)
    for x in list(range(8,110,18))+list(range(382,480,18)):
        y=359-int(abs(x-240)*.05)
        s+=line(f'M{x} {y}h8','#71e0f2',1.45,.8)
    return svg(480,360,s)


def bug(row,frame):
    c,d,e=[('#ff627c','#c41753','#ffeaa2'),('#ffcd40','#df5a15','#fffdcb'),('#ca92ff','#7338cb','#ffddfe'),('#44fff2','#017ca8','#d0ffbf')][row]
    s='<defs>'+grad('shell',e,c,c,d,'#3a154f')+grad('tint','#ffffff',e,c,d,x=.7)+grad('eye','#4a477b','#0c0b2b','#161329')+glow('fire',c)+'</defs>'
    s+=oval(20,16,20,16,'url(#fire)',.64)
    for side in (0,1):
        s+=f'<g transform="translate({40*side} 0) scale({1-2*side} 1)">'
        f=4*frame
        s+=line(f'M11 19L6 {21+f}V{27+f}M16 23L12 {28-f}l2 2',d,3.6)
        s+=line(f'M11 18L6 {20+f}V{26+f}M16 22L12 {27-f}l2 2',c,1.85)
        wing=[f'M14 11L2 {3+f} 4 16 13 22Z',f'M13 11Q1 {1+f} 1 15Q4 {25-f} 11 19Z',f'M13 10L4 {4+f} 0 {15+f} 8 18 4 {25+f} 14 21Z',f'M14 12Q4 {-3+f} 1 {11+f}L4 22 12 20Z'][row]
        s+=path(wing,'url(#tint)')+line(wing,'#080929',1.3)
        s+=line(f'M5 {10+f}L10 15',e,1.5)
        if row!=2:
            s+=line(f'M15 11L{10+f//2} {3+f*.55}',c,1.8)+oval(10+f//2,3+f*.55,2.2,2.2,e)
        else:
            s+=path('M9 12L13 3L18 7L20 1V17Z','url(#tint)')
        s+='</g>'
    s+=path('M7 16Q8 5 20 5Q32 5 33 16L29 24L20 27 11 24Z','url(#shell)')+line('M7 16Q8 5 20 5Q32 5 33 16L29 24L20 27 11 24Z','#100d30',1.4)
    s+=path('M11 11Q20 3 29 11Q20 7 11 11','#ffffff',.8)+path('M17 7L20 12 23 7Z',e)
    s+=path('M10 14Q20 12 30 14Q33 24 20 22Q7 24 10 14','url(#eye)')+line('M10 14Q20 12 30 14',d,1.3)
    if row==1:
        s+=oval(20,17.5,4.3,3.7,c)+oval(20,17.5,2.5,2.8,'white')
    else:
        s+=path(['M12 14L18 17V20H14ZM28 14L22 17V20H26Z','','M12 15H17L18 19H14ZM28 15H23L22 19H26Z','M13 15H17V20H13ZM23 15H27V20H23Z'][row],e)
        s+=oval(15.5,17.6,1.15,1.3,'white')+oval(24.5,17.6,1.15,1.3,'white')
    s+=path('M16 24H24L20 26Z',c)
    return svg(40,32,s)


def ship(frame=0):
    s='<defs>'+grad('shield','#eaffff','#c2e9ff','#4f6ccb','#192d57')+grad('blade','#ffffff','#7aaefe','#2a4d92','#93dbff',x=1,y=0)+grad('cockpit','#f2ffff','#25ffff','#1893ed','#0e3599',x=.5)+glow('engine','#08eaff')+'</defs>'
    for x,h in [(13,32+frame*3),(30,36-frame*3),(47,32+frame*3)]:
        s+=oval(x,27,11,9,'url(#engine)')+path(f'M{x-5} 23L{x} {h} {x+5} 23Z','#1bcfff')+path(f'M{x-3} 23L{x} {h-3} {x+3} 23Z','white')
    for side in (0,1):
        s+=f'<g transform="translate({60*side} 0) scale({1-2*side} 1)">'
        s+=path('M30 1L20 15L10 20 5 9 1 27 21 24 25 28H30Z','url(#shield)')+line('M30 1L20 15L10 20 5 9 1 27 21 24 25 28H30','#061338',1.75)
        s+=path('M30 2L23 19 6 25 26 23Z','url(#blade)')+path('M5 10L10 19 3 23Z','#ff6635')
        s+=path('M12 12L17 17 18 24H9L10 15Z','url(#blade)')+rect(10,23,7,3,'#173360')+rect(11,25,5,1.5,'#89feff')
        s+=line('M12 14V20M17 17L20 16','#ffffff',1.2)+'</g>'
    s+=path('M22 23L26 7L30 1 34 7 38 23 34 27H26Z','url(#shield)')+path('M24 21Q30 -5 36 21L30 24Z','#152d63')
    s+=path('M26 20Q30 1 34 20L30 22Z','url(#cockpit)')+line('M28 17L30 12','white',1.4)+rect(26,25,8,1.6,'#82ffff')
    return svg(60,36,s)


def flash(frame,c,star=True):
    s='<defs>'+glow('spark',c)+'</defs>'
    s+=oval(28,28,26,26,'url(#spark)',[1,.64,.28][frame])
    s+=f'<circle cx="28" cy="28" r="{[8,14,21][frame]}" fill="none" stroke="{c}" stroke-width="{[2,1.5,.6][frame]}" opacity="{[1,.75,.43][frame]}"/>'
    for j in range(12):
        y=20-frame*6-(4 if j%2==0 else 0)
        s+=f'<g transform="rotate({j*30+frame*4} 28 28)">'+line(f'M28 {y}v{[7,5,2][frame]}',c if j%3 else '#ffffff',2 if j%2 else 1.4)+'</g>'
    if star and frame==0:s+=path('M28 7L31 22 45 14 34 26 53 28 34 30 44 44 30 35 28 47 25 34 13 44 22 30 3 28 22 26 14 15 25 22Z','#fffce5')
    return svg(56,56,s)


def palm(x,y,h,lean,r):
    """Serrated palm leaves in silhouette, drawn from paired diverging arcs."""
    s=f'<g transform="translate({x} {y}) scale({lean*h/100:.3f} {h/100:.3f})" fill="#0b1031">'
    s+='<path d="M-5 0Q-3-61 12-100L15-100Q5-47 6 0Z"/>'
    for j,(angle,length) in enumerate([(-71,45),(-46,55),(-24,67),(13,54),(45,42),(72,39)]):
        sign=-1 if j%2 else 1
        s+=f'<g transform="translate(13 -98) scale({sign} 1) rotate({angle+12})">'
        points=[(0,0)]
        fall=r.uniform(.2,.6)
        def curve(t):return length*(fall*t-.91*t*(1-t))
        for k in range(1,26):
            t=k/25
            points.append((t*length,curve(t)-5*math.sin(t*math.pi)))
        for k in range(24,0,-1):
            t=k/25
            y0=curve(t)
            points+=[(t*length+1,y0+r.uniform(4,10)*math.sin(t*math.pi)),(t*length-1,y0+1)]
        s+='<path d="M'+' '.join(f'{xx:.1f},{yy:.1f}' for xx,yy in points)+'Z"/></g>'
    return s+'</g>'


def court():
    r=Random(2641)
    s='<defs>'+grad('twilight','#050822','#281456','#843592','#f2558c','#ffbd79')
    s+=grad('disc','#fff7a9','#ffdb73','#ffb65d')+glow('fire','#ff835e')+glow('rose','#ff2ab0')+glow('blue','#3bf5ff')+glow('shine','#baabff')
    s+=grad('bay','#732e92','#42196d','#221750','#0b1432')
    s+=grad('haze','#a5418e','#3b1a68')+grad('snow','#642976','#241449')
    s+=grad('surface','#090f36 .11','#090e24 .17','#090c25 .23','#08122b .26')
    s+=grad('net','#14c9ff','#7169e9','#cc4bfb','#ff2489',x=1,y=0)+grad('rim','#28365a','#090e28','#151737')
    s+='</defs>'+rect(0,0,480,215,'url(#twilight)')
    s+=stars(r,145,159)+oval(240,165,203,179,'url(#rose)',.53)+oval(240,147,145,124,'url(#fire)',.78)
    for i in range(17):
        x,w,y=r.randint(-20,450),r.randint(25,107),r.randint(84,190)
        s+=path(f'M{x} {y}l{w*.3} -2h{w*.35}l{w*.1} 1h{w*.3}l-7 1Z','#f6c3dd',.23)
    # Segmented sun built from circular arcs, leaving the sky visible in the cuts.
    for i,(a,b) in enumerate([(-66,-17),(-15,-8),(-5,1),(4,10),(14,19),(23,28),(33,37),(42,45),(51,54),(60,62)]):
        xa,xb=math.sqrt(66**2-a*a),math.sqrt(66**2-b*b)
        s+=path(f'M{240-xa:.3f} {148+a}A66 66 0 0 0 {240-xb:.3f} {148+b}H{240+xb:.3f}A66 66 0 0 0 {240+xa:.3f} {148+a}Z',['#ffe58a','#ffb068','#ff9465','#ff7667','#ff5275','#ff3e71','#ff2d8d','#fa1b92','#ec1781','#ef148d'][i] if i else 'url(#disc)')
    s+=oval(240,205,164,21,'url(#fire)',.69)
    # Atmospheric layers of ridges with fluorescent, light-facing facets.
    for side in range(2):
        s+=f'<g transform="translate({480*side} 0) scale({1-2*side} 1)">'
        for j,base in enumerate(['url(#haze)','url(#snow)','#1c1743']):
            p=[]
            for x in range(0,241,24):
                h=192-int(((245-x)/250)**.6*r.randint(35,91))+j*11
                p.append((x,h))
            p[-1]=(240,201+j*6)
            d='M'+' '.join(f'{x} {y}' for x,y in p)
            s+=path(d+'V220H0Z',base)
            for (x,y),(xx,yy) in zip(p,p[1:]):
                if y<yy:
                    s+=path(f'M{x} {y}L{xx} {yy}l12 29-19-24 2 8Z','#ff7285',.34-j*.045)
                else:
                    s+=path(f'M{x} {y}L{xx} {yy}L{x-8} 212Z','#2a105c',.43)
            s+=line(d,'#ffa2af',.95,.7-j*.11)
        s+='</g>'
    s+=rect(0,210,480,150,'url(#bay)')+oval(240,222,102,60,'url(#rose)',.58)
    for i in range(84):
        y=r.randrange(211,336)
        x=r.randrange(124,356)
        if i<40:x=r.randint(205,275)
        s+=rect(x,y,r.randint(4,38),r.choice([.9,1.2,1.6]),'#ffb18a' if abs(x-240)<37 else '#fc74db',.8*(1-(y-211)/142))
    for side in range(2):
        s+=f'<g transform="translate({480*side} 0) scale({1-2*side} 1)">'
        s+=path('M0 196L101 211 178 213 193 216 116 219 146 221 0 227Z','#191233')
        for x in range(0,165,7):
            y=210-r.randrange(3,10)
            s+=path(f'M{x} 215v-{215-y}l3 -2 5 2V215Z','#171138')+rect(x+3,y+2,1.6,1.5,'#ffba7e')
        for x,h in [(149,27),(125,35),(117,20),(85,57),(29,94),(41,74)]:
            s+=palm(x,214,h+r.randint(-8,8),r.choice([1,1,-1]),r)
        s+='</g>'
    s+=rect(0,228,480,122,'#121339',.59)+oval(240,236,209,43,'url(#rose)',.57)
    s+=oval(240,216,84,18,'url(#fire)',.57)
    for x in [195,207,226,242,249,264,285]:
        s+=rect(x,r.randrange(213,225),r.randrange(8,19),.95,'#ffc19a',.63)
    for x in range(-640,1121,56):
        s+=line(f'M{x} 350L{240+(x-240)*.096:.1f} 228','#bc59ff',.8,.45)
    for y in [228,231,235,241,249,260,276,297,323,350]:
        s+=rect(0,y,480,1.2,'url(#net)',.79)
    s+=rect(0,29,480,321,'url(#surface)')+rect(0,0,480,30,'url(#rim)')+rect(0,350,480,10,'url(#rim)')
    # Inlaid fluorescent side rails, center-line diamonds and rival goal arcs.
    for rot,col,k in [(0,'#3af6ff','url(#blue)'),(1,'#ff499e','url(#rose)')]:
        s+=f'<g transform="translate({rot*480} 0) scale({1-rot*2} 1)">'
        s+=oval(0,190,109,262,k,.25)
        for rad,a in [(89,.4),(83,.23)]:
            s+=line(f'M6 {190-rad}a{rad} {rad} 0 0 1 0 {rad*2}',col,1.2,a)
        s+=path('M0 30H6L10 58V322L6 350H0Z','#070f2a')+rect(0,29,240,2,col)+rect(0,348,240,2,col)
        s+=line('M5 43V337',col,2.2,.59)+line('M8 67V313',col,.7)
        s+=line('M0 25H116L126 16H191L199 23H222',col,1,.58)
        for i in range(8):
            s+=path(f'M{132+i*8} 20h6l-4 5h-6Z',col,.22+.08*i)
        for y in range(60,333,11):s+=rect(0,y,8 if y%2 else 5,2,col,.6)
        for y in [32,347]:
            s+=oval(102,y,141,13,k,.21)+line(f'M18 {y}H92l4 {4 if y==32 else -4}h21',col,1.5,.95)
        s+='</g>'
    for x,y,m in [(97,241,1),(395,241,-1),(147,276,1),(322,276,-1),(37,323,1),(441,323,-1)]:
        s+=oval(x,y,37,3,'url(#blue)' if m>0 else 'url(#rose)',.66)
        s+=line(f'M{x} {y}h{14*m}','#9cd7ff' if m>0 else '#ff9fd8',1,.44)
    s+=line('M240 31V349','#edefff',1,.19)
    for y in range(39,349,12):
        s+=rect(239,y,2,5,'#efeaff',.56)
    for y in [16,353]:
        s+=path(f'M240 {y-5}l6 5-6 5-6-5Z','white',.9)
        s+=line(f'M212 {y}h16m24 0h16','#8391e3',1.5)
    return svg(480,360,s)


def paddle(c,mid,lit=False):
    s='<defs>'+grad('caps','#ffffff',c,mid,'#141945',mid,c,'#ffffff',x=1,y=0)+grad('metal','#abbdda','#344569','#0a0f2b','#233554','#d0e5f4',x=1,y=0)+glow('light',c)+'</defs>'
    s+=oval(20,46,20,46,'url(#light)',.95 if lit else .45)
    s+=rect(10,5,20,82,'#070a1d',1,9)+rect(11,6,18,80,'url(#caps)',1,8)+rect(13,8,14,76,'#111733',1,7)
    for y in [8,71]:
        s+=rect(12,y,16,13,'url(#metal)',1,5)+rect(14,y+1,12,1.5,'#deffff',.8,1)
        s+=rect(15,y+4,10,5,c,1,2)+rect(17,y+5,6,2,'white',1,1)
    s+=rect(13,21,14,50,c,1,4)+rect(15,21,10,50,'#ffffff' if lit else 'url(#caps)',1,4)
    s+=rect(18,24,4,44,'#fff',1,2)
    for y in (23,66):
        s+=rect(12,y,16,3,'#0c1837')+rect(14,y+1,12,1,c)
    if lit:s+=oval(20,46,18,45,'url(#light)')+rect(16,27,8,38,'white',1,3)
    return svg(40,92,s)


def ball():
    s='<defs>'+glow('shine','#fff081')+grad('glass','#ffffe6','#ffed80','#ffaf28','#ee5f16')+'</defs>'
    s+=oval(21,21,21,21,'url(#shine)',.69)+oval(21,21,11,11,'#561735')+oval(21,21,10,10,'url(#glass)')
    s+=oval(21,20,8,8,'#fffde9')+oval(19,18,6,5,'#ffffff')
    s+=path('M13 24 Q17 28 25 26Q18 32 13 24','#ffda58')
    return svg(42,42,s)


# Compact block writer, using typed Scratch menus for all dropdown reporters.
class Blocks:
    def __init__(self,p,api):
        self.project=p
        self.targets={t['name']:t for t in p['targets']}
        self.stage=p['targets'][0]
        self.vars={v[0]:k for k,v in self.stage['variables'].items()}
        self.api=api
        self.i=0
        self.bc={v:k for k,v in self.stage['broadcasts'].items()}
        for b in ('WIN','LOSE'):
            if b not in self.bc:
                self.bc[b]='end_'+b
                self.stage['broadcasts'][self.bc[b]]=b

    def var(self,name):
        if name not in self.vars:
            self.vars[name]='arc_'+name.replace(' ','_')
            self.stage['variables'][self.vars[name]]=[name,0]
        return [name,self.vars[name]]

    def block(self,opcode,parent,fields=None,shadow=False):
        self.i+=1
        id='arc'+str(self.i)
        self.b[id]={'opcode':opcode,'next':None,'parent':parent,'inputs':{},'fields':fields or {},'shadow':shadow,'topLevel':parent is None}
        return id

    def expr(self,x,parent):
        if isinstance(x,(float,int)): return [1,[4,str(x)]]
        if isinstance(x,str): return [3,[12,*self.var(x)],[4,'0']]
        op,*args=x
        if op=='key':
            k=self.block('sensing_keypressed',parent)
            m=self.block('sensing_keyoptions',k,{'KEY_OPTION':[args[0],None]},True)
            self.b[k]['inputs']['KEY_OPTION']=[1,m]
            return [2,k]
        binary={'+':'add','-':'subtract','*':'multiply','/':'divide','%':'mod','=':'equals','>':'gt','<':'lt','and':'and','or':'or','random':'random'}
        k=self.block('operator_'+binary[op],parent)
        cond=op in ('=','>','<','and','or')
        names=['OPERAND1','OPERAND2'] if cond else ['FROM','TO'] if op=='random' else ['NUM1','NUM2']
        self.b[k]['inputs']={key:self.expr(value,k) for key,value in zip(names,args)}
        return [2,k] if cond else [3,k,[4,'0']]

    def stack(self,items,parent):
        first=prev=None
        for op,*a in items:
            if op=='sfx':
                self.audio.append((prev,a[0]))
                continue
            code={'set':'data_setvariableto','add':'data_changevariableby','wait':'control_wait','if':'control_if','until':'control_repeat_until','show':'looks_show','hide':'looks_hide','goto':'motion_gotoxy','style':'looks_switchcostumeto','send':'event_broadcast'}[op]
            if op=='if' and len(a)==3:code='control_if_else'
            k=self.block(code,prev or parent)
            if prev:self.b[prev]['next']=k
            first=first or k
            prev=k
            inputs=self.b[k]['inputs']
            if op in ('set','add'):
                self.b[k]['fields']={'VARIABLE':self.var(a[0])}
                inputs['VALUE']=self.expr(a[1],k)
            if op=='goto':
                inputs['X']=self.expr(a[0],k)
                inputs['Y']=self.expr(a[1],k)
            if op=='wait': inputs['DURATION']=self.expr(a[0],k)
            if op=='style':
                if isinstance(a[0],str):
                    m=self.block('looks_costume',k,{'COSTUME':[a[0],None]},True)
                    inputs['COSTUME']=[1,m]
                else:
                    m=self.block('looks_costume',k,{'COSTUME':[self.t['costumes'][0]['name'],None]},True)
                    inputs['COSTUME']=self.expr(a[0],k)
                    inputs['COSTUME'][2]=m
            if op=='send':inputs['BROADCAST_INPUT']=[1,[11,a[0],self.bc[a[0]]]]
            if op in ('if','until'):
                inputs['CONDITION']=self.expr(a[0],k)
                inputs['SUBSTACK']=[2,self.stack(a[1],k)]
                if len(a)>2:inputs['SUBSTACK2']=[2,self.stack(a[2],k)]
        return first

    def effect(self,name,layer):
        # Numeric collision checks in both games are independent of effect sprites.
        t=dict(isStage=False,name=name,variables={},lists={},broadcasts={},blocks={},comments={},
               currentCostume=0,costumes=[],sounds=[],volume=100,layerOrder=layer,visible=False,
               x=0,y=0,size=100,direction=90,draggable=False,rotationStyle="don't rotate")
        self.project['targets'].append(t)
        self.targets[name]=t
        return t

    def actor(self,name,init,loop,visual=True):
        self.t=self.targets[name]
        self.audio=[]
        self.b=self.t['blocks']={}
        for i,(event,script) in enumerate([(None,[('hide',)]),('START',init+[('until',('or',('<','playing',1),('>','playing',1)),loop)]+([('hide',)] if visual else [])),('WIN',[('hide',)]),('LOSE',[('hide',)])]):
            hat=self.block('event_whenbroadcastreceived',None,{'BROADCAST_OPTION':[event,self.bc[event]]}) if event else self.block('event_whenflagclicked',None)
            self.b[hat].update(x=20 if i!=1 else 380,y=30+i*145)
            self.b[hat]['next']=self.stack(script,hat)
        for prev,snd in self.audio:self.api.sound(self.t,prev,snd)


def clamp(v,low,high):
    return [('if',('<',v,low),[('set',v,low)]),('if',('>',v,high),[('set',v,high)])]


def within(a,b,span):
    return ('and',('>',a,('-',b,span)),('<',a,('+',b,span)))


def end(msg):
    return [('set','playing',0),('send',msg)]


def swarm(g,api):
    t=g.targets
    # Clear transient values before the invaders run their first frame on a rematch.
    before=next(b['parent'] for b in g.stage['blocks'].values() if b['opcode']=='event_broadcast' and b['inputs']['BROADCAST_INPUT'][1][1]=='START')
    for v in ('FleetX','Drop','BulletActive','Beat'):
        before=api.append(g.stage,before,'data_setvariableto',{'VALUE':[1,[4,'0']]},{'VARIABLE':g.var(v)})
    # A held fire key must not dismiss a round's result via OS key repeat.
    stage=g.stage
    g.b=b=stage['blocks']
    armed=g.var('Ready')
    flag=next(k for k,v in b.items() if v['opcode']=='event_whenflagclicked')
    api.append(stage,flag,'data_setvariableto',{'VALUE':[1,[4,'1']]},{'VARIABLE':armed})
    conditional=next(k for k,v in b.items() if v['opcode']=='control_if')
    old=b[conditional]['inputs']['CONDITION'][1]
    both=g.block('operator_and',conditional)
    b[conditional]['inputs']['CONDITION']=[2,both]
    b[old]['parent']=both
    b[both]['inputs']={'OPERAND1':[2,old],'OPERAND2':g.expr(('=','Ready',1),both)}
    api.append(stage,before,'data_setvariableto',{'VALUE':[1,[4,'0']]},{'VARIABLE':armed})
    for idx,event in enumerate(('WIN','LOSE')):
        hat=g.block('event_whenbroadcastreceived',None,{'BROADCAST_OPTION':[event,g.bc[event]]})
        b[hat].update(x=740,y=50+250*idx)
        wait=api.append(stage,hat,'control_wait_until')
        release=g.block('operator_not',wait)
        b[wait]['inputs']={'CONDITION':[2,release]}
        b[release]['inputs']={'OPERAND':g.expr(('key','space'),release)}
        api.append(stage,wait,'data_setvariableto',{'VALUE':[1,[4,'1']]},{'VARIABLE':armed})
    api.costume(g.stage,1,sky())
    api.costume(t['Player'],0,ship())
    api.addcostume(t['Player'],'Ignition',ship(1),30,18)
    api.addcostume(t['Player'],'Shield',svg(82,54,'<defs>'+glow('shieldhit','#ff6998')+'</defs>'+oval(41,27,41,27,'url(#shieldhit)')+'<ellipse cx="41" cy="27" rx="39" ry="25" stroke="#ff94b4" stroke-width="2" fill="none"/><g transform="translate(11 9)">'+ship(1).split('>',1)[1][:-6]+'</g>'),41,27)
    for name,c in [('Laser','#6effef'),('EnemyLaser','#ff607d')]:
        shot='<defs>'+glow('charge',c)+grad('tail',c,c+' 0')+'</defs>'
        shot+=f'<g transform="rotate({0 if name=="Laser" else 180} 12 12)">'
        shot+=oval(12,12,12,12,'url(#charge)')+rect(8,10,8,24,'url(#tail)',.74,3)
        shot+=rect(9,5,6,15,c,1,3)+rect(10.5,7,3,10,'white',1,1.5)
        shot+=path('M12 2L14 10L20 12L14 13L12 21L10 13L4 12L10 10Z','white',.73)+'</g>'
        # Rotate inside a padded image so both exhaust streaks are fully visible.
        api.costume(t[name],0,svg(24,48,'<g transform="translate(0 12)">'+shot+'</g>')).update(rotationCenterX=12,rotationCenterY=24)
    g.actor('Player',[('set','Pilot X',0),('set','Shield flash',0),('goto',0,-145),('show',)],[
        ('if',('key','left arrow'),[('add','Pilot X',-8)]),('if',('key','right arrow'),[('add','Pilot X',8)]),
        *clamp('Pilot X',-211,211),('goto','Pilot X',-145),
        ('if',('>','Shield flash',0),[('style','Shield'),('add','Shield flash',-1)],[
            ('if',('<',('%','Beat',5),2),[('style','ship')],[('style','Ignition')])])])
    # Inactive ships never trigger the loss condition.
    for i in range(20):
        name='Invader'+str(i+1)
        ob=t[name]
        api.costume(ob,0,bug(i//5,0))
        api.addcostume(ob,'Flutter',bug(i//5,1),20,16)
        for idx,phase in enumerate(('Pop','Scatter','Fallout')):
            api.addcostume(ob,phase,flash(idx,['#ffa8c1','#ffdc77','#c986ff','#70fff7'][i//5]),28,28)
        x=('+',ob['x'],'FleetX')
        y=('-',ob['y'],'Drop')
        alive='alive'+str(i+1)
        collision=('and',('=','BulletActive',1),('and',within('Pulse X',x,20),within('Pulse Y',y,18)))
        g.actor(name,[('set',alive,1),('style','invader'),('show',)],[
            ('if',('=',alive,1),[
                ('goto',x,y),
                ('if',('<',('%',('+','Beat',(i%5)*2+(i//5)*3),16),8),[('style','invader')],[('style','Flutter')]),
                ('if',collision,[
                    ('set',alive,0),('set','BulletActive',0),('add','Score',10),('sfx','coin'),
                    ('style','Pop'),('if',('=','Score',200),end('WIN')),
                    ('wait',.042),('style','Scatter'),('wait',.048),('style','Fallout'),('wait',.058),('hide',)],
                    [('if',('<',y,-115),end('LOSE'))])])])
    g.actor('Laser',[('set','BulletActive',0),('hide',)],[
        ('if',('=','BulletActive',1),[
            ('add','Pulse Y',16),('goto','Pulse X','Pulse Y'),
            ('if',('>','Pulse Y',144),[('hide',),('set','BulletActive',0)])],[
            ('hide',),('if',('key','space'),[
                ('set','Pulse X','Pilot X'),('set','Pulse Y',-123),('goto','Pulse X','Pulse Y'),
                ('set','BulletActive',1),('show',),('sfx','zap')])])])
    g.actor('EnemyLaser',[('hide',),('set','EnemyActive',0),('set','Delay',42)],[
        ('if',('=','EnemyActive',1),[
            ('add','Spark Y',-6),('goto','Spark X','Spark Y'),
            ('if',('and',within('Spark Y',-145,18),within('Spark X','Pilot X',23)),[
                ('add','Lives',-1),('sfx','hit'),('set','Shield flash',7),('hide',),('set','EnemyActive',0),
                ('if',('<','Lives',1),end('LOSE'))]),
            ('if',('<','Spark Y',-168),[('hide',),('set','EnemyActive',0)])],[
            ('add','Delay',-1),
            ('if',('<','Delay',1),[
                ('set','Delay',('random',12,24)),('set','Spark X',('+','Pilot X',('random',-21,21))),
                ('set','Spark Y',('-',106,'Drop')),*clamp('Spark Y',-30,106),('set','EnemyActive',1),('goto','Spark X','Spark Y'),('show',)])])])
    g.actor('FleetController',[('set','FleetX',0),('set','FleetDir',1),('set','Drop',0),('set','Beat',0)],[
        ('add','Beat',1),('add','FleetX',('*','FleetDir',('+',1.4,('/','Score',180)))),
        ('if',('or',('>','FleetX',75),('<','FleetX',-75)),[
            ('set','FleetDir',('*','FleetDir',-1)),('add','Drop',7)])],False)


def rally(g,api):
    api.costume(g.stage,1,court())
    # Leave six layers below both paddles. The ball stays above every trail sprite.
    for sprite in ('Paddle1','Paddle2','Ball'):
        g.targets[sprite]['layerOrder']+=6
    for i,(c,mid,up,down,x) in enumerate([('#43fbff','#009cb9','w','s',-215),('#ff547e','#c80b62','up arrow','down arrow',215)],1):
        name='Paddle'+str(i)
        api.costume(g.targets[name],0,paddle(c,mid)).update(rotationCenterX=20,rotationCenterY=46)
        api.addcostume(g.targets[name],'Charged',paddle(c,mid,True),20,46)
        timer='Contact '+str(i)
        pos='Pad '+str(i)
        g.actor(name,[('set',pos,0),('set',timer,0),('goto',x,0),('show',)],[
            ('if',('>',timer,0),[('style','Charged'),('add',timer,-1)],[('style','paddle')]),
            ('if',('key',up),[('add',pos,9)]),('if',('key',down),[('add',pos,-9)]),
            *clamp(pos,-128,108),('goto',x,pos)])
    api.costume(g.targets['Ball'],0,ball()).update(rotationCenterX=21,rotationCenterY=21)
    # Copy the actual ball history before integration so the afterimage follows rebounds.
    reset_tail=[('set','Spark time',0)]
    history=[]
    for i in range(6,0,-1):
        name='Afterglow '+str(i)
        t=g.effect(name,7-i)
        a=round((7-i)*.1,2)
        art='<defs>'+glow('ember','#ff8036')+'</defs>'+oval(12,12,12,12,'url(#ember)',a)
        art+=oval(12,12,9-i,9-i,'#ffac55',a)+oval(12,12,7-i,7-i,'#fff3b4',a)
        api.addcostume(t,'Trail',svg(24,24,art),12,12)
        for axis in ('X','Y'):
            var=f'Trail {i} {axis}'
            reset_tail.append(('set',var,0 if axis=='X' else -10))
            history.append(('set',var,f'Trail {i-1} {axis}' if i>1 else 'Ball '+axis))
        g.actor(name,[('hide',)],[('goto',f'Trail {i} X',f'Trail {i} Y'),('show',)])
    burst=g.effect('Impact',max(t['layerOrder'] for t in g.project['targets'])+1)
    for side,c in [('A','#87ffff'),('B','#ff82ca')]:
        for i in range(3):
            api.addcostume(burst,side+str(i),flash(i,c,False),28,28)
    g.actor('Impact',[('hide',)],[('if',('>','Spark time',0),[
        ('goto','Spark X','Spark Y'),('show',),
        ('if',('>','Spark time',4),[('style',('+','Spark color',1))],[
            ('if',('>','Spark time',2),[('style',('+','Spark color',2))],[('style',('+','Spark color',3))])]),
        ('add','Spark time',-1)],
        [('hide',)])])
    def reset(d):
        return [*reset_tail,('set','Ball X',0),('set','Ball Y',-10),('goto',0,-10),('set','Pace',6),('set','vx',d*6),
                ('set','vy',('*',3,('-',('*',2,('random',0,1)),1))),('wait',.55)]
    def edge(sign):
        # Reflect at the front face of each paddle. Contact offset determines spin.
        pad='Pad 1' if sign==-1 else 'Pad 2'
        who='P1' if sign==1 else 'P2'
        return [
            ('if',('and',('>',('*',sign,'vx'),0),('and',('>',('*',sign,'Ball X'),196),
                ('and',('<',('*',sign,'Ball X'),209),within('Ball Y',pad,47)))),[
                ('set','Ball X',sign*196),('set','Contact 1' if sign<0 else 'Contact 2',5),
                ('set','Spark time',6),('set','Spark color',0 if sign<0 else 3),
                ('set','Spark X',sign*204),('set','Spark Y','Ball Y'),
                ('if',('<','Pace',11),[('add','Pace',.5)]),
                ('set','vx',('*',-sign,'Pace')),('set','vy',('/',('-','Ball Y',pad),6)),('sfx','hit')]),
            ('if',('>',('*',sign,'Ball X'),232),[
                ('add',who,1),
                ('if',('>',who,6),end('WIN' if sign==1 else 'LOSE'),[('goto',0,-10),('sfx','coin'),*reset(sign)])])]
    g.actor('Ball',[('goto',0,-10),('show',),*reset(1)],[
        *history,('add','Ball X','vx'),('add','Ball Y','vy'),
        ('if',('>','Ball Y',139),[('set','Ball Y',139),('set','vy',('*',-1,'vy')),('sfx','tap')]),
        ('if',('<','Ball Y',-159),[('set','Ball Y',-159),('set','vy',('*',-1,'vy')),('sfx','tap')]),
        *edge(-1),*edge(1),('goto','Ball X','Ball Y')])


def upgrade(n,p,z,api):
    g=Blocks(p,api)
    if n==5:swarm(g,api)
    if n==6:rally(g,api)
