"""Bug Barrage. Five jewel beetles in a luminous rainforest."""
from random import Random

from arcade import rect, oval, path, line, grad, glow
from api import block, append, addcostume, svg, sound


def group(content, transform, opacity=1):
    return f'<g transform="{transform}" opacity="{opacity}">{content}</g>'


def frond(x, y, rotation, scale, base, tip):
    parts = line('M0 0Q-5 -30 12 -62', base, 2)
    for i in range(7):
        w = 17-i
        for side in (-1, 1):
            leaf = path(f'M0 2Q{w*.7} -2 {w} -15Q{w*.73} -9 {w*.75} -5Q{w*.6} 1 0 2Z', base)
            leaf += path(f'M0 2Q{w*.7} -2 {w} -15Q{w*.62} -4 0 2Z', tip, .7)
            parts += group(leaf, f'translate({i*i*.28-1} {-6-i*7}) rotate({i*3}) scale({side} 1)')
    parts += path('M10 -54Q5 -68 20 -78Q20 -62 10 -54', base)
    return group(parts, f'translate({x} {y}) rotate({rotation}) scale({scale})')


def leaf(x, y, rotation, scale, base, tip):
    s = path('M0 0Q-34 -24 1 -63Q27 -27 0 0Z', base)
    s += path('M0 0Q-5 -21 1 -63Q27 -27 0 0Z', tip)
    s += line('M0 5Q-4 -34 1 -60M-1 -11L8 -23M-2 -28L5 -41M-2 -20L-11 -32', '#94ffaf', .8, .25)
    return group(s, f'translate({x} {y}) rotate({rotation}) scale({scale})')


def flower(x, y, size):
    s = oval(0, 0, 28, 28, 'url(#blossom)', .62)
    for i in range(6):
        p = path('M0 0Q-8 -7 0 -13Q8 -7 0 0Z', 'url(#orchid)')
        p += path('M0 0L-1 -9 2 -1Z', '#fff2b0', .64)
        s += group(p, f'rotate({60*i+8})')
    s += oval(0, 0, 3, 3, '#ffe850') + oval(0, 0, 1.7, 1.7, '#fffcf8')
    return group(s, f'translate({x} {y}) scale({size})')


