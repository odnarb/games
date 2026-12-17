"""Whack Circuit. A six-socket machine with a thirty-second speed round."""
from copy import deepcopy
from random import Random

from covers import gradient, rect, path, line, dot
from api import svg, block, append, sound, costume, addcostume

CENTERS = [(x,y) for y in (141,291) for x in (91,240,389)]
GOAL = 30
SECONDS = 30

def oval(x,y,w,h,c,a=1):
    return f'<ellipse cx="{x}" cy="{y}" rx="{w}" ry="{h}" fill="{c}" opacity="{a}"/>'

def g(x,y,values,extra=''):
    return f'<g transform="translate({x} {y}) {extra}">{values}</g>'

def star(x,y,r,c):
    return g(x,y,path('M0 -1L.2 -.24 1 0 .2 .21 0 1 -.2 .2 -1 0 -.2 -.24Z',c),f'scale({r})')

def bolt(x,y,r):
    return dot(x,y,r+1,'#031220')+dot(x,y,r,'url(#alloy)')+line(f'M{x-r*.5} {y+r*.5}l{r} {-r}','#061b32',1.6)

def socket():
    # A chrome housing with a recessed bore and individual cyan contacts.
    s=oval(0,13,74,34,'#020917',.6)+oval(0,9,69,34,'#020912')
    s+=oval(0,6,67,34,'url(#rim)')+oval(0,3,67,34,'#092238')
    s+=oval(0,2,67,33,'#04dadf')+oval(0,0,68,33,'url(#alloy)')
    s+=oval(0,.5,66,31,'#0d415c')+oval(0,0,64,30,'url(#inlay)')
    for flip in (-1,1):
        s+=g(0,0,line('M61 -5Q57 -20 20 -26','#91fffb',2.3)+line('M57 9Q52 16 37 20','#47ffd9',2),f'scale({flip} 1)')
        for angle in (10,22,34):
            x=flip*angle
            s+=g(x,24.5-angle*.085,rect(-3,-1.7,6,3.4,'#001932',1)+rect(-2.5,-1.4,5,1.7,'#8ffff6',.7),f'rotate({-flip*angle*.5})')
        s+=bolt(flip*60,1,2.8)
    s+=oval(0,-1,55,23,'#05122c')+oval(0,-1,54,22,'url(#bore)')
    s+=oval(0,3,52,16,'#031126')+oval(0,5,50,15,'#061a37')+oval(0,6,49,14,'#010718')
    s+=line('M-44 12Q0 30 44 12','#58dcdb',1.2,.8)
    s+=oval(0,37,27,10,'url(#cyan)')+rect(-14,31.5,28,5,'#001322',2)
    s+=rect(-12,32,24,2.8,'#3efaff',1.4)+rect(-9,32,18,1.5,'#dcfff9',.7)
    return s

