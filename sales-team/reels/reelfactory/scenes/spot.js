// 10. find the odd cap: two quick rounds, then the answer
const AN='Anton',INK='#17120F',Y1='#FFD84A';
const RD=[{t:0,rev:2.3,end:3.5,odd:'cap_black_red',at:[4,2],bg:'#FF6B4A',a:'FIND THE ODD CAP',b:'LEVEL 1',C:6,R:7,CW:166,CH:158,sz:148,f:()=>'cap_black'},{t:3.5,rev:7.6,end:8.7,odd:'cap_black',at:[5,6],bg:'#12B5A6',a:'NOW THE ALL BLACK ONE',b:'LEVEL 2',C:8,R:9,CW:127,CH:121,sz:116,f:(i,j)=>['cap_blue','cap_black_red','cap_black_grey'][(i*5+j*7+(i*j)%4+i*i)%3]}],END=8.7;
const COL=['cap_black','cap_white','cap_red','cap_blue','cap_grey','cap_black_red','cap_black_grey'];
let gr,ht;const build=()=>{gr=grainTile(8,22);ht=dots('rgba(255,255,255,.13)',26,6)};
function back(col){c.fillStyle=col;c.fillRect(-40,-40,W+80,H+80);c.fillStyle=c.createPattern(ht,'repeat');c.fillRect(-40,-40,W+80,H+80)}
function render(t){const[sx,sy]=shake(t,[RD[0].rev,RD[1].t,RD[1].rev,END],14);c.save();c.translate(sx,sy);
 if(t<END){const o=t<RD[1].t?RD[0]:RD[1],lt=t-o.t,rv=t>=o.rev,u=pr(t,o.rev,.25),{C,R,CW,CH,sz}=o,GX=540-CW*(C-1)/2,GY=520;back(o.bg);
  const z=slap(t,o.t,.16,1.35);T(o.a,540,250,(o.t?104:118)*(o.t?z.s:1),AN,'#fff',{st:INK,sw:22});T(o.b,540,375,60,AN,Y1,{st:INK,sw:16,ls:4});
  for(let j=0;j<R;j++)for(let i=0;i<C;i++){const od=i==o.at[0]&&j==o.at[1];if(od&&rv)continue;const d=(i+j)*.018,k=o.t?E.outBack(pr(t,o.t+d,.22)):1;if(k<=0)continue;
   pic(od?o.odd:o.f(i,j),GX+i*CW,GY+j*CH+5*sin(t*4+i*.8+j*.6),sz*k,{a:rv?1-.72*u:1,sh:10,shc:'rgba(0,0,0,.35)'})}
  if(rv){const x=GX+o.at[0]*CW,y=GY+o.at[1]*CH,e=E.outBack(pr(t,o.rev,.35)),px=lerp(x,540,e),py=lerp(y,930,e);c.save();c.globalAlpha=u;c.fillStyle=Y1;star(px,py,520*e,t*.6,.5);c.fill();c.restore();pic(o.odd,px,py,lerp(sz,640,e),{sh:36});T('THERE.',540,1370,130*e,AN,'#fff',{st:INK,sw:22})}
  else{const L=o.rev-o.t,f=1-lt/L,n=Math.ceil(o.rev-t),h=(o.rev-t)%1;c.fillStyle=INK;c.beginPath();c.roundRect(110,1610-40,860,46,23);c.fill();c.fillStyle=f<.35?'#FF2E4C':Y1;c.beginPath();c.roundRect(118,1578,Math.max(30,844*f),30,15);c.fill()}
 }else{back('#121016');const e=E.outBack(pr(t,END,.35));pic('cap_black',540,630+8*sin(t*3),680*e,{sh:50,shc:'rgba(255,255,255,.25)'});
  T('SEVEN COLOURS',540,215,140,AN,Y1);
  COL.forEach((n,i)=>{const k=E.outBack(pr(t,END+.25+i*.07,.25));if(k>0)pic(n,i<4?540+(i-1.5)*225:540+(i-5)*225,i<4?1010:1185,200*k,{sh:14,shc:'rgba(255,255,255,.2)'})});
  const a=E.outCubic(pr(t,END+.85,.3));T('THE CLASSIC CAP · $22.99',540,1365,82,AN,'#fff',{a});c.save();c.globalAlpha=a;pic('logo_white',540,1500,360);c.restore()}
 c.restore();if([RD[0].rev,RD[1].t,RD[1].rev,END].some(h=>t>=h&&t<h+.067)){c.fillStyle='rgba(255,255,255,.6)';c.fillRect(0,0,W,H)}drawGrain(gr,t)}
scene(11.6,[...COL,'logo_white'],["400 100px 'Anton'"],build,render);
