"""Vector scenery and round mechanics for Road Hopper and Sky Shield."""
from copy import deepcopy
from random import Random

def svg(w,h,s):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{s}</svg>'
def rect(x,y,w,h,c,r=0,o=1):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{c}" opacity="{o}"/>'
def dot(x,y,r,c,o=1):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" opacity="{o}"/>'
def path(d,c='none',stroke='none',width=1,o=1):
    return f'<path d="{d}" fill="{c}" stroke="{stroke}" stroke-width="{width}" opacity="{o}"/>'
def gradient(id,*colors):
    return f'<linearGradient id="{id}" x1="0%" x2="0%" y1="0%" y2="100%">'+''.join(f'<stop offset="{int(100*i/(len(colors)-1))}%" stop-color="{c}"/>' for i,c in enumerate(colors))+'</linearGradient>'
def txt(x,y,s,sz,c):
    return f'<text x="{x}" y="{y}" text-anchor="middle" font-family="sans-serif" font-weight="bold" font-size="{sz}" fill="{c}">{s}</text>'

def parkway():
    rng=Random(924)
    s='<defs>'+gradient('lawn','#156054','#41af68','#82d775')+gradient('asphalt','#233451','#344965','#273752')+'</defs>'
    s+=rect(0,0,480,360,'#20644e')
    for y in (0,301):
        s+=rect(0,y,480,59,'url(#lawn)')
        for x in range(-20,481,84):
            s+=path(f'M{x} {y}h39l-25 59h-39Z','#baf873',o=.13)
        for i in range(62):
            x=rng.randrange(480); yy=y+rng.randint(2,53)
            s+=path(f'M{x} {yy}l-2 -4 4 2 3 -4 -1 6Z',rng.choice(('#b7ed89','#1d8c5b')),o=.7)
    for x,y in [(0,337),(27,349),(45,340),(63,352),(86,355),(128,364),(161,358),(462,342),(480,330),(433,349),(404,356),(391,339),(367,356),(340,360),(307,363),(1,24),(22,10),(38,4),(440,2),(472,15),(453,6)]:
        r=rng.randint(10,21)
        s+=dot(x,y+4,r+2,'#103a43',.5)+dot(x,y,r,'#0c5a48')+dot(x-1,y-4,r-2,'#218556')+dot(x+1,y-7,r-5,'#55b758')+dot(x-3,y-10,4,'#9fdb59')
        for i in range(3):
            s+=dot(x+rng.randint(-10,10),y+rng.randint(-6,4),2,rng.choice(('#ffed80','#fff','#ff9165')))
    s+=rect(0,0,480,26,'#0e343b',0,.93)
    s+=txt(388,18,'5 CROSSINGS',12,'#e5ffc1')
    for k in range(3):s+=path(f'M{294+k*9} 9l4 5 -4 5h4l4 -5 -4 -5Z','#aff674')
    for k in range(60):
        s+=rect(k*8,27,8,7,('#faffd9','#274353')[k%2])+rect(k*8,34,8,7,('#274353','#faffd9')[k%2])
    s+=rect(0,46,480,258,'#19253e')
    for row in range(6):
        y=49+42*row
        s+=rect(0,y,480,42,'url(#asphalt)')
        for track in (8,30):
            s+=rect(0,y+track,480,5,'#101c38',1,.13)
        for i in range(14):
            s+=rect(rng.randrange(470),y+rng.randint(3,38),rng.randint(3,14),1,'#bcc7d8',.4,.09)
        for x in (32,234,434):
            flip=-1 if row%2==0 else 1
            s+=f'<g transform="translate({x},{y+21}) scale({flip},1)">'+path('M-10 -3H0V-8L12 0 0 8V3H-10Z','#c7d4ec',o=.25)+'</g>'
        if row:
            for x in range(4,480,34):
                s+=rect(x,y-1,18,2,'#b4c8db',1,.83)
    for y in (173,177):s+=rect(0,y,480,2,'#ffd76e')
    for y in (44,301):
        for i in range(24):
            s+=rect(i*20,y,20,5,('#ec6a51','#fff0c5')[i%2])
            s+=rect(i*20,y+3.5,20,1.5,'#132538',0,.35)
    for x in (180,293):
        for k in (0,7):s+=path(f'M{x} {332-k}l6 -5 6 5','none','#e6ffc3',3)
    return svg(480,360,s)

