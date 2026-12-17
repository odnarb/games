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

def maze_wall(index,adj):
 dark,mid,bright=[('#175895','#4bb8fb','#a6f5ff'),('#096a62','#13bc97','#b0ffcc'),('#af4025','#ff9244','#fff8a7')][index]
 strokes=''; ends=collections.Counter()
 for i,adjacent in enumerate(adj):
  x=20+40*(i%11);y=30+40*(i//11)
  if i%11<10 and i+1 not in adjacent:
   strokes+=f'M{x+40} {y}v40';ends[(x+40,y)]+=1;ends[(x+40,y+40)]+=1
  if i//11<7 and i+11 not in adjacent:
   strokes+=f'M{x} {y+40}h40';ends[(x,y+40)]+=1;ends[(x+40,y+40)]+=1
 strokes+='M20 30H460V350H20Z'
 s='<g transform="translate(0,3)">'+line(strokes,'#07091c',12)+'</g>'
 s+=line(strokes,dark,10)+line(strokes,mid,6)+line(strokes,bright,2)
 for (x,y),n in ends.items():
  if n!=1 or x in (20,460) or y in (30,350):continue
  s+=dot(x,y,6,dark)+dot(x,y,4,bright)+dot(x,y,2,dark)
 for i in range(3):
  x=410+i*17
  s+=rect(x,10,13,7,2,bright if i<=index else '#394365')
 s+=label(396,18,'SECTOR 0'+str(index+1),11,bright,'end')
 return svg(480,360,s)

def maze_field():
 s=gradient('floor','#111c38','#191731')+rect(0,0,480,360,0,'url(#floor)')
 rng=random.Random(501)
 for i in range(88):
  x=40+40*(i%11);y=50+40*(i//11)
  s+=rect(x-19,y-19,38,38,5,'#1c2947' if i%2==0 else '#192644')
  if rng.random()<.3:
   s+=line(f'M{x-10} {y+8}l6 -6h8l6 -6','#2b405c',1.5)+dot(x-10,y+8,2,'#345571')+dot(x+10,y-4,2,'#345571')
  else:s+=rect(x-1.5,y-1.5,3,3,1,'#394b68')
 for x in (9,471):
  for y in range(38,350,12):
   s+=line(f'M{x-1} {y}l3 3','#384564',2)
 s+=dot(40,330,16,'#2b435b')+line('M35 325l6 5 -6 5M43 325l6 5 -6 5','#75aeaa',2)
 return svg(480,360,s)

def portal():
 s=dot(20,20,17,'#672453')+dot(20,20,15,'#fe51bc')+dot(20,20,12,'#9b2356')+dot(20,20,10,'#541741')
 s+=line('M20 7Q32 8 33 20M20 33Q8 32 7 20','#ffd8f1',2)
 s+=path('M20 10L23 17 30 20 23 23 20 30 17 23 10 20 17 17Z','#ffedd6')
 return svg(40,40,s)

def robot():
 return svg(22,22,rect(1,5,20,15,6,'#fc8727')+rect(1,3,20,14,6,'#ffde49')+rect(3,4,15,2,1,'#ffffbc')+rect(5,7,15,9,4,'#201936')+rect(8,9,3,5,1.5,'#fff')+rect(15,9,3,5,1.5,'#fff')+rect(4,18,5,3,1,'#ffeab0')+rect(13,18,5,3,1,'#ffeab0'))

def maze(p,api):
 st,walls,goal,runner=p['targets']
 api.costume(st,1,maze_field())
 api.costume(goal,0,portal());api.costume(runner,0,robot())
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
 s=gradient('pond','#183f40','#103537')+rect(0,0,480,360,0,'#0a2427')
 s+=rect(5,25,470,310,6,'#327456')+rect(7,27,466,306,5,'#a8c473')+rect(9,29,462,302,3,'url(#pond)')
 rng=random.Random(808)
 for y in range(15):
  for x in range(23):
   u=10+20*x;v=30+20*y
   if (x+y)%2:s+=rect(u,v,20,20,1,'#194444')
   if rng.random()<.09:
    s+=line(f'M{u+10} {v+13}l-3 -3m3 3v-6m0 6l3 -4','#276054',1.4)
   if x*y and not x%2 and not y%2:s+=dot(u,v,1,'#32806a')
 for i in range(41):
  x=i*12
  s+=line(f'M{x} 359l7 -14 12 -4','#1b593f',2)
  s+=path(f'M{x} 350q-9 -1 -10 -11q11 -1 10 11M{x+6} 356q2 -13 15 -14q-1 13 -15 14',rng.choice(('#236345','#3a7f48','#296e43')))
  if i%5==1:
   for a in range(5):
    t=math.pi*2*a/5
    s+=dot(round(x+math.sin(t)*5,1),round(348+math.cos(t)*5,1),3.5,'#ffb797' if i%2 else '#fff1cb')
   s+=dot(x,348,3,'#ffad38')
 for i in range(4):
  x=125+i*18
  s+=path(f'M{x} 18q-13 -1 -13 -11q12 -1 13 11M{x} 18q1 -9 11 -10q-1 9 -11 10','#4c9b58')
 s+=label(468,17,'16 APPLES TO WIN',11,'#d6f78f','end')
 s+=line('M332 9h8m-4 -4v8m-18 1h4m-2 -2v4','#f7af66',1.5)
 return svg(480,360,s)

def head_svg():
 return svg(20,20,rect(.5,.5,19,19,8,'#4eb160')+rect(.5,.5,18.5,17,7,'#ccf25a')+rect(2,5,2,7,1,'#fbffac')+
    dot(11,5.3,4,'white')+dot(11,14.6,4,'white')+dot(12.3,5.5,2.5,'#132c37')+dot(12.3,14.5,2.5,'#132c37')+dot(13,4.6,.85,'white')+dot(13,13.7,.85,'white')+dot(17.3,8,.9,'#36673b')+dot(17.3,12,.9,'#36673b'))

def apple_svg():
 return svg(22,22,path('M11 8Q10 1 16 .8L17 3Q13 4 13 8Z','#ffe9a7')+path('M11 6Q3 7 3 1Q10 0 11 6','#a7f158')+
  path('M11 6C19 2 23 11 18 18Q15 22 11 20Q6 22 3 17C-1 10 3 2 11 6','#e32550')+
  path('M11 6C17 3 20 9 17 13Q15 17 8 17C0 16 0 3 11 6','#ff5650')+
  line('M5 12q-.7 -3 3 -4','#fff9c0',2)+dot(6,15,1,'#ffc067'))

def segment(i):
 hues=['#bce854','#98e458','#72db60','#52d976','#3ac88c','#2ac6a7']
 c=hues[min((i-1)//3,len(hues)-1)]
 return svg(20,20,rect(.5,.5,19,19,6,'#197356')+rect(.5,.5,19,16.4,6,c)+rect(3,2,9,2,1,'#e3ff97')+
    path('M10 6l5 4 -5 4 -5 -4Z','#4fad66' if i<=9 else '#209379'))

def snek(p,api):
 st,head,*bodies,apple=p['targets']
 api.costume(st,1,garden());api.costume(head,0,head_svg());api.costume(apple,0,apple_svg())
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
