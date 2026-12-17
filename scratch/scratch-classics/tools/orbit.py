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
def scene(n):
    lunar=n==8
    r=Random(431+n)
    star='#98ffff' if lunar else '#a7bfff'
    sky=('#071128','#0c2541','#126178','#f5b583') if lunar else ('#080f24','#121132','#241441','#08142b')
    s='<defs>'+grad('sky',*sky)+glow('haze','#4162a3/.6','#6b31bc/.15')+glow('gas','#22a7ab/.28','#1169ae/.14')+glow('glint','#b2ffff/.6','#a9f9ff/.14')
    s+=grad('rim', '#ffebbb','#ffbf90','#f26d76','#8c4268','#502953') if lunar else grad('rim','#9588d0','#6965af','#4b3b90','#382460','#211c4e')
    s+=grad('dark','#081433/0','#09132e/.24','#080c29/.85',mode='radial',opts='cx=".16" cy=".24" r=".79"')
    s+=grad('dust','#4895b6','#1b536e','#173251')
    s+='</defs><rect width="480" height="360" fill="url(#sky)"/>'
    s+=dot(80,135,193,'url(#gas)')+dot(377,121,164,'url(#haze)')
    if not lunar:
        for j in range(50):
            x=r.randint(-5,490)
            s+=dot(x,int(305-.54*x+r.gauss(0,28)),r.randint(37,103),'url(#gas)' if j%3 else 'url(#haze)',round(r.uniform(.04,.25),2))
    for j in range(210 if lunar else 550):
        x=r.randint(0,480)
        y=int(298-.54*x+r.gauss(0,30)) if j>275 else r.randint(0,314 if lunar else 360)
        color=r.choice([star,'#adc0f1','#c8d4ff','#ffd9ba','#ffffff'])
        s+=dot(x,y,round(r.uniform(.22,.85),2),color,round(r.uniform(.3,.9),2))
        if j%24==0:
            s+=dot(x,y,6,'url(#glint)',.58)+path(f'M{x} {y-3}l.5 2.5 2.5 .5-2.5 .5-.5 2.5-.5-2.5-2.5-.5 2.5-.5Z',star)
    # Cloud bands are constructed as tapered paths bounded by the planet's limb.
    s+='<g transform="translate(365 117) rotate(-20)" opacity="'+('1' if lunar else '.79')+'">'
    s+=dot(0,0,88,'url(#haze)')+dot(0,0,56,'url(#rim)')
    for j in range(14):
        y=r.randint(-48,47)
        x=int((55**2-y**2)**.5)
        s+=path(f'M{-x} {y}q{x} 9 {x*2} 0q{-x} {r.randint(2,16)} {-2*x} 0Z',r.choice(['#e2ceff','#2e2442']),'opacity=".22"')
    s+=dot(0,0,56,'url(#dark)')+path('M-50 24C-87-58 49-96 56-3C44-93-80-53-50 24Z','#ffeacc' if lunar else '#bdd1ff','opacity=".86"')
    if not lunar:
        s+=path('M-55-9C-131-4-128 14 0 14S131-4 55-9C131 2 65 6 0 6S-131 2-55-9Z','#ad95df','opacity=".73"')
        s+=path('M-81-8C-203 14 102 33 111 1C109 24-195 16-81-8Z','#ebace4','opacity=".64"')
    s+='</g>'
    if lunar:
        s+=dot(297,70,10,'#ffce99')+dot(297,70,10,'url(#dark)')
        for j in range(8):
            x=r.randrange(0,440);y=r.randrange(158,245)
            s+=path(f'M{x} {y}l45 -3 15 1 31 0 -46 2-9 2z','#ffd2aa','opacity=".15"')
        for j,(base,ht,c,light) in enumerate([(264,57,'#456581','#9cb5be'),(285,53,'#2c4a67','#62758e'),(309,43,'#172f50','#365073')]):
            points=[(-10,base)]
            for x in range(0,506,12):
                y=base-r.randrange(0,13)-int(ht*max(0,1-abs((x+j*68)%230-110)/94.))
                points.append((x,y))
            s+=path('M'+'L'.join(f'{x} {y}' for x,y in points)+'V360H-10Z',c)
            for a, b in zip(points,points[1:]):
                if a[1]>b[1]:
                    s+=path(f'M{a[0]} {a[1]}L{b[0]} {b[1]}l-2 7 5 8-10-10 -12 21Z',light,'opacity=".64"')
        s+=path('M0 307L55 309 111 319 170 321 281 324 340 322 421 308 480 301V360H0Z','url(#dust)')
        for i in range(72):
            x=r.randrange(0,480);y=r.randrange(321,360);w=r.randrange(3,26)
            s+=path(f'M{x} {y}l{w} -2 -4 2z',r.choice(['#81c4cf','#101930']),'opacity=".47"')
        for x in (45,411):
            s+=f'<g transform="translate({x} 311)">'
            s+=path('M-31 0V-18H-13V-40H11V-12H19V-16H32V1Z M-11-40V-53H-7V-40Z M5-40V-76H7V-40Z','#0f253f')
            s+=path('M-11-36h20v4h-20ZM-26-14h13v4h-13ZM-11-23h11v4h-11Z','#8fe2f3')
            s+=dot(6,-76,9,'url(#glint)')+dot(6,-76,2,'#fca94c')+'</g>'
        for x in (118,362):
            s+=f'<g transform="translate({x} 321)">'
            s+=path('M-3 0V-43H3V0Z M-11 3L-4-10H4L11 3Z','#1a223e')+path('M-4-40H4V-36H-4ZM-4-30H4V-26H-4ZM-4-20H4V-16H-4Z','#f1a14f')+dot(0,-43,12,'url(#glint)')+dot(0,-43,3,'#c0fffa')+'</g>'
        s+=path('M133 341L152 329H328L347 341 354 354H126Z','#0b1e37')
        s+=path('M152 329H328L337 335H143Z','#85ffef')+path('M152 331H328V333H152Z','#ecffeb')
        for x in range(149,331,17):
            s+=path(f'M{x} 338h9l-6 7h-9Z','#ecad4d')
        for x in [175,305]:
            for y in range(258,326,13):s+=path(f'M{x} {y}v6','none','stroke="#85ffef" stroke-width="1.8" opacity=".86"')
        for y in (280,291,302):s+=path(f'M228 {y}l12 5 12-5v5l-12 5-12-5Z','#90ffed','opacity=".87"')
    else:
        s+=path('M-5 307Q80 300 141 368H-5Z','#1d3a63')+path('M-5 309Q80 302 141 370H-5Z','#0f1b3e')
        s+=path('M-5 303Q80 298 141 364Q80 295-5 303Z','#548adc')
        s+=dot(282,84,9,'#ada3ec')+dot(282,84,9,'url(#dark)')
    return svg(480,360,s)