def auto(index):
    bright,middle,low=[('#fff2a4','#faae2b','#a64427'),('#ffd3c7','#f65748','#96264c'),('#bcf9ff','#2fabef','#273d9d'),('#fbd5ff','#ad7df3','#633689'),('#d6ffdb','#3bd8ab','#157585'),('#fff5ee','#ffe7c8','#a88591')][index-1]
    s='<defs>'+gradient('lacquer',bright,middle,middle,low)+gradient('glass','#335675','#0c1832','#1d365c')+'</defs>'
    for x in (8,45):
        for y in (4,31):
            s+=rect(x,y,12,7,'#0f192c',2)
    s+=rect(1,6,62,31,'#142137',8)+rect(2,6,60,29,'url(#lacquer)',7)
    s+=path('M5 12H58M6 30H56','none',bright,1,.55)
    s+=rect(3,12,3,6,'#ff5355',1)+rect(3,24,3,6,'#ff5355',1)
    if index in (2,5):
        s+=rect(6,8,31,25,low,4)+rect(5,7,31,24,bright,4)
        for y in (12,17,22,27):s+=rect(8,y,24,1.4,middle,.7)
        s+=path('M42 8L51 10Q56 19 51 31L42 33Q48 18 42 8Z','url(#glass)')+path('M38 9h6M38 32h6','none','#23344c',2)
    else:
        s+=path('M13 11Q30 4 47 11Q55 21 47 31Q30 37 13 31Q7 21 13 11Z','url(#glass)')
        s+=path('M14 11L29 9 17 18 12 18ZM41 9L47 12 36 23 35 17Z','#7dc8e7',o=.62)
        s+=rect(18,10,22,22,'url(#lacquer)',5)+rect(19,11,19,18,middle,5)
        s+=rect(23,12,12,1.2,bright,.5)
        if index==1:s+=rect(26,15,6,12,'#283047',1)+rect(27,17,4,8,'#fff2b2',1)
        if index==6:s+=rect(27,11,6,20,'#1d3353',2)+rect(27,11,6,8,'#4389ff',2)+rect(27,22,6,9,'#ff454e',2)
    for y in (10,25):
        s+=rect(57,y,4,7,'#fffbc6',2)+rect(58,y+1,2,5,'#ffffff',1)
    s+=rect(60,18,2.5,6,'#23334b',1)
    return svg(64,42,s.replace('lacquer','lacquer'+str(index)).replace('glass','glass'+str(index)))

def frog():
    s=dot(22,25,17,'#12283a',.4)
    for flip in [1,-1]:
        s+=f'<g transform="translate(22 0) scale({flip} 1)">'+path('M7 27Q18 20 19 30L16 34L19 39L10 37Z','#85dc38','#102f37',2)+path('M11 22L17 18L20 20L17 25Z','#ccf55c','#102f37',2)+'</g>'
    s+=dot(22,26,13,'#113539')+dot(22,25,11,'#72db3d')+dot(22,27,8,'#ebffa3')
    s+=rect(5,9,34,20,'#132e3b',10)+rect(6.5,10,31,17,'#a5ed46',9)
    for x in (13,31):
        s+=dot(x,12,8,'#132e3b')+dot(x,12,6.6,'#e9ff95')+dot(x,12,5.3,'#ffffff')+dot(x,11,3.7,'#101e37')+dot(x+1,10,1.2,'#ffffff')
        s+=rect(x-2,20,5,2.6,'#ff8375',1)
    s+=path('M18 20Q22 25 26 20','none','#174534',1.9)
    return svg(44,44,s)