def forest():
    r = Random(11)
    s = '<defs>' + grad('canopy', '#08293f', '#0f575f', '#127b73', '#126063', '#0e273e')
    s += glow('mist', '#91ffbf') + glow('pollen', '#c1ff68') + glow('blossom', '#ff466f')
    s += grad('orchid', '#fc138d', '#ff5875', '#ffd875')
    s += grad('trunk', '#082539', '#09354a', '#0a283c', x=1, y=0)
    s += grad('water', '#7affeb', '#34c5e2', '#63ffd7')
    s += grad('beam', '#afffc4 .5', '#92ffc6 0') + '</defs>'
    s += rect(0, 0, 480, 360, 'url(#canopy)')
    # Three parallax planes with the distant pool lit through a break in the canopy.
    s += oval(264, 130, 193, 186, 'url(#mist)', .3)
    for i in range(16):
        x = r.randint(0, 480)
        s += path(f'M{x} -10q-25 135 -3 256h20q-28 -99 -7 -256Z', '#042942', .18)
        s += line(f'M{x+3} 140q4 -75 48 -80', '#05263f', 4, .15)
    for x, y, w in [(124, 176, 50), (177, 196, 33), (328, 152, 28), (354, 176, 78)]:
        s += path(f'M{x} 286v-83q0 -{213-y} {w} -{211-y}v90Z', '#155260', .7)
        for _ in range(6):
            s += oval(x+r.randrange(w), y+r.randrange(14), r.randint(9, 18), r.randint(6, 10), '#15605c', .89)
        s += rect(x+5, y+11, w*.53, 245-y, 'url(#water)', .44)
        for k in range(5):
            s += rect(x+5+k*w*.105, y+11, r.choice([1, 1.6, 3]), r.randint(20, 246-y), '#8ffef7', .37)
        s += oval(x+w*.32, 251, w*.9, 18, 'url(#mist)', .57)
    for y in range(249, 309, 2):
        s += rect(r.randint(48, 372), y, r.randint(12, 84), 1.5, '#7bffe9', r.choice([.08,.14,.28]), 1)
    for flip in (0, 1):
        side = path('M0 240L45 201 124 222 168 261 223 266 230 290 0 336Z', '#123950')
        side += path('M0 74Q67 110 58 220L0 267Z', '#0c3349')
        side += path('M0 -10L75 -10Q27 77 75 181Q100 221 142 230L81 234L56 215L73 246L0 259Z', 'url(#trunk)')
        side += path('M45 -2Q25 122 90 199Q44 186 33 124T18 -2Z', '#071b35', .7)
        side += path('M44 80Q55 38 145 14Q192 11 217 -2L143 0Q56 0 39 46Z', '#082437')
        side += line('M55 128Q44 91 69 58T99 -4M61 153Q82 199 109 212', '#19ac92', 2, .35)
        for x, y in [(64, 79), (78, 69), (130, 40), (193, 30)]:
            side += line(f'M{x} 3q4 {y+flip*17} 20 {y+flip*17}t28 -{y+flip*17}', '#0c3542', 1.6)
        for _ in range(21):
            side += oval(r.randrange(240), r.randrange(9), r.randint(10, 40), r.randint(8, 29), '#082b39', .9)
        for _ in range(11):
            side += frond(r.randrange(142), r.randrange(236, 278), r.randint(-34, 64), r.choice([.42,.73,1]), '#072d42', '#0f585c')
        for x, y, a, k in [(8,139,75,1.1),(34,234,37,1.2),(21,252,86,1.4),(93,270,51,1),(130,290,19,.66),(3,198,28,1.48),(7,55,116,1),(42,11,140,.84),(95,0,150,.78),(154,5,131,.5)]:
            side += leaf(x, y, a+flip*9, k, '#071e34', '#0c4954')
        s += group(side, f'translate({480*flip} 0) scale({1-2*flip} 1)')
    for x, w in [(229, 15), (251, 42), (309, 7), (332, 26)]:
        s += path(f'M{x} 0h{w}l-86 255h{-w*2}Z', 'url(#beam)', .25)
    s += oval(263, 23, 146, 91, 'url(#mist)', .25)
    for _ in range(99):
        x, y = r.randrange(480), r.randint(30, 283)
        if r.random() < .38:
            s += oval(x, y, 8, 8, 'url(#pollen)', .7)
        s += oval(x, y, .85, .85, '#f0ffa0', r.choice([.28,.59,.95]))
    # The striped line marks the last chance to intercept a beetle.
    s += path('M0 260Q57 286 111 270L188 287L382 276L480 249V360H0Z', '#08162c')
    for x in range(0, 481, 15):
        s += leaf(x, 300, r.randint(-65, 65), r.choice([.46,.29,.41]), '#0b4150', '#117367')
    for x, y, k in [(18,245,1.2),(41,271,.87),(58,258,.55),(94,277,.74),(384,269,.81),(434,266,1),(466,214,.92),(455,246,1.35),(465,233,.62)]:
        s += flower(x, y, k)
    s += rect(0, 291, 480, 49, '#071c32') + rect(0, 291, 480, 2, '#116064')
    for x in range(0, 480, 18):
        s += path(f'M{x} 291h12l-3 3h-12Z', '#ff8567', .9)
        s += path(f'M{x} 332l9 -22h9l-9 22Z', '#0e3949', .64)
        s += rect(x, 336, 14, 1.3, '#59ffda', .55)
    for x in range(0, 499, 15):
        s += leaf(x, 374, r.randint(-61, 61), r.choice([.66,.42,.54]), '#084151', '#127762')
    for x in (4,39,121,331,344,424,469):
        s += flower(x, r.randint(350,363), r.choice([.7,.94]))
    s += rect(0, 0, 480, 25, '#061829', .93) + rect(0, 24, 480, 1, '#9aff9a', .6)
    return svg(480, 360, s)


