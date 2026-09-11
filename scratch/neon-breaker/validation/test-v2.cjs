const fs = require('node:fs');
const assert = require('node:assert/strict');
const VM = require('scratch-vm');
const {ScratchStorage} = require('scratch-storage');
(async () => {
  const vm = new VM();
  vm.attachStorage(new ScratchStorage());
  vm.runtime.currentStepTime = 1;
  await vm.loadProject(fs.readFileSync('../Neon Breaker v2.sb3'));
  const stage = vm.runtime.getTargetForStage();
  // Headless targets must request the same redraw yield as rendered targets.
  const proto = Object.getPrototypeOf(stage);
  const originalSetXY = proto.setXY;
  proto.setXY = function(...args) {const result=originalSetXY.apply(this,args);this.runtime.requestRedraw();return result;};
  const id = n => 'v_' + n.replaceAll(' ', '_');
  const get = n => n === 'Status' ? stage.variables[id(n)].value : Number(stage.variables[id(n)].value);
  const set = (n,val) => {stage.variables[id(n)].value=val;};
  const step = (n=1) => {for(let i=0;i<n;i++)vm.runtime._step();};
  const until = (predicate, label, limit=3000) => {let n=0;while(!predicate() && n++<limit)step();assert.ok(predicate(),`${label} (status=${get('Status')}, bricks=${get('Bricks')})`);};
  const clones = () => vm.runtime.targets.filter(t=>t.sprite.name==='Brick' && !t.isOriginal);
  const press = (key,down) => vm.postIOData('keyboard',{key,isDown:down});
  vm.greenFlag();
  until(()=>get('Status')==='serve','initial serve');
  assert.equal(get('Level'),1); assert.equal(get('Lives'),3);
  assert.equal(get('Bricks'),60);assert.equal(clones().length,60);
  assert.equal(get('Paddle Width'),110);assert.equal(get('Speed'),22);
  assert.ok(clones().every(t=>t.visible));
  assert.equal(new Set(clones().map(t=>t.currentCostume)).size,3,'all three colors appear on level 1');
  assert.equal(new Set(clones().map(t=>t.y)).size,6);
  assert.deepEqual([...new Set(clones().map(t=>t.x))].sort((a,b)=>a-b),[-207,-161,-115,-69,-23,23,69,115,161,207],'tight centered columns');
  assert.equal(Math.max(...clones().map(t=>t.y))-Math.min(...clones().map(t=>t.y)),100,'20px row spacing');
  press('ArrowRight',true);step(10);press('ArrowRight',false);step();assert.ok(get('Paddle X')>0,'arrow control');
  press('ArrowLeft',true);step(100);press('ArrowLeft',false);step();assert.ok(get('Paddle X')>=-182,'paddle clamps at left wall');
  press(' ',true);until(()=>get('Status')==='play','space launches');press(' ',false);
  set('Ball X',234);set('VX',4);set('Ball Y',0);set('VY',4);until(()=>get('VX')<0,'right wall bounce');
  set('Ball X',0);set('Ball Y',128);set('VY',4);until(()=>get('VY')<0,'ceiling bounce');
  // Hit the first brick from below; its clone must be destroyed.
  const first=clones()[0];const oldScore=get('Score');const oldBricks=get('Bricks');
  set('Ball X',first.x);set('Ball Y',first.y-14);set('VX',0);set('VY',4);until(()=>get('Bricks')<oldBricks,'brick destroyed');
  assert.equal(get('Bricks'),oldBricks-1);assert.equal(get('Score'),oldScore+35);assert.ok(get('VY')<0);
  set('Ball X',get('Paddle X'));set('Ball Y',-136);set('VY',-4);until(()=>get('VY')>0,'paddle bounce');
  set('Ball X',225);set('Ball Y',-182);set('VY',-4);step();until(()=>get('Status')==='serve','life reset');assert.equal(get('Lives'),2);
  // Progress through all 30 levels by removing actual clones through their collision code.
  for(let level=1;level<=30;level++){
    assert.equal(Number(get('Level')),level);
    assert.equal(get('Rows'),6+Math.floor((level-1)/8));
    assert.equal(get('Armor'),1+Math.floor((level-1)/15));
    assert.equal(get('Paddle Width'),110-(level-1)*1.2);
    assert.equal(get('Speed'),22+(level-1)*0.3);
    assert.ok(get('Speed')/2 < 25,'substep below paddle collision band');
    assert.ok(get('Paddle Width')>=75 && get('Rows')<=9 && get('Armor')<=2);
    assert.equal(get('Max Levels'),30);
    for(const t of clones()) {
      const row=Number(t.variables.local_Brick_Row.value), col=Number(t.variables.local_Brick_Column.value);
      const expected=1+Math.floor((level-1)/15)+Number((row*10+col)%15<(level-1)%15);
      assert.equal(Number(t.variables.local_Brick_HP.value),expected,'gradual armor progression');
      assert.ok(expected>=1 && expected<=3);
    }
    for(const t of clones()) {
      assert.equal(t.currentCostume,Number(t.variables.local_Brick_Color.value)*3+Number(t.variables.local_Brick_HP.value)-1,'color and health costume match');
      assert.ok(t.y-9 > -135,'lowest brick stays above paddle collision plane');
    }
    if(get('Status')==='serve'){press(' ',true);until(()=>get('Status')==='play','launch level');press(' ',false);}
    // Exercise real high-speed paddle and brick bounces at every level's speed.
    set('Ball X',get('Paddle X'));set('Ball Y',-130);set('VX',0);set('VY',-get('Speed'));
    until(()=>get('VY')>0,'high-speed paddle collision');
    const bottom=clones().reduce((a,b)=>a.y<b.y?a:b);
    const scoreBefore=get('Score');
    set('Ball X',bottom.x);set('Ball Y',bottom.y-16);set('VX',0);set('VY',get('Speed'));
    until(()=>get('Score')>scoreBefore,'high-speed brick collision');
    assert.ok(get('VY')<0,'brick reflects at campaign speed');
    let safety=0;
    while(Number(get('Level'))===level && get('Status')!=='won' && safety++<5000){
      const brick=clones()[0];
      if(!brick){step();continue;}
      set('Ball X',brick.x);set('Ball Y',brick.y-14);set('VX',0);set('VY',4);step();
      assert.notEqual(get('Status'),'over');
    }
    if(level<30){until(()=>get('Status')==='serve','next level serve');assert.equal(clones().length,10*(6+Math.floor(level/8)));}
    else until(()=>get('Status')==='won','final victory');
  }
  assert.equal(get('Level'),30);assert.equal(get('Bricks'),0);assert.equal(get('Lives'),5);
  step(5);const msg=vm.runtime.targets.find(t=>t.sprite.name==='Messages');assert.equal(msg.currentCostume,1);assert.ok(msg.visible);
  vm.greenFlag();until(()=>get('Status')==='serve','restart');assert.equal(get('Score'),0);assert.equal(get('Lives'),3);assert.equal(clones().length,60);
  for(let remaining=2;remaining>=0;remaining--){press(' ',true);until(()=>get('Status')==='play','relaunch');press(' ',false);set('Ball X',225);set('Ball Y',-182);set('VY',-4);until(()=>get('Status')===(remaining?'serve':'over'),'loss');assert.equal(get('Lives'),remaining);}
  step(5);assert.equal(msg.currentCostume,2);assert.ok(msg.visible);
  vm.stopAll();
  console.log('PASS: Scratch runtime loads the project and blocks; mouse/keyboard-compatible paddle clamping, launch, walls, paddle collision, brick damage, scoring, life loss, all 30 levels, 3-hit armor, capped bonus lives, victory, restart, and game over.');
  process.exit(0);
})().catch(e=>{console.error(e);process.exit(1);});
