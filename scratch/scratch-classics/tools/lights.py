"""Memory Lights. Keep the original sequence engine and give it a four-note instrument."""
import io, math, wave, struct

from covers import rect, label, dot, gradient, path, line
import api

# luminance, enamel, glass, edge, shadow
KEYS = [
    ('#83fcff','#1bcaf2','#146398','#143059','#0a1c36'),
    ('#ffa4ed','#ff489f','#a51d77','#541741','#32112f'),
    ('#ffed86','#ffae17','#b44516','#66221c','#35151a'),
    ('#87ffbb','#1be898','#0c8264','#114647','#092332'),
]
POSITIONS = [(171,133),(309,133),(171,250),(309,250)]

def board():
    s='<defs>'
    s+=gradient('deck','#26316c','#15173d','#080b21',rad=True)
    s+=gradient('case','#748dd6','#374077','#1e2249','#17172f')
    s+=gradient('metal','#edfaff','#647fbe','#34446c','#171f38','#6274ac')
    s+=gradient('edge','#8f9fff','#20305e','#384372','#354174','#0a102a')
    s+=gradient('dial','#182344','#0e122b','#09091d')
    s+=gradient('cool','#00bfff/.68','#3a47ff/.27','#303bff/0',rad=True)
    s+=gradient('warm','#f831ff/.65','#ff1c99/.18','#ff1499/0',rad=True)
    s+='</defs>'+rect(0,0,480,360,'url(#deck)')
    for side in range(2):
        s+='<g transform="translate(480 0) scale(-1 1)">' if side else '<g>'
        neon=['#43faff','#ff6fd4'][side]
        s+=dot(92,180,165,'url(#'+['cool','warm'][side]+')')
        for i in range(6):
            x=9+13*i
            for j in range(24):
                y=32+j*13
                s+=dot(x,y,.7,'#94b9ea',.32)
        # Buried traces and solder vias extending from under the shell.
        for flip in range(2):
            s+='<g transform="translate(0 377) scale(1 -1)">' if flip else '<g>'
            for i in range(7):
                x=12+i*8
                y=39+5*(i%3)
                d=f'M{x} {y}v{32+i*2}l32 32h66'
                s+=line(d,'#040a1f',4,.7)+line(d,neon,1.1,.55 if i%4==0 else .2)
                s+=dot(x,y,3.3,'#090e2a')+dot(x,y,2,neon,.5)+dot(x,y,.8,'#030515')
            for i in range(4):
                d=f'M-1 {100+i*10}h{10+i*2}l{40-i*3} {40-i*3}h55'
                s+=line(d,'#070926',5)+line(d,neon,1,.4)
            for x,y in [(17,87),(63,132),(59,41)]:
                s+=rect(x-5,y,10,5,'#394375',1)+rect(x-3,y-1,6,7,'#0a1029',1)
            s+='</g>'
        for i in range(5):
            x=14+12*i
            s+=path(f'M{x} 183l-5 6 5 6h6l-5-6 5-6Z',neon,f'opacity="{.13+i*.14}"')
        s+=rect(70,102,43,174,'#07081c',13)+rect(71,102,42,170,'url(#metal)',12)
        s+=rect(74,107,32,161,'#14172c',10)
        for i in range(15):
            s+=rect(77,116+i*10,12,6,'#080a1a',2)+rect(78,117+i*10,6,3,neon if i in (0,1,2,12,13,14) else '#48557f',1)
        s+='</g>'
    s+=rect(80,36,320,318,'#030817',38)+rect(81,31,318,317,'url(#edge)',37)
    s+=rect(81,28,318,314,'url(#metal)',37)+rect(83,31,314,307,'url(#case)',35)
    s+=rect(87,34,306,300,'url(#edge)',31)+rect(89,35,302,297,'url(#dial)',30)
    s+=rect(91,36,298,294,'#222d53',28)+rect(92,37,296,292,'url(#dial)',27)
    for x in [105,375]:
        for y in [53,318]:
            s+=dot(x,y,6,'#05081b')+dot(x,y,4,'url(#metal)')+line(f'M{x-2} {y+2}l4-4','#090d27',1.6)
    s+=rect(123,40,234,28,'#020618',10)+line('M132 68H348','#3f5478',1.3)
    for x,y in POSITIONS:
        s+=rect(x-67,y-57,134,114,'#394477',23)
        s+=rect(x-67,y-58,134,114,'#020415',23)
        s+=rect(x-64,y-56,128,110,'#0a0c1d',20)
    s+=rect(128,311,224,14,'#030718',6)+line('M135 325H345','#2d355f',1)
    s+=rect(0,0,480,25,'#070e26')
    s+=line('M0 24H480','#273263',1)
    s+=label('MEMORY LIGHTS',466,16.5,11,'#acb7e7',1.9,anchor='end')
    return api.svg(480,360,s)