def city():
    rng=Random(1984)
    s='<defs>'+gradient('night','#050d2d','#202760','#734082','#e37998','#ffd290')+gradient('giant','#ffddb4','#e581ac','#8354aa','#3a377b')+gradient('horizon','#192959','#121931')+'</defs>'
    s+=rect(0,0,480,360,'url(#night)')
    for i in range(170):
        x=rng.randrange(480);y=rng.randrange(270)
        s+=dot(x,y,rng.choice((.4,.6,1)),'#f6fcff',rng.choice((.28,.47,.8)))
        if i%21==0:s+=path(f'M{x-3} {y}h6m-3 -3v6','none','#c2eeff',.8)
    s+=dot(353,107,53,'#ffc4bd',.07)+dot(353,107,47,'#ffdcaf',.11)+dot(353,107,44,'url(#giant)')
    s+=path('M312 94Q350 106 389 82L393 90Q355 116 311 101Z','#fff0e0',o=.2)
    s+=path('M311 114Q354 124 396 102L396 108Q350 129 313 122Z','#dca8df',o=.25)
    s+=path('M322 132Q366 142 396 111A44 44 0 0 1 322 132Z','#1e2469',o=.38)
    s+=path('M310 113C240 152 441 91 393 91L391 88C458 86 214 163 311 110Z','#ffe6cd',o=.85)
    s+=dot(275,94,8,'#ca9fe3')+dot(277,96,6,'#6b568e')
    for x,y in [(52,207),(270,187),(432,223),(93,237),(175,199),(339,204)]:
        s+=path(f'M{x-65} {y}l28 -2 12 -5 19 2 11 -2 15 5 34 2Z','#f9aeb8',o=.3)
    s+=path('M0 245L35 221L58 234L87 214L128 248L163 228L193 245L264 259L384 217L405 225L424 212L480 242V360H0Z','#674275')
    s+=path('M0 258L45 242L96 254L122 237L188 279L245 254L283 260L330 238L381 251L436 228L480 239V360H0Z','#3a3163')
    for j in range(2):
        x=-4
        while x<480:
            w=rng.randrange(9,22)
            y=rng.randrange(252+j*25,300+j*18)
            c=('#2a2d56','#121b3d')[j]
            s+=rect(x,y,w,355-y,c)+rect(x+1,y+2,2,340-y,'#6b7bd5',0,.38)
            if rng.random()<.4:
                s+=rect(x+3,y-6,w-6,6,c)+rect(x+5,y-15,1,12,c)+dot(x+5.5,y-15,1.3,'#ff9f83')
            for yy in range(y+5,330,7):
                for xx in range(x+4,x+w-2,5):
                    if rng.random()>.58:s+=rect(xx,yy,2.3,3,rng.choice(('#a4dbff','#ffdaa5','#91aaff')),0,.65)
            x+=w+1
    s+=rect(0,324,480,36,'url(#horizon)')+rect(0,324,480,2,'#83fff9')
    for x in range(0,480,80):
        s+=path(f'M{x} 324q40 -42 80 0Z','#55fff4','#67e5ed',2,.26)+path(f'M{x} 324q40 -42 80 0','none','#86f6fc',1.3)
        s+=dot(x+40,324,4,'#65d7ff')+dot(x+40,324,2,'white')
    s+=rect(0,0,480,26,'#071332',0,.85)+txt(395,18,'GOAL   600',12,'#a6ffff')
    s+=txt(240,348,'CLICK  /  F     •     SHIELD PULSE',11,'#a5c8f0')
    return svg(480,360,s)

