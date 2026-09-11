"""Apply the shorter, full-width classic brick layout to v2 (idempotent)."""
from pathlib import Path
import json,zipfile,hashlib
R=Path(__file__).resolve().parent
path=R/'Neon Breaker v2.sb3'
with zipfile.ZipFile(path) as z: files={n:z.read(n) for n in z.namelist()}
p=json.loads(files['project.json']);brick=next(t for t in p['targets'] if t['name']=='Brick')
for c in brick['costumes']:
 old=files[c['md5ext']].decode()
 if 'height="26"' in old:
  # Scale vector drawing vertically, retaining its 44px width and exact bounds.
  body=old[old.index('>')+1:old.rfind('</svg>')]
  old='<svg xmlns="http://www.w3.org/2000/svg" width="44" height="18" viewBox="0 0 44 18"><g transform="scale(1 0.6923076923076923)">'+body+'</g></svg>'
 data=old.encode();digest=hashlib.md5(data).hexdigest();c.update(assetId=digest,md5ext=digest+'.svg',rotationCenterY=9)
 files[c['md5ext']]=data;(R/'artwork-v2'/f'{c["name"]}.svg').write_bytes(data)
for b in brick['blocks'].values():
 for inp in b['inputs'].values():
  if len(inp)>1 and isinstance(inp[1],list) and inp[1][0]==10:
   key=(b['opcode'],str(inp[1][1]))
   replacements={('control_repeat','7'):'10',('operator_multiply','48'):'46',('operator_multiply','28'):'20',('operator_add','-144'):'-207',('operator_lt','19'):'15',('operator_add','19'):'15',('operator_subtract','19'):'15'}
   if key in replacements:inp[1][1]=replacements[key]
stage=next(t for t in p['targets'] if t['isStage'])
for b in stage['blocks'].values():
 if b['opcode']=='data_setvariableto' and b['fields']['VARIABLE'][0]=='Rows':
  expr=stage['blocks'][b['inputs']['VALUE'][1]]
  assert expr['opcode']=='operator_add'
  expr['inputs']['NUM1']=[1,[10,'6']]
brick['comments']['guide']['text']='Classic layout: 10 columns of 44×18 bricks, 46px column pitch, 20px row pitch; 2px gaps. X starts at -207, Y at 94, leaving the open top lane. Level 1 starts with six rows; later levels add up to ten. Collision half-extents including ball radius: 28 horizontal, 15 vertical. Pips show health; colors are independent of health.'
files['project.json']=json.dumps(p,separators=(',',':')).encode()
with zipfile.ZipFile(path,'w',zipfile.ZIP_DEFLATED) as z:
 for n,d in files.items():z.writestr(n,d)
with zipfile.ZipFile(R/'Neon Breaker Artwork v2.zip','w',zipfile.ZIP_DEFLATED) as z:
 for f in (R/'artwork-v2').glob('*.svg'):z.write(f,f.name)
print('Updated v2: 44×18 bricks; 10 columns; 6–10 rows; 2px gaps; open top lane.')
