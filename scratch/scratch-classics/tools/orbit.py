"""Build the two flight games using native vector costumes and Scratch statements."""
from random import Random
from math import sin, cos, pi

def svg(w,h,body):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{body}</svg>'

def path(d,c,opts=''):
    return f'<path d="{d}" fill="{c}" {opts}/>'
def dot(x,y,r,c,op=1):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" opacity="{op}"/>'
def grad(i,*colors,mode='linear',opts='x2="0" y2="1"'):
    colors=[c.split('/') for c in colors]
    stops=''.join(f'<stop offset="{j/(len(colors)-1):.3f}" stop-color="{col[0]}" stop-opacity="{col[1] if len(col)>1 else 1}"/>' for j,col in enumerate(colors))
    return f'<{mode}Gradient id="{i}" {opts}>{stops}</{mode}Gradient>'
def glow(i,c1,c2):
    return grad(i,c1,c2,c2.split('/')[0]+'/0',mode='radial',opts='cx=".5" cy=".5" r=".5"')

def brush(d,c,width=1,op=1):
    return path(d,'none',f'stroke="{c}" stroke-width="{width}" stroke-linecap="round" opacity="{op}"')
def poly(p,c,op=1):
    return path('M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in p)+'Z',c,f'opacity="{op}"')
def oval(x,y,w,h,c,op=1):
    return f'<ellipse cx="{x}" cy="{y}" rx="{w}" ry="{h}" fill="{c}" opacity="{op}"/>'
def flare(x,y,sz,c,col):
    return (dot(x,y,sz*3,'url(#'+c+')')+
        path(f'M{x} {y-sz}l.7 {sz-.6} {sz*1.7} .6 {-sz*1.7} .6-.7 {sz-.6}-.7 {-sz+.6} {-sz*1.7}-.6 {sz*1.7}-.6Z',col))
def shade(i,*colors,center='.5',cy='.5',radius='.5'):
    return grad(i,*colors,mode='radial',opts=f'cx="{center}" cy="{cy}" r="{radius}"')

def world(lunar,r):
    # The illuminated limb, main face and curved gas cloud bands use different falloffs.
    k='Ll' if lunar else 'Df'
    cols=('#68eddc','#14778c','#223a64','#111935') if lunar else ('#ffa882','#cc495f','#6c2952','#250e37')
    s='<defs>'+grad(k+'face',*cols)
    s+=shade(k+'night','#050924/.95','#081331/.84','#11132c/.60','#061636/0',center='.33',cy='.18',radius='.75')
    s+=shade(k+'limb','#ffc08b/0','#ff8a70/0','#ffac7a/0','#ffe784/.08','#ffe7bf/.68')
    s+='</defs>'
    s+='<g transform="'+('translate(391 67) rotate(21) scale(1.68)' if lunar else 'translate(365 116) rotate(-19) scale(.94)')+'">'
    s+=dot(0,0,80,'url(#'+k+'face)')
    for i in range(79):
        y=r.uniform(-77,72)
        x=((79.65**2-y*y)**.5)
        p=r.uniform(-x,x*.16);q=r.uniform(x*.2,x)
        band=r.uniform(1,7)
        s+=path(f'M{p:.1f} {y:.1f}q{(q-p)/2:.1f} {x*.19:.1f} {q-p:.1f} 0q{(p-q)/2:.1f} {x*.19+band:.1f} {p-q:.1f} 0Z',r.choice(['#ffffff','#250a32',cols[0]]),f'opacity="{r.uniform(.07,.32):.2f}"')
    s+=dot(0,0,80,'url(#'+k+'night)')+dot(0,0,80,'url(#'+k+'limb)',.48)
    s+=path('M-64 48 A80 80 0 0 0 78 17 A80.6 82 0 0 1 -64 48Z','#fffacf')
    if not lunar:
        for rad,thick,clr,alpha in [(145,4,'#ffafa7',.27),(152,1.2,'#ffbcab',.82),(165,6,'#d85892',.63),(175,1,'#fff6cc',.75),(183,.5,'#fba493',.47)]:
            ry=round(rad*.109,2)
            s+=path(f'M-79 -9 C{-1.65*rad} -4 {-1.22*rad} {ry} 0 {ry} S{1.65*rad} -4 79 -9 C{1.62*rad} -4 {1.12*rad} {ry-thick} 0 {ry-thick} S{-1.62*rad} -4 -79 -9Z',clr,f'opacity="{alpha}"')
    return s+'</g>'

def scene(n):
    lunar=n==8
    r=Random(938+n)
    k='Ll' if lunar else 'Df'
    sky=('#050d28','#0b3459','#167e99','#55dbce','#f0f9c4','#6ae7df','#25507b') if lunar else ('#08051d','#10082b','#110b30','#050e23')
    defs=grad(k+'sky',*sky)+glow(k+'ice','#89ffef','#37cedc/.29')+glow(k+'hot','#ffebac','#ff7157/.52')
    defs+=glow(k+'blue','#5b63fa/.8','#4045be/.22')+glow(k+'wine','#ff758e/.9','#e11f68/.37')
    defs+=glow(k+'violet','#f09afe/.92','#b423dd/.31')+glow(k+'void','#080528/.96','#0b082e/.48')
    s='<defs>'+defs+'</defs><rect width="480" height="360" fill="url(#'+k+'sky)"/>'
    if not lunar:
        # A cold star-forming region with a warm, broken ridge and silhouetted dust.
        s+=dot(134,199,220,'url(#Dfblue)',.38)+dot(400,125,246,'url(#Dfwine)',.75)
        for i in range(285):
            x=r.randint(-15,495)
            y=233-.47*x+35*sin(x*.024)+r.gauss(0,14)
            j=i//95
            col=r.choice((('blue','violet','blue'),('violet','wine','wine'),('void','void','void'))[j])
            s+=dot(x,round(y+[8,-36,28][j]),r.randint(13,58),'url(#Df'+col+')',round(r.uniform(.08,.41),2))
        for i in range(90):
            x=r.randint(-30,470);y=233-.47*x+35*sin(x*.024)+r.gauss(-20,22)
            s+=path(f'M{x} {y:.1f}q17 -32 61 -35q-44 7-61 35Z',r.choice(['#ffa6be','#02052d','#cc81f4']),f'opacity="{r.uniform(.06,.25):.2f}"')
    else:
        s+=dot(164,190,216,'url(#Llice)',.52)
    for j in range(165 if lunar else 630):
        x=r.randint(0,480)
        y=(r.randint(0,166 if lunar else 360) if j<355 else round(213-.47*x+35*sin(x*.024)+r.gauss(0,24)))
        s+=dot(x,y,round(r.uniform(.24,.82),2),r.choice(['#ffe1d1','#b3cbff','#ffffff']),round(r.uniform(.24,.94),2))
        if j%37==0:s+=flare(x,y,r.randint(2,5),k+'ice','#f3ffff')
    if lunar:
        s+=world(True,r)+surface(r)
    else:
        s+=world(False,r)
        s+=flare(217,83,9,'Dfhot','#ffefc7')+flare(71,235,7,'Dfice','#d4feff')
        # Foreground eclipse and a dim asteroid belt cutting across its horizon.
        s+='<defs>'+shade('Dfabyss','#020618','#090727','#180f38','#434298','#8facff')+'</defs>'
        s+=dot(65,621,375,'url(#Dfblue)',.45)+dot(65,621,336,'url(#Dfabyss)')
        s+=dot(52,646,356,'#0b1035')+dot(46,659,367,'#080c28')
        s+=oval(184,307,84,5,'url(#Dfice)',.36)+dot(184,307,32,'url(#Dfice)',.65)
        for i in range(155):
            x=r.randint(-1,484);y=round(342-.276*x+r.gauss(0,8))
            sz=r.choice([.8,.5,.45,1.3,.5,.6,1,1.9,2.2,3.8])
            s+=f'<g transform="translate({x} {y}) scale({sz})">'+path('M-1 0L-.7-.75 .4-1 1-.21 .8.5 0 .89-.8.5Z','#0f0b28')+path('M-1 0L-.7-.75 .4-1 1-.21 .2-.5-.4-.48Z','#a57fd2')+'</g>'
    return svg(480,360,s)

def surface(r):
    s='<defs>'+grad('Llglare','#00769b/0','#5cfede/.64','#fff49c/.9')+shade('Llsun','#fffdef','#ffcd6a/.7','#ffb65e/.21','#ffbf63/0')+grad('Llground','#407a99','#1a3857','#0b132f')+'</defs>'
    s+='<rect width="480" y="89" height="150" fill="url(#Llglare)"/>'
    s+=dot(220,208,135,'url(#Llsun)')+dot(220,208,42,'#ffed9e')+dot(220,208,39,'#fffedf')
    for j in range(27):
        x=r.randrange(-25,465);y=r.randrange(123,224)
        s+=path(f'M{x} {y}l43 -3 20 1 46 0-70 2-9 2z','#ffefc0',f'opacity="{r.uniform(.12,.56):.2f}"')
    # Irregular ridge silhouettes are lit from the middle of the valley.
    for j,(base,hi,dark,light) in enumerate([(224,51,'#49a4a9','#d5f7c4'),(243,69,'#2f8190','#83dcbc'),(262,100,'#1c526f','#78bcc2'),(288,110,'#102d50','#408fa0')]):
        pp=[]
        for x in range(-8,501,7):
            a=abs((x-219)/259)
            y=base-int(a*hi*(.65+.21*sin(x/18+j*5)+.17*sin(x/9+j*7))+r.uniform(-2,8))
            pp.append((x,y))
        s+=poly(pp+[(500,360),(-10,360)],dark)
        for i,(x,y) in enumerate(pp[1:-1],1):
            d=1 if x<224 else -1
            X,Y=pp[i+1 if d==1 else i-1]
            if Y>y:
                s+=poly([(x,y),(X,Y),(X+d*8,Y+13),(x+d*4,y+9),(x+d*7,y+19),(x+d*3,y+17),(x+d*5,y+33)],light,round(r.uniform(.38,.94),2))
        s+=oval(221,base+3,258,21,'url(#Llice)',.5)
    s+=oval(224,224,159,21,'url(#Llsun)',.78)
    # Research colony, pressurized tubes, communication dishes and flood lamps.
    for x in range(-4,493,10):
        y=r.randrange(254,286)
        s+=path(f'M{x} 306V{y}h11V306Z','#132b4b')
        for d in range(r.randrange(1,5)):
            s+=path(f'M{x+2} {y+3+d*4}h5v1.3h-5Z',r.choice(['#ffd980','#3279a0','#9ceef3']))
    s+=path('M0 293Q180 271 480 292V360H0Z','url(#Llground)')
    for t in ('translate(0 2)','translate(480 8) scale(-1 1)'):
        s+=f'<g transform="{t}">'
        s+=path('M0 306V276H19V266H37V238H57V280H120V309Z','#08162c')
        s+=path('M16 278H90V283H16Z M38 245H55V249H38Z','#408199')
        for x in range(16,112,7):
            s+=path(f'M{x} 287h4v3h-4Z','#f0cc85')
        s+=brush('M46 242V209 M52 238V218 M15 268V204 M20 232Q40 266 72 253','#0b192c',1.5)
        s+=path('M7 267L15 216 23 267H17L15 239 12 267Z','#14203c')+flare(15,204,5,'Llhot','#fff6a3')
        s+=path('M25 220Q41 259 66 235L25 220Z','#16365a')+brush('M25 220L66 235 M46 230L52 212','#98e5de',1.5)
        s+=dot(52,211,2,'#ffca50')+path('M68 281Q68 242 106 242T144 281Z','#132846')
        s+=path('M72 263Q98 224 139 261Q105 234 72 263Z M110 242Q138 268 128 279Q134 271 110 242Z','#89cdcf')
        for x in range(73,142,7):s+=path(f'M{x} 269h5v4h-5Z','#86fbf8')
        s+=path('M0 300L17 294 43 293 108 301 146 305 182 322H0Z','#193559')
        s+='</g>'
    for i in range(141):
        x=r.randrange(0,480);y=r.randrange(293,360);w=r.randrange(3,25)
        s+=path(f'M{x} {y}l{w} -2 -4 2z',r.choice(['#81c4cf','#101930']),'opacity=".42"')
        if i%7==0:s+=path(f'M{x} {y}l5 -5 9 -1 5 6Z','#0f233f')+path(f'M{x} {y}l5 -5 9 -1-7 3Z','#5c8fac')
    for x in (146,334):
        s+=path(f'M{x-5} 333l4 -61h2l4 61Z','#09152f')
        for y in range(279,330,10):s+=path(f'M{x-3} {y}h6v5h-6Z','#ffc75c')
        s+=flare(x,272,7,'Llice','#eeffff')
    s+=path('M118 348L152 329H328L362 348V354H118Z','#05132a')
    s+=path('M152 329H328L337 335H143Z','#78ffef')+path('M152 331H328V333H152Z','#ecffeb')
    for x in range(149,331,17):
        s+=path(f'M{x} 338h9l-6 7h-9Z','#ecad4d')
    for x in (175,305):
        for y in range(258,326,13):s+=brush(f'M{x} {y}v6','#92ffea',1.8)
    s+=path('M0 352L45 346 91 350 136 356H344L393 351 447 343 480 348V360H0Z','#08172b')
    return s

def interceptor(thrust):
    k='T' if thrust else 'I'
    s='<defs>'+grad(k+'armor','#faffff','#81fff8','#70bbe5','#284b87')+grad(k+'canopy','#0d192a','#086dac','#4bfcfd')+'</defs>'
    s+='<g transform="rotate(90 30 30)">'
    if thrust:
        s+=path('M23 42L26 56 28 52 30 59 33 51 34 55 37 42Z','#ff7023')+path('M25 43L30 55 35 43Z','#ffe782')+path('M27 43L30 51 33 43Z','#ffffff')
    s+=path('M30 3L38 24 48 34 49 26 52 28 54 47 36 41 35 45 25 45 24 41 6 47 8 28 11 26 12 34 22 24Z','#173561','stroke="#cdfbff" stroke-width="1.7" stroke-linejoin="round"')
    for tx in ('','translate(60 0) scale(-1 1)'):
        s+=f'<g transform="{tx}">'
        s+=path('M30 3L38 25 50 38 50 42 34 35 32 43 30 42Z',f'url(#{k}armor)')
        s+=path('M34 20L37 29 47 39 36 34Z','#466594')+path('M42 30L49 37 50 42 44 39Z','#ff8b29')
        s+=path('M36 24L39 21 43 30 42 43 36 45Z','#1e4477','stroke="#aefffa" stroke-width="1.4"')+path('M37 29L40 25 42 33 39 36 37 34Z','#e6fbf9')
        s+=path('M37 40L42 40 41 45 36 45Z','#4daffd')+path('M36 42L42 42 41 45 36 45Z','#aefaff')
        if thrust:s+=path('M37 45L39 53 41 45Z','#53f9ff')
        s+='</g>'
    s+=path('M30 12Q23 25 25 31L30 37 35 31Q37 25 30 12Z','#071739')+path('M30 15Q26 23 26 28L30 32 34 28Q34 23 30 15Z',f'url(#{k}canopy)')+path('M26 25L30 17 31 21 27 28Z','#e2ffff')+path('M25 42H35V45H25Z','#ffef96')+'</g>'
    return svg(60,60,s)

def rock(j):
    # Broken basalt plates, facets and hot mineral seams.
    r=Random(j+134)
    k=f'basalt{j}'
    pts=[];inner=[]
    for i in range(13):
        a=2*pi*i/13;rad=r.randint(21,27)
        pts.append((round(28+cos(a)*rad),round(28+sin(a)*rad)))
        inner.append((round(25+cos(a+.15)*rad*.66),round(24+sin(a+.15)*rad*.68)))
    s='<defs>'+grad(k,'#ffe2a3','#ed8542','#aa473a','#462239','#23162f')+glow(k+'g','#fff290','#ff6d02/.55')+'</defs>'
    s+=poly(pts,'url(#'+k+')')
    for i,a in enumerate(pts):
        b=pts[(i+1)%len(pts)]
        u,v=inner[i],inner[(i+1)%len(pts)]
        col=r.choice(['#652539','#a33c35','#541a2b','#431c31'] if a[1]>21 else ['#fa9b47','#ffc966','#ffb447'])
        s+=poly([a,b,v,u],col,.84)+poly([a,u,v],'#291128',.58)
        s+=brush(f'M{a[0]} {a[1]}L{b[0]} {b[1]}','#ffdfa0' if a[1]<22 else '#fa773f',1.4)
    for x,y,size in ((16,19,6),(30,34,9),(35,13,3),(41,26,4),(17,36,2)):
        x+=r.randint(-2,3)
        s+=oval(x,y+1,size,size*.86,'#f9aa50')+oval(x,y-1,size,size*.86,'#401728')+oval(x+1,y,size-2,size*.6,'#873130')
        s+=path(f'M{x-size*.7} {y}l{size} {-size*.4} {size*.6} {size*.6} -1 -3-5 0Z','#55162a')
    x,y=pts[j%4]
    s+=dot(26,20,11,f'url(#{k}g)',.67)
    s+=brush(f'M{x} {y}L38 25 31 23 26 16 25 21 20 25 12 24','#ff691c',2.8)+brush(f'M{x} {y}L38 25 31 23 26 16 25 21 20 25 12 24','#ffed93',1.1)
    return svg(56,56,s)

def craft(thrust):
    k='Jet'+str(int(thrust))
    s='<defs>'+grad(k,'#ffffff','#e9f3fb','#9ab6cc','#526986')+grad(k+'g','#18264f','#106089','#63f8eb')+'</defs>'
    legs='M11 55L21 34H43L53 55 M14 49L26 37M50 49L38 37 M6 55H17M47 55H58'
    s+=brush(legs,'#071932',5)+brush(legs,'#def4f9',2.4)
    if thrust:
        h=[0,58,68,63][int(thrust)]
        s+=path(f'M24 44H40L39 58 37 55 32 {h} 27 55 25 60Z','#ee4819')+path(f'M26 44H38L32 {h-3}Z','#ffbc33')+path(f'M28 44H36L32 {h-7}Z','#fffdee')
    s+=path('M25 35H39L41 45H23Z','#0c2544','stroke="#99d6e6"')+path('M24 42H40V45H24Z','#ffaf4d')
    s+=brush('M18 20V7M41 20V4','#163453',2)+dot(41,4,2.4,'#ff4b22')+dot(41,4,1,'#fffcc4')
    s+=path('M14 32L15 19 24 10H40L49 19 50 32 44 38H20Z',f'url(#{k})','stroke="#0b1a39" stroke-width="2"')
    s+=path('M15 22L18 15 20 14V32H44V14L49 19 50 32 44 38H20L14 32Z','#8aa4c4')
    s+=path('M23 15H41L45 22 42 29H22L19 22Z','#07152b')+path('M24 17H40L43 22 41 27H23L21 22Z',f'url(#{k}g)')+path('M26 17H31L25 25H21ZM39 17H41L35 25H33Z','#a2fbfc')+path('M31 16H33V29H31Z','#ecedde')
    s+=path('M12 30H52V36H12Z','#fda438')+path('M16 32H23V34H16ZM41 32H48V34H41Z','#43395a')+dot(32,33,2,'#fff6d2')
    for x in (6,48):
        s+=f'<rect x="{x}" y="22" width="10" height="18" rx="4" fill="url(#{k})" stroke="#15213d" stroke-width="1.8"/>'+path(f'M{x} 28h10v6h-10z','#f96825')+brush(f'M{x+2} 30h5','#ffdd87')
        if thrust:s+=path(f'M{x+2} 40h6l-3 {8+int(thrust)*2}Z','#ff7c10')+path(f'M{x+3} 40h4l-2 7Z','#fffcd3')
    return svg(64,70 if thrust else 60,s)

def blast(frame):
    k='blast'+str(frame)
    s='<defs>'+glow(k,'#fffac5','#ff770b/.64')+'</defs>'
    s+=dot(44,44,27+frame*7,'url(#'+k+')',1-.22*frame)
    for i in range(15):
        y=(i%4)*3+19-7*frame
        s+=path(f'M42 {y+2}L44 {y-4} 47 {y+6} 44 {y+13}Z','#ffe69a' if i%3 else '#ff7643',f'transform="rotate({i*24} 44 44)"')
    s+=f'<circle cx="44" cy="44" r="{18+10*frame}" stroke-width="{3-frame}" stroke="#ffdb86" opacity=".8" fill="none"/>'
    s+=dot(44,44,17-frame*6,'#ffed9d')+dot(44,44,12-frame*5,'#ffffff')
    return svg(88,88,s)

def ambient(p,n,api):
    stage=p['targets'][0]
    def sprite(name,w,h,art):
        for target in p['targets'][1:]: target['layerOrder']+=1
        t=dict(isStage=False,name=name,variables={},lists={},broadcasts={},blocks={},comments={},currentCostume=0,costumes=[],sounds=[],volume=100,layerOrder=1,visible=False,x=0,y=0,size=100,direction=90,draggable=False,rotationStyle="don't rotate")
        p['targets'].append(t)
        for i,s in enumerate(art):api.addcostume(t,'phase '+str(i+1),svg(w,h,s),w/2,h/2)
        d=Logic(t,stage,api)
        d.root('flag',d.new('looks_hide'))
        return d
    frames=[]
    for i in range(6):
        if n==8:
            art=f'<defs>{glow("pad"+str(i),"#f4fffb","#4cffe2/.44")}</defs>'
            for j in range(3):
                y=18+11*j
                art+=path(f'M96 {y}l12 5 12-5v5l-12 5-12-5Z','#aaffef',f'opacity="{1 if i//2==j else .41}"')
            for j in range(6):
                for x in (22+14*j,194-14*j):
                    art+=dot(x,77,9,'url(#pad'+str(i)+')',1 if i==j else .22)+dot(x,77,1.8,'#f9fff8' if i==j else '#50d8d1')
        else:
            art=f'<defs>{glow("star"+str(i),"#fff4fb","#90cfff/.41")}</defs>'
            for j,(x,y) in enumerate([(88,122),(62,270),(154,315),(297,42),(428,211),(175,61)]):
                art+=flare(x,y,2+[0,1,2,4,2,1][(j+i)%6],'star'+str(i),'#fffcd9')
        frames.append(art)
    d=sprite('Runway' if n==8 else 'Twinkle',216 if n==8 else 480,90 if n==8 else 360,frames)
    b=d.new
    d.root('start',b('motion_gotoxy',X=0,Y=-127 if n==8 else 0),b('looks_show'),d.loop(b('looks_nextcostume'),b('control_wait',DURATION=.086 if n==8 else .132)),b('looks_hide'))
    d.end()
    if n==7:
        d=sprite('Ion wake',16,16,['<defs>'+glow('wake','white','#61ffea/.65')+'</defs>'+dot(8,8,8,'url(#wake)')+dot(8,8,2,'#ccfafe')])
        b=d.new
        d.t['rotationStyle']='all around'
        d.root('start',b('looks_hide'),d.loop(d.test(d.key('up arrow'),
               b('motion_goto',TO=b('motion_goto_menu',{'TO':['Ship',None]})),
               b('motion_pointindirection',DIRECTION=b('sensing_of',{'PROPERTY':['direction',None]},OBJECT=b('sensing_of_object_menu',{'OBJECT':['Ship',None]}))),
               b('motion_movesteps',STEPS=-15),
               b('control_create_clone_of',CLONE_OPTION=b('control_create_clone_of_menu',{'CLONE_OPTION':['_myself_',None]})))))
        d.root('clone',b('looks_show'),b('control_repeat',TIMES=8,SUBSTACK=d.chain(b('motion_movesteps',STEPS=-1),b('looks_changesizeby',CHANGE=-9),b('looks_changeeffectby',{'EFFECT':['GHOST',None]},CHANGE=11))),b('control_delete_this_clone'))
        d.end()

class Logic:
    def __init__(self,t,stage,api):
        self.t=t
        self.b=t['blocks']={}
        self.api=api
        self.vars={v[0]:[v[0],k] for k,v in stage['variables'].items()}
        self.start=next(k for k,v in stage['broadcasts'].items() if v=='START')
        self.sounds=[]
    def new(self,op,fields=None,**inputs):
        key=f"orbit{self.t['name']}_{len(self.b)}"
        b=self.b[key]=dict(opcode=op,next=None,parent=None,inputs={},fields=fields or {},shadow=False,topLevel=False)
        for name,value in inputs.items():
            if isinstance(value,str) and value in self.b:
                ch=self.b[value];ch['parent']=key
                if ch['opcode'].endswith(('menu','_costume')):
                    ch['shadow']=True; inp=[1,value]
                elif name in ('CONDITION','SUBSTACK','SUBSTACK2') or op in ('operator_and','operator_or','operator_not'):
                    inp=[2,value]
                else:inp=[3,value,[4,'0']]
            elif isinstance(value,str) and value in self.vars: inp=[3,[12]+self.vars[value],[4,'0']]
            elif isinstance(value,list):inp=[1,value]
            elif isinstance(value,str):inp=[1,[10,value]]
            else:inp=[1,[4,str(value)]]
            b['inputs'][name]=inp
        return key
    def chain(self,*ks):
        for a,b in zip(ks,ks[1:]):
            self.b[a]['next']=b;self.b[b]['parent']=a
        return ks[0]
    def root(self,event,*ks):
        op,fs={'flag':('event_whenflagclicked',{}),'start':('event_whenbroadcastreceived',{'BROADCAST_OPTION':['START',self.start]}),'clone':('control_start_as_clone',{})}[event]
        k=self.new(op,fs)
        self.b[k].update(topLevel=True,x=20+720*sum(x['topLevel'] for x in self.b.values()),y=30)
        self.chain(k,*ks)
    def po(self,op,x,y):
        kw={'NUM1':x,'NUM2':y} if op in ('add','subtract','multiply','divide','mod') else {'OPERAND1':x,'OPERAND2':y}
        return self.new('operator_'+op,**kw)
    def set(self,name,val,add=False,snd=None):
        k=self.new('data_changevariableby' if add else 'data_setvariableto',{'VARIABLE':self.vars[name]},VALUE=val)
        if snd:self.sounds.append((k,snd))
        return k
    def add(self,name,val,snd=None):return self.set(name,val,True,snd)
    def key(self,k):
        return self.new('sensing_keypressed',KEY_OPTION=self.new('sensing_keyoptions',{'KEY_OPTION':[k,None]}))
    def test(self,cond,*then,alt=None):
        return self.new('control_if_else' if alt else 'control_if',CONDITION=cond,SUBSTACK=self.chain(*then),**({'SUBSTACK2':self.chain(*alt)} if alt else {}))
    def loop(self,*ks):return self.new('control_repeat_until',CONDITION=self.po('gt','playing',1),SUBSTACK=self.chain(*ks))
    def skin(self,name):return self.new('looks_switchcostumeto',COSTUME=self.new('looks_costume',{'COSTUME':[name,None]}))
    def touch(self,name):return self.new('sensing_touchingobject',TOUCHINGOBJECTMENU=self.new('sensing_touchingobjectmenu',{'TOUCHINGOBJECTMENU':[name,None]}))
    def end(self):
        for v in self.b.values():
            if v['opcode']=='sensing_keyoptions':v['shadow']=True
            for k,z in v['inputs'].items():
                if k=='KEY_OPTION':v['inputs'][k]=[1,z[1]]
        for k,s in self.sounds:self.api.sound(self.t,k,s)

def lander(t,stage,api):
    stage['variables']['orbitApproach']=['Approach',1]
    api.costume(t,0,craft(False));api.addcostume(t,'burn',craft(True),32,30)
    api.addcostume(t,'flare',craft(2),32,30)
    api.addcostume(t,'throttle',craft(3),32,30)
    d=Logic(t,stage,api);b=d.new;o=d.po;c=d.test
    d.root('flag',b('looks_hide'))
    def ab(v):return b('operator_mathop',{'OPERATOR':['abs',None]},NUM=v)
    def side(key,dx):return c(d.key(key+' arrow'),b('motion_changexby',DX=dx))
    def limit(direction,x):return c(o(direction,b('motion_xposition'),x),b('motion_setx',X=x))
    def say(msg):return b('looks_sayforsecs',MESSAGE=msg,SECS=1.6)
    crash=d.skin('lander');d.sounds.append((crash,'lose'))
    d.root('start',d.set('Approach',-147),b('looks_show'),
           b('control_forever',SUBSTACK=d.chain(
               d.set('vy',0),d.set('Fuel',100),d.skin('lander'),b('motion_gotoxy',X='Approach',Y=119),
               b('control_repeat_until',CONDITION=o('lt',b('motion_yposition'),-124),SUBSTACK=d.chain(
                   side('left',-3.5),side('right',3.5),limit('lt',-208),limit('gt',208),
                   d.add('vy',-.065),
                   c(o('and',d.key('up arrow'),o('gt','Fuel',0)),d.add('vy',.18),d.add('Fuel',-1),c(o('equals',o('mod','Fuel',3),0),d.skin('burn'),alt=[c(o('equals',o('mod','Fuel',3),1),d.skin('flare'),alt=[d.skin('throttle')])]),alt=[d.skin('lander')]),
                   b('motion_changeyby',DY='vy'),
                   c(o('gt',b('motion_yposition'),121),b('motion_sety',Y=121),d.set('vy',0)),
                   d.set('VSpeed',o('divide',b('operator_round',NUM=o('multiply',ab('vy'),100)),100))
               )),
               b('motion_sety',Y=-124), d.skin('lander'),
               c(o('and',o('lt','VSpeed',2.6),o('lt',ab(b('motion_xposition')),65)),
                 d.add('Score',o('add',100,'Fuel'),'win'),say('Touchdown! Fuel bonus earned.'),d.set('Approach',o('multiply','Approach',-1)),
                 alt=[crash,c(o('gt',ab(b('motion_xposition')),64.99),say('Line up inside the markers.'),alt=[say('Too fast! Stay below 2.6.')])])
           )))
    d.end()

def pilot(t,stage,api):
    api.costume(t,0,interceptor(False));api.addcostume(t,'burn',interceptor(True),30,30)
    t['size']=65
    d=Logic(t,stage,api);b=d.new;o=d.po;c=d.test
    d.root('flag',b('looks_hide'))
    def acc(axis,trig):
        return d.add(axis,o('multiply',.29,b('operator_mathop',{'OPERATOR':[trig,None]},NUM=b('motion_direction'))))
    def wrap(op,axis,threshold):
        return c(o(op,b('motion_'+axis+'position'),threshold),b('motion_set'+axis,**{axis.upper():-threshold}))
    def ghost(a):
        return b('looks_seteffectto',{'EFFECT':['GHOST',None]},VALUE=a)
    d.root('start',b('motion_gotoxy',X=0,Y=-90),b('motion_pointindirection',DIRECTION=0),d.set('Shield',45),
           d.set('Drift X',0),d.set('Drift Y',0),d.skin('ship'),b('looks_show'),
           d.loop(
               c(d.key('left arrow'),b('motion_turnleft',DEGREES=8)),
               c(d.key('right arrow'),b('motion_turnright',DEGREES=8)),
               c(d.key('up arrow'),acc('Drift X','sin'),acc('Drift Y','cos'),d.skin('burn'),alt=[d.skin('ship')]),
               d.set('Drift X',o('multiply','Drift X',.952)),d.set('Drift Y',o('multiply','Drift Y',.952)),
               b('motion_changexby',DX='Drift X'),b('motion_changeyby',DY='Drift Y'),
               wrap('lt','x',-231),wrap('gt','x',231),wrap('lt','y',-169),wrap('gt','y',169),
               c(o('gt','Shield',0),d.add('Shield',-1),c(o('lt',o('mod','Shield',8),4),ghost(45),alt=[ghost(0)]),alt=[ghost(0)])
           ),b('looks_hide'))
    d.end()

def bolt(t,stage,api):
    api.costume(t,0,svg(12,16,'<g transform="rotate(90 6 8)">'+path('M6 2L10 8 6 14 2 8Z','#57edff')+path('M6 3L8 8 6 13 4 8Z','#ffffff')+'</g>'))
    d=Logic(t,stage,api);b=d.new;o=d.po;c=d.test
    d.root('flag',b('looks_hide'))
    shoot=b('control_create_clone_of',CLONE_OPTION=b('control_create_clone_of_menu',{'CLONE_OPTION':['_myself_',None]}))
    d.sounds.append((shoot,'zap'))
    d.root('start',b('looks_hide'),d.loop(c(d.key('f'),
           b('motion_goto',TO=b('motion_goto_menu',{'TO':['Ship',None]})),
           b('motion_pointindirection',DIRECTION=b('sensing_of',{'PROPERTY':['direction',None]},OBJECT=b('sensing_of_object_menu',{'OBJECT':['Ship',None]}))),
           shoot,b('control_wait',DURATION=.175))))
    d.root('clone',b('looks_show'),
           b('control_repeat_until',CONDITION=o('or',d.touch('_edge_'),o('gt','playing',1)),SUBSTACK=b('motion_movesteps',STEPS=12)),
           b('control_delete_this_clone'))
    d.end()

def debris(t,stage,api,j):
    api.costume(t,0,rock(j))
    for i,key in enumerate(['spark','shock','embers']):api.addcostume(t,key,blast(i),44,44)
    d=Logic(t,stage,api);b=d.new;o=d.po;c=d.test
    d.root('flag',b('looks_hide'))
    def recover():
        return [d.skin('spark'),b('control_wait',DURATION=.04),d.skin('shock'),b('control_wait',DURATION=.04),d.skin('embers'),b('control_wait',DURATION=.04),b('looks_hide'),b('control_wait',DURATION=.42),
            b('motion_gotoxy',X=b('operator_random',FROM=-215,TO=215),Y=152),b('motion_pointindirection',DIRECTION=b('operator_random',FROM=132,TO=228)),d.skin('rock'),b('looks_show')]
    d.root('start',b('motion_gotoxy',X=t['x'],Y=t['y']),b('motion_pointindirection',DIRECTION=t['direction']),d.skin('rock'),b('looks_show'),
           d.loop(
               b('motion_movesteps',STEPS=o('add',2.25+j*.22,o('divide',o('mod','Score',650),240))),
               b('motion_ifonedgebounce'),
               c(d.touch('Laser'),d.add('Score',10,'coin'),*recover(),alt=[
                   c(o('and',d.touch('Ship'),o('lt','Shield',1)),d.set('Shield',50),d.add('Lives',-1,'hit'),
                     c(o('lt','Lives',1),d.set('playing',2),b('looks_hide'),b('event_broadcast',BROADCAST_INPUT=[11,'LOSE','orbitLose']),alt=recover()))
               ])
           ),b('looks_hide'))
    d.end()

def upgrade(n,p,z,api):
    stage,*targets=p['targets']
    api.costume(stage,1,scene(n))
    ambient(p,n,api)
    if n==8:
        return lander(targets[0],stage,api)
    stage['broadcasts']['orbitLose']='LOSE'
    for key in ['Shield','Drift X','Drift Y']:
        stage['variables']['orbit'+key.replace(' ','')]=[key,0]
    pilot(targets[0],stage,api)
    bolt(targets[1],stage,api)
    for i,t in enumerate(targets[2:]):debris(t,stage,api,i)
