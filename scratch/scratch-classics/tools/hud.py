"""Scratch costumes for in-game numeric readouts."""
import api,covers,copy
# Label, digit count, left, width, decimal places. Layouts leave the original score area clear.
layout={
1:[('MOVES',4,6,102,0)],
2:[('SCORE',3,5,98,0)],
3:[('SAFE LEFT',2,5,115,0)],
4:[('SCORE',6,5,122,0)],
5:[('SCORE',3,7,105,0),('LIVES',1,121,78,0)],
6:[('PLAYER 1',1,10,98,0),('PLAYER 2',1,372,98,0)],
7:[('SCORE',6,5,120,0),('LIVES',1,134,78,0)],
8:[('FUEL',3,5,96,0),('SPEED',4,108,120,2),('SCORE',5,236,116,0)],
9:[('CROSSED',1,5,98,0),('LIVES',1,111,80,0)],
10:[('SCORE',3,5,102,0),('CITIES',1,117,90,0)],
11:[('SCORE',3,7,105,0),('LIVES',1,121,78,0)],
12:[('SCORE',2,7,99,0),('ROUND',2,116,99,0)],
13:[('PLAYER 1',1,10,98,0),('PLAYER 2',1,372,98,0)],
14:[('SCORE',3,7,105,0),('LIVES',1,121,78,0)],
15:[('SCORE',3,6,104,0),('TIME',2,119,90,0)]}
def digit(p,idx,x,y,color,place,decimal):
    stage=p['targets'][0]
    start=next(k for k,v in stage['broadcasts'].items() if v=='START')
    m=p['monitors'][idx]
    var=m['params']['VARIABLE']
    t=dict(isStage=False,name=f'{var} digit {place+1}',variables={},lists={},broadcasts={},blocks={},comments={},currentCostume=0,costumes=[],sounds=[],volume=100,layerOrder=1+max(v['layerOrder'] for v in p['targets']),visible=False,x=x-240,y=180-y,size=100,direction=90,draggable=False,rotationStyle="don't rotate")
    p['targets'].append(t)
    for k in range(10):
        artwork=covers.label(str(k),5.5,14,15.6,color,limit=10.5)
        api.addcostume(t,'Digit '+str(k),api.svg(11,17,artwork),5.5,8.5)
    h=api.block(t,'event_whenflagclicked')
    api.append(t,h,'looks_hide')
    h=api.block(t,'event_whenbroadcastreceived',fields={'BROADCAST_OPTION':['START',start]},x=305)
    loop=api.append(t,api.append(t,h,'looks_show'),'control_forever')
    switch=api.block(t,'looks_switchcostumeto',loop)
    b=t['blocks']; b[loop]['inputs']={'SUBSTACK':[2,switch]}
    menu=api.block(t,'looks_costume',switch,fields={'COSTUME':['Digit 0',None]},shadow=True)
    def val(x):return [1,[4,str(x)]]
    def expr(k):return [3,k,[4,'0']]
    add=api.block(t,'operator_add',switch)
    b[switch]['inputs']={'COSTUME':[3,add,menu]}
    mod=api.block(t,'operator_mod',add)
    b[add]['inputs']={'NUM1':val(1),'NUM2':expr(mod)}
    floor=api.block(t,'operator_mathop',mod,fields={'OPERATOR':['floor',None]})
    b[mod]['inputs']={'NUM1':expr(floor),'NUM2':val(10)}
    div=api.block(t,'operator_divide',floor)
    b[floor]['inputs']={'NUM':expr(div)}
    v=expr([12,var,m['id']])
    if decimal:
        rd=api.block(t,'operator_round',div)
        mul=api.block(t,'operator_multiply',rd,inputs={'NUM1':v,'NUM2':val(10**decimal)})
        b[rd]['inputs']={'NUM':expr(mul)}
        v=expr(rd)
    b[div]['inputs']={'NUM1':v,'NUM2':val(10**place)}
def setup(n,p):
    st=p['targets'][0]
    a,b,c,d=covers.palette(n)
    for t in p['targets']:
        for block in t['blocks'].values():
            if block['opcode']=='data_showvariable':
                block['opcode']='data_hidevariable'
    s=''
    for i,(word,count,x,w,dec) in enumerate(layout[n]):
        col=d if n in (6,13) and i==1 else a
        s+=covers.rect(x,3,w,19,'#070f23',4)
        s+=covers.rect(x+2,7,2.5,11,col,1)
        s+=covers.label(word,x+10,16.5,11,'#f0f5ff',.6,limit=w-9.8*count-20,anchor='start')
        for place in range(count):
            dx=x+w-10-place*10-(5 if dec and place>=dec else 0)
            digit(p,i,dx,12.5,col,place,dec)
        if dec:s+=covers.dot(x+w-10-10*dec+2.5,17,1.3,col)
    src=api.assets[st['costumes'][1]['md5ext']].decode()
    api.costume(st,1,src.replace('</svg>',s+'</svg>'))
def normalize(p):
    # Keep IDs globally distinct so blocks can be copied between sprites.
    for i,t in enumerate(p['targets']):
        b=t['blocks']
        ids={old:f'g{i:03d}b{j:04d}' for j,old in enumerate(b)}
        for v in b.values():
            for k in ['parent','next']:
                if v.get(k)!=None:v[k]=ids[v[k]]
            for arg in v['inputs'].values():
                for j in range(1,len(arg)):
                    if isinstance(arg[j],str):arg[j]=ids[arg[j]]
            if v['opcode']=='control_stop' and 'mutation' not in v:
                v['mutation']=dict(tagName='mutation',children=[],hasnext='false')
        for note in t['comments'].values():
            if note.get('blockId'):note['blockId']=ids[note['blockId']]
        t['blocks']={ids[k]:v for k,v in b.items()}
