"""Build the individual projects from both Scratch collections."""
import api,covers,hud
import importlib,io,sys,hashlib,re,json,zipfile,traceback
from pathlib import Path
def module(n):
    if not 1<=n<=15: raise ValueError('Choose a game from 1 to 15')
    name=['maze','puzzles','arcade','orbit','city'][(n-1)//2] if n<=10 else ['bugs','lights','duel','joust','whack'][n-11]
    return importlib.import_module(name)
def build(n):
    mod=module(n)
    api.reset()
    source=next(Path('base').glob(f'{n:02d}_*.sb3'))
    with zipfile.ZipFile(source) as z:
        p=json.loads(z.read('project.json'))
        for key in z.namelist():
            if key!='project.json':api.assets[key]=z.read(key)
        mod.upgrade(n,p,z,api)
    st=p['targets'][0]
    api.costume(st,0,covers.cover(n,p))
    if n in (3,4,5,6,7,11,12,14,15):covers.result(n,p)
    for k,v in list(st['blocks'].items()):
        if v['opcode']=='event_broadcast' and 'START' in str(v['inputs']):
            api.sound(st,k,'start')
            break
    for i,m in enumerate(p['monitors']):
        m.update(x=8+116*i,y=3)
    hud.setup(n,p)
    covers.title_sprites(n,p)
    hud.normalize(p)
    p['meta']['agent']='Scratch Classics / Arcade Edition'
    refs=set(c['md5ext'] for t in p['targets'] for c in t['costumes']+t['sounds'])
    out=Path('build')/(f'{n:02d}-'+covers.names[n].replace(' ','-')+'.sb3')
    out.parent.mkdir(exist_ok=True)
    with zipfile.ZipFile(out,'w') as z:
        def write(key,b):
            info=zipfile.ZipInfo(key,(2026,12,16,0,0,0))
            z.writestr(info,b,compress_type=zipfile.ZIP_DEFLATED,compresslevel=9)
        write('project.json',json.dumps(p,separators=(',',':')))
        for ref in sorted(refs):write(ref,api.assets[ref])
    print(out,len(refs),'assets',sum(len(t['blocks']) for t in p['targets']),'blocks')
if __name__=='__main__':
    errs=[]
    for n in (list(map(int,sys.argv[1:])) or range(1,16)):
        try:build(n)
        except Exception as e:traceback.print_exc();errs.append(n)
    if errs:sys.exit('Build failed: '+str(errs))
