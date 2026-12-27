// 12. they all went left. we went right. (poster colours, plain grey hoodies against one real one)
const AN='Anton',INK='#141014',RED='#E3122D',CR='#F6EFDF';const TURN=2.9,CLOSE=5.3,END=7.0;
let gr,gy;const build=()=>{gr=grainTile(3,28);const i=IM.hoodie_white_back;gy=['#8d8b8f','#77757a','#9c9a9e'].map(col=>mk(500,Math.round(500*i.height/i.width),(g,w,h)=>{g.drawImage(i,0,0,w,h);g.globalCompositeOperation='source-in';g.fillStyle=col;g.fillRect(0,0,w,h);g.globalCompositeOperation='source-over';g.strokeStyle='rgba(0,0,0,.16)';g.lineWidth=5;g.beginPath();g.moveTo(w*.38,h*.24);g.quadraticCurveTo(w*.5,h*.34,w*.62,h*.24);g.stroke();g.beginPath();g.moveTo(w*.25,h*.92);g.lineTo(w*.75,h*.92);g.stroke()}))};
function man(im,x,y,w,t,ph,dir){const s=sin(t*9+ph),hh=w*im.height/im.width,b=Math.abs(s)*w*.035;c.save();c.translate(x,y-b);c.lineCap='round';c.strokeStyle='#1c1a20';c.lineWidth=w*.17;for(const q of[1,-1]){c.beginPath();c.moveTo(q*w*.11,hh*.4);c.lineTo(q*w*.11+dir*q*s*w*.16,hh*.4+w*.58-Math.max(0,q*s)*w*.09);c.stroke()}
 c.fillStyle='#2a2126';c.beginPath();c.ellipse(0,-hh*.5,w*.15,w*.18,0,0,7);c.fill();c.rotate(.03*s+dir*.03);c.drawImage(im,-w/2,-hh/2,w,hh);c.restore()}
function crowd(t,sp){const rows=[[700,230,.75],[930,270,.95],[1190,320,1.15]];return rows.map(([y,w,k],j)=>()=>{const st=w*.92,off=(t*sp*k)%st;for(let i=-1;i<9;i++)man(gy[((i+Math.floor(t*sp*k/st))*2+j+30)%3],i*st-off+st*.3*j,y,w,t,i*1.3+j,-1)})}
function render(t){const right=t>=TURN;const[sx,sy]=shake(t,[TURN,CLOSE,END],20);c.save();c.translate(sx,sy);
 if(t<CLOSE){c.fillStyle=right?CR:RED;c.fillRect(-40,-40,W+80,H+80);const ro=crowd(t,right?300:380);ro[0]();ro[1]();if(right)ro[2]();
  if(right){const u=(t-TURN)/(CLOSE-TURN);c.save();c.shadowColor='rgba(227,18,45,.55)';c.shadowBlur=60;man(IM.hoodie_pink_back,lerp(-300,560,E.outCubic(cl(u*1.25))),935,560,t,0,1);c.restore()}
  if(!right)ro[2]();
  if(!right){T('THEY ALL',540,235,190,AN,'#fff');T('WENT LEFT.',540,430,190,AN,'#fff')}else{const z=slap(t,TURN,.18,1.6);T('WE WENT',540,235,190*z.s,AN,INK);T('RIGHT.',540,430,190*z.s,AN,RED)}
  at(540,1625,0,1,()=>{c.fillStyle=right?RED:'#fff';const d=right?1:-1,o=14*sin(t*8)*d;poly([[o-190*d,-26],[o+70*d,-26],[o+70*d,-72],[o+200*d,0],[o+70*d,72],[o+70*d,26],[o-190*d,26]]);c.fill()})}
 else{const e=t>=END;c.fillStyle=e?INK:RED;c.fillRect(-40,-40,W+80,H+80);const q=t-(e?END:CLOSE),w=(e?830:900)*(1+.07*Math.exp(-q*8)*cos(q*24))+(e?0:q*40);
  pic('hoodie_pink_back',540,e?730:940,w,{sh:60,shc:e?'rgba(255,190,210,.35)':'rgba(0,0,0,.4)',r:.02*sin(t*2.4)});
  if(!e)T('NOT MADE TO BLEND IN.',540,300,104,AN,'#fff');
  else{T('STAY DIFFERENT.',540,215,150,AN,'#fff');const a=E.outCubic(pr(t,END+.4,.3));T('THE CLASSIC HOODIE',540,1275,104,AN,'#fff',{a});T('FROM $50.65 · 35% OFF UNTIL 25 JAN',540,1388,58,AN,'#FFB8CE',{a});c.save();c.globalAlpha=a;pic('logo_white',540,1510,350);c.restore()}}
 c.restore();if([TURN,CLOSE,END].some(h=>t>=h&&t<h+.067)){c.fillStyle='rgba(255,255,255,.6)';c.fillRect(0,0,W,H)}drawGrain(gr,t)}
scene(9.8,['hoodie_white_back','hoodie_pink_back','logo_white'],["400 100px 'Anton'"],build,render);
