"""Tank Duel • local two-player hover arena and a five-point match."""
from random import Random

from arcade import Blocks, clamp, end, svg, path, rect, line, oval, glow, grad
from covers import label

# Highlight, hull, shadow and accent.
TEAMS = [('#68ffff','#00c9ff','#1155ad','#caffff'),
         ('#ff67ad','#ff3174','#ac1c68','#ffe1d4')]

def track():
    """A floating track between sandstone towers at dusk."""
    r=Random(13)
    s='<defs>'
    s+=grad('dusk','#542569','#f55166','#ff8538','#ffd269')
    s+=grad('sun','#fffadb','#fff79c','#ffb070')
    s+=grad('metal','#ffa472','#a0424e','#30223e','#291934','#bc5056')
    s+=grad('tile','#44244d','#262048','#30254b','#272048','#1e1a3c')
    s+=glow('haze','#ffb952')+glow('flood','#ff6156')
    for i,(c,*_) in enumerate(TEAMS):s+=glow('team'+str(i),c)
    s+='</defs>'+rect(0,0,480,360,'#321533')
    s+=rect(0,0,480,65,'url(#dusk)')+oval(240,47,155,95,'url(#haze)')
    s+=oval(240,35,28,28,'url(#sun)')
    for j in range(4): s+=rect(211,26+6*j,58,.6+.6*j,'#ff8d4f',.8)
    for j in range(48):
        x=r.randrange(480); y=r.randrange(40)
        s+=oval(x,y,r.randrange(12,56),.4,'#fff3c7',r.choice([.14,.2,.22,.32]))
    for lr in (1,-1):
        s+=f'<g transform="translate(240 0) scale({lr} 1)">'
        for i in range(16):
            x=8+15*i
            y=50-r.randrange(2,9)-i*2
            w=r.randint(3,9)
            s+=path(f'M{x} 60l2 -8 4 -3L{x+7} {y}h{w}l3 8 5 2 15 2 9 35Z','#c04352',.76)
        s+=path('M-1 53L39 43L59 41L62 34L68 33L72 40L93 38L95 23L107 21L111 7L127 8L129 25L139 27L144 38L171 24L174 6L182 5L186 18L211 2L240 0V85H0Z','#6f2446')
        s+=path('M93 38L95 23L107 21L111 7L127 8L114 10L111 27L106 24L98 26L97 36L122 39Z','#f57549')
        s+=path('M0 57L102 48L107 39L125 39L132 30L151 26L183 28L190 17L209 17L213 6L240 4V360H0Z','#361931')
        s+=path('M240 360V0L205 7L198 14L202 15L200 30L167 36L165 46L151 48L145 56L225 86L224 140L198 141L200 265L142 339L73 347L0 351V360Z','url(#metal)')
        for i in range(32):
            y=r.randrange(1,360)
            x=r.randint(207,241)
            s+=path(f'M{x} {y}l7 -6 3 -1 4 1 8 19 -14 -4Z',r.choice(['#371735','#ff8964','#f25e48','#7e2744']),.66)
        for i in range(18):
            x=r.randrange(220)
            s+=path(f'M{x} 360l8 -11 9 -2 12 -8 13 4 -7 10 -4 7Z',r.choice(['#371735','#ff8964','#f25e48','#7e2744']),.66)
        s+='</g>'
    for i in range(60):
        x=r.randrange(480);y=r.randrange(360)
        s+=oval(x,y,1,.7,'#ffda65')
    # Machined edge and sand-lit inner bevel.
    frame='M57 43H423L472 92V296L425 343H55L8 296V92Z'
    for w,c in [(17,'#211630'),(14,'#ff9951'),(11,'#492738'),(7,'#ba6b5d'),(4,'#271434')]:
        s+=line(frame,c,w)
    s+=path(frame,'url(#tile)')
    for row,y in enumerate(range(73,300,40)):
        for column,x in enumerate(range(40,440,40)):
            if (row+column)%2==0:s+=rect(x,y,40,40,'#ac82dc',.039)
    for x in range(40,480,40):
        y=65 if x in (40,440) else 44
        s+=line(f'M{x} {y}V{386-y}','#dbc0ff',.6,.12)
    for y in range(73,340,40):
        x=max(10,83-min(y,386-y)+17)
        s+=line(f'M{x} {y}H{480-x}','#e1afea',.6,.16)
        for j in range(40,480,40):
            s+=line(f'M{j-1.3} {y}h2.6M{j} {y-1.3}v2.6','#fbb6ca',.7,.33)
    s+=oval(240,46,207,97,'url(#flood)',.42)
    s+=oval(240,341,210,70,'url(#flood)',.17)
    for i,(color,*_) in enumerate(TEAMS):
        s+=f'<g transform="translate({480*i} 0) scale({1-i*2} 1)">'
        s+=oval(66,193,66,134,f'url(#team{i})',.14)
        s+=line('M193 51H62L16 97V289L61 334H193',color,3,.51)
        s+=line('M193 51H62L16 97V289L61 334H193',color,1,.94)
        s+=line('M200 64H70L30 104V282L69 321H209','#ffa96d',1,.29)
        s+=line('M108 64L87 83H66L29 121M108 321L87 302H66L29 265','#ffbea0',1,.18)
        for y in (69,310):
            for j in range(7):s+=path(f'M{125+j*8} {y}h4l-3 6h-4Z','#ecc6c1',.18)
        for y in (92,286):
            s+=line(f'M110 {y}h37l6 6h22',color,.9,.3)
            s+=oval(110,y,1.6,1.6,color,.46)
        s+=line('M18 130H39L76 164V222L39 256H18',color,1,.45)
        s+=line('M18 138H36L66 167V219L36 248H18',color,.7,.41)
        for x in (25,35,45):
            s+=path(f'M{x} 180l12 13-12 13h6l12-13-12-13Z',color,.6-x*.008)
        for y in (43,343):
            s+=rect(89,y-7,91,14,'#18132c',1,3)
            s+=rect(92,y-4,85,8,'#442f49',1,2)
            for j in range(5):s+=path(f'M{94+16*j} {y+3}l4-6h12l-4 6Z','#907993',.54)
            s+=oval(135,y,69,13,f'url(#team{i})',.13)
        s+=path('M12 124L1 137V247L12 259Z','#110f22')
        for y in (137,177,217):
            s+=rect(6,y,5,31,color,.85,1)
            s+=rect(8,y+2,2,27,'#fff7ed',1,1)
            s+=oval(10,y+15,10,28,f'url(#team{i})',.45)
        for x,y,rot in [(25,74,-45),(25,311,45)]:
            s+=f'<g transform="translate({x} {y}) rotate({rot})">'
            s+=rect(-21,-5,42,10,'#161329',1,1)
            s+=rect(-19,-2,38,4,color,.95,1)
            s+=rect(-17,-1,34,2,'#fff9e9',1,1)+'</g>'
        s+='</g>'
    # Center line, concentric beacon and lightning insignia.
    s+=oval(240,193,68,68,'#16122f',.25)
    s+='<g transform="translate(240 193)">'
    for rad,w,a in [(74,.7,.26),(64,2,.3),(51,8,.13),(31,1,.33)]:
        s+=f'<circle r="{rad}" fill="none" stroke="#ffc182" stroke-width="{w}" opacity="{a}"/>'
    for j in range(36):
        s+=f'<g transform="rotate({10*j})">'+line('M0 -58V-61','#ffc792',2 if j%3==0 else 1,.45)+'</g>'
    s+=path('M-2 -22H14L3 -4H14L-11 22L-5 4H-15Z','#ffc78b',.53)+'</g>'
    for y in range(52,115,11):
        for v in (y,380-y):s+=rect(239,v,2,6,'#f5acc8',.5,.5)
    s+=path('M179 338H301L292 355H188Z','#14102a')
    s+=label('FIRST TO 5',240,350,10,'#ffdda9',1.3)
    return svg(480,360,s)


