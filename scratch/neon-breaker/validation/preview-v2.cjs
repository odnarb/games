const fs=require('node:fs');
const {Resvg}=require('@resvg/resvg-js');
const path=require('node:path');
const root=path.resolve(__dirname,'..');
const art=name=>fs.readFileSync(path.join(root,/^(cyan|yellow|pink)-/.test(name)?'artwork-v2':'artwork',name+'.svg'),'utf8');
const inner=name=>art(name).replace(/^<svg[^>]*>/,'').replace(/<\/svg>$/,'');
for(const name of fs.readdirSync(path.join(root,'artwork-v2'))){new Resvg(fs.readFileSync(path.join(root,'artwork-v2',name))).render();}
let body=inner('arena');
for(const [label,value,x] of [['Level',1,12],['Score',0,167],['Lives',3,342]]){
body+=`<g transform="translate(${x},26)"><rect width="118" height="18" rx="4" fill="#eef0f4"/><text x="7" y="13" font-family="sans-serif" font-size="11" font-weight="bold" fill="#575e75">${label}</text><rect x="62" y="2" width="52" height="14" rx="5" fill="#ff8c1a"/><text x="88" y="13" text-anchor="middle" font-family="sans-serif" font-size="11" fill="white">${value}</text></g>`;
}
for(let r=0;r<6;r++)for(let c=0;c<10;c++)body+=`<g transform="translate(${11+c*46},${77+r*20})">${inner(['cyan','yellow','pink'][(r+c)%3]+'-1-hit')}</g>`;
body+=`<g transform="translate(185,321.2) scale(1.1)">${inner('paddle')}</g><g transform="translate(233,210)">${inner('ball')}</g>`;
const svg=`<svg xmlns="http://www.w3.org/2000/svg" width="480" height="360">${body}</svg>`;
fs.writeFileSync(path.join(root,'preview-v2.png'),new Resvg(svg,{fitTo:{mode:'width',value:960}}).render().asPng());
console.log('PASS: all 9 SVG assets render; composed artwork preview generated.');