def interceptor(thrust):
    s='<g transform="rotate(90 30 30)">'
    if thrust:
        s+=path('M24 42L30 59 36 42Z','#ff7e32')+path('M26 43L30 54 34 43Z','#ffe782')
    s+=path('M30 3L38 24 48 34 49 26 52 28 54 47 36 41 35 45 25 45 24 41 6 47 8 28 11 26 12 34 22 24Z','#20487b','stroke="#77ecff" stroke-width="1.4" stroke-linejoin="round"')
    for tx in ('','translate(60 0) scale(-1 1)'):
        s+=f'<g transform="{tx}">'+path('M30 5L37 26 50 38 50 43 33 37 31 42 30 42Z','#d8f6ff')+path('M34 23L37 29 48 39 34 35Z','#698db9')+path('M41 31L48 37 49 41 42 38Z','#ff833b')+path('M34 39L44 41 41 47 36 46Z','#4daffd')+path('M36 42L42 43 41 45 36 45Z','#aefaff')+'</g>'
    s+=path('M30 15Q24 25 26 31L30 35 34 31Q36 25 30 15Z','#09335a')+path('M30 18Q27 23 27 28L30 30 33 28Q33 23 30 18Z','#00c9df')+path('M27 25L30 20 31 22 27 28Z','#e2ffff')+path('M25 42H35V45H25Z','#90edff')+'</g>'
    return svg(60,60,s)

