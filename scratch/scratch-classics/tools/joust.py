"""Sky Joust. Clockwork wings, the cloud kingdom, and a height-based tag game."""
from random import Random
from math import cos, sin, pi
from arcade import Blocks, clamp, end, grad, glow, line, oval, path, rect, svg, within


def group(body, transform, alpha=1):
    return f'<g transform="{transform}" opacity="{alpha}">{body}</g>'


def kingdom():
    rng = Random(31415)
    s = '<defs>'
    s += grad('sky','#468ddc','#84e3ff','#ffebb8','#ffaead','#8895e0')
    s += grad('ridge','#ee9baa','#9f86cc','#5c5ba9')
    s += grad('stone','#6571a3','#493175','#9b5891')
    s += grad('treetops','#e1f46b','#48cf91','#157488')
    s += grad('fall','#eaffff','#95faff','#76d6ff .05')
    s += grad('cloud','#fffef0','#ffe2c7','#e2bddd')
    s += glow('sun','#fffab4')+glow('mist','#fff8e3')+'</defs>'
    s += rect(0,0,480,360,'url(#sky)')
    # Broad light shafts, streamer clouds and halo.
    for dx in [-300,-210,-178,-35,85,115,200]:
        s += path(f'M312 114L{318+dx} 360h32Z','#ffffdc',.16)
    s += oval(312,114,140,140,'url(#sun)')
    for r,a in [(71,.12),(46,.3),(32,1)]:
        s += oval(312,114,r,r,'#fffee0',a)
    for i in range(24):
        x,y = rng.randrange(480),rng.randrange(22,138)
        s += path(f'M{x} {y}q30 -4 57 -2l-50 3Z','#fffef2',.12+.1*(i%3))
    for x,y,f in [(0,68,.8),(133,55,.43),(460,79,.96),(324,137,.45),(24,185,.9),(215,170,.5),(435,204,1)]:
        c = path('M-112 3Q-91 -8 -78 -5Q-66 -23 -45 -17Q-22 -60 11 -46Q37 -43 41 -20Q56 -25 66 -10Q86 -12 117 1Z','url(#cloud)')
        c += path('M-85 -4Q-60 -11 -39 -10Q-17 -34 13 -23Q44 -18 39 -5L117 1L-79 8Z','#eee1ee',.8)
        c += oval(18,0,104,3,'#fffbe1',.82)
        s += group(c, f'translate({x} {y}) scale({f})',.78)
    for x,y,f in [(133,84,.36),(449,132,.5),(170,126,.15),(74,99,.12)]:
        s += group(path('M-55 4L-28 14L-5 36L9 27L20 30L46 6L10 -2Z','#7185ba')+
                   oval(-4,1,52,7,'#deffca')+path('M-31 0L-24 -23L-13 -3L7 -37L23 -2Z','#87c0ca'),
                   f'translate({x} {y}) scale({f})',.6)
    for x,y in [(105,81),(117,75),(126,79),(204,199),(193,201),(211,197)]:
        s += line(f'M{x} {y}q3 -1 5 2q2 -4 6 -4','#7385ad',.9,.8)
    # Distant ridges fade toward the horizon.
    for layer in range(3):
        for x in range(-14,540,58):
            y = rng.randint(201,242)+layer*37
            s += path(f'M{x-97} 370L{x-29} {y+37}L{x-23} {y+34}L{x} {y}L{x+20} {y+30}L{x+26} {y+32}L{x+88} 370Z','url(#ridge)',.38+.22*layer)
            s += path(f'M{x} {y}l-35 52 26 -22 5 6 13 -12 12 8Z','#fff8e2',.62)
        s += oval(254,266+layer*31,270,45,'url(#mist)',.85)
    # Walled castle on the far crag.
    def spire(x,y,h,f):
        tower = rect(-9,-h,18,h,'#ffedd0')+rect(2,-h,7,h,'#bd88aa')
        tower += path(f'M-14 {-h}l14 -27 14 27Z','#694793')
        tower += path(f'M-14 {-h}l14 -27 -3 27Z','#ed698c')
        tower += rect(-13,-h,26,3,'#ffbe6f')
        for level in range(8,h-6,12):
            tower += rect(-4,-h+level,4,8,'#7e5b93',1,2)
        tower += line(f'M0 {-h-27}v-13','#9f6c9a')
        tower += path(f'M0 {-h-40}q11 -2 21 2l-5 2 4 4 -20 -1Z','#fa5460')
        tower += oval(0,-h-41,1.8,1.8,'#fff497')
        return group(tower,f'translate({x} {y}) scale({f})')
    palace = spire(-18,2,46,.9)+spire(1,2,77,.95)+spire(25,2,63,.84)
    palace += rect(-37,-23,76,26,'#ffdcad')+rect(-35,-24,70,3,'#e37c76')
    palace += spire(-35,2,43,.65)+spire(35,2,43,.65)+spire(7,2,40,.7)
    s += group(palace,'translate(388 225) scale(.81)',.89)
    def island(x,y,f,trees=False,alpha=1):
        body = ''
        for j in [10,14,17,34]:
            body += rect(j,1,5 if j!=34 else 2,118+2*j,'url(#fall)')
        body += path('M-61 1L-45 21L-40 41L-30 38L-25 54L-11 59L-5 79L9 48L19 54L44 29L60 1Z','url(#stone)')
        body += path('M-61 1L-34 21L-40 41L-45 22ZM-33 19L-19 22L-25 54L-30 37ZM-14 30L-1 16L-5 79Z','#ad71a4')
        body += path('M0 7L24 10L19 54L8 45L-5 79ZM25 7L60 1L44 29L19 54Z','#3c3f77')
        body += path('M-61 1Q-48 -15 -17 -8Q24 -13 60 1L34 15L2 9L-25 16L-52 9Z','url(#treetops)')
        body += oval(0,-3,52,5,'#d1ef7f')
        body += path('M6 -3Q23 -4 24 9V127H10V11Q10 2 6 -3Z','url(#fall)')
        body += line('M11 -1Q17 1 15 17V51M20 5V85','#fffef6',1.5,.77)
        for j in [-48,-34,-20,-13,0,29,41,47]:
            body += line(f'M{j} 7q2 9 0 {rng.randrange(11,34)}','#25737a',1.8)
            body += oval(j,7,rng.randint(4,8),5,'url(#treetops)')
        if trees:
            for j,h in [(-34,26),(-22,41),(-2,23),(32,27),(41,18)]:
                body += line(f'M{j} -2v-{h}','#69456c',3)
                for tx,ty,r in [(0,0,13),(-7,5,9),(7,6,8)]:
                    body += oval(j+tx,-h+ty,r,r,'url(#treetops)')
                body += line(f'M{j} -5v-{h-3}m-5 5l5 5 7 -8','#674168',1.9)
        for j in range(23):
            body += oval(rng.randint(-50,46),rng.randint(-5,3),2,1.6,rng.choice(['#ff7080','#fffbbd','#ecffd3']))
        return group(body,f'translate({x} {y}) scale({f})',alpha)
    s += island(388,224,.84,False,.85)
    s += island(55,167,.87,True,.82)
    s += island(157,233,.42,True,.7)
    s += island(485,284,1.35,True)
    s += island(-3,291,1.46,True)
    # Rolling cloud sea along the lower edge.
    for i in range(23):
        x,y,r = i*23,348+rng.randint(-7,15),rng.randint(22,41)
        s += oval(x,y,r,r*.68,'url(#cloud)')
    for side in [1,-1]:
        b = path('M0 306Q50 314 140 360H0Z','#27396a')
        for j in range(26):
            x = rng.randrange(120)
            y = round(302+x*.52+rng.random()*15)
            b += oval(x,y,16,14,rng.choice(['#29597a','#1d6878','#278481']))
            b += oval(x-1,y-9,10,4,'#4fc596',.6)
            b += oval(x+6,y-10,3,3,'#ff9475')
        s += group(b,f'translate({0 if side==1 else 480} 0) scale({side} 1)')
    s += rect(0,0,480,25,'#182b5a',.87)
    s += line('M0 25H480','#fff3c0',1.3,.85)
    for i in range(12):
        x=262+i*18
        s += path(f'M{x} 12l4 -5 4 5 -4 5Z','#fff4c5',.3)
    return svg(480,360,s)


