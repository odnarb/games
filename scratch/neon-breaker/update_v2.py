"""Apply the v2 brick artwork/layout to the saved project, preserving other code."""
from pathlib import Path
import hashlib,json,zipfile
ROOT=Path(__file__).resolve().parent
with zipfile.ZipFile(ROOT/'Neon Breaker.sb3') as z:
    files={name:z.read(name) for name in z.namelist()}
p=json.loads(files['project.json'])
r=next(t for t in p['targets'] if t['name']=='Brick')
blocks=r['blocks']
art=ROOT/'artwork-v2';art.mkdir(exist_ok=True)
r['costumes']=[]
for name,color,light in [('cyan','#00cfe8','#b5ffff'),('yellow','#ffb900','#fff4a3'),('pink','#f323ad','#ffd0f4')]:
    for hp in range(1,4):
        pips=''.join(f'<rect x="{20+(i-(hp-1)/2)*6}" y="17" width="4" height="3" rx="1" fill="white"/>' for i in range(hp))
        svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="44" height="26" viewBox="0 0 44 26"><defs><linearGradient id="body-{name}-{hp}" x2="0" y2="1"><stop stop-color="{color}"/><stop offset="1" stop-color="{color}" stop-opacity=".65"/></linearGradient></defs><rect x="1" y="1" width="42" height="24" rx="3" fill="#102341" stroke="{color}" stroke-width="2"/><rect x="2" y="2" width="40" height="22" rx="2" fill="url(#body-{name}-{hp})"/><path d="M3 8V3H41" fill="none" stroke="{light}" stroke-width="1.5"/><path d="M3 23H41V8" fill="none" stroke="{color}" stroke-width="2"/><path d="M6 6H38" stroke="white" stroke-opacity=".4"/>{pips}</svg>'''
        data=svg.encode();digest=hashlib.md5(data).hexdigest();filename=digest+'.svg'
        files[filename]=data;costume=f'{name}-{hp}-hit';(art/(costume+'.svg')).write_bytes(data)
        r['costumes'].append(dict(assetId=digest,name=costume,bitmapResolution=1,md5ext=filename,dataFormat='svg',rotationCenterX=22,rotationCenterY=13))
# Exact original geometry inputs; only update the Brick target.
for b in blocks.values():
    for inp in b['inputs'].values():
        if len(inp)>1 and isinstance(inp[1],list) and inp[1][0]==10:
            val=inp[1][1]
            if b['opcode']=='operator_multiply' and val=='24':inp[1][1]='28'
            elif b['opcode']=='operator_multiply' and val=='62':inp[1][1]='48'
            elif b['opcode']=='operator_add' and val=='-186':inp[1][1]='-144'
            elif b['opcode']=='operator_lt' and val=='33':inp[1][1]='28'
            elif b['opcode'] in ['operator_lt','operator_add','operator_subtract'] and val=='15':inp[1][1]='19'
color_id='local_Brick_Color';r['variables'][color_id]=['Color',0]
def block(i,op,inputs,parent=None,fields=None):
    blocks[i]=dict(opcode=op,next=None,parent=parent,inputs=inputs,fields=fields or {},shadow=False,topLevel=False)
def val(n):return [1,[10,str(n)]]
def var(n):return [3,[12,n,'local_Brick_'+n],[10,'']]
# Assign deterministic mixed colors independently of health before each clone.
clone=next(i for i,b in blocks.items() if b['opcode']=='control_create_clone_of')
parent=blocks[clone]['parent']
block('v2_color_add','operator_add',{'NUM1':var('Column'),'NUM2':var('Row')},'v2_color_mod')
block('v2_color_mod','operator_mod',{'NUM1':[2,'v2_color_add'],'NUM2':val(3)},'v2_set_color')
block('v2_set_color','data_setvariableto',{'VALUE':[2,'v2_color_mod']},parent,{'VARIABLE':['Color',color_id]})
blocks[parent]['next']='v2_set_color';blocks['v2_set_color']['next']=clone;blocks[clone]['parent']='v2_set_color'
for i,b in list(blocks.items()):
    if b['opcode']=='looks_switchcostumeto':
        mult=i+'_color';add=i+'_health'
        block(mult,'operator_multiply',{'NUM1':var('Color'),'NUM2':val(3)},add)
        block(add,'operator_add',{'NUM1':[2,mult],'NUM2':var('HP')},i)
        b['inputs']['COSTUME']=[2,add]
r['comments']['guide']['text']='V2: 44×26 neon bricks, centered at (22,13), 48px column spacing and 28px row spacing (4px horizontal gaps, 2px vertical gaps); first column X=-144. Cyan/yellow/pink alternate by column + row, independently of health. Each color has 1–3 pip costumes. Collision half-extents include the 6px ball radius: X=28, Y=19. Color stays fixed as a brick takes damage.'
files['project.json']=json.dumps(p,separators=(',',':')).encode()
with zipfile.ZipFile(ROOT/'Neon Breaker v2.sb3','w',zipfile.ZIP_DEFLATED) as z:
    for name,data in files.items():z.writestr(name,data)
with zipfile.ZipFile(ROOT/'Neon Breaker Artwork v2.zip','w',zipfile.ZIP_DEFLATED) as z:
    for f in art.glob('*.svg'):z.write(f,f.name)
print('Created Neon Breaker v2.sb3 and 9 neon brick costumes.')

# Apply the latest classic layout after rebuilding base v2.
import runpy
runpy.run_path(str(ROOT/"refine_v2.py"))

runpy.run_path(str(ROOT/"progression_30.py"))