def fireball():
    s='<defs>'+gradient('core','#ff6e6e','#ff9161','#ffd269')+'</defs>'
    s+=path('M1 32L2 15 5 21 8 0 11 19 14 11 15 32Z','url(#core)')
    s+=dot(8,32,7.3,'#ff8551')+dot(8,32,6.2,'#ffdc66')+dot(8,32,4.5,'#ffffdc')
    s+=path('M4 30L8 15 10 26 13 21 12 31Z','#ffee95')+dot(8,32,3,'white')
    return svg(16,40,s)
def pulse():
    s=dot(36,36,35,'#8dffff',.23)+dot(36,36,29,'#72efff',.2)
    for r,c,w in [(34,'#70eeff',3),(30,'#fff',1.5),(19,'#84fbff',1.5)]:
        s+=f'<circle cx="36" cy="36" r="{r}" fill="none" stroke="{c}" stroke-width="{w}"/>'
    s+=path('M36 12L39 33L58 36L39 39L36 60L33 39L14 36L33 33Z','#e3ffff')
    return svg(72,72,s)
def cursor():
    s='<circle cx="28" cy="28" r="16" fill="none" stroke="#203651" stroke-width="4"/><circle cx="28" cy="28" r="16" fill="none" stroke="#92faff" stroke-width="2"/>'
    for i in range(4):s+=f'<g transform="rotate({90*i} 28 28)">'+rect(26,4,4,10,'#121936',2)+rect(27,4,2,10,'#fffde5',1)+'</g>'
    return svg(56,56,s+dot(28,28,2,'white'))

def card(n,success):
    color=('#b7f770' if n==9 else '#67f8ef') if success else '#ff9574'
    line=('CROSSING COMPLETE' if n==9 else 'SKY SECURED') if success else ('OUT OF LIVES' if n==9 else 'CITIES LOST')
    s=rect(0,0,480,360,'#040e20',0,.62)+rect(72,117,336,132,'#011322',16)+rect(72,111,336,132,color,16)+rect(74,113,332,128,'#0f2038',14)
    s+=txt(240,140,('ROAD HOPPER' if n==9 else 'SKY SHIELD'),12,color)+txt(240,178,line,24,'#fff')
    s+=rect(140,195,200,30,color,8)+txt(240,215,'SPACE    /    PLAY AGAIN',12,'#0d2334')
    return svg(480,360,s)