def board():
    rng=Random(351)
    s='<defs>'+gradient('plate','#126072','#07364b','#051626',rad=True)
    s+=gradient('rim','#020b23','#165779','#04091c','#157ea2')
    s+=gradient('alloy','#c5fcff','#80d5e1','#224b64','#3198aa','#79f8ee')
    s+=gradient('inlay','#023844','#136477','#002236')+gradient('bore','#02091c','#184258','#092630')
    s+=gradient('cyan','#42fff9/.85','#16fcfb/.28','#10aadc/0',rad=True)
    s+=gradient('rail','#367388','#144257','#031225','#1f6174')+'</defs>'
    s+=rect(0,0,480,360,'#031125')+rect(6,29,468,324,'url(#plate)',20)
    for k in range(45):
        y=rng.randint(34,336)
        x=rng.randint(22,451)
        s+=rect(x,y,rng.randrange(8,24),1,'#104d5b',.5)
    for x,y in CENTERS:
        s+=oval(x,y,83,77,'url(#cyan)',.23)
        # Printed traces and contact pads above each socket.
        for flip in (-1,1):
            trace=''
            for a in range(4):
                Y=-rng.randrange(46,81)
                X=26+9*a
                d=f'M{X} -14v{-12-4*a}l16 -16V{Y}'
                trace+=line(d,'#091f32',3)+line(d,'#168997' if a%2 else '#12707c',1.3)
                trace+=dot(X+16,Y,3,'#0a2637')+dot(X+16,Y,2,'#3bd6cd' if a==2 else '#167980')
                trace+=line(f'M{X+16} {Y-4}v-4','#19a5af',1,.6)
            trace+=line('M15 -19V-73l14 -14h25M20 -16V-65l16 -16h25','#21858e',1.2)
            trace+=dot(54,-87,2.5,'#24939c')+dot(61,-81,2.5,'#27d9d2')
            trace+=line('M6 -17V-73L0 -79','#259498',1.1)
            s+=g(x,y,trace,f'scale({flip} 1)')
        s+=g(x,y,socket())
    for x in (165,315):
        for y in (94,244):
            for i in range(5):
                s+=rect(x-12,y-9+4*i,24,1.8,'#37929c',.5)
            s+=rect(x-8,y-14,16,28,'#020e1c',2)+rect(x-7,y-13,14,25,'#0c2b3f',2)
            for i in range(3):
                s+=rect(x-3.5,y-8+6*i,7,2.7,'#46eece' if i==0 else '#16677a',1)
    for x in (0,480):
        rail=rect(0,26,11,333,'url(#rail)')
        for y in (62,143,222,303):
            rail+=rect(0,y-23,11,46,'#041029',3)+rect(1,y-19,6,38,'#1c8695',2)
            rail+=rect(2,y-17,4,34,'#8cfff8',2)
        rail+=path('M0 26H58L13 71H0ZM0 360H58L13 315H0Z','url(#rail)')
        for y in (39,346):
            rail+=bolt(14,y,6)
        s+=g(x,0,rail,'scale(1 1)' if x==0 else 'scale(-1 1)')
    s+=rect(0,0,480,26,'#040d1f')+rect(0,26,480,2,'#178da6')
    s+=rect(36,344,408,16,'url(#rail)',3)+rect(45,348,390,12,'#051629',3)
    for i in range(45):
        x=49+8.55*i
        s+=path(f'M{x:.1f} 356l3 -6h4l-3 6Z','#ffab41' if i<7 or i>37 else '#16455b')
    return svg(480,360,s)

def face(blink,hit):
    # Draw from the foot of the body. The eyes and nose sit on top of a
    # wraparound visor. Paired ears, whiskers and paws share their geometry.
    s=rect(-29,-39,58,50,'#130d20',18)+rect(-26,-37,52,46,'url(#copper)',14)
    s+=rect(-17,-20,34,30,'url(#cream)',12)+rect(-12,1,24,6,'#371829',3)
    s+=rect(-9,2,18,3,'#6cfdf1',1.5)
    for side in (-1,1):
        ear=dot(27,-60,12,'#311830')+dot(27,-61,10,'url(#copper)')+dot(28,-61,6,'#923849')+dot(28,-60,4,'#ff8590')
        s+=g(6*side,-5,ear,f'scale({side} 1)')
    s+=line('M0 -72L0 -82','#321331',5)+line('M0 -72L0 -83','#c5fdff',2)
    s+=dot(0,-84,12,'url(#spark)')+dot(0,-84,5.4,'#832144')+dot(0,-84,4,'#ff4166')+dot(-1,-85,2,'#fff7d7')
    s+=rect(-39,-76,78,64,'#35162b',27)+rect(-37,-74,74,60,'url(#copper)',25)
    s+=line('M-32 -60Q-25 -75 -5 -72H12Q22 -72 29 -64','#ffe9aa',2.8)
    s+=path('M-7 -73H7L12 -55H-12Z','#fff5b9')
    s+=path('M-3 -73H3L5 -55H-5Z','#ff9b13')
    s+=rect(-35,-58,70,35,'#823427',16)+rect(-35,-56,70,35,'#ffd36d',16)
    s+=rect(-35,-56,70,32,'#202239',16)+rect(-33,-54,66,28,'url(#visor)',14)
    s+=path('M-31 -42Q-31 -53 -18 -53H8L3 -48Q-22 -49 -31 -42Z','#bfffff','opacity=".3"')
    s+=oval(0,-19,16,10,'#380f21')
    for side in (-1,1):
        s+=rect(side*4-3.6,-20,7.2,10,'#fffce2',2)
        s+=oval(side*10,-23,13,9,'url(#cream)')
        s+=line(f'M{side*15} -24l{side*23} -4M{side*15} -21l{side*25} 3','#ffe9ae',1.45,.87)
        eye=dot(15,-40,13,'url(#spark)',.65)
        if hit:
            eye+=line('M10 -45L20 -35M10 -35L20 -45','#ffec5b',3.4)
        elif blink:
            eye+=line('M10 -39Q15 -46 21 -39','#79ffff',3)
        else:
            eye+=rect(11,-47,8,14,'#02d3f2',4)+rect(12,-47,6,12,'#76fff8',3)
            eye+=dot(14,-44,2.5,'#fff')
        eye+=rect(21,-34,6,1.5,'#ff7e73',.75)
        s+=g(0,0,eye,f'scale({side} 1)')
    s+=oval(0,-28,12,8.5,'#7c2732')+oval(0,-29.5,10.8,7.5,'url(#nose)')+oval(-3,-33,4,1.7,'#ffefdd')
    for side in (-1,1):
        paw=oval(30,3,14,11,'#361326')+oval(30,1,13,10,'url(#copper)')
        for i in (-1,0,1):
            paw+=oval(30+6*i,7-abs(i),3.1,5.5,'url(#cream)')
        s+=g(0,0,paw,f'scale({side} 1)')
    return s

