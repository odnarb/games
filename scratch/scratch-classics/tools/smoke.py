"""Deterministic, small subset of Scratch 3 for testing startup paths.

Run: python tools/smoke.py build.  The resulting frames are simulated states,
not screenshots. This is deliberately not Scratch VM. Timing is approximate
(30 fps), collisions use bounding boxes, audio & effects are not rendered.
"""
from pathlib import Path
import argparse, json, math, random, sys, traceback, zipfile

def num(v):
    try:
        f = float(v)
        return int(f) if f.is_integer() else f
    except (TypeError, ValueError):
        return 0

def boolean(v):
    return bool(v) and str(v).lower() not in ("false", "0")

def compare(a,b):
    try:
        return float(a)-float(b)
    except (TypeError, ValueError):
        a,b = str(a).lower(),str(b).lower()
        return (a>b)-(a<b)

def index(v,l):
    if v == "last": return len(l)-1
    return math.floor(num(v))-1

def extent(t):
    c=t["costumes"][t["currentCostume"]]
    return (c["rotationCenterX"]*t["size"]/100, c["rotationCenterY"]*t["size"]/100)

class Stop(Exception): pass

class Playback:
    def __init__(self,filename,seed=12):
        with zipfile.ZipFile(filename) as z:
            p=json.loads(z.read("project.json"))
        self.targets = p["targets"]
        self.byname = {t["name"]:t for t in self.targets}
        self.stage = self.targets[0]
        self.monitors = {m["id"]:m for m in p["monitors"]}
        self.state = {k:v for t in self.targets for group in ("variables","lists") for k,v in t[group].items()}
        self.clock=0
        self.clones=[]
        self.cloneid=0
        self.keys=set()
        self.mouse={"x":50,"y":45}
        self.down=False
        self.trace=[]
        self.tasks=[]
        self.rng=random.Random(seed)
        self.hats={}
        for t in self.targets:
            for k,b in t["blocks"].items():
                if b["topLevel"] and b["opcode"].startswith("event_when"):
                    value=next(iter(b["fields"].values()),[""])[0]
                    self.hats.setdefault((b["opcode"][10:],str(value).casefold()),[]).append((t,k,b["next"]))

    def pos(self,name):
        if name=="_mouse_":return self.mouse
        if name=="_random_":return {"x":self.rng.randint(-240,240),"y":self.rng.randint(-180,180)}
        return self.byname[name]

    def touching(self,t,other):
        w,h=extent(t)
        if other=="_edge_": return abs(t["x"])+w>=240 or abs(t["y"])+h>=180
        if not t.get("visible",True):return False
        if other=="Walls":return False  # Whole-maze box cannot represent paths
        for u in [self.pos(other)]+[c for c in self.clones if c["name"]==other]:
            if not u.get("visible",True):continue
            a,b=(0,0) if other=="_mouse_" else extent(u)
            if abs(t["x"]-u["x"])<w+a and abs(t["y"]-u["y"])<h+b:return True
        return False

    def expr(self,t,id):
        if id is None:return False
        if isinstance(id,list):
            if id[0] in (12,13):return self.state[id[2]][1]
            return num(id[1]) if 4<=id[0]<=8 else id[1]
        b=t["blocks"][id]
        op=b["opcode"]
        f=b["fields"]
        def get(key):return self.expr(t,b["inputs"].get(key,[0,None])[1])
        def n(key):return num(get(key))
        if op.endswith(("menu","_backdrops","_costume","_sounds_menu","sensing_keyoptions")):return next(iter(f.values()))[0]
        if op in ("data_variable","data_listcontents"):return self.state[next(iter(f.values()))[1]][1]
        if "LIST" in f:
            l=self.state[f["LIST"][1]][1]
            if op=="data_itemoflist":
                i=index(get("INDEX"),l)
                return l[i] if 0<=i<len(l) else ""
            if op=="data_lengthoflist":return len(l)
            if op=="data_listcontainsitem":return any(compare(v,get("ITEM"))==0 for v in l)
            if op=="data_itemnumoflist":return next((i+1 for i,v in enumerate(l) if compare(v,get("ITEM"))==0),0)
        if op=="sensing_touchingobject":return self.touching(t,get("TOUCHINGOBJECTMENU"))
        if op=="sensing_keypressed":return get("KEY_OPTION") in self.keys
        if op=="sensing_mousedown":return self.down
        if op=="sensing_mousex":return self.mouse["x"]
        if op=="sensing_mousey":return self.mouse["y"]
        if op=="sensing_timer":return self.clock/30
        if op=="sensing_of":
            u=self.pos(get("OBJECT"))
            key=f["PROPERTY"][0]
            return u.get({"x position":"x","y position":"y"}.get(key,key),0)
        if op=="sensing_distanceto":
            u=self.pos(get("DISTANCETOMENU"))
            return math.hypot(t["x"]-u["x"],t["y"]-u["y"])
        if op=="motion_xposition":return t["x"]
        if op=="motion_yposition":return t["y"]
        if op=="motion_direction":return t["direction"]
        if op=="looks_size":return t["size"]
        if op in ("looks_costumenumbername","looks_backdropnumbername"):
            u=t if op=="looks_costumenumbername" else self.stage
            i=u["currentCostume"]
            return i+1 if f["NUMBER_NAME"][0]=="number" else u["costumes"][i]["name"]
        if op=="operator_not":return not boolean(get("OPERAND"))
        if op=="operator_random":
            a,c=sorted([n("FROM"),n("TO")])
            return self.rng.randint(a,c) if type(a) is type(c) is int else self.rng.uniform(a,c)
        if op=="operator_mathop":
            v=n("NUM")
            return {"abs":abs,"ceiling":math.ceil,"floor":math.floor,"sqrt":math.sqrt,
                "sin":lambda x:math.sin(math.radians(x)),"cos":lambda x:math.cos(math.radians(x)),
                "tan":lambda x:math.tan(math.radians(x))}[f["OPERATOR"][0]](v)
        if op=="operator_round":return math.floor(n("NUM")+.5)
        if op=="operator_join":return str(get("STRING1"))+str(get("STRING2"))
        if op=="operator_letter_of":
            i=int(n("LETTER"))-1
            s=str(get("STRING"))
            return s[i] if 0<=i<len(s) else ""
        if op=="operator_length":return len(str(get("STRING")))
        if "NUM1" in b["inputs"]:
            x,y=n("NUM1"),n("NUM2")
            if op=="operator_add":return x+y
            if op=="operator_subtract":return x-y
            if op=="operator_multiply":return x*y
            if op=="operator_divide":return x/y
            if op=="operator_mod":return x%y
        if "OPERAND1" in b["inputs"]:
            x,y=get("OPERAND1"),get("OPERAND2")
            if op=="operator_and":return boolean(x) and boolean(y)
            if op=="operator_or":return boolean(x) or boolean(y)
            if op=="operator_equals":return compare(x,y)==0
            if op=="operator_lt":return compare(x,y)<0
            if op=="operator_gt":return compare(x,y)>0
        raise NotImplementedError((t["name"],op))

    def costume(self,t,v):
        names=[c["name"] for c in t["costumes"]]
        if v in names:i=names.index(v)
        elif str(v).startswith("next "):i=t["currentCostume"]+1
        elif str(v).startswith("previous "):i=t["currentCostume"]-1
        else:
            try:i=math.floor(float(v)+.5)-1
            except ValueError:raise AssertionError("missing costume: "+str((t["name"],v,names)))
        t["currentCostume"]=i%len(names)
        if t["isStage"]:self.fire("backdropswitchesto",names[t["currentCostume"]])

    def run(self,t,id):
        def arg(key):return b["inputs"].get(key,[0,None])[1]
        def get(key):return self.expr(t,arg(key))
        def n(key):return num(get(key))
        steps=0
        while id is not None:
            steps+=1
            if steps>50000:raise RuntimeError("script did not yield")
            b=t["blocks"][id]
            op=b["opcode"]
            f=b["fields"]
            if op=="procedures_call":
                code=b["mutation"]["proccode"]
                blocks=t["blocks"]
                script=next(d["next"] for d in blocks.values() if d["opcode"]=="procedures_definition" and blocks[d["inputs"]["custom_block"][1]]["mutation"]["proccode"]==code)
                if b["mutation"].get("warp") in ("true",True):
                    for i,_ in enumerate(self.run(t,script)):
                        if i>20000:raise RuntimeError("warp task did not end")
                else:yield from self.run(t,script)
            elif op=="control_create_clone_of":
                v=get("CLONE_OPTION")
                u=t if v=="_myself_" else self.byname[v]
                self.cloneid+=1
                clone=dict(u,cloneId=self.cloneid)
                self.clones.append(clone)
                for k,hat in clone["blocks"].items():
                    if hat["opcode"]=="control_start_as_clone":
                        self.tasks.append({"gen":self.run(clone,hat["next"]),"name":clone["name"],"hat":k,"wake":self.clock,"cancel":False})
            elif op=="control_delete_this_clone":
                if "cloneId" in t:
                    self.clones.remove(t)
                    raise Stop
            elif op in ("control_if","control_if_else"):
                child=arg("SUBSTACK") if boolean(get("CONDITION")) else arg("SUBSTACK2")
                if child:yield from self.run(t,child)
            elif op in ("control_forever","control_repeat_until","control_repeat","control_while"):
                count=math.floor(n("TIMES")+.5) if op=="control_repeat" else math.inf
                while count>0:
                    if op=="control_repeat_until" and boolean(get("CONDITION")):break
                    if op=="control_while" and not boolean(get("CONDITION")):break
                    yield from self.run(t,arg("SUBSTACK"))
                    count-=1
                    yield 1
            elif op=="control_wait_until":
                while not boolean(get("CONDITION")):yield 1
            elif op in ("control_wait","looks_sayforsecs","looks_thinkforsecs"):
                yield max(1,math.ceil(30*n("DURATION" if op=="control_wait" else "SECS")))
            elif op=="control_stop":
                opt=f["STOP_OPTION"][0]
                if opt=="all":
                    for task in self.tasks:task["cancel"]=True
                elif opt.startswith("other"):
                    for task in self.tasks:
                        if task is not self.current and task["name"]==t["name"]:task["cancel"]=True
                if not opt.startswith("other"):raise Stop
            elif op in ("event_broadcast","event_broadcastandwait"):
                tasks=self.fire("broadcastreceived",get("BROADCAST_INPUT"))
                if op=="event_broadcastandwait":
                    while any(not q["cancel"] for q in tasks):yield 1
            elif op in ("data_setvariableto","data_changevariableby"):
                v=self.state[f["VARIABLE"][1]]
                v[1]=get("VALUE") if op=="data_setvariableto" else num(v[1])+n("VALUE")
            elif op in ("data_showvariable","data_hidevariable","data_showlist","data_hidelist"):
                key=next(iter(f.values()))[1]
                if key in self.monitors:self.monitors[key]["visible"]="show" in op
            elif op.startswith("data_") and "LIST" in f:
                l=self.state[f["LIST"][1]][1]
                i=index(get("INDEX"),l)
                if op=="data_addtolist":l.append(get("ITEM"))
                elif op=="data_deletealloflist":l.clear()
                elif op=="data_deleteoflist":
                    if get("INDEX")=="all":l.clear()
                    elif 0<=i<len(l):l.pop(i)
                elif op=="data_insertatlist":
                    if 0<=i<=len(l):l.insert(i,get("ITEM"))
                elif op=="data_replaceitemoflist":
                    if 0<=i<len(l):l[i]=get("ITEM")
                else:raise NotImplementedError(op)
            elif op in ("looks_show","looks_hide"):t["visible"]=op=="looks_show"
            elif op=="looks_switchcostumeto":self.costume(t,get("COSTUME"))
            elif op=="looks_switchbackdropto":self.costume(self.stage,get("BACKDROP"))
            elif op=="looks_nextcostume":self.costume(t,t["currentCostume"]+2)
            elif op=="looks_setsizeto":t["size"]=n("SIZE")
            elif op=="looks_changesizeby":t["size"]+=n("CHANGE")
            elif op=="looks_gotofrontback":
                layer=max(q.get("layerOrder",0) for q in self.targets)+1 if f["FRONT_BACK"][0]=="front" else 0
                t["layerOrder"]=layer
            elif op.startswith("sound_") or op in ("looks_say","looks_think","looks_cleargraphiceffects","looks_seteffectto","looks_changeeffectby","looks_goforwardbackwardlayers"):pass
            elif op=="motion_glidesecstoxy":
                length=max(1,math.ceil(30*n("SECS")))
                x,y=t["x"],t["y"]
                dx,dy=n("X")-x,n("Y")-y
                for i in range(1,length+1):
                    yield 1
                    t["x"],t["y"]=x+dx*i/length,y+dy*i/length
            elif op=="motion_gotoxy":t["x"],t["y"]=n("X"),n("Y")
            elif op=="motion_goto":
                u=self.pos(get("TO"))
                t["x"],t["y"]=u["x"],u["y"]
            elif op=="motion_changexby":t["x"]+=n("DX")
            elif op=="motion_changeyby":t["y"]+=n("DY")
            elif op=="motion_setx":t["x"]=n("X")
            elif op=="motion_sety":t["y"]=n("Y")
            elif op=="motion_pointindirection":t["direction"]=n("DIRECTION")
            elif op=="motion_turnleft":t["direction"]-=n("DEGREES")
            elif op=="motion_turnright":t["direction"]+=n("DEGREES")
            elif op=="motion_movesteps":
                d=math.radians(t["direction"])
                step=n("STEPS")
                t["x"]+=math.sin(d)*step
                t["y"]+=math.cos(d)*step
            elif op=="motion_ifonedgebounce":
                w,h=extent(t)
                if abs(t["x"])>=240-w:
                    t["direction"]=-t["direction"]
                    t["x"]=math.copysign(240-w,t["x"])
                elif abs(t["y"])>=180-h:
                    t["direction"]=180-t["direction"]
                    t["y"]=math.copysign(180-h,t["y"])
            else:raise NotImplementedError((t["name"],id,op))
            id=b["next"]

    def fire(self,kind,value="",sprite=None):
        self.trace.append([self.clock,kind,value,sprite])
        result=[]
        for t,k,start in self.hats.get((kind,str(value).casefold()),[]):
            if sprite and sprite!=t["name"]:continue
            old=next((q for q in self.tasks if not q["cancel"] and q["name"]==t["name"] and q["hat"]==k),None)
            if old:
                if kind=="keypressed":continue
                old["cancel"]=True
            q={"gen":self.run(t,start),"name":t["name"],"hat":k,"wake":self.clock,"cancel":False}
            self.tasks.append(q)
            result.append(q)
        return result

    def tick(self,frames=1):
        for _ in range(frames):
            for i,q in enumerate(self.tasks):
                if i>50000:raise RuntimeError("broadcast recursion")
                if q["cancel"] or q["wake"]>self.clock:continue
                self.current=q
                try:q["wake"]=self.clock+next(q["gen"])
                except (Stop,StopIteration):q["cancel"]=True
            self.tasks=[q for q in self.tasks if not q["cancel"]]
            self.clock+=1

    def key(self,v,duration=1):
        self.keys.add(v)
        self.fire("keypressed",v)
        self.tick(duration)
        self.keys.discard(v)

    def values(self):
        return {v[0]:v[1] for v in self.stage["variables"].values()}

    def frame(self):
        for id,m in self.monitors.items():
            if id in self.state:m["value"]=self.state[id][1]
        return dict(tick=self.clock,events=self.trace,vars=self.values(),monitors=list(self.monitors.values()),
            targets=[{k:v for k,v in t.items() if k not in ("blocks","sounds","comments")} for t in self.targets+self.clones])

