"""Native Scratch stages, game art and logic for the two puzzles."""
from copy import deepcopy
from itertools import count
import random

def svg(w,h,body):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{body}</svg>'
def r(x,y,w,h,c,rad=0,a=1):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rad}" fill="{c}" opacity="{a}"/>'
def circle(x,y,rad,c,a=1):
    return f'<circle cx="{x}" cy="{y}" r="{rad}" fill="{c}" opacity="{a}"/>'
def path(d,c,a=1):
    return f'<path d="{d}" fill="{c}" opacity="{a}"/>'
def line(d,c,w=1,a=1):
    return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" opacity="{a}" stroke-linejoin="round" stroke-linecap="round"/>'
def txt(x,y,t,s,c='#ffffff'):
    return f'<text x="{x}" y="{y}" fill="{c}" font-family="Arial, sans-serif" font-size="{s}" text-anchor="middle" font-weight="bold">{t}</text>'
def grad(name,*colors):
    stops=''.join(f'<stop offset="{j/(len(colors)-1):.3f}" stop-color="{c}"/>' for j,c in enumerate(colors))
    return f'<defs><linearGradient id="{name}" x1="0" x2="0" y1="0" y2="1">{stops}</linearGradient></defs>'

def ocean():
    rng=random.Random(9)
    a=grad('sea','#1a8791','#104663','#092a4d','#061934')+r(0,0,480,360,'url(#sea)')
    for i in range(15):
        x=rng.randint(-80,600)
        a+=path(f'M{x} 0l-180 315L{x+30} 0Z','#c1ffed',.042)
    for y in range(5,23,6):
        a+=line('M-2 '+str(y)+' q'+ ' '.join(f'12 {-k} 24 0 12 {k} 24 0' for k in [rng.randint(3,8) for _ in range(11)]),'#b2ffee',1,.17)
    for x,y in [(26,62),(55,84),(439,213),(452,222),(61,68),(24,201),(441,77)]:
        a+=path(f'M{x} {y}q9 -7 18 0q-9 7 -18 0l-6 -4v8z','#002c41',.43)
    for _ in range(95):
        x,y=rng.randrange(480),rng.randrange(360)
        a+=circle(x,y,rng.choice([1,1,2,3]),'#9bfdf3',.24)
    for x in range(0,480,11):
        h=rng.randint(25,93)
        a+=line(f'M{x} 357q6 -20 -1 -40t9 -{h//2}m-8 19l-10 -12m9 32q10 -8 13 -20',rng.choice(['#0b4353','#0e5460','#12606a']),4,.8)
    for _ in range(85):
        x=rng.randrange(480)
        a+=circle(x,rng.randrange(322,360),rng.randint(9,26),rng.choice(['#0a253c','#051c37','#09263f']))
    for x,sign in [(43,1),(432,-1)]:
        a+=f'<g transform="translate({x} 326) scale({sign} 1)">'+line('M0 0l-5 -21 7 -12 -4 -16M-5 -21l-15 -5 -3 -12M2 -33l10 -5 3 -11M-19 -26v-16M-5 -21l19 -1 7 -10','#f6806d',5)+line('M0 0l-5 -21 7 -12 -4 -16','#ffb881',1.3)+'</g>'
    a+=r(81,21,318,318,'#051529',11)+r(84,24,312,312,'#4aa6a3',9)+r(86,26,308,308,'#051d31',8)
    for x in (87,393):
        for y in (27,333):
            a+=circle(x,y,3,'#b5fff4')+circle(x,y,1.5,'#123854')
    a+=txt(300,16,'S O N A R    /    6   M I N E S',10,'#d1fff4')
    a+=txt(240,354,'CLICK  Reveal       •       Hover + F  Flag or unflag',11,'#e9fffd')
    for side in [44,436]:
        for i in range(3):
            a+=f'<circle cx="{side}" cy="143" r="{11+i*9}" fill="none" stroke="#6ee8df" stroke-width="1.1" opacity=".38"/>'
        a+=line(f'M{side-31} 143h62M{side} 112v62','#52e4da',1,.5)
        a+=path(f'M{side} 143l24 -16a29 29 0 0 1 4 12z','#80fcce',.35)+circle(side+13,137,3,'#aaffda')
    return svg(480,360,a)

