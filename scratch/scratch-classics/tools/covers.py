"""Procedural arcade covers. All lettering outlines are built to remain portable in Scratch."""
from pathlib import Path
import json,os
from functools import lru_cache
from random import Random
import re,math
import api
FONT = Path(os.environ.get('ARCADE_FONT_DIR','fonts'))
OUTLINES = json.loads(Path(__file__).with_name('lettering.json').read_text(encoding='utf-8'))
names=['', 'Maze Runner','Snek','Minesweeper','Stack Shift','Star Swarm','Neon Rally','Drift Field','Lunar Lander','Road Hopper','Sky Shield']
info=[None,
('Find the portal in all three mazes.', 'ARROW KEYS    Move'),
('Eat 16 apples. Avoid the walls and your tail.', 'ARROW KEYS    Steer'),
('Reveal 30 safe tiles. Leave six mines hidden.', 'CLICK    Reveal        F    Flag tile under pointer'),
('Complete rows before the stack reaches the top.', 'LEFT / RIGHT    Move        UP    Rotate        DOWN    Drop'),
('Clear the swarm before it reaches the ground.', 'LEFT / RIGHT    Fly        SPACE    Fire'),
('Two players. First to seven points wins.', 'W / S    Left paddle        UP / DOWN    Right paddle'),
('Break the rocks. Keep your ship in one piece.', 'LEFT / RIGHT    Turn        UP    Thrust        F    Fire'),
('Land on the pad with speed below 2.6.', 'LEFT / RIGHT    Steer        UP    Thrust'),
('Cross six lanes of traffic five times.', 'ARROW KEYS    Hop'),
('Stop 30 comets before the six cities fall.', 'MOUSE    Aim        CLICK or F    Pulse')]
colors=['', '64f2ff 1063ba 073655 ff50b5','acff68 14915e 07594a ff7350','63ffdf 167898 084154 ffd346','ffcb66 8e35ee 582481 ff6496','8bf7ff 4d54ce 342083 ff5198','50efff 4169e0 302481 ff489c','79f4fa 385abb 262075 ff8a47','74f5e0 247591 203357 ffbe57','ffe779 d86032 58295a 74efd3','8defff 335bb5 3e2868 ff985b']
def palette(n):return ['#'+v for v in colors[n].split()]
@lru_cache(None)
def font(hero):
    from fontTools.ttLib import TTFont
    return TTFont(FONT/('barlow-condensed/BarlowCondensed_700Bold_Italic.ttf' if hero else 'space-grotesk/SpaceGrotesk_700Bold.ttf'))
def fmt(x):return str(round(x,1)).rstrip('0').rstrip('.') if '.' in str(round(x,1)) else str(round(x,1))
@lru_cache(120)
def letters(s,size,spacing,hero):
    key=json.dumps([s,size,spacing,hero])
    if key in OUTLINES:
        return OUTLINES[key]
    from fontTools.pens.svgPathPen import SVGPathPen
    from fontTools.pens.transformPen import TransformPen
    f=font(hero); gs=f.getGlyphSet();cmap=f.getBestCmap();scale=size/f['head'].unitsPerEm
    pen=SVGPathPen(gs,ntos=fmt);x=0
    for c in s:
        g=gs[cmap[ord(c)]]
        g.draw(TransformPen(pen,(scale,0,0,-scale,x,0)))
        x+=g.width*scale+spacing
    return pen.getCommands(), x-spacing
def label(s,x,y,size,c,spacing=0,hero=False,limit=460,anchor='middle',extra=''):
    d,w=letters(s,size,spacing,hero)
    sx=min(1,limit/w)
    return f'<path fill="{c}" d="{d}" transform="translate({x-sx*w*dict(start=0,middle=.5,end=1)[anchor]:.2f} {y}) scale({sx:.4f} 1)" {extra}/>'