def icon(k,col,w):
    if k==1:return line('M0-24L26 20H-26Z',col,w)
    if k==2:return f'<circle r="23" fill="none" stroke="{col}" stroke-width="{w}"/>'
    if k==3:return line('M0-25L25 0 0 25-25 0Z',col,w)
    return line('M0-22V22M-22 0H22',col,w*1.38)

def keycap(k,active):
    a,b,c,d,e=KEYS[k-1]
    s='<defs>'
    s+=gradient('shell',a,b,c,e)
    s+=gradient('inner',a,b,c if not active else a)
    s+=gradient('key',*(('#ffffff',a,b) if active else (c,d,e)))
    s+=gradient('lens',a+'/.62',b+'/.24',c+'/0',rad=True)
    s+=gradient('sheen','#ffffff/.33','#ffffff/.025')
    s+='</defs>'
    s+=rect(2,3,124,101,'url(#shell)',19)
    s+=rect(5,4,118,97,'#070c1a',17)
    s+=rect(11,98,106,5,c,2.5)
    s+=rect(25,100,78,2,b,1)
    if active:s+='<g transform="translate(0 4)">'
    s+=rect(4,1,120,98,'url(#inner)',17)
    s+=rect(6,3,116,94,'url(#key)',16)
    s+=path('M8 19Q8 5 23 5H105Q120 5 120 19V25L8 62Z','url(#sheen)')
    s+=line('M12 28V22Q12 10 24 10H50M113 68V76Q113 89 100 89H86',a,1,.51)
    s+=line('M18 6Q21 4 25 4H78','#ffffff',1,.65)
    for i in range(3):
        s+=rect(93+6*i,78,3,6,a if active else b,1)
    s+='<g transform="translate(65 50)">'
    if active:
        s+=dot(0,0,39,'#ffffff',.42)
        s+=icon(k,'#ffffff',12)+icon(k,e,8)
        for j in (0,1,2,3,5,6,7):
            s+=f'<g transform="rotate({22.5+j*45})">'+line('M33 0h7',e,2,.7)+'</g>'
    else:
        s+=dot(0,0,46,'url(#lens)')
        s+='<g opacity=".23">'+icon(k,b,15)+'</g>'
        s+=icon(k,b,9)+icon(k,a,6)+icon(k,'#ffffff',2)
    s+='</g>'
    s+=rect(16,14,20,20,e,6)
    s+=label(str(k),26,29,14,a)
    if active:s+='</g>'
    return api.svg(128,106,s)

def screen(word,col):
    s=label(word,115,18,15,col,1.7,limit=125)
    return api.svg(230,24,s)

def meter(k):
    # Paired LED meters mirror each note's color and register.
    s=''
    col=KEYS[k-1][0] if k else '#526687'
    for i in range(9):
        h=1+math.floor(4*math.exp(-.45*(i-1-2*(k-1))**2)+.9*math.sin(.8*i)**2) if k else 1
        for x in [10+i*4,218-i*4]:
            for j in range(5):
                s+=rect(x,20-4*j,2.6,2.8,col if j<h else '#182648',.8)
    return api.svg(230,24,s)

def bar(count):
    s=''
    for i in range(12):
        x=1+18*i
        s+=rect(x,1,14,6,'#2e4263' if i>=count else '#22cbe8',2)
        if i<count:s+=rect(x+1,1.8,12,2.8,'#a9fcff',1)
    return api.svg(216,8,s)