def tile(style):
    if style in ('hidden','flag'):
        a=grad('glass','#50d7cf','#2189a1')+r(0,1,48,47,'#0a526a',7)+r(0,0,48,43,'#a5fff3',7)+r(1,2,46,41,'url(#glass)',6)
        a+=path('M2 7Q2 2 7 2H42L6 37H2Z','#cdfff3',.11)+line('M6 12V8Q6 6 9 6H15','#c5fffa',2,.87)
        if style=='flag':
            a+=line('M13 36H34M17 36V8','#092c4a',4)+path('M18 8L40 16L18 25Z','#ff5663')+path('M18 8L40 16L18 14Z','#ffba74')+circle(17,8,2,'#fff3af')
        else:
            a+=circle(24,23,6,'#065574',.35)+circle(24,23,3.5,'#5fe1d9',.55)
    elif style=='mine':
        a=r(0,0,48,48,'#ac3856',7)+r(2,2,44,44,'#ff7065',6)+circle(24,24,12,'#160f32')+line('M24 8V40M8 24H40M12 12L36 36M36 12L12 36','#160f32',4)+circle(20,19,3.6,'#ffcca0')
    else:
        i=int(style)
        a=r(0,0,48,48,'#10334b',6)+r(1,1,46,46,'#0a283f',6)
        if i:
            a+=txt(24,35,i,31,['','#6be8ff','#77f7af','#ffd372','#ff858a','#d6a7ff','#ebfaff'][i])
        else:a+=circle(24,24,2,'#19435a')
    return svg(48,48,a)

def sunset():
    rng=random.Random(204)
    a=grad('sky','#1c1453','#683e9d','#f25d8b','#ffac74','#713272')+r(0,0,480,360,'url(#sky)')
    for _ in range(95):
        x,y=rng.randrange(480),rng.randrange(177)
        a+=circle(x,y,rng.choice([.6,.9,1.25]),'#fff6cd',rng.choice([.45,.68,.95]))
    for i in range(5):a+=circle(410,186,43+6*i,'#ffd278',.067)
    a+=grad('sundisk','#fffbc2','#ffb75a')+circle(410,186,42,'url(#sundisk)')
    for j in range(6): a+=r(366,185+j*6,88,1+j*.38,'#f07a8e')
    for j in range(30):a+=r(rng.randrange(480),rng.randrange(110,217),rng.randrange(6,66),rng.choice([1,2]),'#ffdf9f',1,.3)
    for j,c in enumerate(['#bb4d83','#7a3778','#4d2c69']):
        d='M0 360'+''.join(f'L{x} {rng.randrange(177+j*25,237+j*20)}' for x in range(0,501,25))+'V360Z'
        a+=path(d,c)
    for color,lo in [('#472265',219),('#251651',244),('#110f38',268)]:
        for x in range(-4,480,19):
            y=rng.randrange(lo,lo+64)
            a+=r(x,y,20,360-y,color)+r(x+4,y-4,11,5,color)
            if rng.random()<.25:a+=r(x+5,y-19,1,20,color)+circle(x+5,y-20,1.2,'#ff9fa4')
            for u in [3,9,15]:
                for j in range(y+5,353,8):
                    if rng.random()<.33:a+=r(x+u,j,2.5,4,rng.choice(['#ffac80','#cc8dff','#62f1ef']),0,.83)
    a+=r(132,12,216,336,'#1b1240',7)+r(135,15,210,330,'#b490fc',5)+r(137,17,206,326,'#3c236a',4)
    a+=grad('well','#0c102d','#17163c')+r(140,20,200,320,'url(#well)')
    for i in range(11):a+=r(140+20*i,20,1,320,'#8376b7',0,.19)
    for i in range(17):a+=r(140,20+i*20,200,1,'#8376b7',0,.19)
    for y in range(40,340,40):
        for x in [135,341]:a+=r(x,y,4,10,'#93fff6',2)
    a+=r(364,32,100,91,'#1b1240',9)+r(370,59,88,57,'#0d1133',6)+txt(414,51,'N E X T',12,'#fff1a0')
    a+=r(12,55,105,116,'#20174a',8,.94)
    for j,(t,k) in enumerate([('MOVE','←   →'),('TURN','UP'),('DROP','DOWN')]):
        y=82+31*j
        a+=r(20,y-15,43,21,'#604494',4)+txt(41,y,k,11,'#ffe6a8')+txt(86,y,t,11,'#d5d2ff')
    a+=txt(240,358,'S T A C K     S H I F T',9,'#fff5fa')
    return svg(480,360,a)

PAL=[('#edafff','#ac64f3','#5932bb'),('#fff7a0','#ffc342','#e38229'),('#aeffff','#3bdfed','#247bc9'),('#b7ffb5','#4bea94','#069c77'),('#ffaeab','#ff6588','#bb2854'),('#9abaff','#5b85ff','#3d46b3'),('#ffdaa1','#ff9846','#e64937')]
def jewel(i):
    a,b,c=PAL[i]
    return r(.5,.5,19,19,c,3)+r(.5,.5,19,15,a,3)+r(1.5,2.5,17,14,b,2)+path('M2 15L16 3H4Q2 3 2 5Z',a,.5)+line('M4 7V5H9','#ffffff',1,.8)+line('M16 11V14H13',c,1,.6)

