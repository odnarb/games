"""Circuit mazes and garden snake. All logic compiles to editable Scratch blocks."""
import random, collections, copy, math
from xml.sax.saxutils import escape

def svg(w,h,s):return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{s}</svg>'
def rect(x,y,w,h,r,c,extra=''):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{c}" {extra}/>'
def dot(x,y,r,c):return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>'
def line(d,c,w=1):return f'<path d="{d}" stroke-linejoin="round" stroke-linecap="round" fill="none" stroke="{c}" stroke-width="{w}"/>'
def path(d,c):return f'<path d="{d}" fill="{c}"/>'
def gradient(name,a,b):return f'<defs><linearGradient id="{name}" x2="0%" y2="100%"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient></defs>'
def label(x,y,s,size,c,anchor='middle'):
 return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="sans-serif" font-size="{size}" font-weight="bold" fill="{c}">{escape(s)}</text>'

# Small block builder that preserves ownership of connected statements and reporters.
class Script:
 def __init__(self,t,stage,api):
  self.t=t; self.b=t['blocks']={}; self.api=api; self.s=stage; self.tones=[]
 def node(self,op,fields={},**inputs):
  ident=f"m{self.t['name']}_{len(self.b)}"
  b=self.b[ident]=dict(opcode=op,inputs={},fields=fields,next=None,parent=None,shadow=False,topLevel=False)
  for k,v in inputs.items():
   if isinstance(v,list):b['inputs'][k]=v
   elif isinstance(v,str) and v in self.b:
    self.b[v]['parent']=ident
    if self.b[v]['shadow']:b['inputs'][k]=[1,v]
    elif k in ('CONDITION','OPERAND') or k.startswith('SUBSTACK') or op in ('operator_or','operator_and'):b['inputs'][k]=[2,v]
    else:b['inputs'][k]=[3,v,[10,'']]
   else:b['inputs'][k]=[1,[4 if type(v) in (int,float) else 10,str(v)]]
  return ident
 def series(self,*seq):
  for a,b in zip(seq,seq[1:]): self.b[a]['next']=b;self.b[b]['parent']=a
  return seq[0]
 def stack(self,x,y,*seq):
  a=self.series(*seq);self.b[a].update(topLevel=True,x=x,y=y)
 def menu(self,op,key,value):
  n=self.node(op,{key:[value,None]});self.b[n]['shadow']=True;return n
 def field(self,n):
  k=next((i for i,v in self.s['variables'].items() if v[0]==n),None)
  if k is None:k='m_'+n.replace(' ','_');self.s['variables'][k]=[n,0]
  return [n,k]
 def var(self,n):return [3,[12,*self.field(n)],[10,'']]
 def set(self,n,v):return self.node('data_setvariableto',{'VARIABLE':self.field(n)},VALUE=v)
 def add(self,n,v):return self.node('data_changevariableby',{'VARIABLE':self.field(n)},VALUE=v)
 def li(self,n,op,**inputs):
  k=next((i for i,v in self.s['lists'].items() if v[0]==n),None)
  if k is None:k='ms_'+n;self.s['lists'][k]=[n,[]]
  return self.node('data_'+op,{'LIST':[n,k]},**inputs)
 def start(self):return self.node('event_whenbroadcastreceived',{'BROADCAST_OPTION':['START',next(i for i,v in self.s['broadcasts'].items() if v=='START')]})
 def flag(self):return self.node('event_whenflagclicked')
 def eq(self,x,y):return self.node('operator_equals',OPERAND1=x,OPERAND2=y)
 def gt(self,x,y):return self.node('operator_gt',OPERAND1=x,OPERAND2=y)
 def both(self,x,y):return self.node('operator_and',OPERAND1=x,OPERAND2=y)
 def either(self,x,y):return self.node('operator_or',OPERAND1=x,OPERAND2=y)
 def plus(self,x,y):return self.node('operator_add',NUM1=x,NUM2=y)
 def times(self,x,y):return self.node('operator_multiply',NUM1=x,NUM2=y)
 def check(self,test,*seq):return self.node('control_if',CONDITION=test,SUBSTACK=self.series(*seq))
 def until(self,test,*seq):return self.node('control_repeat_until',CONDITION=test,SUBSTACK=self.series(*seq))
 def forever(self,*seq):return self.node('control_forever',SUBSTACK=self.series(*seq))
 def key(self,k):return self.node('sensing_keypressed',KEY_OPTION=self.menu('sensing_keyoptions','KEY_OPTION',k+' arrow'))
 def go(self,x,y):return self.node('motion_gotoxy',X=x,Y=y)
 def show(self):return self.node('looks_show')
 def hide(self):return self.node('looks_hide')
 def wait(self,x):return self.node('control_wait',DURATION=x)
 def switch(self,k):return self.node('looks_switchcostumeto',COSTUME=k)
 def tone(self,a,t):self.tones.append((a,t));return a
 def finish(self):
  for a,t in self.tones:self.api.sound(self.t,a,t)
  for i,b in self.b.items(): assert b['parent'] or b['topLevel'],(self.t['name'],i,b)

