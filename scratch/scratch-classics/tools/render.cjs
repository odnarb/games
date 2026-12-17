const fs=require('node:fs'), sharp=require('sharp'), {execFileSync}=require('node:child_process')
const dir=process.argv[2]||'build', scale=2, W=480*scale,H=360*scale, out=process.argv[3]||'tools/render'
fs.mkdirSync(out,{recursive:true})
const raster=async(svg)=>sharp(Buffer.from(svg),{density:72*scale}).png().toBuffer()
const img = async (n,game)=>{
  const pre=String(n).padStart(2,'0'),file=dir+'/'+fs.readdirSync(dir).find(x=>x.startsWith(pre)&&x.endsWith('.sb3'))
  const asset=k=>execFileSync('unzip',['-p',file,k],{maxBuffer:4000000})
  let data=JSON.parse(asset('project.json')), p=game?JSON.parse(fs.readFileSync('tools/frames/'+pre+'.json')):data
  let key=game?'play':'title'
  let stage = p.targets[0], bg = stage.costumes[game?stage.currentCostume:0]
  let layers=[],cache={}
  if(!game){
    for(const t of data.targets.filter(t=>t.visible)){
      const c=t.costumes[t.currentCostume]
      const input=c.dataFormat==='jpg'?asset(c.md5ext):await raster(asset(c.md5ext))
      layers.push({input,left:(240+t.x)*scale-c.rotationCenterX*scale/c.bitmapResolution,top:(180-t.y)*scale-c.rotationCenterY*scale/c.bitmapResolution})
    }
  }
  if(game){
    for(const t of p.targets.filter(t=>t.visible).sort((a,b)=>a.layerOrder-b.layerOrder)){
      const c=t.costumes[t.currentCostume],k=c.md5ext
      let rotate=t.rotationStyle==='all around'?t.direction-90:0
      if(!cache[k])cache[k]=asset(k).toString()
      let svg=cache[k]
      let body=svg.slice(svg.indexOf('>',svg.indexOf('<svg'))+1,svg.lastIndexOf('</svg>'))
      let layer='<svg width="480" height="360" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 360"><g transform="translate('+(240+t.x)+' '+(180-t.y)+') rotate('+rotate+') scale('+t.size/100+') translate('+(-c.rotationCenterX)+' '+(-c.rotationCenterY)+')">'+body+'</g></svg>'
      layers.push({input:await raster(layer),left:0,top:0})
    }
    let hud=''
    for(const m of p.monitors.filter(m=>m.visible)){
      const text=m.params.VARIABLE,w=Math.round(6.8*text.length)+59
      let value=typeof m.value==='number'?Math.round(m.value*100)/100:m.value
      hud+='<g transform="translate('+m.x+' '+m.y+')"><rect width="'+w+'" height="21" rx="4" fill="#ebeef2" stroke="#c8d0de"/><rect width="40" height="16" rx="4" fill="#ff8c1a" x="'+(w-43)+'" y="2.5"/><g font-family="Liberation Sans, sans-serif" font-size="12"><text x="6" y="15" font-weight="bold" fill="#505875">'+text+'</text><text fill="white" x="'+(w-23)+'" y="15" text-anchor="middle">'+value+'</text></g></g>'
    }
    if(hud)layers.push({input:await raster('<svg width="480" height="360" xmlns="http://www.w3.org/2000/svg">'+hud+'</svg>'),left:0,top:0})
  }
  await sharp(await raster(asset(bg.md5ext))).composite(layers).png().toFile(out+'/'+key+pre+'.png')
}
const sheet=async (name,cols=2,w=480,types=['title','play'])=>{
  let layers=[],g=8,i=0,h=w*.75
  for(let j=1;j<=15;j++)for(const k of types){
    const f=out+'/'+k+String(j).padStart(2,'0')+'.png'
    if(!fs.existsSync(f))continue
    layers.push({input:await sharp(f).resize(w).png().toBuffer(),top:g+Math.floor(i/cols)*(h+g),left:g+i%cols*(w+g)})
    i++
  }
  if(i)await sharp({create:{width:cols*(w+g)+g,height:Math.ceil(i/cols)*(h+g)+g,channels:3,background:'#121421'}}).composite(layers).png().toFile(out+'/'+name+'.png')
}
// Keep the individual screenshots at twice the Scratch stage resolution.
// Group each title and round so the gallery works even when viewed on its own.
async function gallery(){
 const files=fs.readdirSync(dir).filter(x=>x.endsWith('.sb3')).sort()
 if(files.length!==15)throw Error('Build and simulate all 15 games before refreshing the gallery.')
 fs.mkdirSync('screenshots',{recursive:true})
 const w=320,h=240,g=18,part=5,group=2*w+part,rows=5,cols=3
 const layers=[]
 for(const [i,file] of files.entries()){
   const stem=file.slice(0,-4), pre=stem.slice(0,2)
   const x=g+(i%cols)*(group+g), y=g+Math.floor(i/cols)*(h+g)
   for(const key of ['title','play']){
     const path=out+'/'+key+pre+'.png', scene=key==='title'?'title':'gameplay'
     await sharp(path).jpeg({quality:91,mozjpeg:true,chromaSubsampling:'4:4:4'}).toFile('screenshots/'+stem+'-'+scene+'.jpg')
     layers.push({input:await sharp(path).resize(w,h).png().toBuffer(),left:x+(key==='title'?0:w+part),top:y})
   }
 }
 await sharp({create:{width:cols*(group+g)+g,height:rows*(h+g)+g,channels:3,background:'#0b0e1c'}})
   .composite(layers).png({palette:true,colours:256,dither:0.42,effort:8})
   .toFile('Arcade-Preview.png')
}
;(async()=>{
 for(let n=1;n<=15;n++){
   if(!fs.readdirSync(dir).some(x=>x.startsWith(String(n).padStart(2,'0')))) continue
   await img(n,false)
   if(dir==='build')await img(n,true)
 }
 await sheet('titles',2,480,['title'])
 await sheet('games',2,480,['play'])
 await sheet('preview',6,320)
 if(dir==='build' && out==='tools/render')await gallery()
})()
