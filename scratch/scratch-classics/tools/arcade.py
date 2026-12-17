"""Star Swarm and Neon Rally • native Scratch 3 graphics and block scripts."""
import math
from random import Random


def svg(w,h,art):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{art}</svg>'


def grad(name,*colors,x=0,y=1,rad=False):
    tag='radialGradient' if rad else 'linearGradient'
    attrs='' if rad else f' x1="0%" y1="0%" x2="{x*100}%" y2="{y*100}%"'
    return f'<{tag} id="{name}"{attrs}>'+''.join(f'<stop offset="{round(i*100/(len(colors)-1),2)}%" stop-color="{c[:7]}" stop-opacity="{c[8:] or 1}"/>' for i,c in enumerate(colors))+f'</{tag}>'


def sky():
    r=Random(485)
    art='<defs>'+grad('sky','#070d24','#15123a','#3c2152','#c85468')+grad('neb','#649cff .31','#7d50c4 0',rad=True)+grad('air','#a3ecff .55','#38c0ff .17','#218cff 0')+grad('rock','#365387','#23194f','#19163b','#070e25')+grad('ring','#8cdaff 0','#ffb9e5 .75','#91cfff .15',x=1,y=0)+'</defs>'
    art+='<rect width="480" height="360" fill="url(#sky)"/><ellipse cx="61" cy="167" rx="248" ry="126" fill="url(#neb)"/>'
    for _ in range(200):
        x,y=r.randrange(480),r.randrange(1,315)
        art+=f'<circle cx="{x}" cy="{y}" r="{r.choice([.45,.5,.6,.7,1.05])}" fill="{r.choice(["#75e6ff","#d7c5ff","#fff4de"])}" opacity="{r.choice([.28,.39,.64,.88])}"/>'
    for x,y in [(44,74),(57,226),(191,96),(420,45),(457,204),(342,174),(82,133),(222,30),(152,201)]:
        art+=f'<path transform="translate({x} {y})" fill="#aadaff" d="M0 -4L.8 -.8 4 0 .8 .8 0 4 -.8 .8 -4 0 -.8 -.8Z"/>'
    art+='''<g transform="translate(377 222) rotate(-19)" opacity=".87">
    <circle r="65" fill="#aae6ef" opacity=".08"/><circle r="59" fill="#bbfaff"/>
    <circle cy="2" r="58" fill="url(#rock)"/>
    <path fill="#8273ae" opacity=".26" d="M-50-27Q-11-43 45-33L50-26Q0-34-54-17ZM-58 1Q0-11 58 1L57 8Q0-4-58 7ZM-47 36Q0 25 47 36L42 41Q0 32-42 41Z"/>
    <path d="M-55-11C-161-10-147 16 0 16S161-10 55-11" fill="none" stroke="url(#ring)" stroke-width="4"/>
    <path d="M-56-14C-188-9-153 22 0 22S188-9 56-14" fill="none" stroke="url(#ring)" stroke-width="1.2"/></g>
    <path d="M0 292Q240 253 480 292V360H0Z" fill="url(#air)" opacity=".38"/>
    <path d="M0 292Q240 253 480 292" fill="none" stroke="#a482c6"/>
    <path fill="#48264c" d="M0 284L20 299 45 288 81 311 124 297 151 314 220 290 251 300 282 288 303 311 332 309 364 298 414 311 480 279V360H0Z"/>'''
    for i,(base,fill) in enumerate([(326,'#27183c'),(346,'#10112e'),(365,'#070a1f')]):
        for x in range(-3,480,11):
            y=base-r.randrange(10,42)
            art+=f'<rect x="{x}" y="{y}" width="{r.randrange(11,19)}" height="70" fill="{fill}"/>'
            if r.random()<.16:
                art+=f'<path d="M{x+5} {y}v-16" stroke="{fill}" stroke-width="2"/><circle cx="{x+5}" cy="{y-16}" r="1" fill="#ff9089"/>'
            for j in range(r.randrange(1,4)):
                art+=f'<rect x="{x+3}" y="{y+j*4+3}" width="{r.choice([2,5])}" height="1" fill="{r.choice(["#ffc39b","#4782ad","#79f7ff"])}" opacity=".58"/>'
    return svg(480,360,art)