DIRECTIONS=[('right',1,0),('left',-1,0),('up',0,-1),('down',0,1)]
def make_maze(seed,min_steps,max_steps):
 # Each edge in the generated spanning tree is bidirectional. Reject short solutions.
 rng=random.Random(seed)
 while True:
  adj=[set() for _ in range(88)]; stack=[77]; seen={77};steps=0
  while stack:
   i=stack[-1]
   if i==10 and not steps:steps=len(stack)-1
   cand=[i+x+11*y for _,x,y in DIRECTIONS if 0<=i%11+x<11 and 0<=i//11+y<8 and i+x+11*y not in seen]
   if not cand:stack.pop();continue
   j=rng.choice(cand);stack.append(j);seen.add(j);adj[i].add(j);adj[j].add(i)
  if min_steps<=steps<=max_steps and 10 not in adj[21] and 78 in adj[77]:return adj,steps

# Soft lights use stacked strokes or transparent gradients so Scratch's SVG
# renderer needs no filters. Finite animation frames are normal costumes.
def ramp(key,*stops,radial=False,origin='50% 50%'):
 tag='radialGradient' if radial else 'linearGradient'
 a,b=origin.split()
 attr=(f'cx="{a}" cy="{b}" r="58%"' if radial else 'x1="0%" x2="0%" y1="0%" y2="100%"')
 values=''.join(f'<stop offset="{round(100*j/(len(stops)-1),2)}%" stop-color="{c.split("/")[0]}" stop-opacity="{c.split("/")[-1] if "/" in c else "1"}"/>' for j,c in enumerate(stops))
 return f'<defs><{tag} id="{key}" {attr}>{values}</{tag}></defs>'
def group(s,move='',alpha=1):
 t=f' transform="{move}"' if move else ''
 return f'<g{t} opacity="{alpha}">{s}</g>'
def oval(x,y,w,h,c):
 return f'<ellipse cx="{x}" cy="{y}" rx="{w}" ry="{h}" fill="{c}"/>'
def star(x,y,r,c):
 return group(path('M0 -1Q.08 -.09 .8 0Q.08 .09 0 1Q-.08 .09 -.8 0Q-.08 -.09 0 -1',c),f'translate({x} {y}) scale({r})')

def maze_wall(index,adj):
 # Draw each segment using identical coordinates to the movement grid.
 shade,metal,tube,lit,core=[('#071444','#1c4b87','#006ff2','#09d7ff','#c9ffff'),
   ('#062638','#157162','#00be94','#3cffbb','#e8ffdd'),
   ('#481330','#982854','#ff442a','#ff9a25','#fff5a2')][index]
 strokes=''; ends=collections.Counter()
 for i,adjacent in enumerate(adj):
  x=20+40*(i%11);y=30+40*(i//11)
  if i%11<10 and i+1 not in adjacent:
   strokes+=f'M{x+40} {y}v40';ends[(x+40,y)]+=1;ends[(x+40,y+40)]+=1
  if i//11<7 and i+11 not in adjacent:
   strokes+=f'M{x} {y+40}h40';ends[(x,y+40)]+=1;ends[(x+40,y+40)]+=1
 strokes+='M20 30H460V350H20Z'
 tag=f'N{index}'
 s=ramp(tag+'pin','#e9fdff','#759bca','#364876','#070f22')
 s+=ramp(tag+'glow',lit,lit+'/.25',tube+'/0',radial=True)
 s+=group(line(strokes,'#010315',14),'translate(0 3.5)',.9)
 s+=group(line(strokes,tube,24),'',.065)+group(line(strokes,tube,18),'',.1)
 s+=line(strokes,'#050b24',13)+group(line(strokes,metal,11),'translate(0 -.5)')
 s+=line(strokes,shade,9.4)+line(strokes,tube,7.2)+group(line(strokes,lit,5),'translate(0 -.65)')
 s+=group(line(strokes,core,2.2),'translate(0 -1.2)')+group(line(strokes,'#ffffff',.8),'translate(0 -1.7)')
 for (x,y),n in sorted(ends.items()):
  if n==2 or x in (20,460) or y in (30,350):continue
  if n==1:
   s+=dot(x,y,15,f'url(#{tag}glow)')+dot(x,y+1,7.8,'#080f26')+dot(x,y-.3,7,f'url(#{tag}pin)')+dot(x,y,5.5,shade)+dot(x,y,4,tube)+dot(x,y,3,lit)+dot(x-.5,y-1,2,core)+dot(x-1.2,y-1.8,1,'#fff')
  else:s+=dot(x,y,11,f'url(#{tag}glow)')+dot(x,y,3.4,core)+star(x,y-.5,6,'#ffffff')
 for x in (20,460):
  for y in (30,350):
   s+=rect(x-6,y-6,12,12,3,f'url(#{tag}pin)')+dot(x,y,4,shade)+line(f'M{x-1.5} {y+1.5}l3 -3',lit,1.4)
 s+=path('M314 6l5 -4h139l7 6v11l-4 3H324l-10 -10Z','#111b36')
 s+=line('M320 2h138l7 6','#3d5379',1)
 for i in range(3):
  x=412+i*16
  s+=path(f'M{x} 8h12l-4 9h-12Z',lit if i<=index else '#314565')
  if i<=index:s+=line(f'M{x} 9h10',core,1)
 s+=label(397,16.5,'SECTOR 0'+str(index+1),11,core,'end')
 return svg(480,360,s)

def maze_field():
 s=ramp('mzDeck','#1b2a4e','#080e21','#05081b')+rect(0,0,480,360,0,'url(#mzDeck)')
 s+=ramp('mzPlate','#243057','#131d3d','#101632')
 s+=ramp('mzPlate2','#1b274c','#121833','#0f1528')
 s+=ramp('mzAura','#fd218d/.54','#ff258c/.15','#fc1186/0',radial=True)
 rng=random.Random(501)
 for i in range(88):
  x=40+40*(i%11);y=50+40*(i//11)
  plate='M-19 -14l5 -5h28l5 5v28l-5 5h-28l-5 -5Z'
  a=path(plate,'#070d1e')+group(path(plate,'url(#mzPlate)' if i%2 else 'url(#mzPlate2)'),'translate(0 -1)')
  a+=line('M-18 -14l4 -4h28l4 4','#354368',.7)+line('M-18 12l5 5h26l5 -5','#243154',.8)
  a+=line('M-16 -10v5m32 13v4','#313c62',1)
  if rng.random()<.28:
   circuit='M-19 -3H-9l5 -5h8M19 2H9l-6 6h-7M-19 1H-7l3 -4h8l3 -4h12'
   a+=group(line(circuit,'#354067',1.2),f'rotate({rng.randrange(4)*90})')
  elif rng.random()<.24:
   for m in range(3):
    a+=line(f'M{-6+4*m} 3l4 -6','#090f27',2.5)+line(f'M{-6+4*m} 4l4 -6','#313957',.7)
  else:a+=path('M0 -2l2 2 -2 2 -2 -2Z','#424c78')
  s+=group(a,f'translate({x} {y})')
 s+=dot(440,50,40,'url(#mzAura)')
 s+=rect(30,320,20,20,5,'#192742')+line('M34 325l6 5 -6 5M42 325l6 5 -6 5','#6884ae',2)
 for side in (0,1):
  g=''
  for j in range(4):
   y=37+j*80
   g+=rect(3,y,6,64,2,'#293864')+rect(3.5,y,5,63,2,'#080d25')
   g+=line(''.join(f'M4 {y+5+6*m}l3 2' for m in range(10)),'#586693',1.25)
   g+=dot(6,y+70,2,'#92477e')+dot(6,y+70,1,'#ffb1d8')
  s+=group(g,'translate(480 0) scale(-1 1)' if side else '')
 s+=line('M115 8h29l6 6h74l5 -5h62l7 7h11M114 12h28l5 6h86l5 -5h46','#436297',1)
 s+=line('M150 14h55M256 9h17','#25aaff',1.3)
 for x in [115,223,284,309]:s+=dot(x,{115:8,223:14,284:13,309:16}[x],1.5,'#61eafa')
 return svg(480,360,s)

def portal(frame=0):
 key='gate'+str(frame)
 s=ramp(key,'#ffe7ff','#ff76cf','#ba24db','#621284','#200c50',radial=True)
 s+=ramp(key+'s','#ff16b8','#ff3b76/.55','#ff3199/0',radial=True)
 s+=dot(20,20,19.8,'url(#'+key+'s)')+dot(20,20,14.8,'#690b6e')+dot(20,20,13.7,'#ff4097')+dot(20,20,12.7,'#fff1ff')+dot(20,20,11.5,'url(#'+key+')')
 for j in range(3):
  s+=group(line('M20 4A16 16 0 0 1 34 12','#ff95da',1.8)+dot(20,4,2,'#fff8da')+path('M20 9Q29 10 30 22Q26 14 20 9','#f573de'),f'rotate({j*120+frame*10} 20 20)')
 pulse=9.6+1.8*math.sin(math.pi*frame/6)
 s+=star(20,20,round(pulse,2),'#fffcad')+star(20,20,round(.76*pulse,2),'#fff')
 return svg(40,40,s)

def robot():
 s=ramp('botShell','#ffffcd','#ffda1c','#ff9b0e','#ec4a11')
 s+=ramp('botGlass','#083475','#101332','#0b1031')
 s+=ramp('botEye','#f4ffff','#62fff9','#1cc7ff')
 s+=oval(11,20,9.5,2,'#070c26')+line('M7 5L5 1.8','#becffb',1.2)+dot(5,1.8,1.8,'#fc7043')+dot(4.5,1.3,.9,'#fff7b4')
 for x in (3,13):
  s+=rect(x,16,6,5,1.5,'#556182')+rect(x+.6,16,4.8,4.5,1.4,'#182139')+line(f'M{x+1.2} 19h3.4','#85f1ff',1)
 s+=rect(0,9,22,6,1.6,'url(#botShell)')+rect(1.5,3.3,19,15,5,'url(#botShell)')+rect(4.2,6.3,15.8,9.8,4,'#fff5a9')+rect(4.5,6.6,15.2,9.1,4,'url(#botGlass)')
 s+=path('M5 11Q5 7 9 7H16L12 10Z','#375a95')+line('M5 5h9','#fffed4',1.1)
 for x in (8,14.5):
  s+=rect(x,8.6,2.8,5.2,1.4,'url(#botEye)')+dot(x+1.2,9.7,.65,'#ffffff')
 s+=line('M2 11v2','#ffe877',.9)+rect(9,17,4,1,.5,'#562b3a')
 return svg(22,22,s)


def maze(p,api):
 st,walls,goal,runner=p['targets']
 api.costume(st,1,maze_field())
 api.costume(goal,0,portal());api.costume(runner,0,robot())
 for i in range(1,12):api.addcostume(goal,'Flux '+str(i),portal(i),20,20)
 g=Script(goal,st,api)
 g.stack(-240,0,g.flag(),g.hide())
 g.stack(100,0,g.start(),g.go(200,130),g.switch(1),g.show(),
    g.until(g.eq(g.var('playing'),0),g.wait(.06),g.node('looks_nextcostume')))
 g.finish()
 for target,x,y in ((goal,200,130),(runner,-200,-150)):
  target.update(x=x,y=y)
  for b in target['blocks'].values():
   if b['opcode']=='motion_gotoxy':b['inputs']={'X':[1,[4,str(x)]],'Y':[1,[4,str(y)]]}
 maps=[make_maze(540,21,25),make_maze(840,31,37),make_maze(990,45,51)]
 for k,(adj,_) in enumerate(maps):
  wallsvg=maze_wall(k,adj)
  if k==0:api.costume(walls,0,wallsvg)
  else:api.addcostume(walls,'Sector '+str(k+1),wallsvg,240,180)
 w=Script(walls,st,api);v=w.var
 w.stack(-180,0,w.flag(),w.hide())
 w.stack(100,0,w.start(),w.switch(1),w.show(),w.forever(w.switch(v('Sector')),w.wait(.03)))
 w.finish()
 r=Script(runner,st,api);v=r.var
 r.stack(-200,0,r.flag(),r.hide())
 moves=[]
 for name,dx,dy in DIRECTIONS:
  stride=dx+11*dy
  codes=[''.join('1' if i+stride in neighbors else '0' for i,neighbors in enumerate(mp)) for mp,_ in maps]
  st['lists']['ms_'+name]=[name,codes]
  permit=r.node('operator_letter_of',LETTER=v('Tile'),STRING=r.li(name,'itemoflist',INDEX=v('Sector')))
  test=r.both(r.both(r.key(name),r.eq(permit,'1')),r.eq(v('Stepped'),0))
  moves.append(r.check(test,r.set('Stepped',1),r.add('Tile',stride),r.add('Moves',1),
    r.node('motion_glidesecstoxy',SECS=.088,X=r.plus(r.node('motion_xposition'),dx*40),Y=r.plus(r.node('motion_yposition'),-dy*40))))
 r.stack(100,0,r.start(),r.set('Sector',1),
  r.node('control_repeat',TIMES=3,SUBSTACK=r.series(
     r.set('Tile',78),r.go(-200,-150),r.show(),
     r.until(r.eq(v('Tile'),11),r.set('Stepped',0),*moves),
     r.tone(r.hide(),'coin'),r.wait(.24),r.check(r.gt(3,v('Sector')),r.add('Sector',1)) )),
  r.tone(r.set('playing',0),'win'))
 r.finish()

def garden():
 # Deep teal pond, checkerboard shallows, dappled sun and a planted bank.
 s=ramp('swWater','#378378','#156566','#0c4759','#113746')+rect(0,0,480,360,0,'#0b3432')
 s+=ramp('swGlow','#fffac2/.27','#b8faac/.08','#91ed7e/0',radial=True)
 s+=ramp('swRay','#fffbba/.23','#cdffad/.08','#8ef8b4/0')
 s+=ramp('swBed','#163641','#114b3a','#06212d')
 s+=ramp('swLeaf','#b3e347','#68ad27','#147846')
 s+=ramp('swLeaf2','#70d36c','#15995c','#066055')
 s+=ramp('swGold','#ffffb9','#ffcf25','#ec7228')
 s+=ramp('swRose','#fff8da','#ff92b2','#f64f87')
 s+=ramp('swPearl','#fffef1','#fff0ab','#fbb264')
 s+=rect(0,0,480,360,0,'url(#swBed)')+rect(5,25,470,310,7,'#040e24')+rect(8,28,464,304,4,'url(#swWater)')
 rng=random.Random(518)
 for y in range(15):
  for x in range(23):
   u=10+20*x;v=30+20*y
   if (x+y)%2:s+=rect(u,v,20,20,0,'#05283d','opacity=".135"')
   if x*y and not x%2 and not y%2:s+=dot(u,v,.9,'#528785')
 for a,b,c in [(35,115,140),(84,30,185),(440,325,95)]:s+=dot(a,b,c,'url(#swGlow)')
 for a,b in [(54,24),(99,9),(128,66),(210,7),(238,23),(312,17)]:
  s+=path(f'M{a} 28h{b}l-149 286h-{int(b*1.25)}Z','url(#swRay)')
 for i in range(102):
  x=rng.randrange(21,460);y=rng.randrange(41,320)
  s+=group(oval(x,y,rng.randrange(1,4),.7,'#bafee3'),'',round(rng.uniform(.09,.3),2))
 for x,y,sc in [(95,84,.74),(366,87,.85),(247,231,.75),(410,286,.55),(34,246,1),(271,136,.4)]:
  s+=group(line('M-22 -5C-52 5 42 13 30 -2M-21 -10Q0 -14 19 -10M-14 0C-14 6 25 4 14 -1M24 10Q33 9 37 6','#92ecce',1.25),f'translate({x} {y}) scale({sc})',.34)
  s+=group(star(x-14,y,3.7,'#e2ffdc')+star(x+19,y+4,2,'#fff8c4'),'',.65)
 # Submerged koi silhouettes are deliberately darker and less saturated than the fruit.
 for x,y,angle,sc in [(328,260,47,.8),(355,234,58,.58),(115,117,218,.68)]:
  fish=path('M-7 1Q-23 -9 -32 -2Q-21 -2 -14 4Q-8 11 -4 9L-3 18Q6 18 8 10Q29 12 36 0Q27 -15 6 -10Q3 -22 -6 -19L-3 -10Q-14 -8 -16 -7Z','#043845')
  fish+=path('M-18 1Q-31 -9 -41 -19Q-45 -2 -29 3Q-39 4 -40 13Q-30 13 -18 1','#043845')+path('M9 -8Q27 -9 32 0Q18 -3 9 -8','#87ba95')
  s+=group(fish,f'translate({x} {y}) rotate({angle}) scale({sc})',.29)
 for x,y,r,a in [(24,65,18,-35),(49,48,11,40),(440,315,14,-75),(457,288,10,33),(453,105,14,140),(26,292,8,-12)]:
  leaf=oval(0,4,18,14,'#114139')+path('M0 0L16 -7A18 14 0 1 0 17 5Z','#4b935c')+line('M-16 -2Q-10 -15 7 -12M0 0L-6 -8M0 0L-12 4','#86b962',1.3)
  s+=group(leaf,f'translate({x} {y}) rotate({a}) scale({round(r/18,2)})',.64)
 s+=rect(9,29,462,302,2,'none','stroke="#d5f490" stroke-width="1.8" opacity=".86"')
 def leaves(x,y,ang,scale,color):
  body=path('M0 1Q-13 -12 -2 -25Q13 -15 0 1','url(#'+color+')')+line('M0 -1Q2 -8 -2 -23M0 -10L-5 -15M0 -6L4 -11','#d7ef76' if color=='swLeaf' else '#77c477',.95)
  return group(body,f'translate({x} {y}) rotate({ang}) scale({scale})')
 def bloom(x,y,r,c):
  petals=''
  for j in range(6):
   petals+=group(path('M0 1C-11 -14 1 -17 4 -11Q7 -7 0 1','url(#'+c+')'),'rotate('+str(j*60)+')')
  petals+=dot(0,0,5,'#c26522')+dot(0,-1,4,'url(#swGold)')+dot(-1,-2.5,1,'#fffacf')
  return group(oval(0,4,14,12,'#083c30')+petals,f'translate({x} {y}) scale({r})')
 for x in range(0,488,11):
  s+=leaves(x,362,rng.randrange(-50,60),rng.choice([.85,1,1.3]),'swLeaf2' if x%3 else 'swLeaf')
  s+=leaves(x+6,368,rng.randrange(-50,50),rng.choice([.9,1.1]),'swLeaf' if x%3 else 'swLeaf2')
 for j in range(0,340,16):
  for x,ang in [(0,51),(480,-43)]:
   s+=leaves(x,j+30,ang+rng.randrange(-33,21),rng.choice([.45,.53,.58]),'swLeaf2' if j%3 else 'swLeaf')
 for x,y,r,c in [(24,345,1.12,'swPearl'),(47,351,.66,'swRose'),(124,349,.78,'swRose'),(195,350,.65,'swPearl'),(273,344,.92,'swPearl'),(294,349,.54,'swRose'),(398,350,.65,'swPearl'),(457,345,1.18,'swRose'),(9,81,.57,'swPearl'),(472,162,.62,'swPearl'),(7,239,.6,'swRose')]:
  s+=bloom(x,y,r,c)
 for x in range(112,302,13):
  s+=leaves(x,-1,rng.randrange(125,226),rng.choice([.78,.98,1.1]),'swLeaf' if x%2 else 'swLeaf2')
 s+=bloom(167,10,.82,'swRose')+bloom(240,5,.6,'swPearl')+bloom(257,12,.76,'swRose')
 s+=label(469,17,'16 APPLES TO WIN',11,'#fcffcb','end')
 s+=star(325,12,6,'#ffdb72')+star(316,16,2.5,'#ffffb3')
 return svg(480,360,s)

def head_svg(blink=False):
 key='eyeShut' if blink else 'eyeOpen'
 s=ramp(key,'#ffff91','#d9fb37','#76cb1b','#289946')
 s+=rect(.6,1,19.2,19,7.8,'#122925')+rect(.2,.2,19.3,18.7,8,'url(#'+key+')')
 s+=line('M3 6q0 -3 5 -4M2.5 8v1','#ffffbd',1.4)+path('M2 12L6 10 4 14Z','#65af1e')
 for y in (5.2,14):
  if blink:s+=line(f'M11 {y-2.7}q2 2.5 0 5.4','#07342d',1.7)
  else:
   s+=dot(11,y+.3,4.35,'#387533')+dot(11,y,4.25,'#fffeed')+dot(12,y,3.1,'#173e4b')+dot(12.2,y-.35,2.65,'#0b182c')+dot(13,y-1.4,1.15,'white')+dot(11.6,y+1,.58,'#87ddea')
  s+=dot(6.3,y,.92,'#ff8761')
 s+=dot(17.4,7.8,.8,'#397637')+dot(17.4,11.6,.8,'#397637')
 return svg(20,20,s)

def apple_svg(frame=0):
 key='orchard'+str(frame)
 s=ramp(key,'#fff7a2','#ff9a56','#ff3b36','#e31644','#990b41',radial=True,origin='36% 31%')
 s+=oval(11,19,8,2.7,'#113638')+line('M11 8Q10 2 16 1.5','#ffc66c',2.25)
 s+=path('M11 6Q4 8 2 1Q9 -1 11 6','#bdfa44')+line('M4 2L10 5','#69ba32',1)
 s+=path('M11 5.8C20 1 24 12 18 19Q15 22.2 11 20.6Q6 22 3 18C-2 10 3 2 11 5.8Z','url(#'+key+')')
 s+=line('M3 8Q5 4 10 6Q13 6.3 15 5Q19 5 20 9','#ffbf84',1.1)+line('M5 12Q5 9 8 8.5','#ffffce',1.8)+dot(6,15,1,'#ffca8a')+line('M18.8 14q-1 4 -4 4.5','#ff706d',1.5)
 s+=star(17,6,[3.1,5.6,3,1.1,.3][frame],'#ffffed')
 return svg(22,22,s)

def segment(i):
 colors=[('#eeff64','#97eb26','#249a37'),('#ceff43','#5fe82d','#198c40'),('#8bff48','#3ef958','#17884b'),('#72ff8d','#21ed91','#06836b'),('#42ffce','#2bdcbe','#037980')]
 top,mid,base=colors[min((i-1)//4,4)]
 k='emerald'+str(i)
 s=ramp(k,'#fcffa7',top,mid,base,'#124933')
 s+=rect(.3,.3,19.4,19.7,6,'#0c332b')+rect(.5,.25,19,18.4,6,'url(#'+k+')')
 s+=path('M1 11L4 4 10 9 16 4 19 11 10 17Z',base)+path('M1 10L4 4 10 10 16 4 19 10 10 15Z',mid)
 s+=path('M4 4L10 2 16 4 10 10Z',top)+path('M10 11L16 5 14 12 10 15Z',base)+path('M10 10L15 5 14 10 10 13Z',top)
 s+=line('M2.8 6Q4 1 10 2','#fffdb6',1.5)+dot(13,2.5,.9,'#ffffdb')+line('M5 14L10 17 15 14',base,1)
 return svg(20,20,s)

def snek(p,api):
 st,head,*bodies,apple=p['targets']
 api.costume(st,1,garden());api.costume(head,0,head_svg());api.costume(apple,0,apple_svg())
 api.addcostume(head,'Wink',head_svg(True),10,10)
 for i in range(1,5):api.addcostume(apple,'Glint '+str(i),apple_svg(i),11,11)
 head['rotationStyle']='all around' 
 for i,t in enumerate(bodies,1):
  api.costume(t,0,segment(i))
  b=Script(t,st,api)
  b.stack(-240,0,b.flag(),b.hide())
  b.stack(100,0,b.start(),b.forever(
     b.node('control_if_else',CONDITION=b.gt(b.var('Len'),i-1),SUBSTACK=b.series(
       b.go(b.li('HX','itemoflist',INDEX=i),b.li('HY','itemoflist',INDEX=i)),b.show()),SUBSTACK2=b.hide())))
  b.finish()
 a=Script(apple,st,api)
 a.stack(-240,0,a.flag(),a.hide())
 a.stack(100,0,a.start(),a.forever(a.go(a.var('Fruit X'),a.var('Fruit Y')),a.show()))
 a.stack(530,0,a.start(),a.switch(1),a.until(a.eq(a.var('playing'),0),
    a.node('control_repeat',TIMES=4,SUBSTACK=a.series(a.wait(.07),a.node('looks_nextcostume'))),
    a.wait(.65),a.switch(1)))
 a.finish()
 h=Script(head,st,api);v=h.var
 def cell(x,y):return h.plus(h.times(1000,x),y)
 def x():return h.node('motion_xposition')
 def y():return h.node('motion_yposition')
 def rand(extent):return h.times(20,h.node('operator_random',FROM=-extent,TO=extent))
 def ate():return h.both(h.eq(v('Fruit X'),x()),h.eq(v('Fruit Y'),y()))
 def close(v):return h.node('operator_mathop',{'OPERATOR':['abs',None]},NUM=v)
 def last(n):return h.li(n,'deleteoflist',INDEX='last')
 def insert(n,k):return h.li(n,'insertatlist',INDEX=1,ITEM=k)
 def collide(k):return h.li('Occupied','listcontainsitem',ITEM=k)
 def neg(k):return h.node('operator_not',OPERAND=k)
 def end(soundstate):
  return [h.tone(h.set('Outcome',soundstate),'win' if soundstate==1 else 'lose'),h.set('playing',0),h.node('control_stop',{'STOP_OPTION':['this script',None]})]
 h.stack(-300,-200,h.flag(),h.hide())
 for i,(name,dx,dy) in enumerate(DIRECTIONS):
  allow=h.eq(v('dx' if dx else 'dy'),0)
  h.stack(-450,i*350,h.node('event_whenkeypressed',{'KEY_OPTION':[name+' arrow',None]}),
    h.check(h.both(h.eq(v('Can turn'),1),allow),
      h.set('Can turn',0),h.set('dx',dx*20),h.set('dy',dy*-20),h.set('Facing',[90,-90,0,180][i])))
 fill=[]
 for i in range(1,5):
  for n,k in [('HX',-100-i*20),('HY',0),('Occupied',(-100-i*20)*1000)]:fill.append(h.li(n,'addtolist',ITEM=k))
 h.stack(100,0,h.start(),
   h.set('Outcome',0),h.set('Len',4),h.set('dx',20),h.set('dy',0),h.set('Facing',90),h.set('Can turn',1),
   h.set('Fruit X',100),h.set('Fruit Y',0),h.set('Beat',.126),
   *[h.li(n,'deletealloflist') for n in ['HX','HY','Occupied']],*fill,
   h.go(-100,0),h.node('motion_pointindirection',DIRECTION=90),h.show(),
   h.forever(h.wait(v('Beat')),insert('HX',x()),insert('HY',y()),insert('Occupied',cell(x(),y())),
     h.node('motion_pointindirection',DIRECTION=v('Facing')),
     h.node('motion_changexby',DX=v('dx')),h.node('motion_changeyby',DY=v('dy')),h.set('Can turn',1),
     h.check(neg(ate()),last('HX'),last('HY'),last('Occupied')),
     h.check(h.either(h.either(h.gt(close(x()),220),h.gt(close(y()),140)),collide(cell(x(),y()))),*end(2)),
     h.check(ate(),h.add('Len',1),h.add('Score',10),h.add('Beat',-.004),
       h.check(h.eq(v('Score'),160),*end(1)),
       h.tone(h.set('Fruit X',x()),'coin'),
       h.until(neg(h.either(ate(),collide(cell(v('Fruit X'),v('Fruit Y'))))),h.set('Fruit X',rand(11)),h.set('Fruit Y',rand(7))))))
 h.stack(860,0,h.start(),h.switch(1),h.until(h.eq(v('playing'),0),
   h.wait(2.2),h.switch(2),h.wait(.074),h.switch(1)))
 h.finish()

def panel(p,n,api):
 st=p['targets'][0]
 t=copy.deepcopy(p['targets'][-1])
 t.update(name='Results',costumes=[],sounds=[],blocks={},layerOrder=len(p['targets']),x=0,y=0,direction=90,rotationStyle="don't rotate",visible=False)
 for i,title in enumerate(['MAZE CLEARED'] if n==1 else ['GARDEN CLEARED','CRASH!']):
  c='#b4f776' if i==0 else '#ff8569'
  s=rect(0,0,264,106,16,'#070f21')+rect(3,3,258,100,14,'#122035',f'stroke="{c}" stroke-width="2"')
  s+=label(132,29,('ALL THREE SECTORS' if n==1 else ('16 APPLES' if i==0 else 'TRY AGAIN')),11,c)
  s+=label(132,60,title,24,'#f8fbff')+label(132,86,'SPACE TO PLAY AGAIN',12,c)
  api.addcostume(t,title,svg(264,106,s),132,53)
 k=Script(t,st,api)
 k.stack(-220,0,k.flag(),k.hide())
 k.stack(100,0,k.start(),k.hide(),k.node('control_wait_until',CONDITION=k.eq(k.var('playing'),0)),
   k.switch(1 if n==1 else k.var('Outcome')),k.show())
 k.finish();p['targets'].append(t)

def upgrade(n,p,z,api):
 (maze if n==1 else snek)(p,api)
 panel(p,n,api)
