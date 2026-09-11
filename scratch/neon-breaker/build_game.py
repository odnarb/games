"""Generate a self-contained Scratch 3 project using native, editable blocks."""
from pathlib import Path
import hashlib, json, zipfile
ROOT = Path(__file__).resolve().parent
ART = ROOT / 'artwork'
ART.mkdir(exist_ok=True)
assets = {}
def svg_asset(name, svg, cx, cy):
    data = svg.encode()
    digest = hashlib.md5(data).hexdigest()
    assets[digest + '.svg'] = data
    (ART / (name + '.svg')).write_bytes(data)
    return dict(assetId=digest, name=name, bitmapResolution=1, md5ext=digest+'.svg', dataFormat='svg', rotationCenterX=cx, rotationCenterY=cy)
def svg(w,h,body):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{body}</svg>'
back = svg_asset('arena', svg(480,360,'''
<rect width="480" height="360" fill="#0b1026"/>
<path d="M8 46H472V354H8Z" fill="#111b38" stroke="#31476b" stroke-width="2"/>
<path d="M8 315H472" stroke="#233659" stroke-dasharray="4 6"/>
<text x="240" y="22" fill="#82fff0" font-family="sans-serif" font-size="13" font-weight="bold" text-anchor="middle">NEON BREAKER / 8 LEVEL CHALLENGE</text>
<text x="240" y="348" fill="#afc3e2" font-family="sans-serif" font-size="10" text-anchor="middle">MOUSE or LEFT / RIGHT  •  SPACE to launch  •  Green flag to restart</text>
'''),240,180)
paddle = svg_asset('paddle',svg(100,16,'<rect x="1" y="1" width="98" height="14" rx="7" fill="#50e7de" stroke="#c8fffb" stroke-width="2"/><rect x="18" y="4" width="64" height="3" rx="1.5" fill="#efffff"/>'),50,8)
ball = svg_asset('ball',svg(14,14,'<circle cx="7" cy="7" r="6" fill="#ffffff" stroke="#88f5ff" stroke-width="2"/>'),7,7)
bricks=[]
for hp,color in [(1,'#55dccd'),(2,'#ffbf66'),(3,'#ff779f')]:
    marks=''.join(f'<rect x="{22 + i*5 - (hp-1)*2.5}" y="7" width="3" height="3" rx="1" fill="#ffffff"/>' for i in range(hp))
    bricks.append(svg_asset(f'brick-{hp}-hit',svg(54,18,f'<rect x="1" y="1" width="52" height="16" rx="4" fill="{color}"/><path d="M6 3H48" stroke="#ffffff" stroke-opacity=".5" stroke-width="2"/>{marks}'),27,9))
def panel(name,title,sub,color):
    return svg_asset(name,svg(370,86,f'<rect x="1" y="1" width="368" height="84" rx="14" fill="#0b1026" stroke="{color}" stroke-width="2"/><text x="185" y="36" fill="{color}" font-family="sans-serif" font-size="22" font-weight="bold" text-anchor="middle">{title}</text><text x="185" y="61" fill="#dce7ff" font-family="sans-serif" font-size="12" text-anchor="middle">{sub}</text>'),185,43)