def bug(row,frame):
    c,d=[('#ff769b','#c11f61'),('#ffcf5e','#e56330'),('#b798ff','#8240df'),('#66ffe3','#149eba')][row]
    arm=4 if frame else 0
    art='<defs>'+grad('shell','#fff9c8',c,c,d)+'</defs>'
    for trans in ('','translate(40 0) scale(-1 1)'):
        art+=f'<g transform="{trans}">'
        # Hinged antennae, fanned fins, paired forelegs.
        art+=f'<path d="M14 10L9 {3+arm}M10 19L5 20V{28-arm}H8M13 21L11 {26+arm}H15" stroke="{c}" stroke-width="2.6" fill="none"/><circle cx="9" cy="{3+arm}" r="2" fill="#fff5c6"/>'
        wing=[f'M12 13L2 {6+arm} 3 17 11 21Z',f'M11 12L1 {10+arm} 4 19 12 20Z',f'M13 15L6 8 2 {16+arm} 10 20Z',f'M10 12L3 {4+arm} 1 17 10 22Z'][row]
        art+=f'<path d="{wing}" fill="url(#shell)" stroke="#110f2f" stroke-width="1.1"/></g>'
    art+=f'''<path d="M8 20Q6 6 20 6Q34 6 32 20L27 24H13Z" fill="url(#shell)" stroke="#191135" stroke-width="1.25"/>
      <path d="M12 11Q20 5 28 11Q20 9 12 11" fill="white"/>
      <rect x="10" y="13" width="20" height="8" rx="4" fill="#141538"/>
      <path d="M13 15l5 1v3h-4ZM27 15l-5 1v3h4Z" fill="#fafed9"/>
      <path d="M17 24h6l-3 {3+frame*2}Z" fill="{c}"/>'''
    return svg(40,32,art)


def ship():
    return svg(60,36,'<defs>'+grad('armor','#ffffff','#d3f3ff','#728adc')+grad('glass','#a1ffff','#10ccfc','#2165aa')+'</defs>'+'''
    <path d="M9 23L13 35 17 23M43 23L47 35 51 23M23 25L30 36 37 25" fill="#01c9fb"/>
    <path d="M10 23L13 31 16 23M44 23L47 31 50 23M25 23L30 32 35 23" fill="#fff"/>
    <path d="M3 26L6 11 10 17 22 14 30 1 38 14 50 17 54 11 57 26 38 24 34 28 26 28 22 24Z" fill="url(#armor)" stroke="#101d47" stroke-width="2" stroke-linejoin="round"/>
    <path d="M9 22L20 17 16 23H9ZM51 22L40 17 44 23H51Z" fill="#355197"/>
    <path d="M6 10L10 17 4 21ZM54 10L50 17 56 21Z" fill="#ff974a"/>
    <path d="M24 22Q30 -1 36 22Z" fill="url(#glass)" stroke="#24386e" stroke-width="2"/>
    <path d="M27 18L30 12 30 18Z" fill="white"/>
    <path d="M8 25h10M42 25h10M26 26h8" stroke="#6dfffc" stroke-width="2"/>''')