def gradient(k,*cols,rad=False):
    tag='radialGradient' if rad else 'linearGradient'
    coords='' if rad else ' x1="0" y1="0" x2="0" y2="1"'
    return f'<{tag} id="{k}"{coords}>'+''.join(f'<stop offset="{i/(len(cols)-1):.2f}" stop-color="{c.split("/")[0]}" stop-opacity="{c.split("/")[-1] if "/" in c else 1}"/>' for i,c in enumerate(cols))+f'</{tag}>'
def path(d,c,extra=''):return f'<path d="{d}" fill="{c}" {extra}/>'
def line(d,c,w=1,a=1):return path(d,'none',f'stroke="{c}" stroke-width="{w}" opacity="{a}" stroke-linejoin="round" stroke-linecap="round"')
def rect(x,y,w,h,c,r=0):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{c}"/>'
def dot(x,y,r,c,a=1):return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" opacity="{a}"/>'
def hero(n,targets):
    T={t['name']:t for t in targets}
    uid=0
    def sprite(name,x,y,s,idx=0,rot=0):
        nonlocal uid
        t=targets[name] if isinstance(name,int) else T[name]
        c=t['costumes'][idx];uid+=1
        b=api.assets[c['md5ext']].decode()
        b=b[b.index('>',b.index('<svg'))+1:b.rindex('</svg>')]
        for ide in set(re.findall(r'\bid="([^"]+)"',b)):
            u='img'+str(uid)+'_'+ide
            b=b.replace(f'id="{ide}"',f'id="{u}"').replace(f'url(#{ide})',f'url(#{u})')
        return f'<g transform="translate({x} {y}) rotate({rot}) scale({s}) translate({-c["rotationCenterX"]} {-c["rotationCenterY"]})">{b}</g>'
    a,b,c,d=palette(n);art=''
    if n==1:
        for side in (0,1):
            g='M0 136H61V164H110V136H158 M0 164H32V193H138V222H90 M0 222H55V249 M138 163H164'
            art+=f'<g transform="translate({480 if side else 0} 0) scale({-1 if side else 1} 1)">'+line(g,'#081127',10)+line(g,b,6)+line(g,a,2)+'</g>'
        art+=sprite('Goal',287,172,2.4)+sprite('Runner',202,187,3.6,rot=-9)
    if n==2:
        for i,(x,y) in enumerate([(102,199),(135,199),(135,166),(135,133),(168,133),(201,133),(201,166),(201,199),(234,199),(267,199)]):
            art+=sprite('Body1',x,y,1.76)
        art+=sprite('Head',268,159,2.6)+sprite('Food',351,164,3,rot=13)
    if n==3:
        ts=[i for i,t in enumerate(targets) if t['name'].startswith('Cell')]
        mine=next(((i,j) for i in ts for j,v in enumerate(targets[i]['costumes']) if 'mine' in v['name'].lower()),(ts[1],2))
        art+=sprite(ts[0],135,180,1.2,0,-16)+sprite(ts[0],343,180,1.2,0,16)+sprite(ts[0],185,178,1.55,1,-9)+sprite(ts[-1],295,178,1.55,1,9)+sprite(*[mine[0],240,169,2.0,mine[1]])
    if n==4:
        for j,(ox,oy,tilelist) in enumerate([(131,153,[(0,0),(0,1),(1,1),(2,1)]),(223,129,[(0,0),(0,1),(0,2),(1,1)]),(288,148,[(1,0),(2,0),(0,1),(1,1)])]):
            art+=f'<g transform="rotate({-11+j*11} {ox+27} {oy+30})">'
            for x,y in tilelist:
                art+=sprite('Active1',ox+x*31,oy+y*31,1.58,(j*2+1)%len(T['Active1']['costumes']))
            art+='</g>'
    if n==5:
        for i,(x,y,s) in enumerate([(68,160,.97),(128,163,1.7),(240,161,3.35),(352,163,1.7),(412,160,.97)]):
            art+=sprite('Invader'+str([1,6,11,6,1][i]),x,y,s,rot=(i-2)*10)
        art+=sprite('Player',240,221,1.36)
    if n==6:
        art+=sprite('Paddle1',109,188,1.24,rot=13)+sprite('Paddle2',371,156,1.24,rot=13)
        for i in range(9):
            art+=dot(162+i*14,202-i*5,5+i*1.2,a,(i+1)/13)
        art+=sprite('Ball',286,157,2.12)
    if n==7:
        for i,(x,y,s) in enumerate([(75,172,1),(152,145,.58),(339,200,.87),(395,155,1.54)]):
            art+=sprite('Asteroid'+str(i+1),x,y,s,rot=23*i)
        art+=sprite('Ship',235,176,1.91,min(1,len(T['Ship']['costumes'])-1),rot=-29)
    if n==8:
        for x in (117,359):
            art+=line(f'M{x} 239v-45',a,2)+path(f'M{x} 193l27 8 -27 7Z',d)+dot(x,193,3,'#fff')
        art+=sprite('Lander',240,168,1.95,min(1,len(T['Lander']['costumes'])-1),rot=0)
    if n==9:
        art+=sprite('Car1',94,185,1.7,rot=8)+sprite('Car2',386,166,1.7,rot=8)+sprite('Hopper',242,169,2.5,rot=-8)
    if n==10:
        art+=sprite('Blast',240,173,1.69)
        for i,(x,y,s) in enumerate([(72,155,1.05),(136,174,1.74),(240,166,2.1),(357,147,1.3),(402,186,1.06)]):
            art+=sprite('Comet '+str(i+1),x,y,s,rot=24)
    return art
