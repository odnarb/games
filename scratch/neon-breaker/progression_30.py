"""Patch v2 with a bounded 30-level progression, preserving the current layout."""
from pathlib import Path
import json,zipfile,hashlib
R=Path(__file__).resolve().parent
path=R/'Neon Breaker v2.sb3'
with zipfile.ZipFile(path) as z:files={n:z.read(n) for n in z.namelist()}
p=json.loads(files['project.json']);stage=next(t for t in p['targets'] if t['isStage']);brick=next(t for t in p['targets'] if t['name']=='Brick')
class Expr:
 def __init__(self,t):self.blocks=t['blocks'];self.t=t;self.n=0
 def literal(self,n):return [1,[10,str(n)]]
 def var(self,n):return [3,[12,n,('local_Brick_'+n) if n in ['Row','Column'] else 'v_'+n.replace(' ','_')],[10,'']]
 def make(self,op,inputs,fields=None):
  self.n+=1;i='p30_'+str(self.n)
  # Permit reruns without overwriting an existing expression.
  while i in self.blocks:self.n+=1;i='p30_'+str(self.n)
  self.blocks[i]=dict(opcode=op,next=None,parent=None,inputs=inputs,fields=fields or {},shadow=False,topLevel=False)
  for value in inputs.values():
   if isinstance(value[1],str):self.blocks[value[1]]['parent']=i
  return [2,i]
 def op(self,op,a,b):
  keys=('OPERAND1','OPERAND2') if op in ['lt','gt','equals'] else ('NUM1','NUM2')
  return self.make('operator_'+op,{keys[0]:a,keys[1]:b})
 def floor(self,a):return self.make('operator_mathop',{'NUM':a},{'OPERATOR':['floor',None]})
 def age(self):return self.op('subtract',self.var('Level'),self.literal(1))
 def replace(self,b,value):
  def drop(inp):
   if len(inp)>1 and isinstance(inp[1],str):
    old=self.blocks.pop(inp[1],None)
    if old:
     for sub in old['inputs'].values():drop(sub)
  drop(b['inputs']['VALUE']);b['inputs']['VALUE']=value
  if isinstance(value[1],str):self.blocks[value[1]]['parent']=next(i for i,x in self.blocks.items() if x is b)
s=Expr(stage)
for b in list(stage['blocks'].values()):
 if b['opcode']!='data_setvariableto':continue
 name=b['fields']['VARIABLE'][0];a=s.literal
 if name=='Max Levels':s.replace(b,a(30))
 elif name=='Speed':s.replace(b,s.op('add',a(22),s.op('multiply',s.age(),a(.3))))
 elif name=='Paddle Width':s.replace(b,s.op('subtract',a(110),s.op('multiply',s.age(),a(1.2))))
 elif name=='Rows':s.replace(b,s.op('add',a(6),s.floor(s.op('divide',s.age(),a(8)))))
 elif name=='Armor':s.replace(b,s.op('add',a(1),s.floor(s.op('divide',s.age(),a(15)))))
stage['variables']['v_Max_Levels'][1]=30
r=Expr(brick)
for b in list(brick['blocks'].values()):
 if b['opcode']=='data_setvariableto' and b['fields']['VARIABLE'][0]=='HP':
  # Spread extra armor uniformly throughout the grid; increases every level.
  pattern=r.op('mod',r.op('add',r.op('multiply',r.var('Row'),r.literal(10)),r.var('Column')),r.literal(15))
  extra=r.op('lt',pattern,r.op('mod',r.age(),r.literal(15)))
  r.replace(b,r.op('add',r.var('Armor'),extra))
stage['comments']['guide']['text']='30-level progression. Speed = 22 + 0.3×(Level−1); paddle width = 110 − 1.2×(Level−1); rows = 6 + floor((Level−1)/8). Armor base = 1 + floor((Level−1)/15). Bricks gradually gain one extra hit via their row/column pattern. Within levels 1–30: speed 22–30.7, paddle 110–75.2, rows 6–9, health 1–3. Existing bonus lives cap at 5. Level 30 clears to victory.'
brick['comments']['guide']['text']+=' 30-level mode uses 6–9 rows. HP = Armor + (((Row×10+Column) mod 15) < ((Level−1) mod 15)). Numeric true adds one hit; colors remain independent of HP. Every level adds armor to another portion of the grid, with no health above 3.'
for t in p['targets']:
 for c in t['costumes']:
  if c['dataFormat']!='svg':continue
  text=files[c['md5ext']].decode();new=text.replace('8 LEVEL CHALLENGE','30 LEVEL CHALLENGE').replace('ALL 8 LEVELS CLEARED!','ALL 30 LEVELS CLEARED!')
  if new!=text:
   # Fit the longer victory title within its existing panel.
   if 'ALL 30 LEVELS' in new:new=new.replace('font-size="22"','font-size="20"')
   data=new.encode();digest=hashlib.md5(data).hexdigest();c.update(assetId=digest,md5ext=digest+'.svg');files[c['md5ext']]=data
   (R/'artwork'/f'{c["name"]}.svg').write_bytes(data)
files['project.json']=json.dumps(p,separators=(',',':')).encode()
with zipfile.ZipFile(path,'w',zipfile.ZIP_DEFLATED) as z:
 for n,data in files.items():z.writestr(n,data)
print('Updated v2: 30 levels, start speed 22, bounded speed/paddle/rows/armor.')