def beetle(i, phase):
    hi, mid, dark = [
        ('#ffed91','#ff6345','#a00c52'), ('#fcff70','#abf321','#087a4a'),
        ('#ffd6ff','#ea64ff','#5e23a5'), ('#ffff90','#ffb311','#c64b19'),
        ('#defff8','#2ce8ff','#205cc2')][i]
    s = '<defs>'+grad('shell',hi,mid,dark)+grad('wing','#f4ffdb','#72ffe3','#189eb8')+'</defs>'
    s += oval(28, 24, 16, 12, '#061a2e', .46)
    for side in (1, -1):
        a = [17, 7, -20, -2][(phase+i)%4]
        wing = path('M7 1C11 -11 28 -13 27 -8Q27 -1 8 4Z','url(#wing)')
        wing += line('M7 2Q22 -8 25 -9M14 -2L18 -6','#fbfff3',1.2,.9)
        wing += path('M7 4C16 -2 25 1 23 6Q19 11 7 4Z','url(#wing)', .95)
        edges = line('M7 1C11 -11 28 -13 27 -8Q27 -1 8 4', '#effff0', .55, .74)
        body = group(wing+edges, f'rotate({a} 7 1)', .94)
        body += line('M6 -8Q6 -14 12 -15M9 5L16 9L15 13M4 8L9 12L8 15','#061426',2.6)
        body += oval(12,-15,2.5,2.5,hi)
        s += group(body, f'translate(28 20) scale({side} 1)')
    s += oval(28,20,14.4,13.5,'#041629') + oval(28,19.4,12.8,12,'url(#shell)')
    s += path('M18 15Q21 7 32 9L28 12Z', '#fff', .9)
    # A distinct crest on each beetle keeps the swarm legible without color alone.
    if i == 0:
        s += line('M28 8V15', dark, 1.15, .88)
        for x in (23,33):
            s += oval(x,11,1.4,1.45,dark)
    elif i == 1:
        s += path('M21 9L23 3 27 8L30 2 32 8L36 5 35 11Z', '#0b2634')
        s += path('M23 9L24 6 27 10 30 5 32 10 34 8 34 11Z', hi)
    elif i == 2:
        s += path('M22 8L28 2 34 8 28 15Z', dark)
        s += path('M24 8L28 4 32 8 28 13Z', '#84fff4')
        s += path('M24 8L28 4 28 10Z','#ffffff')
    elif i == 3:
        s += line('M22 10L26 15M34 10L30 15', '#7a361f', 2.5)
    else:
        s += path('M21 12Q18 5 24 2Q26 12 35 6Q34 15 21 12Z', '#163765')
        s += path('M22 10L23 5Q25 11 33 8Q31 12 22 10Z',hi)
    s += oval(28,22.8,11.65,7.2,'#061832')
    for x in (22,34):
        s += oval(x,21.6,4.5,4.8,'#fbfff5') + oval(x,23,3.1,3.4,'#07172d') + oval(x-1,21,1.4,1.4,'#fff')
    s += path('M26 26H30Q28 30 26 26','#ff6b82')
    for x in (19,37):
        s += oval(x,14,2.15,1.75, dark)
        s += oval(x,26.7,1.75,.85, mid)
    return svg(56,40,s)


def burst(frame):
    s = '<defs>'+glow('flash','#ffd54a')+'</defs>'+oval(32,32,31,31,'url(#flash)',1-.28*frame)
    for i in range(11):
        d = 4+frame*8+i%3
        a = path(f'M0 -{d}l-2 -6 3 -{12-frame*4} 1 12Z', ['#fff883','#ffffff','#6affdf'][i%3])
        s += group(a, f'translate(32 32) rotate({i*32.73})')
    s += oval(32,32,10-frame*4,10-frame*4,'#fffce2')
    return svg(64,64,s)


def rover(recoil):
    s = '<defs>'+grad('plate','#fffe8c','#ffc434','#fa6930')+grad('glass','#2380a2','#071a35')+glow('fire','#39ffef')+'</defs>'
    s += oval(30,41,26,4,'#021128')
    s += rect(10,29,40,12,'#03162a',6)
    for x in range(15,49,6):
        s += rect(x,36,3,4,'#60e7d5',.8,1)
    nozzle = rect(23,1,14,21,'#071629',1,4)+rect(25,2,10,16,'#43638f',1,3)
    nozzle += rect(26,3,8,9,'#7effff',1,2)+rect(22,8,16,4,'#122943',1,2)
    nozzle += rect(27,4,3,4,'#fff')+oval(30,5,16,13,'url(#fire)',.66)
    s += group(nozzle, f'translate(0 {4 if recoil else 0})')
    s += rect(11,12,38,25,'#05182d',1,10)+rect(13,13,34,22,'url(#plate)',1,9)
    s += rect(16,17,28,14,'url(#glass)',1,6)
    for side in (1,-1):
        pod = rect(14,20,13,16,'#07182f',1,4)+rect(16,21,10,13,'url(#plate)',1,4)
        pod += rect(18,24,6,3,'#fffde7',1,1)+rect(18,30,6,2,'#99352e')
        pod += rect(5,20 if not recoil else 22,4,7 if not recoil else 3,'#a0fff6',1,2)
        s += group(pod, f'translate(30 0) scale({side} 1)')
    s += line('M22 15H36','#ffffdb',1.2)+line('M28 26Q30 28 32 26','#a0fff6',1.1)
    return svg(60,46,s)