def bird(team, phase, mirror):
    # All motion is drawn as native Scratch costumes. Anchor both directions
    # about the same saddle so horizontal turns don't displace the bird.
    bright,mid,dark,helmet,scarf = [
        ('#fff57e','#ffb20c','#e85119','#18ebc9','#ff353e'),
        ('#ffa6ed','#c556e7','#6228b8','#b89aff','#bbf1ff'),
        ('#82f7ff','#06aeeb','#3a52cc','#91d9ff','#ff965c'),
        ('#ffb3a7','#ff476e','#a22370','#ff8199','#7beaff')][team]
    ink = '#27163e'
    rival = bool(team)
    out = '<defs>'+grad('feather',bright,mid,dark)+grad('wing',bright,mid)+grad('glass','#a2fff7','#19b4cc','#244582')+grad('chrome','#ffffff',helmet,'#374594')+'</defs>'
    def edge(d,c,w=1.3):
        return f'<path d="{d}" fill="{c}" stroke="{ink}" stroke-width="{w}" stroke-linejoin="round"/>'
    a = (-29, -16, 7, 26, 10, -18)[phase]
    # Back wing and fanned tail.
    wing = edge('M0 0Q-10 -1 -21 -10Q-23 -5 -17 -2L-20 -2Q-18 2 -14 3L-16 4Q-6 11 1 5Q6 2 0 0Z','url(#wing)')
    wing += path('M-20 -8Q-12 -1 0 1Q-9 4 -16 -2L-12 -1Z',bright)
    wing += path('M-15 1Q-10 6 1 3Q-6 7 -13 4L-10 3Z',dark,.86)
    wing += line('M-13 -3q9 4 13 4','#fffadd',.9,.85)
    t = group(wing,f'translate(39 23) rotate({a+15}) scale(.91 .86)')
    tail = edge('M21 29Q7 28 3 20Q1 28 9 32L6 33Q10 40 24 33Z','url(#feather)')
    tail += line('M7 28q7 6 15 3',bright,2)
    t += group(tail,f'rotate({-a*.23} 22 31)')
    # Two trailing talons.
    t += edge('M36 35l-6 7 5 -1 3 2 3 -6ZM26 33l-9 8 6 -1 2 2 6 -6Z','#ff8631',1.1)
    t += edge('M14 28Q17 21 31 20Q40 18 49 23Q55 32 43 38Q26 44 14 28Z','url(#feather)',1.8)
    t += path('M26 29Q39 34 48 28Q47 39 34 38Q27 38 22 33Z','#fff7cf')
    t += edge('M14 26Q20 23 28 23L38 19Q40 28 31 32L18 31Z','#794277')
    t += line('M19 28Q30 34 36 25','#ffcb56',1.4)
    # Pilot, helmet and flowing silk scarf.
    scarf_y = [1,0,-3,-1,2,3][phase]
    t += edge(f'M26 16Q18 {21+scarf_y} 6 {12+scarf_y}L8 {17+scarf_y}L4 {18+scarf_y}Q13 {25+scarf_y} 25 22Z',scarf,1)
    t += line(f'M22 19Q12 {21+scarf_y} 7 {16+scarf_y}','#fff6ce',.75,.8)
    t += edge('M20 16Q19 21 18 25L29 27L32 18Z','#363973')
    t += edge('M24 20L32 23L37 19L39 22Q33 30 24 24Z',helmet,1.1)
    t += edge('M19 16L31 16L32 20Q28 22 19 19Z',scarf)
    t += edge('M17 8Q18 2 26 2Q34 2 35 10L34 16Q26 20 19 16Q16 14 17 8Z','url(#chrome)',1.55)
    t += line('M21 6Q25 3 29 5','#fff',1.3)
    t += edge('M17 9L34 8L36 11Q36 18 25 16L20 13L17 13Z',ink,.85)
    if rival:
        t += path('M24 10L34 11Q31 16 26 14Z','#fff481')
        t += path('M29 12L31 12L30 14Z',ink)
        t += edge('M21 8L13 3Q12 9 19 12Z','#ffd17a',1)
    else:
        t += edge('M24 10Q24 8 29 8H35Q38 13 33 15L27 15Q24 14 24 10Z','url(#glass)',.8)
        t += path('M26 10L31 9L27 14L26 13ZM32 9L34 9L31 13L29 14Z','#d3fff9')
    t += oval(19,12,3,3,ink)+oval(19,12,2,2,'#ffbf40')+oval(19,12,.9,.9,'#fff5a8')
    # Bright crest, hooked beak and readable face.
    t += edge('M35 20L31 16L39 16L34 11Q40 11 44 14Q54 13 55 23Q55 29 47 31L41 30L38 32L37 28L33 26L36 25Q33 23 35 20Z','url(#feather)',1.45)
    t += path('M35 25Q40 27 43 23L50 24Q49 29 43 30L39 28L38 29L37 26Z','#fffce1')
    t += edge('M49 26L53 21Q59 22 60 28L56 26L52 29Z','#ff8937',1.25)
    t += path('M53 22Q57 23 58 25L52 24Z','#ffef98')
    t += oval(46,21,4.4,4.4,'#fff')+oval(47.3,21,2.9,3.5,ink)+oval(48.4,19.7,1.1,1.1,'#fff')
    t += line('M41 16Q47 19 51 17',ink,1.5)
    t += line('M43 15Q47 14 50 16',bright,.9)
    t += oval(41,25,1.9,.8,scarf,.9)
    t += group(wing,f'translate(28 29) rotate({a})')
    if mirror:
        t = group(t,'translate(62 0) scale(-1 1)')
    return svg(62,46,out+t)