def rock(j):
    r=Random(j+134)
    pts=[]
    for i in range(11):
        a=2*pi*i/11;rad=r.randint(21,27)
        pts.append((round(28+cos(a)*rad),round(28+sin(a)*rad)))
    s=path('M'+'L'.join(f'{x} {y}' for x,y in pts)+'Z','#b97860','stroke="#ffcca0" stroke-width="1.5"')
    for a,b in zip(pts,pts[1:]+pts[:1]):
        s+=path(f'M{a[0]} {a[1]}L{b[0]} {b[1]} 26 21Z',r.choice(['#865358','#884c48','#d48e63','#9c645a','#52384a'] if a[1]>21 else ['#da9868','#f4bc82','#e09964']))
    for x,y,size in ((16,19,6),(30,34,9),(35,13,3),(41,26,4),(17,36,2)):
        x+=r.randint(-2,3)
        s+=dot(x,y+1,size,'#f4b87d')+dot(x,y-1,size,'#633b46')+dot(x-1,y,size-2,'#9e5c51')
    return svg(56,56,s)

def craft(thrust):
    s=path('M11 55L21 34H43L53 55 M14 49L26 37M50 49L38 37 M6 55H17M47 55H58','none','stroke="#c4e6ed" stroke-width="3.4" stroke-linejoin="round"')
    if thrust:
        s+=path('M24 44H40L36 54 32 59 28 54Z','#ff7a16')+path('M27 44H37L32 56Z','#fff6a0')
    s+=path('M25 35H39L41 45H23Z','#0c2544','stroke="#99d6e6"')+path('M24 42H40V45H24Z','#ffaf4d')
    s+=path('M18 20V7M41 20V4','none','stroke="#a4dae9" stroke-width="1.5"')+dot(41,4,2,'#ff9955')
    s+=path('M14 32L15 19 24 10H40L49 19 50 32 44 38H20Z','#fff2d5','stroke="#ffffff" stroke-width="1.8"')
    s+=path('M15 22L18 15 20 14V32H44V14L49 19 50 32 44 38H20L14 32Z','#a2b5c9')
    s+=path('M23 15H41L45 22 42 29H22L19 22Z','#113656')+path('M24 17H40L42 21H22Z','#5ce8eb')+path('M26 17H31L25 25H21Z','#a2fbfc')+path('M31 16H33V29H31Z','#ecedde')
    s+=path('M12 30H52V36H12Z','#fda438')+path('M16 32H23V34H16ZM41 32H48V34H41Z','#43395a')+dot(32,33,2,'#fff6d2')
    for x in (6,48):
        s+=f'<rect x="{x}" y="22" width="10" height="18" rx="4" fill="#ebf7ff"/>'+path(f'M{x} 28h10v6h-10z','#ff8f38')
    return svg(64,60,s)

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
                   c(o('and',d.key('up arrow'),o('gt','Fuel',0)),d.add('vy',.18),d.add('Fuel',-1),d.skin('burn'),alt=[d.skin('lander')]),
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
    spark=''.join(path(f'M27 16L28 2 31 16 28 22Z','#fff2ac' if i%3 else '#fd9d47',f'transform="rotate({i*40} 28 28)"') for i in range(9))+dot(28,28,9,'#fe8c58')+dot(28,28,5,'#fff3b4')
    api.addcostume(t,'spark',svg(56,56,spark),28,28)
    d=Logic(t,stage,api);b=d.new;o=d.po;c=d.test
    d.root('flag',b('looks_hide'))
    def recover():
        return [d.skin('spark'),b('control_wait',DURATION=.12),b('looks_hide'),b('control_wait',DURATION=.42),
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
    if n==8:
        return lander(targets[0],stage,api)
    stage['broadcasts']['orbitLose']='LOSE'
    for key in ['Shield','Drift X','Drift Y']:
        stage['variables']['orbit'+key.replace(' ','')]=[key,0]
    pilot(targets[0],stage,api)
    bolt(targets[1],stage,api)
    for i,t in enumerate(targets[2:]):debris(t,stage,api,i)
