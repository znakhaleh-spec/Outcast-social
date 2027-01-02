// 8. price per wear: the same tee goes everywhere and its price tag keeps falling
const AN='Anton',INK='#111014',P0=24.99;
const S=[{t:0,n:1,s:'DAY ONE',bg:'#FFC93C',d:'sun'},{t:1.7,n:2,s:'THE AIRPORT',bg:'#4CC3FF',d:'plane'},{t:2.75,n:5,s:'SHAWARMA RUN',bg:'#4B2A8C',d:'night'},{t:3.75,n:10,s:'IT RAINED',bg:'#5C7C99',d:'rain'},{t:4.7,n:20,s:'HIS BIRTHDAY',bg:'#FF6FA3',d:'party'}],RUN=5.6,END=7.05;
const fmt=n=>{const p=P0/n;return p>=1?'$'+p.toFixed(2):Math.round(p*100)+'¢'};
let gr;const build=()=>{gr=grainTile(4,26)};
function bg(k,t,lt){const o=S[k];c.fillStyle=o.bg;c.fillRect(-40,-40,W+80,H+80);c.save();
 if(o.d=='sun'){at(540,800,t*.12,1,()=>{c.fillStyle='rgba(255,255,255,.35)';for(let i=0;i<16;i++){c.rotate(PI/8);poly([[-70,-260],[70,-260],[190,-1500],[-190,-1500]]);c.fill()}});c.fillStyle='#fff';c.globalAlpha=.5;c.beginPath();c.arc(540,800,430,0,7);c.fill()}
 if(o.d=='plane'){c.fillStyle='rgba(255,255,255,.85)';for(const[x,y,r]of[[150,520,90],[920,640,120],[230,1230,130],[880,1330,100]])for(const q of[-1,0,1]){c.beginPath();c.arc(x+q*r*.9-lt*60,y+(q?20:0),r*(q?.7:1),0,7);c.fill()}
  at(lerp(-200,1300,cl(lt/1.05)),lerp(620,380,cl(lt/1.05)),-.16,1.5,()=>{c.fillStyle='#fff';c.beginPath();c.ellipse(0,0,170,30,0,0,7);c.fill();poly([[-20,0],[40,0],[-60,120],[-100,120]]);c.fill();poly([[-165,0],[-120,0],[-170,-80],[-200,-80]]);c.fill()})}
 if(o.d=='night'){const r=rng(5);c.fillStyle='#fff';for(let i=0;i<60;i++){c.globalAlpha=.4+.5*sin(t*5+i)**2;c.beginPath();c.arc(r()*W,r()*1250,2+r()*5,0,7);c.fill()}c.globalAlpha=1;c.fillStyle='#FFE9A8';c.beginPath();c.arc(890,520,95,0,7);c.fill();c.fillStyle=o.bg;c.beginPath();c.arc(850,495,85,0,7);c.fill();
  at(170,1330,.5+.05*sin(t*9),1.25,()=>{c.fillStyle='#E9B872';c.beginPath();c.roundRect(-55,-150,110,300,55);c.fill();c.fillStyle='#7BC043';for(const x of[-30,0,30]){c.beginPath();c.arc(x,-140,24,0,7);c.fill()}c.fillStyle='#B5532A';for(const x of[-16,18]){c.beginPath();c.arc(x,-150,18,0,7);c.fill()}c.fillStyle='#fff';c.beginPath();c.roundRect(-60,-20,120,175,[10,10,55,55]);c.fill()})}
 if(o.d=='rain'){const r=rng(9);c.strokeStyle='rgba(225,240,255,.75)';c.lineWidth=6;c.lineCap='round';for(let i=0;i<90;i++){const x=r()*1300,y=(r()*2100+t*2600)%2100-90;c.beginPath();c.moveTo(x-y*.12,y);c.lineTo(x-y*.12-9,y+75);c.stroke()}}
 if(o.d=='party'){const r=rng(3);const K=['#FFD23F','#3BCEAC','#fff','#7A3CFF'];for(let i=0;i<70;i++){const x=r()*W,y=(r()*2100+lt*(300+r()*500))%2100-60;at(x,y,t*4*r()+i,1,()=>{c.fillStyle=K[i%4];c.fillRect(-16,-9,32,18)})}
  for(const[x,y,k]of[[120,560,0],[970,520,1],[930,1290,3]]){c.fillStyle=K[k];c.beginPath();c.ellipse(x,y+18*sin(t*3+k),78,96,0,0,7);c.fill();c.strokeStyle='rgba(255,255,255,.7)';c.lineWidth=5;c.beginPath();c.moveTo(x,y+96+18*sin(t*3+k));c.lineTo(x+12,y+270);c.stroke()}}
 c.restore()}