def court():
    art='<defs>'+grad('base','#111d38','#090e24','#19112f',x=1,y=0)+grad('sides','#3ae8ff .65','#5f81cc .25','#ff4d95 .65',x=1,y=0)+grad('sun','#fcffae','#ffa74b','#fd3a86','#b735a2')+'</defs>'
    art+='<rect width="480" height="360" fill="url(#base)"/>'
    r=Random(528)
    for _ in range(84):
        art+=f'<circle cx="{r.randrange(480)}" cy="{r.randrange(34,176)}" r="{r.choice([.5,.8])}" fill="#bfbdfb" opacity=".5"/>'
    art+='<circle cx="240" cy="163" r="58" fill="url(#sun)" opacity=".75"/>'
    for i in range(9):
        art+=f'<rect x="178" y="{137+i*8}" width="124" height="{1+i*.48}" fill="#0b1127"/>'
    for side,color in ((0,'#4cbbfa'),(1,'#fd4fb3')):
        art+=f'<g transform="translate({side*480} 0) scale({1-side*2} 1)">'
        for j in range(2):
            p=[(x,int(192-((255-x)/300)*r.randint(31,85)+j*19)) for x in range(0,241,20)]
            p[-1]=(240,184+j*15)
            path=' '.join(f'{x} {y}' for x,y in p)
            art+=f'<path d="M{path}L240 226H0Z" fill="#151839"/><polyline points="{path}" stroke="{color}" opacity=".68" fill="none"/>'
            for (x,y),(a,b) in zip(p,p[1:]):
                art+=f'<path d="M{x} {y}L{a} {b}L{x+43} 215Z" fill="{color}" opacity=".09"/>'
        for x in range(13,231,7):
            h=r.randint(8,38)*min(1,(245-x)/85)
            art+=f'<rect x="{x}" y="{212-h:.1f}" width="8" height="{h:.1f}" fill="#090e23"/><rect x="{x+1}" y="{214-h:.1f}" width="3" height="1" fill="{color}" opacity=".67"/>'
        art+='</g>'
    art+='<rect y="211" width="480" height="149" fill="#101130"/>'
    for x in range(-570,1051,54):
        art+=f'<path d="M{x} 350L{240+(x-240)*.12:.1f} 211" stroke="#785bce" opacity=".38"/>'
    for y in (212,216,222,230,241,256,277,307,349):
        art+=f'<rect y="{y}" width="480" height="1" fill="url(#sides)"/>'
    art+='<rect y="30" width="480" height="320" fill="#08102a" opacity=".29"/><path d="M240 31V350" stroke="#e5eaff" stroke-dasharray="5 7" opacity=".55" stroke-width="1.5"/>'
    for rot,col in [(0,'#37e4ff'),(1,'#ff5199')]:
        art+=f'<g transform="translate({rot*480} 0) scale({1-rot*2} 1)"><path d="M0 31H190L200 39H220M0 349H190L200 341H220M8 42V338" stroke="{col}" stroke-width="2" fill="none"/>'
        for y in range(56,330,16): art+=f'<path d="M0 {y}h{5 if y%32==24 else 9}" stroke="{col}" opacity=".65"/>'
        for x in range(0,5): art+=f'<path d="M{18+9*x} 36h6l-4 6h-6ZM{18+9*x} 344h6l-4-6h-6Z" fill="{col}" opacity="{.8-.13*x:.2f}"/>'
        art+='</g>'
    return svg(480,360,art)


def paddle(c,mid):
    return svg(18,80,f'<defs>{grad("caps",c,mid,c)}</defs>'+f'''
    <rect x="1" y="1" width="16" height="78" rx="8" fill="url(#caps)" stroke="#f5ffff" stroke-width="1"/>
    <rect x="4" y="5" width="10" height="70" rx="5" fill="#151b41"/>
    <rect x="6" y="9" width="6" height="62" rx="3" fill="{c}"/>
    <path d="M9 14V66" stroke="white" stroke-width="2.5" stroke-linecap="round"/>
    <path d="M3 23H15M3 57H15" stroke="{mid}" stroke-width="2"/>''')