cards=[panel('launch','READY? PRESS SPACE','Move with mouse or arrow keys. Keep the ball alive.','#82fff0'),panel('victory','ALL 8 LEVELS CLEARED!','You beat Neon Breaker. Green flag to play again.','#82fff0'),panel('game-over','GAME OVER','Try again! Click the green flag to restart.','#ff779f')]
V = {name:'v_'+name.replace(' ','_') for name in ['Level','Score','Lives','Bricks','Status','Ball X','Ball Y','VX','VY','Speed','Paddle X','Paddle Width','Rows','Armor','Hit','Max Levels']}
B = {x:'msg_'+x for x in ['build','clear','serve','tick']}
class Target:
    def __init__(self,name,costumes,stage=False,locals=()):
        self.local={x:'local_'+name+'_'+x for x in locals}
        self.blocks={}; self.n=0
        self.data=dict(isStage=stage,name=name,variables=({i:[n,8 if n=='Max Levels' else 0] for n,i in V.items()} if stage else {i:[n,0] for n,i in self.local.items()}),lists={},broadcasts=({i:n for n,i in B.items()} if stage else {}),blocks=self.blocks,comments={},currentCostume=0,costumes=costumes,sounds=[],volume=100,layerOrder=0 if stage else len(targets),tempo=60,videoTransparency=50,videoState='on',textToSpeechLanguage=None) if stage else dict(isStage=False,name=name,variables={i:[n,0] for n,i in self.local.items()},lists={},broadcasts={},blocks=self.blocks,comments={},currentCostume=0,costumes=costumes,sounds=[],volume=100,layerOrder=len(targets),visible=False,x=0,y=0,size=100,direction=90,draggable=False,rotationStyle="don't rotate")
        targets.append(self.data)
    def id(self):
        self.n+=1; return self.data['name'].replace(' ','_')+'_'+str(self.n)
    def varid(self,n): return self.local.get(n,V.get(n))
    def inp(self,v,parent):
        if isinstance(v,tuple) and v[0]=='var': return [3,[12,v[1],self.varid(v[1])],[10,'']]
        if isinstance(v,tuple) and v[0]=='expr':
            self.blocks[v[1]]['parent']=parent; return [2,v[1]]
        return [1,[10,str(v)]]
    def block(self,op,inputs=None,fields=None):
        i=self.id(); self.blocks[i]=dict(opcode=op,next=None,parent=None,inputs={},fields=fields or {},shadow=False,topLevel=False)
        self.blocks[i]['inputs']={k:self.inp(v,i) for k,v in (inputs or {}).items()}; return i
    def expr(self,op,**inputs): return ('expr',self.block(op,inputs))
    def chain(self,items,parent=None):
        for j,i in enumerate(items):
            self.blocks[i]['parent']=parent if j==0 else items[j-1]
            self.blocks[i]['next']=items[j+1] if j+1<len(items) else None
        return items[0] if items else None
    def control(self,op,body,inputs=None,other=None):
        i=self.block(op,inputs)
        if body: self.blocks[i]['inputs']['SUBSTACK']=[2,self.chain(body,i)]
        if other: self.blocks[i]['inputs']['SUBSTACK2']=[2,self.chain(other,i)]
        return i
    def iff(self,cond,body,other=None): return self.control('control_if_else' if other else 'control_if',body,{'CONDITION':cond},other)
    def set(self,n,v): return self.block('data_setvariableto',{'VALUE':v},{'VARIABLE':[n,self.varid(n)]})
    def change(self,n,v): return self.block('data_changevariableby',{'VALUE':v},{'VARIABLE':[n,self.varid(n)]})
    def hat(self,op,body,fields=None,x=30,y=30):
        i=self.block(op,fields=fields); self.blocks[i].update(topLevel=True,x=x,y=y)
        if body: self.blocks[i]['next']=self.chain(body,i)
    def msg(self,n):
        i=self.block('event_broadcastandwait')
        self.blocks[i]['inputs']['BROADCAST_INPUT']=[1,[11,n,B[n]]]
        return i
    def menu(self,op,key,val,ident=None):
        i=self.block(op,fields={key:[val,ident]}); self.blocks[i]['shadow']=True; return i
    def recv(self,n,body,x=30,y=30): self.hat('event_whenbroadcastreceived',body,{'BROADCAST_OPTION':[n,B[n]]},x,y)
    def key(self,n): return self.expr('sensing_keypressed',KEY_OPTION=('expr',self.menu('sensing_keyoptions','KEY_OPTION',n)))
    def goto(self,x,y): return self.block('motion_gotoxy',{'X':x,'Y':y})
    def wait(self,s): return self.block('control_wait',{'DURATION':s})
    def costume(self,n): return self.block('looks_switchcostumeto',{'COSTUME':('expr',self.menu('looks_costume','COSTUME',n))})
    def forever(self,body): return self.control('control_forever',body)
    def repeat(self,n,body): return self.control('control_repeat',body,{'TIMES':n})
    def op(self,op,a,b):
        fields={'add':('NUM1','NUM2'),'subtract':('NUM1','NUM2'),'multiply':('NUM1','NUM2'),'divide':('NUM1','NUM2'),'lt':('OPERAND1','OPERAND2'),'gt':('OPERAND1','OPERAND2'),'equals':('OPERAND1','OPERAND2'),'and':('OPERAND1','OPERAND2'),'or':('OPERAND1','OPERAND2')}
        ka,kb=fields[op]; return self.expr('operator_'+op,**{ka:a,kb:b})
    def math(self,f,a):
        return ('expr',self.block('operator_mathop',{'NUM':a},{'OPERATOR':[f,None]}))
    def plain(self,op): return self.block(op)
    def comment(self,text):
        self.data['comments']['guide']=dict(blockId=None,x=650,y=30,width=350,height=240,minimized=False,text=text)
def v(n): return ('var',n)
targets=[]
s=Target('Stage',[back],True)
def setup():
    return [s.set('Status','build'),s.msg('clear'),s.set('Rows',s.op('add',3,s.math('floor',s.op('divide',v('Level'),2)))),s.set('Armor',s.op('add',1,s.math('floor',s.op('divide',s.op('subtract',v('Level'),1),3)))),s.set('Speed',s.op('add',4,s.op('multiply',s.op('subtract',v('Level'),1),0.55))),s.set('Paddle Width',s.op('subtract',100,s.op('multiply',s.op('subtract',v('Level'),1),5))),s.set('Bricks',0),s.msg('build'),s.msg('serve')]