def mole(phase):
    s='<defs>'+gradient('copper','#fff4ac','#ffbb26','#ff7424','#ba3924','#80233b')
    s+=gradient('cream','#fffbdd','#ffd9a6','#ec955c')+gradient('visor','#276087','#02081d','#122849')
    s+=gradient('nose','#ffcbca','#ff6694','#dc2b5a')+gradient('spark','#5fffea/.93','#1be7fc/.4','#20deed/0',rad=True)
    s+=gradient('burst','#fffb98','#ffb229','#ff5b14')+'</defs>'
    hit=phase=='Zap'
    sy={'Peek':.52,'Spring':1.06,'Blink':.96,'Zap':.72,'Ready':1}[phase]
    art=oval(0,1,56,24,'url(#spark)',.52)+oval(0,1,47,16,'#140c21',.89)
    if hit:
        art+=path('M-46 4L-68 -12 -51 -20 -68 -50 -37 -43 -38 -77 -8 -55 0 -81 20 -55 47 -71 41 -43 69 -58 53 -27 68 -17 49 5Z','url(#burst)','stroke="#fff7b9" stroke-width="2"')
        art+=path('M-41 3L-56 -6 -41 -18 -58 -40 -31 -31 -32 -59 -8 -36 16 -48 32 -27 52 -34 45 3Z','#fff9c0')
        art+=star(-51,-73,12,'#fff87e')+star(57,-75,9,'#fff686')+star(64,-2,5,'#fff')
        art+=path('M-16 -95H-10V-89H-4V-83H-10V-77H-16V-83H-22V-89H-16ZM-1 -93L8 -100H15V-79H21V-73H0V-79H7V-91L2 -87Z','#fff987','stroke="#642435" stroke-width="1.8"')
    else:
        art+=star(-49,-32,6,'#8cfff5')+star(48,-19,4,'#ffea8e')
    art+=g(0,0,face(phase=='Blink',hit),f'scale(1 {sy})')
    return svg(144,140,s+g(72,110,art))

