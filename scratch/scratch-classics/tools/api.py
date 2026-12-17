"""Small utilities for authoring Scratch 3 assets and event blocks."""
import hashlib,math,wave,io,struct,random,re
from xml.etree import ElementTree as ET
assets={}
def reset():
    assets.clear()
def asset(b,ext):
    digest=hashlib.md5(b).hexdigest()
    key=f'{digest}.{ext}'
    assets[key]=b
    return dict(assetId=digest,md5ext=key,dataFormat=ext)
def costume(target,index,svg):
    if isinstance(svg,str):svg=svg.encode()
    ET.fromstring(svg)
    item=target['costumes'][index]
    item.update(asset(svg,'svg'),bitmapResolution=1)
    return item
def addcostume(target,name,svg,cx,cy):
    target['costumes'].append(dict(name=name,rotationCenterX=cx,rotationCenterY=cy))
    return costume(target,-1,svg)
def svg(w,h,body):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{body}</svg>'
def tone(name):
    # start frequency, end frequency, duration in milliseconds
    notes={
        'coin': [(784,784,55),(1175,1175,110)],
        'hit': [(210,52,98)],
        'win': [(523,523,88),(659,659,88),(784,784,90),(1047,1047,220)],
        'lose': [(440,392,100),(330,294,100),(247,131,230)],
        'jump': [(300,830,97)],
        'tap': [(444,306,48)],
        'zap': [(1080,154,92)],
        'start':[(392,392,75),(587,587,75),(784,784,140)]
    }
    fr=22050
    samp=bytearray()
    for start,end,ms in notes[name]:
        N=int(ms*fr/1000)
        for i in range(N):
            r=i/N
            a=2*math.pi*(i/fr)*(start+0.5*r*(end-start))
            value=math.sin(a)+0.19*math.sin(a*3)+0.09*math.sin(a*5)
            env=min(i/80,1)*(1-r)**0.85*min(1,(N-i)/98)
            samp.extend(struct.pack('<h',int(9050*value*env)))
    data=io.BytesIO()
    with wave.open(data,'wb') as w:
        w.setparams((1,2,fr,0,'NONE','not compressed'))
        w.writeframes(samp)
    return dict(asset(data.getvalue(),'wav'),name=name,format='',rate=fr,sampleCount=len(samp)//2)
def block(t,opcode,parent=None,inputs=None,fields=None,shadow=False,x=30,y=40,key=None):
    b=t['blocks']
    ident=key or ('ac_%04d'%len(b))
    while ident in b: ident+='x'
    v=dict(opcode=opcode,parent=parent,inputs=inputs or {},fields=fields or {},shadow=shadow,topLevel=parent is None,next=None)
    if parent is None:v.update(x=x,y=y)
    b[ident]=v
    return ident
def append(t,after,opcode,inp=None,fields=None):
    b=t['blocks']
    new=block(t,opcode,after,inp,fields)
    nxt=b[after]['next']
    b[after]['next']=new
    b[new]['next']=nxt
    if nxt:b[nxt]['parent']=new
    return new
def sound(target,after_block_id,name):
    if name not in [s['name'] for s in target['sounds']]:
        target['sounds'].append(tone(name))
    new=append(target,after_block_id,'sound_play')
    menu=block(target,'sound_sounds_menu',new,fields={'SOUND_MENU':[name,None]},shadow=True)
    target['blocks'][new]['inputs']={'SOUND_MENU':[1,menu]}
    return new