def pulse():
    s = '<defs>'+grad('tail','#ffffff','#58fff3','#53fffd 0')+glow('aura','#19fff1')+'</defs>'
    s += oval(9,10,9,10,'url(#aura)')+path('M5 7H13L9 35Z','url(#tail)')+oval(9,8,3.8,6.7,'#affff8')+oval(9,7,2.2,4.2,'#ffffff')
    return svg(18,36,s)


# Scratch's menu inputs retain their shadows so players can edit the blocks.
def number(value):
    return [1, [4, str(value)]]


def key(t, parent, name):
    sense = block(t, 'sensing_keypressed', parent)
    menu = block(t, 'sensing_keyoptions', sense, fields={'KEY_OPTION':[name, None]}, shadow=True)
    t['blocks'][sense]['inputs'] = {'KEY_OPTION':[1, menu]}
    return [2, sense]


def wear(t, parent, name):
    switch = append(t, parent, 'looks_switchcostumeto')
    menu = block(t, 'looks_costume', switch, fields={'COSTUME':[name,None]}, shadow=True)
    t['blocks'][switch]['inputs'] = {'COSTUME':[1,menu]}
    return switch


def compare(t, parent, op, source, value):
    return [2, block(t, 'operator_'+op, parent, inputs={
        'OPERAND1':[3, source, [10, '']], 'OPERAND2':number(value)})]