def wake(phase,mirror):
    # Paper-thin streaks and small stars live on their own layer behind the rider.
    body = path('M52 33Q23 39 3 35Q21 42 50 36Z','#ffa633',.80)
    body += path('M52 32Q25 35 7 32Q23 37 53 35Z','#ffffcf')
    body += path('M54 36Q27 43 15 41Q35 45 55 39Z','#fffdbc',.8)
    for i in range(7):
        f=(phase/6+i/7)%1
        x=round(50-47*f,2)
        y=round(31+sin(2*pi*i/7)*9+f*5,2)
        body += group(path('M0 -6L2 -2L5 0L2 2L0 6L-2 2L-5 0L-2 -2Z','#ff961b')+
                      path('M0 -4L1 -1L4 0L1 1L0 4L-1 1L-4 0L-1 -1Z','#fffeb9'),
                      f'translate({x} {y}) scale({round(1.05-f*.85,2)})')
    if mirror:body=group(body,'translate(144 0) scale(-1 1)')
    return svg(144,60,body)


def sparks(phase,hit):
    out = '<defs>'+glow('shine','#fff283' if hit else '#ff6f7e')+'</defs>'
    col = '#ffd62a' if hit else '#ff4f6d'
    r = 13+phase*5
    out += oval(48,48,r+7,r+7,'url(#shine)',.66-.12*phase)
    out += f'<circle cx="48" cy="48" r="{r}" fill="none" stroke="#fffdd1" stroke-width="{3-phase*.55}" opacity=".83"/>'
    for i in range(10):
        x=round(48+cos(.2+i*pi/5)*(r+3),1)
        y=round(48+sin(.2+i*pi/5)*(r+3),1)
        out += group(path('M0 -8L2 -2L6 0L2 2L0 8L-2 2L-6 0L-2 -2Z',col)+path('M0 -5L1 -1L3 0L1 1L0 5L-1 1L-3 0L-1 -1Z','#fff'),
                    f'translate({x} {y}) rotate({i*36}) scale({1.2-phase*.17-(i%2)*.3})')
    return svg(96,96,out)


