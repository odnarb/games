"""Procedural arcade covers. All lettering outlines are built to remain portable in Scratch."""
from pathlib import Path
import json,os
from functools import lru_cache
from random import Random
import re,math
import api
FONT = Path(os.environ.get('ARCADE_FONT_DIR','fonts'))
OUTLINES = json.loads(Path(__file__).with_name('lettering.json').read_text(encoding='utf-8'))
names=['', 'Maze Runner','Snek','Minesweeper','Stack Shift','Star Swarm','Neon Rally','Drift Field','Lunar Lander','Road Hopper','Sky Shield',
       'Bug Barrage','Memory Lights','Tank Duel','Sky Joust','Whack Circuit']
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
('Stop 30 comets before the six cities fall.', 'MOUSE    Aim        CLICK or F    Pulse'),
('Stop 25 bugs before you lose three lives.', 'LEFT / RIGHT    Move        HOLD F    Fire'),
('Repeat the growing pattern for 12 rounds.', 'CLICK or 1 2 3 4    Play the lights in order'),
('Two players. First to five hits wins.', 'P1    WASD + F        P2    ARROWS + M'),
('Tag 12 rivals from above. Guard your three lives.', 'LEFT / RIGHT    Glide        UP    Flap'),
('Whack 30 robo-moles in 30 seconds.', 'CLICK    Whack a mole')]
colors=['', '64f2ff 1063ba 073655 ff50b5','acff68 14915e 07594a ff7350','63ffdf 167898 084154 ffd346','ffcb66 8e35ee 582481 ff6496','8bf7ff 4d54ce 342083 ff5198','50efff 4169e0 302481 ff489c','79f4fa 385abb 262075 ff8a47','74f5e0 247591 203357 ffbe57','ffe779 d86032 58295a 74efd3','8defff 335bb5 3e2868 ff985b',
        'b5ff71 20a78c 0e4243 ff766a','76faff 544cdd 352362 ff67bc','68faff 2672d8 46285a ff5f9d',
        'ffdf77 e68852 483478 9df4ff','67fff1 068baa 064458 ffa33c']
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
def cover(n,p):
    a,b,c,d=palette(n)
    rng=Random(n+103)
    out='<defs>'+gradient('coverSky','#070b19',c,'#080d20')+gradient('shade',c+'/.50','#090d20')+gradient('light',a+'/.58',b+'/.18',b+'/0',rad=True)+gradient('chrome','#fff','#f5ffff',a)+gradient('edge',a,'#ffffff',b)+'</defs>'
    out+=rect(0,0,480,360,'#050917')+rect(0,0,480,112,'url(#coverSky)')+rect(0,230,480,130,'url(#shade)')
    out+=f'<ellipse cx="242" cy="87" rx="245" ry="75" fill="url(#light)"/>'
    for j in range(62):
        x=rng.randrange(2,478);y=rng.randrange(29,93)
        out+=dot(x,y,rng.choice([.4,.65,.95]),a,rng.choice([.17,.34,.65]))
    for flip in [1,-1]:
        out+=f'<g transform="translate({0 if flip==1 else 480} 0) scale({flip} 1)">'
        for j in range(6):
            out+=path(f'M0 {46+j*9}l{117-j*12} 0 -29 2H0Z',a,'opacity=".22"')
            out+=line(f'M{14*j-4} 360l13 -19h22l9 -15',b,.75,.38)
        out+='</g>'
    for i,col in enumerate([b,a,'#ffffff']):
        out+=path(f'M{19+i*6} 13h4l-3 9h-4Z',col)
    out+=label('SCRATCH CLASSICS',42,21.5,11,'#e2eafa',1.7,anchor='start')
    out+=label(f'{n:02d}   /   15',462,21.5,12,a,1.2,anchor='end')
    for i in range(15):
        out+=path(f'M{197+i*13} 15h10l-1.6 4h-10Z',a if i==n-1 else '#ffffff',f'opacity="{1 if i==n-1 else .15}"')
    name=names[n].upper()
    for j,col in [(6,'#050718'),(4,b),(2,a),(0,'url(#chrome)')]:
        out+=label(name,237,85+j,78 if len(name)>5 else 88,col,.55,True,420,extra='stroke="#050718" stroke-width="6" stroke-linejoin="round"' if j==6 else '')
    out+=rect(0,99,480,1,a)+rect(0,244,480,1,a)
    goal,keys=info[n]
    out+=label(goal,240,266,16,'#ffffff',limit=453)
    out+=label(keys,240,287,12.7,'#c6d5eb',.28,limit=450)
    for i in range(3):
        for x in (111,352):
            out+=path(f'M{x+7*i} 313h4l-6 18h-4Z',a,f'opacity="{.2+.21*(i if x==111 else 2-i)}"')
    return api.svg(480,360,out)