def upgrade(n,p,z,api):
    if n not in (9,10):return
    stage,*actors=p['targets']
    A=api.append
    B=api.block
    num=lambda x:[1,[4,str(x)]]
    var={v[0]:[v[0],k] for k,v in stage['variables'].items()}
    val=lambda v:[3,[12,*var[v]],[10,'']]
    def cond(t,parent,name='playing',value=1,op='equals'):
        return [2,B(t,'operator_'+op,parent,{'OPERAND1':val(name),'OPERAND2':num(value)})]
    def ids(t,op):
        return [k for k,b in t['blocks'].items() if b['opcode']==op]
    def wrap(t,head,expression):
        b=t['blocks']; child=b[head]['next']
        guard=A(t,head,'control_if')
        b[guard].update(next=None,inputs={'CONDITION':expression(guard),'SUBSTACK':[2,child]})
        return guard
    def speed(t,field,slope):
        b=t['blocks'];k=ids(t,'motion_movesteps' if n==9 else 'motion_changeyby')[0]
        v=b[k]['inputs'][field]
        plus=B(t,'operator_add',k)
        mul=B(t,'operator_multiply',plus,{'NUM1':val('Score'),'NUM2':num(slope)})
        b[plus]['inputs']={'NUM1':v,'NUM2':[3,mul,[4,'0']]}
        b[k]['inputs'][field]=[3,plus,[4,'0']]
    def popup():
        result=deepcopy(actors[0]); result.update(name='Finish',x=0,y=0,size=100,layerOrder=8,blocks={},costumes=[],sounds=[],visible=False,currentCostume=0)
        p['targets'].append(result)
        for success in (True,False):
            api.addcostume(result,'Clear' if success else 'Fail',card(n,success),240,180)
        flag=B(result,'event_whenflagclicked');A(result,flag,'looks_hide')
        start=B(result,'event_whenbroadcastreceived',fields={'BROADCAST_OPTION':['START',next(iter(stage['broadcasts']))]},x=330,y=30)
        hide=A(result,start,'looks_hide')
        wait=A(result,hide,'control_wait_until')
        b=result['blocks']
        check=B(result,'operator_or',wait)
        life='Lives' if n==9 else 'Cities'
        amount=5 if n==9 else 600
        b[check]['inputs']={'OPERAND1':cond(result,check,life,1,'lt'),'OPERAND2':cond(result,check,'Score',amount-1,'gt')}
        b[wait]['inputs']={'CONDITION':[2,check]}
        end=A(result,wait,'data_setvariableto',{'VALUE':num(0)},{'VARIABLE':var['playing']})
        switch=A(result,end,'control_if_else')
        b[switch]['inputs']={'CONDITION':cond(result,switch,life,0,'gt')}
        for branch,display,noise in [('SUBSTACK','Clear','win'),('SUBSTACK2','Fail','lose')]:
            pick=B(result,'looks_switchcostumeto',switch)
            menu=B(result,'looks_costume',pick,fields={'COSTUME':[display,None]},shadow=True)
            b[pick]['inputs']={'COSTUME':[1,menu]}
            b[switch]['inputs'][branch]=[2,pick]
            api.sound(result,pick,noise)
        front=A(result,switch,'looks_gotofrontback',fields={'FRONT_BACK':['front',None]})
        A(result,front,'looks_show')
    if n==9:
        api.costume(stage,1,parkway())
        hopper,*cars=actors
        api.costume(hopper,0,frog())
        for i,car in enumerate(cars,1):
            api.costume(car,0,auto(i))
            # Wrap at the curb, always following the painted traffic arrows.
            b=car['blocks']; edge=ids(car,'motion_ifonedgebounce')[0]
            right=car['direction']>0
            comp=B(car,'operator_gt' if right else 'operator_lt',edge)
            pos=B(car,'motion_xposition',comp)
            b[comp]['inputs']={'OPERAND1':[3,pos,[10,'']],'OPERAND2':num(243 if right else -243)}
            reset=B(car,'motion_setx',edge,{'X':num(-243 if right else 243)})
            b[edge].update(opcode='control_if',inputs={'CONDITION':[2,comp],'SUBSTACK':[2,reset]})
            speed(car,'STEPS',.45)
        b=hopper['blocks']
        # Seven hops to the checkered line. Guard the lower sidewalk and sides.
        for k in ids(hopper,'motion_gotoxy'):b[k]['inputs']['Y']=num(-142)
        for k in ids(hopper,'event_whenkeypressed'):
            key=b[k]['fields']['KEY_OPTION'][0]
            move=b[k]['next']
            del b[b[move]['next']];b[move]['next']=None
            api.sound(hopper,move,'jump')
            guard=wrap(hopper,k,lambda parent:cond(hopper,parent))
            if key!='up arrow':
                direction,limit,axis={'down arrow':('gt',-141,'y'),'left arrow':('gt',-209,'x'),'right arrow':('lt',209,'x')}[key]
                both=B(hopper,'operator_and',guard)
                on=b[guard]['inputs']['CONDITION']
                b[on[1]]['parent']=both
                border=B(hopper,'operator_'+direction,both)
                pos=B(hopper,'motion_'+axis+'position',border)
                b[border]['inputs']={'OPERAND1':[3,pos,[10,'']],'OPERAND2':num(limit)}
                b[both]['inputs']={'OPERAND1':on,'OPERAND2':[2,border]}
                b[guard]['inputs']['CONDITION']=[2,both]
        for k in ids(hopper,'data_changevariableby'):
            api.sound(hopper,k,'coin' if b[k]['fields']['VARIABLE'][0]=='Score' else 'hit')
    else:
        api.costume(stage,1,city())
        pointer,shield,*rocks=actors
        api.costume(pointer,0,cursor())
        api.costume(shield,0,pulse())
        for i,rock in enumerate(rocks):
            rock.update(rotationStyle="don't rotate",direction=90,name=f'Comet {i+1}')
            api.costume(rock,0,fireball())
            rock['costumes'][0]['name']='comet'
            b=rock['blocks']
            speed(rock,'DY',-.0018)
            # Stagger first arrivals so there is time to learn the controls.
            start=ids(rock,'event_whenbroadcastreceived')[0]
            if i:A(rock,start,'control_wait',{'DURATION':num(i*.48)})
            for k in ids(rock,'motion_gotoxy'):
                b[k]['inputs']['Y']=num(138)
            for k in ids(rock,'operator_lt'):b[k]['inputs']['OPERAND2']=num(-128)
            for k in ids(rock,'data_changevariableby'):
                won=b[k]['fields']['VARIABLE'][0]=='Score'
                api.sound(rock,k,'coin' if won else 'hit')
                if not won:
                    # Bound simultaneous losses at zero.
                    parent=b[k]['parent']
                    guard=B(rock,'control_if',parent)
                    b[guard]['inputs']={'CONDITION':cond(rock,guard,'Cities',0,'gt'),'SUBSTACK':[2,k]}
                    b[k]['parent']=guard
                    b[parent]['inputs']['SUBSTACK']=[2,guard]
        # The pulse expands briefly, then releases before the next click.
        b=shield['blocks']
        f=ids(shield,'event_whenkeypressed')[0]
        launch=ids(shield,'motion_goto')[0]
        b[launch]['opcode']='motion_gotoxy'
        del b[b[launch]['inputs']['TO'][1]]
        b[launch]['inputs']={axis:[3,B(shield,'sensing_mouse'+axis.lower(),launch),[4,'0']] for axis in ('X','Y')}
        api.sound(shield,launch,'zap')
        show=ids(shield,'looks_show')[0]
        change=A(shield,show,'looks_setsizeto',{'SIZE':num(45)})
        ring=A(shield,change,'control_repeat',{'TIMES':num(5)})
        grow=B(shield,'looks_changesizeby',ring,{'CHANGE':num(15)})
        b[ring]['inputs']['SUBSTACK']=[2,grow]
        b[ids(shield,'control_wait')[0]]['inputs']['DURATION']=num(.09)
        # Send both controls through one event, so rapid taps restart cleanly.
        message='ac_pulse'
        stage['broadcasts'][message]='Pulse'
        b[f].update(opcode='event_whenbroadcastreceived',fields={'BROADCAST_OPTION':['Pulse',message]})
        def trigger(parent):
            return A(shield,parent,'event_broadcast',{'BROADCAST_INPUT':[1,[11,'Pulse',message]]})
        key=B(shield,'event_whenkeypressed',fields={'KEY_OPTION':['f',None]},x=800,y=30)
        trigger(key)
        flag=B(shield,'event_whenflagclicked',x=800,y=200)
        loop=B(shield,'control_forever',flag)
        b[flag]['next']=loop
        wait=B(shield,'control_wait_until',loop)
        b[loop]['inputs']={'SUBSTACK':[2,wait]}
        b[wait]['inputs']={'CONDITION':[2,B(shield,'sensing_mousedown',wait)]}
        release=A(shield,trigger(wait),'control_wait_until')
        inv=B(shield,'operator_not',release)
        b[inv]['inputs']={'OPERAND':[2,B(shield,'sensing_mousedown',inv)]}
        b[release]['inputs']={'CONDITION':[2,inv]}
    for actor in actors:
        for k in ids(actor,'control_forever'):
            if actor['name']=='Blast':continue
            block=actor['blocks'][k];block['opcode']='control_repeat_until'
            block['inputs']['CONDITION']=cond(actor,k,'playing',0)
    popup()