def upgrade(n, p, z, api):
    stage, hero, laser, *bugs = p['targets']
    api.costume(stage, 1, forest())
    stage['broadcasts'].update(garden_win='WIN', garden_lose='LOSE', garden_shoot='Pulse')
    events = {name:uid for uid,name in stage['broadcasts'].items()}
    variables = {v[0]:uid for uid,v in stage['variables'].items()}

    def var(name):
        return [12, name, variables[name]]

    def received(t, name, x):
        return block(t, 'event_whenbroadcastreceived',
                     fields={'BROADCAST_OPTION':[name,events[name]]}, x=x)

    def emit(t, parent, name):
        return append(t, parent, 'event_broadcast', {'BROADCAST_INPUT':[1,[11,name,events[name]]]})

    def stop_at_end(t, loop):
        b = t['blocks'][loop]
        b['opcode'] = 'control_repeat_until'
        b['inputs']['CONDITION'] = compare(t, loop, 'equals', var('playing'), 0)

    def finish(t, parent, name, limit, result):
        branch = append(t, parent, 'control_if')
        stop = block(t, 'data_setvariableto', branch, inputs={'VALUE':number(0)},
                     fields={'VARIABLE':['playing',variables['playing']]})
        t['blocks'][branch]['inputs'] = {
            'CONDITION':compare(t, branch, 'equals', var(name), limit), 'SUBSTACK':[2,stop]}
        emit(t, stop, result)
        return branch

    # Continuous movement with safe margins and a short recoil after a pulse.
    hero['costumes'] = []
    for k, name in enumerate(['Ready','Recoil']):
        addcostume(hero, name, rover(k), 30, 23)
    hero['blocks'] = {}
    append(hero, block(hero, 'event_whenflagclicked'), 'looks_hide')
    place = append(hero, received(hero, 'START', 240), 'motion_gotoxy', {'X':number(0), 'Y':number(-138)})
    ready = wear(hero, place, 'Ready')
    loop = append(hero, append(hero, ready, 'looks_show'), 'control_repeat_until')
    stop_at_end(hero, loop)
    for i, (button, op, speed) in enumerate([('left arrow','gt',-7),('right arrow','lt',7)]):
        branch = block(hero, 'control_if', loop) if i==0 else append(hero,branch,'control_if')
        if i==0:
            hero['blocks'][loop]['inputs']['SUBSTACK'] = [2,branch]
        cond = block(hero, 'operator_and', branch)
        test = block(hero, 'operator_'+op,cond)
        hero['blocks'][test]['inputs'] = {
            'OPERAND1':[3,block(hero,'motion_xposition',test),[10,'']], 'OPERAND2':number(speed*30)}
        hero['blocks'][cond]['inputs'] = {'OPERAND1':key(hero,cond,button), 'OPERAND2':[2,test]}
        move = block(hero,'motion_changexby', branch, inputs={'DX':number(speed)})
        hero['blocks'][branch]['inputs'] = {'CONDITION':[2,cond], 'SUBSTACK':[2,move]}
    flash = wear(hero, received(hero, 'Pulse', 860), 'Recoil')
    wear(hero, append(hero, flash, 'control_wait', {'DURATION':number(.08)}), 'Ready')

    # Keep the original piercing pulse. Holding F launches again when it expires.
    laser.update(costumes=[], rotationStyle="don't rotate")
    addcostume(laser, 'Pulse', pulse(), 9, 10)
    b = laser['blocks']
    hat = next(k for k,v in b.items() if v['opcode']=='event_whenkeypressed')
    b[hat].update(opcode='event_whenbroadcastreceived', fields={'BROADCAST_OPTION':['START',events['START']]})
    hide = append(laser, hat, 'looks_hide')
    loop = append(laser, hide, 'control_repeat_until')
    stop_at_end(laser,loop)
    branch = b[loop]['next']
    b[loop]['inputs']['SUBSTACK'] = [2,branch]
    b[loop]['next'] = None
    del b[b[branch]['inputs']['CONDITION'][1]]
    b[branch]['inputs']['CONDITION'] = key(laser,branch,'f')
    move = b[branch]['inputs']['SUBSTACK'][1]
    lift = append(laser,move,'motion_changeyby',{'DY':number(16)})
    sound(laser,emit(laser,lift,'Pulse'),'zap')
    repeat = next(v for v in b.values() if v['opcode']=='control_repeat')
    repeat['inputs']['TIMES'] = number(19)
    # Cool down outside the HUD so streaks never cover the score.
    append(laser,repeat['next'],'control_wait',{'DURATION':number(.01)})
    b[repeat['inputs']['SUBSTACK'][1]]['inputs']['STEPS'] = number(14)

    # A garden progress light blooms with every hit.
    from copy import deepcopy
    progress = deepcopy(hero)
    progress.update(name='Garden lights', x=118, y=167.5, blocks={}, costumes=[],
                    layerOrder=max(t['layerOrder'] for t in p['targets'])+1)
    p['targets'].append(progress)
    for step in range(26):
        row = ''
        for j in range(25):
            x = j*8+4+(j//5)*5
            row += oval(x,5,2.8,2.8,'#b5ff71' if j<step else '#296365')
            if j<step:
                row += oval(x-.5,4,.85,.85,'#fff')
        addcostume(progress, 'Garden '+str(step),svg(220,10,row),110,5)
    append(progress, block(progress,'event_whenflagclicked'), 'looks_hide')
    loop = append(progress, append(progress, received(progress,'START',260),'looks_show'),'control_forever')
    switch = block(progress,'looks_switchcostumeto',loop)
    menu = block(progress,'looks_costume',switch,fields={'COSTUME':['Garden 0',None]},shadow=True)
    add = block(progress,'operator_add',switch)
    div = block(progress,'operator_divide',add,inputs={'NUM1':[3,var('Score'),[4,'0']],'NUM2':number(10)})
    progress['blocks'][loop]['inputs'] = {'SUBSTACK':[2,switch]}
    progress['blocks'][switch]['inputs'] = {'COSTUME':[3,add,menu]}
    progress['blocks'][add]['inputs'] = {'NUM1':number(1),'NUM2':[3,div,[4,'0']]}

    # Extend each original zigzag path with wing beats, a burst, and a new entry.
    # Waits happen only inside a hit animation, so the other four beetles keep flying.
    for i, t in enumerate(bugs):
        t.update(costumes=[], rotationStyle="don't rotate", size=93)
        for phase in range(4):
            addcostume(t, 'Flight '+str(phase+1), beetle(i,phase),28,20)
        for frame in range(3):
            addcostume(t, 'Spark '+str(frame+1), burst(frame),32,32)
        b = t['blocks']
        def ids(op):
            return [k for k,v in b.items() if v['opcode']==op]
        start, respawn, missed = ids('motion_gotoxy')
        b[start]['inputs']['Y'] = number([121,74,39,-5,109][i])
        wear(t,start,'Flight 1')
        loop, = ids('control_forever')
        stop_at_end(t,loop)
        step, = ids('motion_movesteps')
        dx = block(t,'operator_add',step)
        speed = block(t,'operator_divide',dx,inputs={'NUM1':[3,var('Score'),[4,'0']], 'NUM2':number(110)})
        b[dx]['inputs'] = {'NUM1':number([3,4,3.5,4.5,3.75][i]), 'NUM2':[3,speed,[4,'0']]}
        b[step]['inputs'] = {'STEPS':[3,dx,[4,'0']]}
        flap = append(t, step, 'control_if')
        phase = block(t,'looks_costumenumbername',flap,fields={'NUMBER_NAME':['number',None]})
        test = compare(t,flap,'gt',phase,3)
        b[phase]['parent'] = test[1]
        b[flap]['opcode'] = 'control_if_else'
        first = block(t,'looks_switchcostumeto',flap)
        menu = block(t,'looks_costume',first,fields={'COSTUME':['Flight 1',None]},shadow=True)
        b[first]['inputs'] = {'COSTUME':[1,menu]}
        b[flap]['inputs'] = {'CONDITION':test,'SUBSTACK':[2,first],'SUBSTACK2':[2,block(t,'looks_nextcostume',flap)]}
        # Trim the turn points and nest all respawns below the HUD.
        # Two beetles work the edges. Camping at the center no longer wins.
        lo,hi = {1:(-203,-52),3:(52,203)}.get(i, (-203,203))
        for target in (respawn,missed):
            x = b[target]['inputs']['X'][1]
            b[x]['inputs'] = {'FROM':number(lo+6),'TO':number(hi-6)}
        for op,edge in [('operator_gt',hi),('operator_lt',lo)]:
            b[ids(op)[0]]['inputs']['OPERAND2'] = number(edge)
        b[ids('operator_lt')[1]]['inputs']['OPERAND2'] = number(-111)
        b[b[respawn]['inputs']['Y'][1]]['inputs'] = {'FROM':number(79),'TO':number(128)}
        b[missed]['inputs']['Y'] = number(122)
        for k in ids('motion_changeyby'):
            b[k]['inputs']['DY'] = number(-22)
        score, lives = ids('data_changevariableby')
        hit = finish(t,score,'Score',250,'WIN')
        k = sound(t,hit,'coin')
        for j in range(3):
            k = wear(t,k,'Spark '+str(j+1))
            k = append(t,k,'control_wait',{'DURATION':number(.06)})
        wear(t,k,'Flight 1')
        sound(t,finish(t,lives,'Lives',0,'LOSE'),'hit')


def simulate(p):
    """Weave through the left side and fire from three positions."""
    p.keys.add('f')
    for direction, frames in [('left',28),('right',28),('left',28),('right',6)]:
        p.key(direction+' arrow', frames)
    p.keys.discard('f')
    assert p.values()['Score']>0 and p.values()['Lives']==3
    assert p.byname['Laser']['visible'] and p.byname['Cannon']['x']<0


def extended(p):
    """Let the garden fall, then clear the next round using regular controls."""
    def restart(result):
        panel = p.byname['Round result']
        assert not p.values()['playing'] and panel['visible']
        assert panel['costumes'][panel['currentCostume']]['name']==result
        p.key('space')
        p.tick(4)
        assert p.values()['playing']==1 and not panel['visible']
        assert p.values()['Score']==0 and p.values()['Lives']==3

    p.tick(1500)
    assert p.values()['Lives']==0
    restart('LOSE')
    p.keys.add('f')
    p.key('right arrow',20)
    for j in range(30):
        p.key('right arrow' if j%2 else 'left arrow',40)
        if not p.values()['playing']:
            break
    p.keys.discard('f')
    p.tick(10)
    assert p.values()['Score']==250 and p.values()['Lives']>0
    restart('WIN')