# Emit regular, editable Scratch blocks. Operands are copied per use.
def op(code,inputs=None,fields=None,**meta):
    return dict(opcode=code,inputs=inputs or {},fields=fields or {},**meta)
def logic(kind,a,b):
    return op('operator_'+kind,{'OPERAND1':a,'OPERAND2':b})
def eq(a,b):return logic('equals',a,b)
def both(a,b):return logic('and',a,b)
def either(a,b):return logic('or',a,b)
def assign(v,val,d=False):
    return op('data_changevariableby' if d else 'data_setvariableto',{'VALUE':val},{'VARIABLE':v[1:]})
def iff(cond,yes,no=None):
    return op('control_if_else' if no else 'control_if',dict(CONDITION=cond,SUBSTACK=yes,**({'SUBSTACK2':no} if no else {})))
def switch(which):
    return op('looks_switchcostumeto',{'COSTUME':which})
def rnd(hi,lo=1):
    return op('operator_random',{'FROM':lo,'TO':hi})
def item(lst,index):
    return op('data_itemoflist',{'INDEX':index},{'LIST':lst})
def ctx(s):
    v={name:[12,name,k] for k,(name,_) in s['variables'].items()}
    bc={name:[name,k] for k,name in s['broadcasts'].items()}
    lists={name:[name,k] for k,(name,_) in s['lists'].items()}
    return v,bc,lists
def event(bc):
    return op('event_whenbroadcastreceived',fields={'BROADCAST_OPTION':bc})
def send(bc,wait=False):
    return op('event_broadcastandwait' if wait else 'event_broadcast', {'BROADCAST_INPUT':[11,*bc]})
class Scripts:
    def __init__(self,t):
        self.t=t
        self.b=t['blocks']
        self.keys=count()
        self.col=0
    def put(self,model,parent=None,top=False):
        k=f"puz_{self.t['name']}_{next(self.keys)}"
        b=self.b[k]=dict(next=None,parent=parent,topLevel=top,shadow=False,**model)
        b['inputs']={}
        if top:
            b.update(x=self.col*840,y=24)
            self.col+=1
        for name,val in model['inputs'].items():
            if name.startswith('SUBSTACK'):b['inputs'][name]=[2,self.chain(val,k)]
            elif isinstance(val,(int,float)):b['inputs'][name]=[1,[4,str(val)]]
            elif isinstance(val,str):b['inputs'][name]=[1,[10,val]]
            elif isinstance(val,list) and val[0]==11:b['inputs'][name]=[1,val]
            else:
                node=self.put(val,k) if isinstance(val,dict) else val
                if name=='CONDITION' or model['opcode'] in ['operator_and','operator_or']:b['inputs'][name]=[2,node]
                elif name=='TOUCHINGOBJECTMENU':
                    b['inputs'][name]=[1,node]
                    self.b[node]['shadow']=True
                elif name=='COSTUME':
                    menu=self.put(op('looks_costume',fields={'COSTUME':[self.t['costumes'][0]['name'],None]}),k)
                    self.b[menu]['shadow']=True
                    b['inputs'][name]=[3,node,menu]
                else:b['inputs'][name]=[3,node,[10,'']]
        return k
    def chain(self,models,parent=None):
        prev=parent
        for i,m in enumerate(models):
            key=self.put(m,prev,not prev)
            if not i:head=key
            else:self.b[prev]['next']=key
            prev=key
        return head
    def after(self,id,*models):
        k=self.b[id]['next']
        new=self.chain(models,id)
        self.b[id]['next']=new
        while self.b[new]['next']:new=self.b[new]['next']
        self.b[new]['next']=k
        if k:self.b[k]['parent']=new
        return new
    def warp(self,first,last,name,offset):
        m=dict(tagName='mutation',children=[],proccode=name,argumentids='[]',warp='true')
        df=self.put(op('procedures_definition'),top=True)
        self.b[df].update(x=offset,y=-890)
        proto=self.put(op('procedures_prototype',mutation={**m,'argumentnames':'[]','argumentdefaults':'[]'}),df)
        self.b[proto]['shadow']=True
        self.b[df].update(inputs={'custom_block':[1,proto]},next=first)
        old=self.b[first]['parent']
        new=self.put(op('procedures_call',mutation=m),old)
        self.b[old]['next']=new
        self.b[first]['parent']=df
        nxt=self.b[last]['next']
        self.b[last]['next']=None
        self.b[new]['next']=nxt
        if nxt:self.b[nxt]['parent']=new

