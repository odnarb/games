"""Check archive integrity and block graph invariants with no external dependencies."""
import hashlib,json,io,sys,wave
from collections import Counter
from xml.etree import ElementTree as ET
from pathlib import Path
from zipfile import ZipFile
def check(path):
    with ZipFile(path) as z:
        assert z.testzip() is None
        assert len(z.namelist())==len(set(z.namelist()))
        raw=z.read('project.json')
        p=json.loads(raw);ts=p['targets'];stage=ts[0]
        assert len({t['name'] for t in ts})==len(ts)
        assert stage['isStage'] and not p['extensions']
        assert stage['costumes'][stage['currentCostume']]['name']=='TITLE'
        assert {t['name'] for t in ts if t.get('visible')}=={'Cover illustration','Play'}
        assert all(not m['visible'] for m in p['monitors'])
        assert not any(v[2:] for v in stage['variables'].values())
        files={'project.json'}; used=set()
        for t in ts:
            assert t['costumes'] and 0<=t['currentCostume']<len(t['costumes'])
            for c in t['costumes']+t['sounds']:
                key=c['md5ext']
                if key in files:continue
                data=z.read(key)
                assert key==c['assetId']+'.'+c['dataFormat']
                assert hashlib.md5(data).hexdigest()==c['assetId']
                if key.endswith('.svg'):
                    tree=ET.fromstring(data)
                    assert tree.tag.endswith('svg') and 'viewBox' in tree.attrib
                    refs=[v.attrib['id'] for v in tree.iter() if 'id' in v.attrib]
                    assert len(refs)==len(set(refs)),(t['name'],c['name'],Counter(refs).most_common(3))
                    assert not any(n.tag.endswith('script') for n in tree.iter())
                elif key.endswith('.jpg'):
                    assert data.startswith(bytes.fromhex('ffd8')) and data.endswith(bytes.fromhex('ffd9'))
                    assert c['bitmapResolution']==2 and c['rotationCenterX']==480 and c['rotationCenterY']==144
                elif key.endswith('.wav'):
                    with wave.open(io.BytesIO(data),'rb') as wav:
                        assert wav.getnframes()==c['sampleCount'] and wav.getframerate()==c['rate']
                else:raise AssertionError(key)
                files.add(key)
            b=t['blocks'];local=set()
            ids={**stage['variables'],**stage['lists'],**t['variables'],**t['lists']}
            for k,v in b.items():
                assert k not in used
                used.add(k)
                assert bool(v['topLevel'])==(v['parent'] is None),(t['name'],k,v)
                if v['topLevel']:assert not v['shadow'] and 'x' in v and 'y' in v
                if v['opcode']=='sound_sounds_menu':
                    assert v['fields']['SOUND_MENU'][0] in [c['name'] for c in t['sounds']]
                for keyref,val in v['fields'].items():
                    if keyref in ('VARIABLE','LIST'):assert ids[val[1]][0]==val[0],(t['name'],k,val)
                    if keyref=='BROADCAST_OPTION':assert stage['broadcasts'][val[1]]==val[0]
                def edge(child):
                    assert child in b and b[child]['parent']==k,(t['name'],k,child,b.get(child))
                    assert child not in local,(k,child)
                    local.add(child)
                if v['next']:edge(v['next'])
                for param,arg in v['inputs'].items():
                    assert arg[0] in (1,2,3) and len(arg)==(3 if arg[0]==3 else 2)
                    for i,child in enumerate(arg[1:]):
                        if isinstance(child,str):
                            edge(child)
                            assert b[child]['shadow']==(arg[0]==1 or i==1),(t['name'],k,v['opcode'],param,b[child])
                        elif isinstance(child,list):
                            if child[0]==11:assert stage['broadcasts'][child[2]]==child[1]
                            if child[0] in (12,13):assert ids[child[2]][0]==child[1]
            assert local=={k for k,v in b.items() if not v['topLevel']}
            for k in b:
                past=set()
                while k:
                    assert k not in past
                    past.add(k);k=b[k]['parent']
        assert set(z.namelist())==files
        print(f'{path.name}   {len(used)} blocks   {len(files)-1} assets   {len(raw)} JSON bytes')
if __name__=='__main__':
    files=sorted(Path(sys.argv[1] if len(sys.argv)>1 else 'build').glob('*.sb3'))
    assert [int(f.name[:2]) for f in files]==list(range(1,16))
    for f in files:check(f)