def keycap(n,phase):
    a,b,c,d=palette(n)
    out='<defs>'+gradient('keygloss','#ffffff',a,a)+'</defs>'
    out+=path('M14 6H204L194 41H4Z',b)
    out+=path('M14 2H204L194 37H4Z','url(#keygloss)')
    out+=line('M15 4H201','#ffffff',1.3,.9)
    offset=round(4*math.sin(phase*math.pi/4),2)
    out+=path(f'M{25+offset} 13l11 6.5 -11 6.5Z','#0a1024')+label('SPACE TO START',114,25,16,'#080f21',.65,limit=134)
    return api.svg(208,44,out)
def title_sprites(n,p):
    """The illustrated panel is a separate bitmap. The type and button remain vector art."""
    st=p['targets'][0]
    start=next(k for k,v in st['broadcasts'].items() if v=='START')
    def layer(name,y):
        t=dict(isStage=False,name=name,variables={},lists={},broadcasts={},blocks={},comments={},currentCostume=0,costumes=[],sounds=[],volume=100,layerOrder=1+max(t['layerOrder'] for t in p['targets']),visible=True,x=0,y=180-y,size=100,direction=90,draggable=False,rotationStyle="don't rotate")
        p['targets'].append(t)
        h=api.block(t,'event_whenflagclicked')
        show=api.append(t,h,'looks_show')
        h=api.block(t,'event_whenbroadcastreceived',fields={'BROADCAST_OPTION':['START',start]},x=370,y=35)
        api.append(t,h,'looks_hide')
        return t,show
    picture,_=layer('Cover illustration',172)
    data=Path(f'artwork/{n:02d}.jpg').read_bytes()
    picture['costumes']=[dict(name=names[n],bitmapResolution=2,rotationCenterX=480,rotationCenterY=144,**api.asset(data,'jpg'))]
    button,show=layer('Play',324)
    for frame in range(8):
        api.addcostume(button,'Play '+str(frame+1),keycap(n,frame),104,22)
    loop=api.append(button,show,'control_repeat_until')
    playing=next(k for k,v in st['variables'].items() if v[0]=='playing')
    cond=api.block(button,'operator_equals',loop,inputs={'OPERAND1':[3,[12,'playing',playing],[10,'']],'OPERAND2':[1,[4,'1']]})
    nxt=api.block(button,'looks_nextcostume',loop)
    api.append(button,nxt,'control_wait',{'DURATION':[1,[4,'0.09']]})
    button['blocks'][loop]['inputs']={'CONDITION':[2,cond],'SUBSTACK':[2,nxt]}
    # Space, the picture, and the visible Play control all call the original guarded launch script.
    key='cover_begin'
    msg='Launch game'
    st['broadcasts'][key]=msg
    space=next(v for v in st['blocks'].values() if v['opcode']=='event_whenkeypressed' and v['fields']['KEY_OPTION'][0]=='space')
    space.update(opcode='event_whenbroadcastreceived',fields={'BROADCAST_OPTION':[msg,key]})
    trigger={'BROADCAST_INPUT':[1,[11,msg,key]]}
    h=api.block(st,'event_whenkeypressed',fields={'KEY_OPTION':['space',None]},x=-330,y=30)
    api.append(st,h,'event_broadcast',trigger)
    for t in (button,picture):
        h=api.block(t,'event_whenthisspriteclicked',x=370,y=215)
        api.append(t,h,'event_broadcast',trigger)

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
        msg={3:('ALL CLEAR','MINE HIT'),4:('BOARD CLEAR','STACK FULL'),5:('SWARM CLEARED','GAME OVER'),6:('LEFT WINS','RIGHT WINS'),7:('FIELD CLEAR','GAME OVER'),
             11:('GARDEN SAVED','GAME OVER'),12:('PERFECT MEMORY','PATTERN MISSED'),
             14:('SKY CHAMPION','GAME OVER'),15:('CIRCUIT CLEAR','TIME UP')}[n][i-2]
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