def tank(team,mode):
    c,m,d,ice=TEAMS[team]
    s='<defs>'+glow('lamp',c)
    s+=grad('shell',ice,c,m,d)+grad('tint','#b2ffff','#23b3ee','#171c4e','#130b27')
    s+=grad('steel','#ffdaac','#585679','#201338','#8b7295')+'</defs>'
    s+='<g transform="translate(42 42)">'
    s+=oval(0,2,33,29,'#0c091a',.54)+oval(0,0,42,36,'url(#lamp)',.82)
    s+=path('M-21 -20L15 -20L23 -11V11L15 20H-21L-27 9V-9Z','#080b1d')
    s+=rect(-21,-13,38,26,'url(#steel)',1,4)
    for sign in (1,-1):
        s+=f'<g transform="scale(1 {sign})">'
        jet=[-32,-39,-35,-31,-33][mode]
        s+=oval(-27,15,14,11,'url(#lamp)')
        s+=path(f'M-21 10L{jet} 14L-32 16L{jet+4} 19L-21 20Z',c)
        s+=path(f'M-22 12L{jet+2} 15L-22 18Z','#ffffff')
        s+=path('M-22 7H15L23 14V18L16 24H-18L-25 20V12Z','#100d25')
        s+=path('M-22 10H14L21 14V18L15 22H-17L-23 19Z','url(#shell)')
        s+=path('M-22 11H14L21 14L16 14H-18Z',ice)
        s+=path('M-17 14H7L4 20H-17L-20 18Z',d)
        for x in (-16,-12):
            s+=line(f'M{x} 18l2-3','#100d25',2,.85)
        for x in (-7,-2):
            s+=line(f'M{x} 14l3 3-3 3',ice,1.8,.93)
        s+=line('M-17 21H12',c,1.4)
        s+=path('M11 12L20 14L19 18L13 21L9 17Z',m)
        s+=line('M17 14L19 15L18 18L15 19','#ffffff',1.9)
        s+=oval(18,16,10,9,'url(#lamp)',.8)+oval(18,16,2,1.8,'#ffffff')
        s+='</g>'
    # Ringed plasma emitter, beveled glass cap and team fins.
    s+=rect(8,-6,22,12,'#0c0c2b',1,2)+rect(10,-4,19,8,'url(#steel)',1,1)
    s+=rect(13,-1.7,16,3.4,c)
    s+=rect(23,-6,7,12,d,1,2)+rect(25,-5,5,10,m,1,1)
    s+=line('M29 -4V4','#ffffff',2)+oval(30,0,10,9,'url(#lamp)',.86)
    s+=oval(30,0,1.6,3.7,'#ffffff')
    s+=oval(-3,0,18,15,'#130f27')+oval(-3,0,16,13,'url(#shell)')
    s+=path('M-14 -9L-8 -10L-11 -3L-10 9L-16 5Z',d)
    s+=path('M-13 -3L-7 0L-13 3Z',ice)
    s+=oval(2,0,10,11,'#0c1430')+oval(2,0,8.5,9.5,'url(#tint)')
    s+=oval(-2,-5,3,1.3,'#ffffff',.82)
    for y in (-4.5,4.5):
        s+=oval(4,y,4.6,4.6,'url(#lamp)')+oval(4,y,2,1.7,ice)
    s+=path('M5 -1.9Q8 0 5 1.9Z',ice)
    if mode>=3:
        s+=oval(0,0,39,39,'url(#lamp)',.75 if mode==3 else .3)
        s+=f'<circle r="{36 if mode==3 else 35}" fill="none" stroke="{ice}" stroke-width="1.7" opacity="{.92 if mode==3 else .5}"/>'
        for a in range(0,360,60):
            s+=f'<g transform="rotate({a+mode*7})">'+line('M-7 37H7',c,2)+'</g>'
    return svg(84,84,s+'</g>')