def scene(n):
    rng=Random(68+n)
    a,b,c,d=palette(n)
    out='<defs>'+gradient('nsky','#080c22',c,b)+gradient('nsun','#ffefad',d,b)+gradient('nshine',a+'/.52',a+'/0',rad=True)+gradient('nlow','#090f22/0','#090f22')+gradient('nlogo','#ffffff','#f5ffff',a)+'</defs>'
    out+=rect(0,0,480,255,'url(#nsky)')+dot(240,182,202,'url(#nshine)')
    for j in range(93):
        x=rng.randint(4,476);y=rng.randint(16,205)
        r=rng.choice([.4,.5,.6,.7,1.0,1.2])
        out+=dot(x,y,r,'#ffffff',rng.choice([.25,.4,.5,.8]))
        if j%13==0:out+=path(f'M{x} {y-4}l1 3 3 1 -3 1 -1 3 -1 -3 -3 -1 3 -1Z',a)
    if n in (5,7,8,10):
        for i in range(5):
            x=rng.choice([rng.randrange(0,120),rng.randrange(370,480)]);y=rng.randrange(74,190)
            out+=path(f'M{x} {y}l48 -22 -40 21Z',a,'opacity=".45"')
    out+=dot(240,194,80,'url(#nsun)')+dot(240,194,87,'none')+f'<circle cx="240" cy="194" r="86" fill="none" stroke="{a}" opacity=".48"/>'
    for j in range(8):
        y=173+10*j;dx=math.floor(math.sqrt(80**2-(y-194)**2))-1
        out+=rect(240-dx,y,2*dx,1+j/1.8,c)
    for k in range(2):
        g='M0 252'
        x=0
        while x<480:
            y=round(195+23*k+rng.randint(-24,10)+.14*(165-abs(240-x)))
            w=rng.randrange(12,32)
            if n in [1,4,6,9,10]:
                g+=f'L{x} {y}h{w}'
            else:g+=f'L{x} {y}'
            x+=w
        out+=path(g+'L480 192V252Z',['#182044','#0b1231'][k])
    if n==3:
        for i in range(20):
            x=rng.randint(12,467);y=rng.randint(109,222)
            out+=f'<circle cx="{x}" cy="{y}" r="{rng.randint(1,7)}" fill="none" stroke="{a}" opacity=".45"/>'
    if n==9:
        out+=path('M0 122L480 173V222L0 171Z','#1d2039')
        out+=line('M0 146L480 197',a,2,.6)
    out+=rect(0,220,480,32,'url(#nlow)')+rect(0,251,480,109,'#090f22')
    return out