class Flights(Blocks):
    def expr(self,x,parent):
        if isinstance(x,tuple) and x[0] in ('floor','sin'):
            k=self.block('operator_mathop',parent,{'OPERATOR':[x[0],None]})
            self.b[k]['inputs']={'NUM':self.expr(x[1],k)}
            return [3,k,[4,'0']]
        return super().expr(x,parent)


def flap(t,api,team):
    t.update(costumes=[],rotationStyle="don't rotate",direction=90,size=100 if not team else 85,
             layerOrder=6 if not team else 1+team,visible=False)
    for rev in [False,True]:
        for phase in range(6):
            api.addcostume(t,('West' if rev else 'East')+' '+str(phase+1),bird(team,phase,rev),31,23)


def frame(base,clock):
    return ('style',('+',base,('%',('floor',('/',clock,2)),6)))


def player(g):
    init = [('set','Glide',0),('set','Lift',0),('set','Wing beat',0),('set','Flap delay',0),
            ('set','Bird X',-65),('set','Bird Y',49),('set','Facing',1),('set','Grace',0),
            ('set','Spark',0),('show',)]
    move = [
        ('add','Wing beat',1),
        ('if',('key','left arrow'),[('add','Glide',-1.65),('set','Facing',7)]),
        ('if',('key','right arrow'),[('add','Glide',1.65),('set','Facing',1)]),
        ('set','Glide',('*','Glide',.8)),('add','Bird X','Glide'),
        *clamp('Bird X',-209,209),
        ('if',('>','Flap delay',0),[('add','Flap delay',-1)]),
        ('if',('and',('key','up arrow'),('=','Flap delay',0)),
             [('set','Lift',5.9),('set','Flap delay',16),('sfx','tap')]),
        ('add','Lift',-.42),('if',('<','Lift',-5.5),[('set','Lift',-5.5)]),
        ('add','Bird Y','Lift'),
        ('if',('>','Bird Y',130),[('set','Bird Y',130),('set','Lift',-1)]),
        ('if',('<','Bird Y',-126),[('set','Bird Y',-126),('set','Lift',0)]),
        ('goto','Bird X','Bird Y'),frame('Facing','Wing beat'),
        ('if',('>','Grace',0),[('add','Grace',-1)]),
        ('if',('and',('>','Grace',0),('<',('%','Grace',6),2)),[('hide',)],[('show',)])]
    g.actor('Rider',init,move)