def plasma(team):
    c,m,d,ice=TEAMS[team]
    s='<defs>'+glow('n',c)+grad('tail',c+' 0',m+' .65',c,x=1,y=0)+'</defs>'
    s+=path('M0 16L56 11V21Z','url(#tail)')+path('M8 13L53 12V14Z',m,.74)+path('M17 20L56 18V21Z',c,.83)
    s+=oval(52,16,19,16,'url(#n)')+oval(52,16,10,5,c)
    s+=path('M13 16L53 13L62 16L53 19Z','#ffffff')
    s+=path('M54 6L55 15L63 16L55 17L54 26L53 17L37 16L53 15Z',ice)
    return svg(72,32,s)


class DuelBlocks(Blocks):
    """Scratch bearings use 0 for north and 90 for east."""
    def expr(self,x,parent):
        if isinstance(x,tuple) and x[0] in ('cos','sin'):
            k=self.block('operator_mathop',parent,{'OPERATOR':[x[0],None]})
            self.b[k]['inputs']['NUM']=self.expr(x[1],k)
            return [3,k,[4,'0']]
        return super().expr(x,parent)

    def moving(self,name,heading,init,loop):
        self.actor(name,init,loop)
        self.t['rotationStyle']='all around'
        for k,v in list(self.b.items()):
            if v['opcode']=='motion_gotoxy':
                self.api.append(self.t,k,'motion_pointindirection',
                                {'DIRECTION':[3,[12,*self.var(heading)],[8,'90']]})