def vicinity(i):
    return {j for j in range(36) if i!=j and abs(i//6-j//6)<=1 and abs(i%6-j%6)<=1}
def fields():
    # Save boards that a player can solve using only elementary forced moves.
    rng=random.Random(8403)
    near=[vicinity(i) for i in range(36)]
    boards=[]
    for variant in range(12):
        for i in range(36):
            while True:
                mines=set(rng.sample(sorted(set(range(36))-{i}-near[i]),6))
                clues=[len(ns&mines) if j not in mines else 9 for j,ns in enumerate(near)]
                encoded=''.join(map(str,clues))
                if encoded in boards:continue
                opened={i}
                flagged=set()
                while True:
                    before=(len(opened),len(flagged))
                    for j in tuple(opened):
                        left=near[j]-opened-flagged
                        need=clues[j]-len(near[j]&flagged)
                        if need==0:opened.update(left)
                        elif len(left)==need:flagged.update(left)
                    if before==(len(opened),len(flagged)):break
                if len(opened)==30 and any(clues[j] and not any(clues[k]==0 for k in near[j]) for j in opened):
                    boards.append(encoded)
                    break
    return boards

def mines(p,api):
    stage=p['targets'][0]
    api.costume(stage,1,ocean())
    stage['variables'].update(sonar=['Field',''],wave=['Expanding',0],busy=['Sweeping',0])
    stage['lists']['boards']=['Charts',fields()]
    stage['broadcasts'].update(scan='Scan',expand='Open region')
    v,bc,ls=ctx(stage)
    live=v['playing']
    board=v['Field']
    busy=v['Sweeping']
    expanding=v['Expanding']
    left=v['Safe Left']
    stage_script=Scripts(stage)
    start=next(k for k,b in stage['blocks'].items() if b['opcode']=='data_showvariable')
    stage_script.after(start,assign(board,''),assign(busy,0))
    expander=stage_script.chain([event(bc['Open region']),
        op('control_repeat_until',{'CONDITION':eq(expanding,0),'SUBSTACK':[assign(expanding,0),send(bc['Scan'],True)]}),
        iff(eq(left,0),[assign(live,0),send(bc['WIN'])]),assign(busy,0)])
    stage['blocks'][expander].update(x=620,y=70)
    api.sound(stage,expander,'tap')
    for i,t in enumerate(p['targets'][1:37]):
        t['costumes']=t['costumes'][:2]
        for j,name in enumerate(['hidden','flag']):api.costume(t,j,tile(name))
        for name in ['mine',*range(7)]:
            api.addcostume(t,'mine' if name=='mine' else 'open'+str(name),tile(name),24,24)
        t['blocks']={}
        ts=Scripts(t)
        cell=v['cell'+str(i+1)]
        clue=op('operator_letter_of',{'LETTER':i+1,'STRING':board})
        layout=op('operator_add',{'NUM1':i+1,'NUM2':op('operator_multiply',{'NUM1':rnd(11,0),'NUM2':36})})
        ts.chain([op('event_whenflagclicked'),op('looks_hide')])
        ts.chain([event(bc['START']),assign(cell,0),switch(1),op('motion_gotoxy',{'X':t['x'],'Y':t['y']}),op('looks_show')])
        reveal=[assign(cell,1),switch(op('operator_add',{'NUM1':4,'NUM2':clue})),assign(left,-1,True),iff(eq(clue,0),[assign(cell,3),assign(expanding,1)])]
        states=[eq(v[f'cell{j+1}'],3) for j in sorted(vicinity(i))]
        while len(states)>1:states=[either(states[j],states[j+1]) if j+1<len(states) else states[j] for j in range(0,len(states),2)]
        ts.chain([event(bc['Scan']),iff(both(eq(cell,0),states[0]),reveal)])
        can=both(eq(live,1),eq(busy,0))
        ts.chain([op('event_whenthisspriteclicked'),iff(both(can,eq(cell,0)),[
            assign(busy,1),iff(eq(board,''),[assign(board,item(ls['Charts'],layout))]),
            iff(eq(clue,9),[assign(live,0),assign(busy,0),send(bc['LOSE'])],[
                assign(expanding,0),*reveal,send(bc['Open region'])])])])
        hover=op('sensing_touchingobject',{'TOUCHINGOBJECTMENU':op('sensing_touchingobjectmenu',fields={'TOUCHINGOBJECTMENU':['_mouse_',None]})})
        ts.chain([op('event_whenkeypressed',fields={'KEY_OPTION':['f',None]}),iff(both(can,hover),[iff(eq(cell,0),[assign(cell,2),switch(2)],[iff(eq(cell,2),[assign(cell,0),switch(1)])])])])
        ts.chain([event(bc['LOSE']),iff(eq(clue,9),[switch(3)])])
        ts.chain([event(bc['WIN']),iff(eq(clue,9),[switch(2)])])
        for key,b in list(t['blocks'].items()):
            if b['opcode']=='looks_switchcostumeto':
                dest=b['inputs']['COSTUME'][1]
                if dest==[4,'2'] and t['blocks'][b['parent']]['opcode']=='data_setvariableto':
                    api.sound(t,key,'coin')

def stack(p,api):
    stage,game=p['targets'][:2]
    api.costume(stage,1,sunset())
    stage['variables']['upcoming']=['Next shape',1]
    stage['broadcasts']['placed']='Refresh board'
    v,bc,ls=ctx(stage)
    sc=Scripts(game)
    b=sc.b
    keys={int(k.split('_')[1]):k for k in b}
    # Save the shape number in each settled cell so all seven colors survive a line clear.
    for idx,block in b.items():
        if block['opcode']=='operator_equals':
            ref=block['inputs']['OPERAND1'][1]
            if isinstance(ref,str) and b[ref]['fields'].get('LIST')==ls['Board']:
                block['opcode']='operator_gt'
                block['inputs']['OPERAND2']=[1,[4,'0']]
    for n in [288,306,324,342]:b[keys[n]]['inputs']['ITEM']=[3,v['Type'],[10,'']]
    nextv=v['Next shape']
    sc.after(keys[41],assign(nextv,rnd(7)),send(bc['Refresh board']))
    del b[keys[401]]
    b[keys[400]]['inputs']['VALUE']=[3,nextv,[10,'']]
    sc.after(keys[404],assign(nextv,rnd(7)),send(bc['Refresh board']))
    # Avoid a 160-frame startup and a several-second pause per lock in Scratch.
    sc.warp(keys[34],keys[35],'Reset grid',-450)
    sc.warp(keys[360],keys[361],'Clear completed rows',180)
    sc.after(keys[342],assign(v['Score'],4,True))
    api.sound(game,keys[342],'tap')
    api.sound(game,keys[398],'coin')
    # Each position updates once on spawn or lock, instead of 160 permanent polling loops.
    tilelist=[svg(20,20,jewel(j)) for j in range(7)]
    for t in p['targets'][2:166]:
        api.costume(t,0,tilelist[0])
        for j in range(1,7):api.addcostume(t,'shade'+str(j+1),tilelist[j],10,10)
        if t['name'].startswith('Cell'):
            t['blocks']={}
            cell=Scripts(t)
            val=item(ls['Board'],int(t['name'][4:]))
            cell.chain([op('event_whenflagclicked'),op('looks_hide')])
            cell.chain([event(bc['Refresh board']),iff(logic('gt',val,0),[switch(val),op('looks_show')],[op('looks_hide')])])
        else:
            act=Scripts(t)
            for key,block in list(act.b.items()):
                if block['opcode']=='looks_show':
                    act.after(key,switch(v['Type']))
                if block['opcode']=='looks_sayforsecs':
                    act.b[block['parent']]['next']=None
                    del act.b[key]
            act.chain([event(bc['Refresh board']),switch(v['Type'])])
    new=deepcopy(p['targets'][-1])
    new.update(name='Up next',x=174,y=93,costumes=[],blocks={},sounds=[],layerOrder=max(t['layerOrder'] for t in p['targets'])+1)
    p['targets'].append(new)
    ox,oy=[stage['lists'][ls[a][1]][1] for a in ['OX','OY']]
    for i in range(7):
        pieces=list(zip(ox[16*i:16*i+4],oy[16*i:16*i+4]))
        w,h=(max(axis)+1 for axis in zip(*pieces))
        art=''.join(f'<g transform="translate({40-8*w+16*x} {24-8*h+16*(h-1-y)}) scale(.8)">{jewel(i)}</g>' for x,y in pieces)
        api.addcostume(new,'shape'+str(i+1),svg(80,48,art),40,24)
    preview=Scripts(new)
    preview.chain([op('event_whenflagclicked'),op('looks_hide')])
    preview.chain([event(bc['Refresh board']),switch(nextv),op('looks_show')])
    preview.chain([event(bc['LOSE']),op('looks_hide')])

def upgrade(n,p,z,api):
    if n==3:mines(p,api)
    if n==4:stack(p,api)