def rival(g,i,start_x,altitude,direction,speed,swell,angle):
    # Distinct flight bands keep every rival in reach. A tag sends the
    # opponent back to its entry edge, leaving room for a follow-up flap.
    name='Rival'+str(i)
    x,y,dx,pose,clock,rest = [name+' '+s for s in ('X','Y','Direction','Pose','Phase','Rest')]
    init = [('set',x,start_x),('set',y,altitude),('set',dx,direction),
            ('set',clock,i*7),('set',rest,0),('show',)]
    beat = [('set','Spark',10),('set','Flash X',x),('set','Flash Y',y),
            ('if',('>','Bird Y',('+',y,2)),
             [('set','Badge',0),('add','Score',10),('sfx','coin'),('set','Lift',4.3),
              ('if',('>','Score',119),end('WIN'))],
             [('set','Badge',5),('add','Lives',-1),('sfx','hit'),('set','Lift',-2),
              ('set','Grace',36),('if',('<','Lives',1),end('LOSE'))]),
            ('hide',),('set',rest,('random',17,28)),
            ('set',x,('*',dx,-210)),('set',clock,('random',0,100))]
    near = ('and',within('Bird X',x,37),within('Bird Y',y,26))
    ceiling = ('+',altitude,('/','Score',6)) if i==1 else altitude
    flying = [('add',clock,1),('show',),
        ('add',x,('*',dx,('+',speed,('/','Score',95)))),
        ('if',('>',x,212),[('set',dx,-1),('set',x,212)]),
        ('if',('<',x,-212),[('set',dx,1),('set',x,-212)]),
        ('set',y,('+',ceiling,('*',swell,('sin',('*',clock,angle))))),
        ('goto',x,y),('if',('<',dx,0),[('set',pose,7)],[('set',pose,1)]),frame(pose,clock),
        ('if',('and',('=','Grace',0),near),beat)]
    g.actor(name,init,[('if',('>',rest,0),[('add',rest,-1)],flying)])