s.hat('event_whenflagclicked',[s.set('Max Levels',8),s.set('Score',0),s.set('Lives',3),s.set('Level',1)]+setup()+[s.forever([s.iff(s.op('and',s.op('equals',v('Bricks'),0),s.op('equals',v('Status'),'play')),[s.iff(s.op('equals',v('Level'),v('Max Levels')),[s.set('Status','won')],[s.change('Level',1),s.change('Score',100),s.iff(s.op('lt',v('Lives'),5),[s.change('Lives',1)])]+setup())])])])
s.comment('NEON BREAKER — 8 levels. Stage owns progression. Each cleared level grants 100 points and one life, capped at 5. Rows, armor, speed, and paddle width scale with Level. Max Levels is reset to 8 on the green flag. Broadcasts serialize collision checks, so a single substep damages at most one brick.')
p=Target('Paddle',[paddle],locals=['Last mouse'])
mouse=lambda:p.expr('sensing_mousex')
xpos=lambda:p.expr('motion_xposition')
bound=lambda:p.op('subtract',232,p.op('divide',v('Paddle Width'),2))
p.hat('event_whenflagclicked',[p.goto(0,-150),p.plain('looks_show'),p.set('Last mouse',mouse()),p.forever([p.block('looks_setsizeto',{'SIZE':v('Paddle Width')}),p.iff(p.key('left arrow'),[p.block('motion_changexby',{'DX':-9})],[p.iff(p.key('right arrow'),[p.block('motion_changexby',{'DX':9})],[p.iff(p.expr('operator_not',OPERAND=p.op('equals',mouse(),v('Last mouse'))),[p.block('motion_setx',{'X':mouse()})])])]),p.set('Last mouse',mouse()),p.iff(p.op('gt',xpos(),bound()),[p.block('motion_setx',{'X':bound()})]),p.iff(p.op('lt',xpos(),p.op('multiply',-1,bound())),[p.block('motion_setx',{'X':p.op('multiply',-1,bound())})]),p.set('Paddle X',xpos())])])
p.comment('Mouse movement updates the paddle only when the mouse moves, so arrow controls can be used without fighting a stationary cursor. Paddle Width is both its size percentage and its logical width (the artwork is 100px wide).')
b=Target('Ball',[ball])
b.recv('serve',[b.set('Ball X',v('Paddle X')),b.set('Ball Y',-134),b.set('VX',b.op('multiply',v('Speed'),0.42)),b.set('VY',v('Speed')),b.goto(v('Ball X'),v('Ball Y')),b.set('Status','serve'),b.plain('looks_show')],x=30,y=700)
# Two small movement substeps keep the ball from skipping 18px bricks.
step=[b.change('Ball X',b.op('divide',v('VX'),2)),b.change('Ball Y',b.op('divide',v('VY'),2)),b.iff(b.op('gt',v('Ball X'),232),[b.set('Ball X',232),b.set('VX',b.op('multiply',-1,b.math('abs',v('VX'))))]),b.iff(b.op('lt',v('Ball X'),-232),[b.set('Ball X',-232),b.set('VX',b.math('abs',v('VX')))]),b.iff(b.op('gt',v('Ball Y'),127),[b.set('Ball Y',127),b.set('VY',b.op('multiply',-1,b.math('abs',v('VY'))))]),b.iff(b.op('and',b.op('lt',v('VY'),0),b.op('and',b.op('lt',v('Ball Y'),-135),b.op('and',b.op('gt',v('Ball Y'),-160),b.op('lt',b.math('abs',b.op('subtract',v('Ball X'),v('Paddle X'))),b.op('add',b.op('divide',v('Paddle Width'),2),6))))),[b.set('Ball Y',-135),b.set('VX',b.op('multiply',b.op('divide',b.op('subtract',v('Ball X'),v('Paddle X')),b.op('divide',v('Paddle Width'),2)),b.op('multiply',v('Speed'),0.8))),b.iff(b.op('lt',b.math('abs',v('VX')),0.7),[b.set('VX',0.7)]),b.set('VY',v('Speed'))]),b.set('Hit',0),b.msg('tick'),b.goto(v('Ball X'),v('Ball Y')),b.iff(b.op('lt',v('Ball Y'),-181),[b.change('Lives',-1),b.iff(b.op('gt',v('Lives'),0),[b.msg('serve')],[b.set('Status','over'),b.plain('looks_hide')])])]
b.hat('event_whenflagclicked',[b.forever([b.iff(b.op('equals',v('Status'),'serve'),[b.set('Ball X',v('Paddle X')),b.set('Ball Y',-134),b.goto(v('Ball X'),v('Ball Y')),b.iff(b.key('space'),[b.set('Status','play')])]),b.iff(b.op('equals',v('Status'),'play'),[b.repeat(2,[b.iff(b.op('equals',v('Status'),'play'),step)])]),b.iff(b.op('or',b.op('equals',v('Status'),'won'),b.op('equals',v('Status'),'over')),[b.plain('looks_hide')])])])
b.comment('Global Ball X/Y are the physics coordinates. Each frame uses two substeps; tick waits for brick collision checks. Paddle contact changes horizontal velocity based on hit offset. Only downward-moving balls can bounce on the paddle.')
r=Target('Brick',bricks,locals=['Clone','Column','Row','HP'])
r.hat('event_whenflagclicked',[r.set('Clone',0),r.plain('looks_hide')])
r.recv('clear',[r.plain('control_delete_this_clone')],x=450,y=30)
clone=r.block('control_create_clone_of',{'CLONE_OPTION':('expr',r.menu('control_create_clone_of_menu','CLONE_OPTION','_myself_'))})
r.recv('build',[r.set('Row',0),r.repeat(v('Rows'),[r.set('Column',0),r.repeat(7,[r.goto(r.op('add',-186,r.op('multiply',v('Column'),62)),r.op('subtract',94,r.op('multiply',v('Row'),24))),r.set('HP',v('Armor')),r.set('Clone',1),clone,r.set('Clone',0),r.change('Bricks',1),r.change('Column',1)]),r.change('Row',1)])],x=30,y=180)
r.hat('control_start_as_clone',[r.block('looks_switchcostumeto',{'COSTUME':v('HP')}),r.plain('looks_show')],x=450,y=150)
collision=r.op('and',r.op('equals',v('Clone'),1),r.op('and',r.op('equals',v('Hit'),0),r.op('and',r.op('lt',r.math('abs',r.op('subtract',v('Ball X'),r.expr('motion_xposition'))),33),r.op('lt',r.math('abs',r.op('subtract',v('Ball Y'),r.expr('motion_yposition'))),15))))
r.recv('tick',[r.iff(collision,[r.set('Hit',1),r.iff(r.op('gt',v('VY'),0),[r.set('Ball Y',r.op('subtract',r.expr('motion_yposition'),15))],[r.set('Ball Y',r.op('add',r.expr('motion_yposition'),15))]),r.set('VY',r.op('multiply',v('VY'),-1)),r.change('HP',-1),r.change('Score',10),r.iff(r.op('equals',v('HP'),0),[r.change('Bricks',-1),r.change('Score',25),r.plain('control_delete_this_clone')],[r.block('looks_switchcostumeto',{'COSTUME':v('HP')})])])],x=850,y=30)
r.comment('Build creates 7 columns and 3–7 rows. Each clone inherits HP (1–3) and position. Pips show remaining hits. Collision separates the ball from the brick before reversing vertical velocity, avoiding repeated damage while overlapping. The hidden original never collides.')
u=Target('Messages',cards)
u.hat('event_whenflagclicked',[u.forever([u.iff(u.op('equals',v('Status'),'serve'),[u.goto(0,-94),u.costume('launch'),u.plain('looks_show')],[u.iff(u.op('equals',v('Status'),'won'),[u.goto(0,-40),u.costume('victory'),u.plain('looks_show')],[u.iff(u.op('equals',v('Status'),'over'),[u.goto(0,-40),u.costume('game-over'),u.plain('looks_show')],[u.plain('looks_hide')])])])])])
monitors=[]
for name,x in [('Level',12),('Score',167),('Lives',342)]:
    monitors.append(dict(id=V[name],mode='default',opcode='data_variable',params={'VARIABLE':name},spriteName=None,value=0,width=0,height=0,x=x,y=26,visible=True,sliderMin=0,sliderMax=100,isDiscrete=True))
project=dict(targets=targets,monitors=monitors,extensions=[],meta={'semver':'3.0.0','vm':'0.2.0','agent':'Neon Breaker generator'})
(ROOT/'project.json').write_text(json.dumps(project,indent=2))
with zipfile.ZipFile(ROOT/'Neon Breaker.sb3','w',zipfile.ZIP_DEFLATED) as z:
    z.writestr('project.json',json.dumps(project,separators=(',',':')))
    for name,data in assets.items(): z.writestr(name,data)
with zipfile.ZipFile(ROOT/'Neon Breaker Artwork.zip','w',zipfile.ZIP_DEFLATED) as z:
    for path in sorted(ART.glob('*.svg')): z.write(path,path.name)
print(f'Built {len(targets)} targets, {sum(len(t["blocks"]) for t in targets)} native blocks, {len(assets)} SVG assets.')