def cover(n,p):
    a,b,c,d=palette(n)
    out=scene(n)
    out+=hero(n,p['targets'])
    for i,col in enumerate([b,a,'#ffffff']):
        out+=path(f'M{19+i*6} 15h4l-3 9h-4Z',col)
    out+=label('SCRATCH CLASSICS',42,23.5,11,'#e2eafa',1.7,anchor='start')
    out+=label(f'{n:02d}   /   10',462,23.5,12,a,1.2,anchor='end')
    title=names[n].upper()
    for j in [7,5,3,1,0]:
        out+=label(title,237,93+j,78 if len(title)>5 else 88,['url(#nlogo)',a,'',b,'',b,'','#060b25'][j],.55,True,420,extra='stroke="#090f25" stroke-width="6" stroke-linejoin="round"' if j==7 else '')
    goal,controls=info[n]
    out+=label(goal,240,261,16,'#ffffff',limit=453)
    out+=label(controls,240,285,12.7,'#bbcbdf',.28,limit=450)
    out+=path('M154 306H337L327 340H144Z',b)
    out+=path('M154 303H337L327 336H144Z',a)
    out+=path('M169 313l10 6 -10 6Z','#080f21')+label('SPACE TO START',249,325,16,'#080f21',.65,limit=134)
    for i in range(3):
        for x in (117,344):
            out+=path(f'M{x+7*i} 310h4l-6 18h-4Z',a,f'opacity="{.2+.21*(i if x==117 else 2-i)}"')
    return api.svg(480,360,out)
def result(n,p):
    import copy
    st=p['targets'][0]
    events={v:k for k,v in st['broadcasts'].items()}
    t=copy.deepcopy(p['targets'][1])
    t.update(name='Round result',x=0,y=0,visible=False,draggable=False,rotationStyle="don't rotate",direction=90,size=100,blocks={},variables={},lists={},broadcasts={},sounds=[],costumes=[],comments={},layerOrder=1+max(t['layerOrder'] for t in p['targets']),currentCostume=0)
    p['targets'].append(t)
    for i,trigger in enumerate(['flag','START','WIN','LOSE']):
        if trigger=='flag':hat=api.block(t,'event_whenflagclicked')
        elif trigger in events:
            hat=api.block(t,'event_whenbroadcastreceived',fields={'BROADCAST_OPTION':[trigger,events[trigger]]},x=40+i*275,y=40)
        else:continue
        if i<2:api.append(t,hat,'looks_hide');continue
        msg={3:('ALL CLEAR','MINE HIT'),4:('BOARD CLEAR','STACK FULL'),5:('SWARM CLEARED','GAME OVER'),6:('LEFT WINS','RIGHT WINS'),7:('FIELD CLEAR','GAME OVER')}[n][i-2]
        a,b,c,d=palette(n)
        col=a if i==2 else d
        out=rect(0,0,480,360,'#050920').replace('rx="0"','opacity=".62"')
        out+=rect(64,111,352,138,'#080e21',14)+line('M92 111H388',col,3)
        out+=label(names[n].upper(),240,139,12,col,2)
        out+=label(msg,238,190,49,'#ffffff',.2,True,316)
        out+=label('GREEN FLAG TO RESTART' if n==7 else 'SPACE TO PLAY AGAIN',240,226,13,col,1.2)
        api.addcostume(t,trigger,api.svg(480,360,out),240,180)
        key=api.append(t,hat,'looks_switchcostumeto')
        menu=api.block(t,'looks_costume',key,fields={'COSTUME':[trigger,None]},shadow=True)
        t['blocks'][key]['inputs']={'COSTUME':[1,menu]}
        key=api.append(t,key,'looks_gotofrontback',fields={'FRONT_BACK':['front',None]})
        api.sound(t,api.append(t,key,'looks_show'),'win' if i==2 or n==6 else 'lose')