def nearby(x,y,other,span):
    dx=('-',x,other+' X')
    dy=('-',y,other+' Y')
    return ('<',('+',('*',dx,dx),('*',dy,dy)),span*span)


def drive(g,team):
    p='P'+str(team+1)
    rival='P'+str(2-team)
    name='Tank'+str(team+1)
    control=('a','d','w','s') if not team else ('left arrow','right arrow','up arrow','down arrow')
    left,right,forward,reverse=control
    x,y,a,v,timer,beat=[p+' '+k for k in ('X','Y','angle','speed','shield','beat')]
    t=g.targets[name]
    t['costumes']=[]
    for i,style in enumerate(['Hover','Drive','Glide','Shield','Recharge']):
        g.api.addcostume(t,style,tank(team,i),42,42)
    # Compute the candidate position and reject moves that push into the other player.
    nx,ny=p+' next X',p+' next Y'
    g.moving(name,a,[('set',beat,0),('set',timer,0),('set',v,0),('style','Hover'),
                     ('goto',x,y),('show',)],[
        ('add',beat,1),('set',v,0),
        ('if',('key',left),[('add',a,-5)]),('if',('key',right),[('add',a,5)]),
        ('if',('key',forward),[('set',v,3.6)]),('if',('key',reverse),[('set',v,-2.8)]),
        ('set',nx,('+',x,('*',v,('sin',a)))),('set',ny,('+',y,('*',v,('cos',a)))),
        *clamp(nx,-191,191),*clamp(ny,-122,96),
        ('if',nearby(nx,ny,rival,54),[('set',v,0)],[('set',x,nx),('set',y,ny)]),
        ('goto',x,y),
        ('if',('>',timer,0),[
            ('add',timer,-1),('if',('<',('%',timer,6),3),[('style','Shield')],[('style','Recharge')])],[
            ('if',('=',v,0),[
                ('if',('<',('%',beat,12),6),[('style','Hover')],[('style','Glide')])],[
                ('if',('<',('%',beat,4),2),[('style','Glide')],[('style','Drive')])])])
    ])


def pulse(g,team):
    from arcade import flash
    p,rival='P'+str(team+1),'P'+str(2-team)
    key='m' if team else 'f'
    name='Shell'+str(team+1)
    x,y,a,active,cool,fx=[p+' '+k for k in ('pulse X','pulse Y','pulse angle','pulse','delay','spark')]
    t=g.targets[name]
    t['costumes']=[]
    t['size']=90
    g.api.addcostume(t,'Plasma',plasma(team),54,16)
    for i in range(3):
        g.api.addcostume(t,'Spark '+str(i),flash(i,TEAMS[team][0]),28,28)
    # One live pulse per player. A short visible shield lets the rival dodge after a hit.
    def offset(axis,key,step):return ('*',step,('sin' if axis=='X' else 'cos',key))
    def depart():
        return [('set',a,p+' angle'),
                ('set',x,('+',p+' X',offset('X',a,34))),
                ('set',y,('+',p+' Y',offset('Y',a,34))),
                ('set',active,1),('set',cool,12),('style','Plasma'),('goto',x,y),('show',),('sfx','zap')]
    hit=[('set',active,0),('set',fx,6),('style','Spark 0'),('sfx','hit'),
         ('if',('=',rival+' shield',0),[
             ('add',p,1),('set',rival+' shield',25),
             ('if',('=',p,5),end('LOSE' if team else 'WIN'))])]
    bounds=('or',('or',('<',x,-224),('>',x,224)),('or',('<',y,-154),('>',y,128)))
    g.moving(name,a,[('hide',),('set',active,0),('set',cool,0),('set',fx,0)],[
        ('if',('>',cool,0),[('add',cool,-1)]),
        ('if',('>',fx,0),[
            ('add',fx,-1),
            ('if',('<',fx,5),[('style','Spark 1')]),
            ('if',('<',fx,3),[('style','Spark 2')]),
            ('if',('=',fx,0),[('hide',)])],[
            ('if',('=',active,1),[
                ('add',x,offset('X',a,9)),('add',y,offset('Y',a,9)),('goto',x,y)],[
                ('if',('and',('key',key),('=',cool,0)),depart())]),
            ('if',('=',active,1),[
                ('if',nearby(x,y,rival,26),hit,[
                    ('if',bounds,[('set',active,0),('set',fx,4),('style','Spark 0'),('sfx','tap')])])])])
    ])