def progress(points):
    # A contact closes for each hit. The gold star lights at 30.
    s=rect(0,0,246,19,'#101d36',4)
    for i in range(GOAL):
        x=7+i*6+(i//5)*3
        color=('#6effd7' if i<20 else '#ffd565') if i<points else '#2d5067'
        s+=path(f'M{x} 15l2 -11h4l-2 11Z',color)
    s+=path('M214 2l2.3 5 5.5 .5-4.2 3.7 1.4 5.6-5 -2.9-5 2.9 1.4-5.6-4.2-3.7 5.5-.5Z','#ffe071')
    s+=line('M225 5h5v4h-4.5M230 9v5h-5M234 5h5v9h-5Z','#fff9c4',1.8)
    return svg(246,19,s)

# Scratch expressions use a fresh reporter block at every point of use.
def variable(t,name,value=0):
    key='wc_'+t['name']+'_'+name.replace(' ','_')
    t['variables'][key]=[name,value]
    return key

def fields(st,t,name):
    return [name,next(k for k,v in {**st['variables'],**t['variables']}.items() if v[0]==name)]

def expr(st,t,parent,value):
    if isinstance(value,(int,float)):
        return [1,[4,str(value)]]
    if isinstance(value,str):
        return [3,[12,*fields(st,t,value)],[4,'0']]
    op,*args=value
    if op=='timer':
        k=block(t,'sensing_timer',parent)
    elif op=='floor':
        k=block(t,'operator_mathop',parent,fields={'OPERATOR':['floor',None]})
        t['blocks'][k]['inputs']={'NUM':expr(st,t,k,args[0])}
    else:
        k=block(t,'operator_'+op,parent)
        if op in ('and','or','equals','lt','gt'):
            a,b=('OPERAND1','OPERAND2')
        elif op=='random':
            a,b=('FROM','TO')
        else:
            a,b=('NUM1','NUM2')
        t['blocks'][k]['inputs']={a:expr(st,t,k,args[0]),b:expr(st,t,k,args[1])}
        if op in ('and','or','equals','lt','gt'):return [2,k]
    return [3,k,[4,'0']]

def assign(st,t,after,name,value,change=False):
    k=append(t,after,'data_changevariableby' if change else 'data_setvariableto',fields={'VARIABLE':fields(st,t,name)})
    t['blocks'][k]['inputs']['VALUE']=expr(st,t,k,value)
    return k

def switch(t,after,name):
    k=append(t,after,'looks_switchcostumeto')
    menu=block(t,'looks_costume',k,fields={'COSTUME':[name,None]},shadow=True)
    t['blocks'][k]['inputs']={'COSTUME':[1,menu]}
    return k

def receive(st,t,event,x,y=40):
    key=next(k for k,v in st['broadcasts'].items() if v==event)
    return block(t,'event_whenbroadcastreceived',fields={'BROADCAST_OPTION':[event,key]},x=x,y=y)

def finish(st):
    st['broadcasts'].update(wc_win='WIN',wc_lose='LOSE')
    variable(st,'Start time')
    variable(st,'Warning')
    h=receive(st,st,'START',170)
    k=assign(st,st,h,'Start time',('timer',))
    k=assign(st,st,k,'Time',SECONDS)
    k=assign(st,st,k,'Warning',0)
    loop=append(st,k,'control_repeat_until')
    test=('or',('lt','Time',1),('equals','Score',GOAL))
    sec=block(st,'data_setvariableto',loop,fields={'VARIABLE':fields(st,st,'Time')})
    elapsed=('floor',('subtract',('timer',),'Start time'))
    st['blocks'][sec]['inputs']={'VALUE':expr(st,st,sec,('subtract',SECONDS,elapsed))}
    st['blocks'][loop]['inputs']={'CONDITION':expr(st,st,loop,test),'SUBSTACK':[2,sec]}
    warn=append(st,sec,'control_if')
    cue=block(st,'data_setvariableto',warn,inputs={'VALUE':[1,[4,'1']]},fields={'VARIABLE':fields(st,st,'Warning')})
    sound(st,cue,'tap')
    once=('and',('lt','Time',6),('equals','Warning',0))
    st['blocks'][warn]['inputs']={'CONDITION':expr(st,st,warn,once),'SUBSTACK':[2,cue]}
    k=assign(st,st,loop,'playing',0)
    end=append(st,k,'control_if_else')
    def announce(event):
        return block(st,'event_broadcast',end,inputs={'BROADCAST_INPUT':[1,[11,event,'wc_'+event.lower()]]})
    won=announce('WIN')
    lost=block(st,'data_setvariableto',end,inputs={'VALUE':[1,[4,'0']]},fields={'VARIABLE':fields(st,st,'Time')})
    append(st,lost,'event_broadcast',{'BROADCAST_INPUT':[1,[11,'LOSE','wc_lose']]})
    st['blocks'][end]['inputs']={'CONDITION':expr(st,st,end,('equals','Score',GOAL)),'SUBSTACK':[2,won],'SUBSTACK2':[2,lost]}

def meter(p):
    st=p['targets'][0]
    t=deepcopy(p['targets'][1])
    t.update(name='Circuit charge',blocks={},variables={},costumes=[],sounds=[],x=106,y=167.5,layerOrder=7)
    p['targets'].append(t)
    for i in range(GOAL+1):
        addcostume(t,'Charge '+str(i),progress(i),123,9.5)
    append(t,block(t,'event_whenflagclicked'),'looks_hide')
    show=append(t,receive(st,t,'START',280),'looks_show')
    loop=append(t,show,'control_forever')
    k=block(t,'looks_switchcostumeto',loop)
    menu=block(t,'looks_costume',k,fields={'COSTUME':['Charge 0',None]},shadow=True)
    t['blocks'][k]['inputs']={'COSTUME':[3,expr(st,t,k,('add','Score',1))[1],menu]}
    t['blocks'][loop]['inputs']={'SUBSTACK':[2,k]}

def animate(st,t,cx,cy):
    # Keep the original socket's flag, START and click hats, update the
    # timing loop and guard every hit with a per-socket latch.
    t['costumes']=[]
    t.update(x=cx-240,y=180-cy,visible=False)
    for phase in ('Peek','Spring','Ready','Blink','Zap'):
        addcostume(t,phase,mole(phase),72,110)
    b=t['blocks']
    def first(op):
        return next(k for k,v in b.items() if v['opcode']==op)
    start=first('event_whenbroadcastreceived')
    move=b[start]['next']
    b[move]['inputs']={'X':[1,[4,str(t['x'])]],'Y':[1,[4,str(t['y'])]]}
    flag=first('event_whenflagclicked')
    click=first('event_whenthisspriteclicked')
    loop=b[move]['next']
    hide=b[loop]['inputs']['SUBSTACK'][1]
    wait=b[hide]['next']
    random=b[wait]['inputs']['DURATION'][1]
    test=b[click]['next']
    change=b[test]['inputs']['SUBSTACK'][1]
    keep={start,move,flag,b[flag]['next'],click,loop,hide,wait,random,test,change}
    for k in list(b):
        if k not in keep:del b[k]
    b[wait]['next']=b[change]['next']=None
    variable(t,'Armed')
    variable(t,'Close at')
    assign(st,t,move,'Armed',0)
    assign(st,t,hide,'Armed',0)
    # The target is clickable from its first visible frame. A click locks
    # out further hits until a fresh pop, even during the burst animation.
    k=assign(st,t,wait,'Armed',1)
    duration=('add',.55,('multiply','Time',.015))
    k=assign(st,t,k,'Close at',('add',('timer',),duration))
    k=append(t,switch(t,k,'Peek'),'looks_show')
    for delay,name in ((.055,'Spring'),(.06,'Ready'),(.24,'Blink'),(.07,'Ready')):
        k=append(t,k,'control_wait',{'DURATION':[1,[4,str(delay)]]})
        k=append(t,k,'control_if')
        sw=block(t,'looks_switchcostumeto',k)
        menu=block(t,'looks_costume',sw,fields={'COSTUME':[name,None]},shadow=True)
        b[sw]['inputs']={'COSTUME':[1,menu]}
        b[k]['inputs']={'CONDITION':expr(st,t,k,('equals','Armed',1)),'SUBSTACK':[2,sw]}
    k=append(t,k,'control_wait_until')
    b[k]['inputs']={'CONDITION':expr(st,t,k,('or',('equals','Armed',0),('gt',('timer',),'Close at')))}
    k=append(t,k,'control_if_else')
    down=block(t,'looks_switchcostumeto',k)
    menu=block(t,'looks_costume',down,fields={'COSTUME':['Peek',None]},shadow=True)
    b[down]['inputs']={'COSTUME':[1,menu]}
    append(t,down,'control_wait',{'DURATION':[1,[4,'0.05']]})
    burst=block(t,'control_wait',k,inputs={'DURATION':[1,[4,'0.14']]})
    b[k]['inputs']={'CONDITION':expr(st,t,k,('equals','Armed',1)),'SUBSTACK':[2,down],'SUBSTACK2':[2,burst]}
    # The final folding frame is still clickable.
    append(t,assign(st,t,k,'Armed',0),'looks_hide')
    active=('and',('equals','playing',1),('equals','Armed',1))
    within=('and',('lt','Score',GOAL),('lt',('subtract',('timer',),'Start time'),SECONDS))
    b[test]['inputs']['CONDITION']=expr(st,t,test,('and',active,within))
    k=assign(st,t,change,'Armed',0)
    sound(t,switch(t,k,'Zap'),'coin')
    for y,event in enumerate(('WIN','LOSE')):
        h=receive(st,t,event,700,40+220*y)
        k=append(t,h,'control_stop',fields={'STOP_OPTION':['other scripts in sprite',None]})
        b[k]['mutation']=dict(tagName='mutation',children=[],hasnext='true')
        append(t,assign(st,t,k,'Armed',0),'looks_hide')

def current(p):
    """Running lights behind the sprites intensify in the last five seconds."""
    st=p['targets'][0]
    t=deepcopy(p['targets'][1])
    t.update(name='Power lines',blocks={},variables={},costumes=[],sounds=[],x=0,y=0,layerOrder=1)
    for item in p['targets'][1:]:
        item['layerOrder']+=1
    p['targets'].append(t)
    for color in ('#3ffcf9','#ff7954'):
        defs='<defs>'+gradient('pulse',color+'/.85',color+'/.25',color+'/0',rad=True)+'</defs>'
        for frame in range(8):
            light=''
            for i,(x,y) in enumerate(CENTERS):
                for side in (-1,1):
                    # Traces lead from each chip to the next socket.
                    phase=(frame+2*i+side)%8
                    px,py=[(53,-87),(39,-87),(28,-86),(17,-75),(15,-67),(15,-57),(15,-47),(15,-37)][phase]
                    px=x+side*px
                    py+=y
                    light+=dot(px,py,11,'url(#pulse)')+dot(px,py,1.8,'#edffff')
                    if phase==0:light+=star(px,py,5,'#dffffb')
                if (frame+i*2)%8 in (1,2,3):
                    light+=oval(x,y+34,30,11,'url(#pulse)')+rect(x-10,y+32,20,2,color,1)
            for k,(x,y) in enumerate(((165,94),(315,94),(165,244),(315,244))):
                h=y-7+((frame//2+k)%3)*6
                light+=dot(x,h,9,'url(#pulse)')+rect(x-3,h-1,6,2,color,1)
            if color=='#ff7954':
                for side in (4,476):
                    for y in (62,143,222,303):
                        light+=rect(side-2,y-17,4,34,color,2)
            addcostume(t,'Pulse '+str(len(t['costumes'])+1),svg(480,360,defs+light),240,180)
    append(t,block(t,'event_whenflagclicked'),'looks_hide')
    show=append(t,receive(st,t,'START',280),'looks_show')
    loop=append(t,show,'control_repeat_until')
    k=block(t,'looks_switchcostumeto',loop)
    stop=expr(st,t,loop,('equals','playing',0))
    menu=block(t,'looks_costume',k,fields={'COSTUME':['Pulse 1',None]},shadow=True)
    # Advance with elapsed time, never with frame count.
    frame=('mod',('floor',('multiply',('timer',),10)),8)
    index=('add',('add',frame,1),('multiply','Warning',8))
    t['blocks'][k]['inputs']={'COSTUME':[3,expr(st,t,k,index)[1],menu]}
    t['blocks'][loop]['inputs']={'CONDITION':stop,'SUBSTACK':[2,k]}

def upgrade(n,p,z,api):
    st=p['targets'][0]
    costume(st,1,board())
    key=variable(st,'Time',SECONDS)
    p['monitors'].append(dict(p['monitors'][0],id=key,params={'VARIABLE':'Time'},value=SECONDS))
    finish(st)
    for t,(cx,cy) in zip(p['targets'][1:],CENTERS):
        animate(st,t,cx,cy)
    meter(p)
    current(p)

def targets(p):
    return [t for t in p.targets if t['name'].startswith('Mole') and t['visible'] and t['costumes'][t['currentCostume']]['name']=='Ready']

def simulate(p):
    # A steady rhythm builds the charge meter throughout a real round.
    for step in range(401):
        if step%17==0:
            candidates=targets(p)
            if candidates:p.fire('thisspriteclicked',sprite=candidates[0]['name'])
        p.tick()
    assert 0<p.values()['Score']<GOAL and p.values()['Time']<SECONDS

def extended(p):
    panel=p.byname['Round result']
    p.tick(905)
    assert p.values()['playing']==0 and p.values()['Time']==0 and panel['visible']
    assert panel['costumes'][panel['currentCostume']]['name']=='LOSE'
    p.key('space')
    p.tick(5)
    assert p.values()['playing']==1 and p.values()['Score']==0 and not panel['visible']
    for _ in range(350):
        choices=targets(p)
        if choices:
            name=choices[0]['name']
            score=p.values()['Score']
            p.fire('thisspriteclicked',sprite=name)
            p.tick()
            p.fire('thisspriteclicked',sprite=name)
            p.tick()
            assert p.values()['Score']==score+1
        if not p.values()['playing']:break
        p.tick()
    assert p.values()['Score']==GOAL and panel['visible']
    assert panel['costumes'][panel['currentCostume']]['name']=='WIN'
    p.key('space')
    p.tick(5)
    assert p.values()['playing']==1 and not panel['visible'] and p.values()['Time']==SECONDS
    print('Whack Circuit | timeout, restart, duplicate-click lock, win and replay passed')