function tag(x,y,txt,s,r,col){at(x,y,r,s,()=>{c.save();c.shadowColor='rgba(0,0,0,.4)';c.shadowBlur=26;c.shadowOffsetY=14;c.fillStyle='#FFFDF5';poly([[-250,0],[-180,-125],[270,-125],[270,125],[-180,125]]);c.fill();c.restore();c.strokeStyle=INK;c.lineWidth=7;poly([[-250,0],[-180,-125],[270,-125],[270,125],[-180,125]]);c.stroke();c.fillStyle=INK;c.beginPath();c.arc(-190,0,15,0,7);c.fill();T(txt,45,-22,142,AN,col);T('PER WEAR',45,84,44,AN,INK,{ls:5})})}
function render(t){let k=0;S.forEach((q,i)=>{if(t>=q.t)k=i});let n=S[k].n,lab=S[k].s,lt=t-S[k].t;const run=t>=RUN&&t<END,end=t>=END;
 if(run){const u=(t-RUN)/(END-RUN);n=Math.round(lerp(21,100,u*u*.4+u*.6));k=Math.floor((t-RUN)/.13)%5;lab='AND AGAIN';lt=(t-RUN)%.13+.4}
 if(end){n=100;lab='AND STILL GOING'}
 const hits=[...S.slice(1).map(q=>q.t),END],[sx,sy]=shake(t,hits,18);c.save();c.translate(sx,sy);
 if(end){const g=c.createRadialGradient(540,860,100,540,860,1150);g.addColorStop(0,'#5b5b66');g.addColorStop(1,'#0c0b10');c.fillStyle=g;c.fillRect(-40,-40,W+80,H+80)}else bg(k,t,lt);
 // hoodie: back print always readable, bounces at every new place
 const h0=end?t-END:lt,pop=1+.09*Math.exp(-h0*9)*cos(h0*26),w=(end?800:830)*(t<.35?lerp(.86,1,E.outBack(pr(t,0,.35))):1);
 const sway=run?.05*sin(t*40):.035*sin(t*3.1);
 c.save();c.shadowColor='rgba(255,255,255,'+(end?'.25':'.9')+')';c.shadowBlur=end?60:34;pic('tee_original_black_back',540,end?775:880,w,{r:sway,sx:pop,sy:2-pop});c.restore();
 pic('tee_original_black_back',540,end?775:880,w,{r:sway,sx:pop,sy:2-pop});
 if(!end){T(t<1.7?'THIS TEE COSTS '+fmt(1):lab,540,250,t<1.7?96:120,AN,'#fff',{st:INK,sw:20});
  const z=slap(t,run?0:S[k].t,.16,1.5);T('WEAR #'+n,540,395,150*(t<1.7?1:z.s),AN,'#FFE14A',{st:INK,sw:24})}
 const tz=run||end?{s:1}:slap(t,S[k].t+.12,.2,1.35);
 if(!end)tag(700,1290,fmt(n),1.05*(t<.4?1:tz.s),-.09+.05*sin(t*4),n==1?INK:'#E0253A');
 else{const z=slap(t,END,.2,2.2);T('25¢ A WEAR',540,300,210*z.s,AN,'#FFE14A',{st:INK,sw:26});const a=E.outCubic(pr(t,END+.45,.3));T('AFTER 100 WEARS',540,1255,84,AN,'#fff',{a});
  const b=E.outCubic(pr(t,END+.85,.3));c.save();c.globalAlpha=b;pic('logo_white',540,1420,520);T('MINIMAL ORIGINAL TEE · '+fmt(1)+' · SALE ENDS 25 JAN',540,1535,46,AN,'#fff',{ls:1});c.restore()}
 c.restore();if(hits.some(h=>t>=h&&t<h+.067)){c.fillStyle='rgba(255,255,255,.55)';c.fillRect(0,0,W,H)}drawGrain(gr,t)}
scene(9.8,['tee_original_black_back','logo_white'],["400 100px 'Anton'"],build,render);