def effects(g,api):
    trail=g.effect('Sun trail',5)
    for rev in [False,True]:
        for i in range(6):
            api.addcostume(trail,('West' if rev else 'East')+' '+str(i+1),wake(i,rev),72,30)
    g.actor(trail['name'],[('hide',)],[('goto','Bird X','Bird Y'),frame('Facing','Wing beat'),
                                      ('if',('=','Grace',0),[('show',)],[('hide',)])])
    t=g.effect('Stardust',7)
    for hit in (True,False):
        for i in range(5):
            api.addcostume(t,('Gold' if hit else 'Rose')+' '+str(i+1),sparks(i,hit),48,48)
    burst = [('goto','Flash X','Flash Y'),('show',),
             ('style',('+',('+',1,'Badge'),('floor',('/',('-',10,'Spark'),2)))),
             ('add','Spark',-1)]
    g.actor(t['name'],[('hide',)],[('if',('>','Spark',0),burst,[('hide',)])])
    t=g.effect('Sky medals',8)
    for count in range(13):
        row=''
        for i in range(count):
            x=6+18*i
            row += path(f'M{x} 1l5 6 -5 6 -5 -6Z','#ffad28')
            row += path(f'M{x} 1l5 6h-10Z','#fff476')
            row += path(f'M{x} 3l2 4 -2 3 -2 -3Z','#fff')
        api.addcostume(t,'Medals '+str(count),svg(210,14,row),105,7)
    g.actor(t['name'],[('goto',125,168),('show',)],[('style',('+',1,('/','Score',10)))])


def upgrade(n,p,z,api):
    stage=p['targets'][0]
    api.costume(stage,1,kingdom())
    g=Flights(p,api)
    for i,t in enumerate(p['targets'][1:]):
        flap(t,api,i)
    player(g)
    rival(g,1,179,85,-1,3.1,22,3.7)
    rival(g,2,-185,4,1,2.76,32,3.2)
    rival(g,3,137,-83,-1,4.1,35,4.5)
    effects(g,api)


def simulate(p):
    # Steer through a tag, crest the first dive, and turn across the valley.
    for ticks,keys in [(19,['right','up']),(9,['up']),(17,['right']),(12,[]),
                       (30,['left','up']),(6,['left']),(3,['right'])]:
        p.keys={k+' arrow' for k in keys}
        p.tick(ticks)
    p.keys.clear()
    assert p.values()['Score']==10 and p.values()['Lives']==3
    assert p.values()['Bird X']<0 and p.values()['Facing']==1
    assert p.byname['Sky medals']['currentCostume']==1


def extended(p):
    # Drop into the lower lane and check damage, game over and replay.
    for _ in range(2400):
        if not p.values()['playing']:break
        p.tick()
    p.tick(3)
    panel=p.byname['Round result']
    assert p.values()['Lives']==0 and not p.values()['playing']
    assert panel['visible'] and panel['costumes'][panel['currentCostume']]['name']=='LOSE'
    p.key('space')
    p.tick(4)
    assert not panel['visible'] and p.values()['playing']==1
    assert p.values()['Score']==0 and p.values()['Lives']==3
    assert p.byname['Sky medals']['currentCostume']==0