def smoke(f,out):
    p=Playback(f)
    n=int(f.name[:2])
    p.fire("flagclicked")
    p.tick(3)
    assert num(p.values()["playing"])==0,"flag should wait for Space"
    assert p.stage["currentCostume"]==0,"title not active"
    for name in ("Play","Cover illustration"):
        if name in p.byname:
            assert p.byname[name]["visible"]
            alt=Playback(f)
            alt.fire("flagclicked")
            alt.tick(3)
            alt.fire("thisspriteclicked",sprite=name)
            alt.tick(4)
            assert alt.values()["playing"]==1 and alt.stage["currentCostume"]==1
            assert not alt.byname["Play"]["visible"] and not alt.byname["Cover illustration"]["visible"]
    p.key("space")
    p.tick(4)
    assert num(p.values()["playing"])==1,"Space did not activate gameplay"
    assert p.stage["currentCostume"]==1,"game backdrop not active"
    # Short deterministic input traces on the upgraded games. No edits to the
    # game state are made to stage a scene. Old builds only get a simple launch.
    if "_" in f.stem[:3]:
        p.tick(175 if n==4 else 6)
    elif n==1:
        for key in ["right"]*9+["up","left","up","up","up"]:
            p.key(key+" arrow")
            p.tick(3)
        assert p.values()["Moves"]>0
    elif n==2:
        p.tick(47)
        p.key("down arrow",15)
        p.key("left arrow",15)
        p.key("up arrow",12)
        assert p.values()["Score"]>=10 and p.values()["Len"]>=5
    elif n==3:
        p.fire("thisspriteclicked",sprite="Cell1")
        p.tick(12)
        p.mouse={"x":125,"y":125}
        p.key("f")
        assert p.values()["Safe Left"]<30
        assert p.values()["cell6"]==2
    elif n==4:
        for offset in [-3,1,4,-1,3,0,-3,0,3]:
            for _ in range(abs(offset)):
                p.key("left arrow" if offset<0 else "right arrow")
            for _ in range(60):
                previous_y=p.values()["PY"]
                p.key("down arrow")
                if p.values()["PY"]>previous_y:break
            p.tick(5)
        assert sum(t["visible"] for t in p.targets if t["name"].startswith("Cell"))>=4
    elif n==5:
        p.key("space",4)
        assert p.values()["Score"]>0
    elif n==6:
        p.tick(11)
        p.key("up arrow",10)
        p.key("w",4)
        p.tick(31)
        assert p.values()["vx"]<0 and p.values()["Pace"]>6
    elif n==7:
        p.key("f",2)
        p.key("right arrow",4)
        p.key("up arrow",3)
        assert p.values()["Shield"]<45 and p.values()["Drift Y"]>0
    elif n==8:
        p.key("right arrow",36)
        p.key("up arrow",11)
        assert p.values()["Fuel"]<100 and abs(p.byname["Lander"]["x"])<65
    elif n==9:
        p.tick(28)
        for _ in range(3):
            p.key("up arrow")
            p.tick()
        assert p.byname["Hopper"]["y"]>-100
    elif n==10:
        p.tick(45)
        for i in (1,2):
            u=p.byname[f"Comet {i}"]
            p.mouse={"x":u["x"],"y":u["y"]-8}
            if i==1:p.key("f")
            else:
                p.down=True
                p.tick()
                p.down=False
            p.tick(4)
        assert p.values()["Score"]>0 and p.values()["Cities"]==6
    elif n>=11:
        from build import module
        module(n).simulate(p)
    else:p.tick(8)
    frame=p.frame()
    vis=[t for t in frame["targets"] if t.get("visible")]
    assert any(" digit " not in t["name"] for t in vis),"empty scene"
    for t in p.targets:
        if " digit " not in t["name"]:continue
        label,place=t["name"].rsplit(" digit ",1)
        value=frame["vars"][label]
        raw=round(value*100) if label=="VSpeed" else int(value)
        expected=(raw//(10**(int(place)-1)))%10
        assert t["visible"] and t["currentCostume"]==expected, f"digit mismatch: {label} place {place}"
    assert num(p.values()["playing"])==1,"game stopped immediately"
    assert all(math.isfinite(t["x"]) and math.isfinite(t["y"]) for t in vis)
    assert all(0<=t["currentCostume"]<len(t["costumes"]) for t in vis)
    (out/f"{n:02d}.json").write_text(json.dumps(frame,indent=1))
    print(f"{f.name} | {p.clock} ticks | {len(vis)} visible |", {m["params"].get("VARIABLE",m["id"]):m["value"] for m in p.monitors.values() if m.get("opcode")=="data_variable"})
    return p

def exercise_round(f):
    """Exercise a complete round in the upgraded collection from regular inputs."""
    n=int(f.name[:2])
    p=Playback(f)
    def start():
        p.fire("flagclicked")
        p.tick(3)
        p.key("space")
        p.tick(4)
    start()
    if n==1:
        # Breadth-first search on the actual directional access tables.
        for sector in range(3):
            queue=[(78,[])]
            seen={78}
            while queue:
                tile,path=queue.pop(0)
                if tile==11:break
                for name,grids in p.stage["lists"].values():
                    delta={"left":-1,"right":1,"up":-11,"down":11}.get(name)
                    if not delta:continue
                    dst=tile+delta
                    if dst not in seen and grids[sector][tile-1]=="1":
                        queue.append((dst,path+[name]))
                        seen.add(dst)
            else:raise AssertionError(f"unreachable portal in sector {sector+1}")
            for name in path:
                p.key(name+" arrow")
                p.tick(3)
            p.tick(15)
        assert p.values()["Sector"]==3 and p.values()["Tile"]==11
    elif n==2:
        p.tick(140)
        assert p.values()["Score"]>=10
    elif n==3:
        p.fire("thisspriteclicked",sprite="Cell1")
        p.tick(20)
        mine=p.values()["Field"].index("9")+1
        p.fire("thisspriteclicked",sprite="Cell"+str(mine))
        p.tick(10)
    elif n==4:
        for i in range(200):
            if not p.values()["playing"]:break
            p.key("down arrow")
        p.tick(80)
    elif n in (5,6,7,10):
        p.tick({5:1200,6:800,7:4000,10:260}[n])
        if n==6:assert max(p.values()["P1"],p.values()["P2"])==7
    elif n==8:
        p.key("right arrow",42)
        while p.byname["Lander"]["y"]>-124 and p.clock<200:
            if p.values()["vy"]<-2.2:p.key("up arrow")
            else:p.tick()
        p.tick(3)
        assert p.values()["Score"]>100,"expected fuel bonus on soft touchdown"
        p.tick(60)
        assert p.values()["Approach"]>0,"next approach did not change sides"
        print(f"{f.name} | touchdown, fuel bonus, next approach")
        return
    elif n==9:
        for i in range(90):
            if not p.values()["playing"]:break
            p.key("up arrow")
            p.tick(4)
        p.tick(20)
    assert p.values()["playing"]!=1, "round did not finish"
    panel=next(t for t in p.targets if t["name"] in ("Finish","Results","Round result"))
    assert panel["visible"],"missing result panel"
    result=panel["costumes"][panel["currentCostume"]]["name"]
    if n==7:
        # Green flag stops every prior thread before the flag scripts run.
        p.tasks.clear()
        p.clones.clear()
        start()
    else:
        p.key("space")
        p.tick(5)
    assert p.values()["playing"]==1 and not panel["visible"],"restart failed"
    print(f"{f.name} | {result} | restarted")

if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory",type=Path)
    parser.add_argument("--out",type=Path,default=Path(__file__).resolve().parent/"frames")
    parser.add_argument("--extended",action="store_true",help="exercise full round and restart controls on upgraded projects")
    args=parser.parse_args()
    args.out.mkdir(parents=True,exist_ok=True)
    files=sorted(args.directory.glob("*.sb3"))
    failed=0
    for f in files:
        try:
            p=smoke(f,args.out)
            if args.extended:
                if int(f.name[:2])<=10:exercise_round(f)
                else:
                    from build import module
                    module(int(f.name[:2])).extended(p)
                    print(f"{f.name} | round and restart passed")
        except Exception:
            print(f.name,"failed",file=sys.stderr)
            traceback.print_exc()
            failed+=1
    if not files:raise SystemExit("no .sb3 files found")
    if failed:raise SystemExit(f"{failed} of {len(files)} startup simulations failed")