# Compact block writer, using typed Scratch menus for all dropdown reporters.
class Blocks:
    def __init__(self,p,api):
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
    for name,c in [('Laser','#6effef'),('EnemyLaser','#ff607d')]:
        api.costume(t[name],0,svg(12,18,f'<rect x="1" width="10" height="18" rx="5" fill="{c}" opacity=".3"/><rect x="3" y="1" width="6" height="16" rx="3" fill="{c}"/><rect x="5" y="3" width="2" height="12" rx="1" fill="#ffffff"/>'))
    g.actor('Player',[('set','Pilot X',0),('goto',0,-145),('show',)],[
        ('if',('key','left arrow'),[('add','Pilot X',-8)]),('if',('key','right arrow'),[('add','Pilot X',8)]),
        *clamp('Pilot X',-211,211),('goto','Pilot X',-145)])
    # Inactive ships never trigger the loss condition.
    for i in range(20):
        name='Invader'+str(i+1)
        ob=t[name]
        api.costume(ob,0,bug(i//5,0))
        api.addcostume(ob,'Flutter',bug(i//5,1),20,16)
        rays=''.join(f'<path transform="rotate({a} 20 16)" d="M20 1V7" stroke="{("#ffc363" if a%90 else "#f9ffff")}" stroke-width="2.7"/>' for a in range(0,360,45))
        api.addcostume(ob,'Pop',svg(40,32,rays+'<circle cx="20" cy="16" r="6" fill="#fff3a0"/>'),20,16)
        x=('+',ob['x'],'FleetX')
        y=('-',ob['y'],'Drop')
        alive='alive'+str(i+1)
        collision=('and',('=','BulletActive',1),('and',within('Pulse X',x,20),within('Pulse Y',y,18)))
        g.actor(name,[('set',alive,1),('style','invader'),('show',)],[
            ('if',('=',alive,1),[
                ('goto',x,y),
                ('if',('<',('%','Beat',16),8),[('style','invader')],[('style','Flutter')]),
                ('if',collision,[
                    ('set',alive,0),('set','BulletActive',0),('add','Score',10),('sfx','coin'),
                    ('style','Pop'),('if',('=','Score',200),end('WIN')),
                    ('wait',.10),('hide',)],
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
                ('add','Lives',-1),('sfx','hit'),('hide',),('set','EnemyActive',0),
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
    for i,(c,mid,up,down,x) in enumerate([('#43fbff','#009cb9','w','s',-215),('#ff547e','#c80b62','up arrow','down arrow',215)],1):
        name='Paddle'+str(i)
        api.costume(g.targets[name],0,paddle(c,mid))
        pos='Pad '+str(i)
        g.actor(name,[('set',pos,0),('goto',x,0),('show',)],[
            ('if',('key',up),[('add',pos,9)]),('if',('key',down),[('add',pos,-9)]),
            *clamp(pos,-128,108),('goto',x,pos)])
    api.costume(g.targets['Ball'],0,svg(20,20,'<circle cx="10" cy="10" r="10" fill="#ffc338"/><circle cx="10" cy="10" r="8" fill="#fffcc6"/><circle cx="10" cy="9" r="6" fill="#ffffff"/>'))
    def reset(d):
        return [('set','Ball X',0),('set','Ball Y',-10),('goto',0,-10),('set','Pace',6),('set','vx',d*6),
                ('set','vy',('*',3,('-',('*',2,('random',0,1)),1))),('wait',.55)]
    def edge(sign):
        # Reflect at the front face of each paddle. Contact offset determines spin.
        pad='Pad 1' if sign==-1 else 'Pad 2'
        who='P1' if sign==1 else 'P2'
        return [
            ('if',('and',('>',('*',sign,'vx'),0),('and',('>',('*',sign,'Ball X'),196),
                ('and',('<',('*',sign,'Ball X'),209),within('Ball Y',pad,47)))),[
                ('set','Ball X',sign*196),
                ('if',('<','Pace',11),[('add','Pace',.5)]),
                ('set','vx',('*',-sign,'Pace')),('set','vy',('/',('-','Ball Y',pad),6)),('sfx','hit')]),
            ('if',('>',('*',sign,'Ball X'),232),[
                ('add',who,1),
                ('if',('>',who,6),end('WIN' if sign==1 else 'LOSE'),[('goto',0,-10),('sfx','coin'),*reset(sign)])])]
    g.actor('Ball',[('goto',0,-10),('show',),*reset(1)],[
        ('add','Ball X','vx'),('add','Ball Y','vy'),
        ('if',('>','Ball Y',139),[('set','Ball Y',139),('set','vy',('*',-1,'vy')),('sfx','tap')]),
        ('if',('<','Ball Y',-159),[('set','Ball Y',-159),('set','vy',('*',-1,'vy')),('sfx','tap')]),
        *edge(-1),*edge(1),('goto','Ball X','Ball Y')])


def upgrade(n,p,z,api):
    g=Blocks(p,api)
    if n==5:swarm(g,api)
    if n==6:rally(g,api)
