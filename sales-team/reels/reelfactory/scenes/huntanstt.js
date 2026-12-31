// find the odd hoodie: three levels. Level 3 is never solved here, the answer reel sits on the profile (hunt = game, huntans = answer)
const HANDLE='@outcastae',ANS=true;
const AN='Anton',INK='#17120F',Y1='#FFD84A';
const L3={C:5,R:6,CW:200,CH:188,sz:176,odd:'MIRROR',at:[1,4],bg:'#5B3DF5',f:()=>'hoodie_black_back'};
const RD=ANS?[{...L3,t:0,rev:3.4,end:5.6,a:'ONE PRINT IS BACKWARDS',b:'LEVEL 3: THE ANSWER'}]:[
 {t:0,rev:2.5,end:3.5,C:5,R:6,CW:200,CH:188,sz:176,odd:'hoodie_black_front',at:[3,3],bg:'#FF6B4A',a:'ONE IS FACING YOU',b:'LEVEL 1',f:()=>'hoodie_black_back'},
 {t:3.5,rev:7.2,end:8.2,C:6,R:7,CW:168,CH:155,sz:148,odd:'hoodie_sand_back',at:[1,5],bg:'#12B5A6',a:'FIND THE SAND ONE',b:'LEVEL 2',f:(i,j)=>['hoodie_white_back','hoodie_pink_back','hoodie_white_back','hoodie_blue_back'][(i*3+j*5+(i*j)%3)%4]},
 {...L3,t:8.2,rev:14.6,end:14.6,a:'ONE PRINT IS BACKWARDS',b:'LEVEL 3'}];
const END=RD[RD.length-1].end;
let gr,ht;const build=()=>{gr=grainTile(8,22);ht=dots('rgba(255,255,255,.13)',26,6)};
function back(col){c.fillStyle=col;c.fillRect(-40,-40,W+80,H+80);c.fillStyle=c.createPattern(ht,'repeat');c.fillRect(-40,-40,W+80,H+80)}
const put=(n,x,y,w,o={})=>n=='MIRROR'?pic('hoodie_black_back',x,y,w,{...o,sx:-1}):pic(n,x,y,w,o);
function pill(y,s,k,t){c.save();c.translate(540,y);const b=k*(1+.035*sin(t*7));c.scale(b,b);c.font=F(80,AN);const w=c.measureText(s).width+110;c.fillStyle=Y1;c.beginPath();c.roundRect(-w/2,-80,w,160,80);c.fill();T(s,0,4,80,AN,INK);c.restore()}
function render(t){const[sx,sy]=shake(t,[...RD.map(r=>r.rev),...RD.map(r=>r.t).filter(x=>x),END],14);c.save();c.translate(sx,sy);
 if(t<END){const o=[...RD].reverse().find(r=>t>=r.t),rv=t>=o.rev,u=pr(t,o.rev,.25),{C,R,CW,CH,sz}=o,GX=540-CW*(C-1)/2,GY=560;back(o.bg);
  const z=slap(t,o.t,.16,1.35);T(o.a,540,270,o.a.length>18?100:122,AN,'#fff',{st:INK,sw:22,sx:o.t?z.s:1,sy:o.t?z.s:1});T(o.b,540,395,60,AN,Y1,{st:INK,sw:16,ls:4});
  for(let j=0;j<R;j++)for(let i=0;i<C;i++){const od=i==o.at[0]&&j==o.at[1];if(od&&rv)continue;const k=o.t?E.outBack(pr(t,o.t+(i+j)*.018,.22)):1;if(k<=0)continue;
   put(od?o.odd:o.f(i,j),GX+i*CW,GY+j*CH+4*sin(t*4+i*.8+j*.6),sz*k,{a:rv?1-.72*u:1,sh:10,shc:'rgba(0,0,0,.35)'})}
  if(rv){const x=GX+o.at[0]*CW,y=GY+o.at[1]*CH,e=E.outBack(pr(t,o.rev,.35)),px=lerp(x,540,e),py=lerp(y,930,e);c.save();c.globalAlpha=u;c.fillStyle=Y1;star(px,py,470*e,t*.6,.5);c.fill();c.restore();put(o.odd,px,py,lerp(sz,690,e),{sh:36});T(ANS?'BACKWARDS.':'THERE.',540,1420,130*e,AN,'#fff',{st:INK,sw:22})}
  else{const f=1-(t-o.t)/(o.rev-o.t);c.fillStyle=INK;c.beginPath();c.roundRect(110,1620,860,46,23);c.fill();c.fillStyle=f<.35?'#FF2E4C':Y1;c.beginPath();c.roundRect(118,1628,Math.max(30,844*f),30,15);c.fill()}
 }else if(ANS){back('#121016');const e=E.outBack(pr(t,END,.35)),a=E.outBack(pr(t,END+.5,.3)),b=E.outBack(pr(t,END+1.1,.3));
  T('THE REAL ONE',540,270,150*Math.max(.01,e),AN,'#fff');pic('hoodie_black_back',540,800+8*sin(t*3),820*e,{sh:50,shc:'rgba(255,255,255,.28)'});
  if(a>0)T('THE CLASSIC HOODIE · FROM $50.65',540,1320,72*a,AN,'#fff');if(b>0)pill(1490,'OutcastClothings ON ETSY',b,t)
 }else{back('#121016');const e=E.outBack(pr(t,END,.3)),a=E.outBack(pr(t,END+.7,.3)),b=E.outBack(pr(t,END+1.4,.3));
  T("TIME'S UP.",540,280,170*Math.max(.01,e),AN,'#FF4A62');c.save();c.globalAlpha=.5;const s=sin(t*3)*.03;pic('hoodie_black_back',540,790,640*e,{sh:40,shc:'rgba(255,255,255,.25)',r:s});c.restore();
  c.save();T('?',540,800,520*e,AN,Y1,{st:INK,sw:36,r:-s*2});c.restore();
  if(a>0){T('THE ANSWER IS',540,1190,104*a,AN,'#fff');T('ON OUR PROFILE',540,1315,104*a,AN,'#fff')}if(b>0)pill(1490,'TAP '+HANDLE,b,t)}
 c.restore();if([...RD.map(r=>r.t).filter(x=>x),...RD.map(r=>r.rev),END].some(h=>t>=h&&t<h+.067)){c.fillStyle='rgba(255,255,255,.6)';c.fillRect(0,0,W,H)}drawGrain(gr,t)}
scene(10.4,['hoodie_black_back','hoodie_black_front','hoodie_sand_back','hoodie_white_back','hoodie_pink_back','hoodie_blue_back'],["400 100px 'Anton'"],build,render);