def chime(k):
    # Four pitches of a bright major chord with a short attack and long decay.
    pitch=(392.0,493.88,587.33,784.0)[k-1]
    rate=22050
    buf=io.BytesIO()
    samples=bytearray()
    for i in range(int(rate*.37)):
        t=i/rate
        w=2*math.pi*pitch*t
        a=(math.sin(w)+.29*math.sin(2*w)+.1*math.sin(3*w))
        a*=min(1,t*240)*math.exp(-7*t)*min(1,(.37-t)*55)
        samples.extend(struct.pack('<h',int(11700*a)))
    with wave.open(buf,'wb') as f:
        f.setparams((1,2,rate,0,'NONE','not compressed'))
        f.writeframes(samples)
    return dict(api.asset(buf.getvalue(),'wav'),name=('G4','B4','D5','G5')[k-1],format='',rate=rate,sampleCount=len(samples)//2)

def val(n):
    return [1,[4,str(n)]]

def change(t,parent,costume):
    new=api.append(t,parent,'looks_switchcostumeto')
    menu=api.block(t,'looks_costume',new,shadow=True,fields={'COSTUME':[costume,None]})
    t['blocks'][new]['inputs']['COSTUME']=[1,menu]
    return new

def configure_pad(t,k,ids,events):
    x,y=POSITIONS[k-1]
    t.update(x=x-240,y=180-y,blocks={},costumes=[],sounds=[chime(k)])
    for active,name in enumerate(['normal','glow']):
        api.addcostume(t,name,keycap(k,active),64,53)
    def event(name,x,y):
        return api.block(t,'event_whenbroadcastreceived',x=x,y=y,fields={'BROADCAST_OPTION':[name,events[name]]})
    def test(key,var,n):
        return api.block(t,'operator_equals',key,inputs={'OPERAND1':[3,[12,var,ids[var]],[10,'']],'OPERAND2':val(n)})
    def play(parent):
        sound=api.block(t,'sound_play',parent)
        menu=api.block(t,'sound_sounds_menu',sound,fields={'SOUND_MENU':[t['sounds'][0]['name'],None]},shadow=True)
        t['blocks'][sound]['inputs']['SOUND_MENU']=[1,menu]
        return sound
    api.append(t,api.block(t,'event_whenflagclicked'),'looks_hide')
    start=event('START',30,170)
    start=api.append(t,start,'motion_gotoxy',{'X':val(t['x']),'Y':val(t['y'])})
    api.append(t,change(t,start,'normal'),'looks_show')
    flash=api.append(t,event('FLASH',320,40),'control_if')
    sound=play(flash)
    t['blocks'][flash]['inputs']={'CONDITION':[2,test(flash,'target',k)],'SUBSTACK':[2,sound]}
    change(t,sound,'glow')
    change(t,event('DARK',320,310),'normal')
    msg='Pad '+str(k)
    for trigger in [api.block(t,'event_whenthisspriteclicked',x=30,y=500),
                    api.block(t,'event_whenkeypressed',fields={'KEY_OPTION':[str(k),None]},x=310,y=500)]:
        send=api.append(t,trigger,'event_broadcast',{'BROADCAST_INPUT':[1,[11,msg,events[msg]]]})
        if t['blocks'][trigger]['opcode']=='event_whenkeypressed':
            wait=api.append(t,send,'control_wait_until')
            neg=api.block(t,'operator_not',wait)
            down=api.block(t,'sensing_keypressed',neg)
            key=api.block(t,'sensing_keyoptions',down,fields={'KEY_OPTION':[str(k),None]},shadow=True)
            t['blocks'][down]['inputs']['KEY_OPTION']=[1,key]
            t['blocks'][neg]['inputs']['OPERAND']=[2,down]
            t['blocks'][wait]['inputs']['CONDITION']=[2,neg]
    # Only the controller consumes a press. Close the latch until the next beat.
    guard=api.append(t,event(msg,650,40),'control_if')
    allowed=api.block(t,'operator_and',guard)
    t['blocks'][allowed]['inputs']={'OPERAND1':[2,test(allowed,'accepting',1)],'OPERAND2':[2,test(allowed,'pressed',0)]}
    setval=api.block(t,'data_setvariableto',guard,inputs={'VALUE':val(k)},fields={'VARIABLE':['pressed',ids['pressed']]})
    t['blocks'][guard]['inputs']={'CONDITION':[2,allowed],'SUBSTACK':[2,setval]}
    metronome=api.append(t,setval,'data_setvariableto',{'VALUE':val(k)},{'VARIABLE':['Pitch',ids['Pitch']]})
    metronome=api.append(t,metronome,'event_broadcast',{'BROADCAST_INPUT':[1,[11,'Pulse',events['Pulse']]]})
    api.append(t,metronome,'event_broadcast',{'BROADCAST_INPUT':[1,[11,'Echo '+str(k),events['Echo '+str(k)]]]})
    light=change(t,event('Echo '+str(k),650,320),'glow')
    sound=play(light)
    t['blocks'][light]['next']=sound
    change(t,api.append(t,sound,'control_wait',{'DURATION':val(.14)}),'normal')

def upgrade(n,p,z,api):
    stage,ctrl,*pads=p['targets']
    api.costume(stage,1,board())
    stage['variables']['memorypitch']=['Pitch',0]
    stage['broadcasts']['memory_meter']='Pulse'
    ids={v[0]:k for k,v in stage['variables'].items()}
    for k in range(1,5):
        stage['broadcasts'][f'memory_key_{k}']='Pad '+str(k)
        stage['broadcasts'][f'memory_echo_{k}']='Echo '+str(k)
    stage['broadcasts']['memory_advance']='One round clear'
    events={v:k for k,v in stage['broadcasts'].items()}
    # Clear the input latch on a new green flag, even from halfway through a round.
    hat=next(k for k,b in stage['blocks'].items() if b['opcode']=='event_whenflagclicked')
    api.append(stage,hat,'data_setvariableto',{'VALUE':val(0)},{'VARIABLE':['accepting',ids['accepting']]})
    for k,t in enumerate(pads,1):
        configure_pad(t,k,ids,events)
    ctrl.update(x=0,y=126,costumes=[])
    for name,color in [('WATCH','#7aeaff'),('YOUR TURN','#ffdf6d'),('IN SYNC','#72ffb1')]:
        api.addcostume(ctrl,name,screen(name,color),115,12)
    # Attach cues to the original project's sequence, input and scoring loops.
    blocks=ctrl['blocks']
    def match(op,field=None,word=None):
        return next(k for k,v in blocks.items() if v['opcode']==op and (field is None or v['fields'][field][0]==word))
    start=match('event_whenbroadcastreceived','BROADCAST_OPTION','START')
    show=api.append(ctrl,start,'looks_show')
    intro=change(ctrl,show,'WATCH')
    api.append(ctrl,intro,'control_wait',{'DURATION':val(.41)})
    pitch=api.append(ctrl,match('data_setvariableto','VARIABLE','target'),'data_setvariableto',
                     {'VALUE':[3,[12,'target',ids['target']],[4,'0']]},{'VARIABLE':['Pitch',ids['Pitch']]})
    api.append(ctrl,pitch,'event_broadcast',{'BROADCAST_INPUT':[1,[11,'Pulse',events['Pulse']]]})
    index=match('data_setvariableto','VARIABLE','i')
    change(ctrl,index,'WATCH')
    latch=match('data_setvariableto','VARIABLE','accepting')
    change(ctrl,latch,'YOUR TURN')
    # End each successful round on a green panel. Avoid incrementing to round 13.
    wait=next(k for k,b in blocks.items() if b['opcode']=='control_wait' and b['inputs']['DURATION'][1][1]=='0.35')
    blocks[wait]['inputs']['DURATION']=val(.55)
    clear=change(ctrl,blocks[wait]['parent'],'IN SYNC')
    api.append(ctrl,clear,'event_broadcast',{'BROADCAST_INPUT':[1,[11,'One round clear',events['One round clear']]]})
    rnd=match('data_changevariableby','VARIABLE','Round')
    cond=api.append(ctrl,wait,'control_if')
    blocks[cond]['next']=None
    lt=api.block(ctrl,'operator_lt',cond,inputs={'OPERAND1':[3,[12,'Round',ids['Round']],[10,'']],'OPERAND2':val(12)})
    blocks[cond]['inputs']={'CONDITION':[2,lt],'SUBSTACK':[2,rnd]}
    # Match each extra beat with a slightly quicker playback tempo.
    flash=next(k for k,b in blocks.items() if b['opcode']=='control_wait' and b['inputs']['DURATION'][1][1]=='0.42')
    tempo=api.block(ctrl,'operator_subtract',flash)
    decay=api.block(ctrl,'operator_multiply',tempo,inputs={'NUM1':val(.012),'NUM2':[3,[12,'Round',ids['Round']],[4,'0']]})
    blocks[tempo]['inputs']={'NUM1':val(.45),'NUM2':[3,decay,[4,'0']]}
    blocks[flash]['inputs']={'DURATION':[3,tempo,[4,'0']]}
    track=dict(ctrl,name='Round lights',blocks={},layerOrder=6,x=0,y=-138,costumes=[],sounds=[])
    p['targets'].append(track)
    for i in range(13):
        api.addcostume(track,'Cleared '+str(i),bar(i),108,4)
    api.append(track,api.block(track,'event_whenflagclicked'),'looks_hide')
    hat=api.block(track,'event_whenbroadcastreceived',fields={'BROADCAST_OPTION':['START',events['START']]},x=300)
    api.append(track,change(track,hat,'Cleared 0'),'looks_show')
    hat=api.block(track,'event_whenbroadcastreceived',fields={'BROADCAST_OPTION':['One round clear',events['One round clear']]},x=580)
    api.append(track,hat,'looks_nextcostume')
    levels=dict(ctrl,name='Tone meters',layerOrder=7,blocks={},sounds=[],costumes=[])
    p['targets'].append(levels)
    for i in (1,2,3,4,0):
        api.addcostume(levels,'Pitch '+str(i),meter(i),115,12)
    api.append(levels,api.block(levels,'event_whenflagclicked'),'looks_hide')
    hat=api.block(levels,'event_whenbroadcastreceived',fields={'BROADCAST_OPTION':['START',events['START']]},x=300)
    api.append(levels,change(levels,hat,'Pitch 0'),'looks_show')
    hat=api.block(levels,'event_whenbroadcastreceived',fields={'BROADCAST_OPTION':['Pulse',events['Pulse']]},x=580)
    pulse=change(levels,hat,'Pitch 1')
    choice=levels['blocks'][pulse]['inputs']['COSTUME']
    choice[:]=[3,[12,'Pitch',ids['Pitch']],choice[1]]
    change(levels,api.append(levels,pulse,'control_wait',{'DURATION':val(.18)}),'Pitch 0')

def advance(p,test):
    for _ in range(500):
        if test():return
        p.tick()
    raise AssertionError(p.values())

def perform(p):
    advance(p,lambda:p.values()['accepting']==1)
    seq=next(iter(p.stage['lists'].values()))[1]
    for i,k in enumerate(seq[:p.values()['Round']]):
        score=p.values()['Score']
        if i%2==0:
            p.fire('thisspriteclicked',sprite='Light'+str(k))
        else:
            p.key(str(k))
        p.tick(6)
        assert p.values()['Score']==score+1
    advance(p,lambda:p.values()['accepting']==0)

def simulate(p):
    # Premature taps during playback must be ignored.
    p.key('1')
    assert p.values()['Score']==p.values()['accepting']==0
    for _ in range(5):perform(p)
    advance(p,lambda:p.values()['Round']==6 and p.values()['i']==3 and
            any(t['currentCostume']==1 for t in p.targets if t['name'].startswith('Light')))
    p.tick(3)
    assert p.byname['Tone meters']['currentCostume']==p.values()['target']-1
    assert p.values()['Score']==15 and p.byname['Round lights']['currentCostume']==5

def extended(p):
    while p.values()['playing'] and p.values()['Score']<78:perform(p)
    advance(p,lambda:p.values()['playing']==0)
    panel=p.byname['Round result']
    assert panel['visible'] and panel['costumes'][panel['currentCostume']]['name']=='WIN'
    assert p.values()['Round']==12 and p.byname['Round lights']['currentCostume']==12
    p.key('space')
    advance(p,lambda:p.values()['accepting'])
    miss=next(iter(p.stage['lists'].values()))[1][0]%4+1
    p.key(str(miss))
    p.tick(8)
    assert not p.values()['playing'] and panel['visible'] and panel['costumes'][panel['currentCostume']]['name']=='LOSE'
    p.key('space')
    p.tick(5)
    assert p.values()['playing'] and p.values()['Round']==1 and p.values()['Score']==0 and not panel['visible']