def score_strip(g,team):
    """Each lit pair of lamps on the arena rim represents one point."""
    p='P'+str(team+1)
    t=g.effect(p+' lap lights',team+5)
    c,m,d,ice=TEAMS[team]
    for score in range(6):
        s='<defs>'+glow('lap',c)+'</defs>'
        s+=f'<g transform="translate({108*team} 0) scale({1-2*team} 1)">'
        for y in (12,312):
            for i in range(score):
                x=14+16*i
                s+=oval(x+8,y,17,12,'url(#lap)',.77)
                s+=path(f'M{x} {y+3}l4-6h12l-4 6Z',c)
                s+=line(f'M{x+4} {y-1.2}h9',ice,1)
            s+=oval(54,y,1,1,c,.06)
        g.api.addcostume(t,'Points '+str(score),svg(108,324,s+'</g>'),54,162)
    g.actor(t['name'],[('goto',(-106 if not team else 106),-13),('show',)],
            [('style',('+',p,1))])


def match(g):
    t=g.effect('Results',7)
    for i,trigger in enumerate(('WIN','LOSE')):
        color=TEAMS[i][0]
        art=rect(0,0,480,360,'#08071e',.49)
        art+=path('M91 108H407L425 129V234L404 257H77L56 234V133Z','#0d122a')
        art+=line('M61 133L84 111H400L421 131M61 231L79 252H401L420 231',color,2)
        art+=label('TANK DUEL',240,139,12,color,2)
        art+=label('PLAYER '+str(i+1)+' WINS',240,197,56,'#ffffff',.2,True,312)
        art+=label('SPACE TO PLAY AGAIN',240,230,13,color,1.2)
        g.api.addcostume(t,trigger,svg(480,360,art),240,180)
    g.t=t
    g.b=t['blocks']
    for i,event in enumerate((None,'START','WIN','LOSE')):
        hat=g.block('event_whenbroadcastreceived',None,{'BROADCAST_OPTION':[event,g.bc[event]]}) if event else g.block('event_whenflagclicked',None)
        g.b[hat].update(x=40+270*i,y=30)
        if i<2:g.api.append(t,hat,'looks_hide')
        else:
            g.b[hat]['next']=g.stack([('style',event),('show',)],hat)
            g.api.sound(t,g.b[hat]['next'],'win')


def upgrade(n,p,z,api):
    g=DuelBlocks(p,api)
    api.costume(g.stage,1,track())
    # Spawn locations mirror across the arena center. Initialize both before either actor runs.
    before=next(b['parent'] for b in g.stage['blocks'].values() if b['opcode']=='event_broadcast')
    for i in range(2):
        sign=1 if i==0 else -1
        for suffix,value in [('X',-148*sign),('Y',-13-69*sign),('angle',90*sign),('shield',0)]:
            before=api.append(g.stage,before,'data_setvariableto',{'VALUE':[1,[4,str(value)]]},
                              {'VARIABLE':g.var('P'+str(i+1)+' '+suffix)})
        drive(g,i)
        pulse(g,i)
        score_strip(g,i)
    match(g)


def simulate(p):
    p.key('a',5)
    p.key('left arrow',5)
    p.key('f',1)
    p.tick(36)
    assert p.values()['P1']==1
    p.key('m')
    p.tick(36)
    assert p.values()['P2']==1
    # Both players reposition and exchange shots just off the center line.
    p.key('w',6)
    p.key('up arrow',5)
    p.key('d',3)
    p.key('right arrow',3)
    p.keys.update(['f','m'])
    p.tick(10)
    p.keys.clear()
    assert p.byname['Shell1']['visible'] and p.byname['Shell2']['visible']


def extended(p):
    p.tick(28)
    p.key('a',3)
    p.key('f',220)
    p.tick(6)
    panel=p.byname['Results']
    assert p.values()['P1']==5 and p.values()['playing']==0 and panel['visible'] and panel['currentCostume']==0
    p.key('space')
    p.tick(4)
    assert p.values()['playing']==1 and not panel['visible'] and p.values()['P1']==p.values()['P2']==0
    p.key('left arrow',5)
    p.key('m',270)
    p.tick(6)
    assert p.values()['P2']==5 and p.values()['playing']==0 and panel['visible'] and panel['currentCostume']==1
    p.key('space')
    p.tick(4)
    assert p.values()['playing']==1 and not panel['visible']
