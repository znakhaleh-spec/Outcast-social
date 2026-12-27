// 9. price per wear, tear-off wall calendar: every page the same shorts cost less
const AN='Anton',HW='Patrick Hand',INK='#16130f',RED='#D7263D',PX=540,PY=860,PW=860,PH=1165;
const S=[{t:0,n:1,s:'bought them',p:'$29.99'},{t:1.55,n:2,s:'gym',p:'$15.00'},{t:2.45,n:5,s:'beach',p:'$6.00'},{t:3.3,n:10,s:'padel. lost.',p:'$3.00'},{t:4.2,n:30,s:'laundry day. wore them.',p:'$1.00'}],RUN=5.3,END=6.9,P0=29.99;
const RN=[34,41,48,56,63,70,78,85,92,97],RT=RN.map((_,i)=>RUN+i*(END-RUN)/RN.length);
const ALL=[...S,...RN.map((n,i)=>({t:RT[i],n,s:'again',p:Math.round(P0/n*100)+'¢'})),{t:END,n:100,s:'and still going',p:'30¢',last:1}];
let gr,wall;const build=()=>{gr=grainTile(6,24);wall=mk(W+80,H+80,(g,w,h)=>{g.fillStyle='#2F8F83';g.fillRect(0,0,w,h);const r=rng(12);for(let y=0;y<h;y+=96){for(let x=(y/96%2)*-120;x<w;x+=240){g.fillStyle=`rgba(${r()>.5?'255,255,255':'0,0,0'},${.02+r()*.05})`;g.fillRect(x+4,y+4,232,88)}}g.strokeStyle='rgba(0,0,0,.16)';g.lineWidth=5;for(let y=0;y<h;y+=96){g.beginPath();g.moveTo(0,y);g.lineTo(w,y);g.stroke();for(let x=(y/96%2)*-120;x<w;x+=240){g.beginPath();g.moveTo(x,y);g.lineTo(x,y+96);g.stroke()}}})};
// one paper page, drawn around its own top middle
function page(o,t,pop=1){c.save();c.shadowColor='rgba(0,0,0,.35)';c.shadowBlur=30;c.shadowOffsetY=12;c.fillStyle='#FBF6E9';c.fillRect(-PW/2,0,PW,PH);c.restore();
 c.fillStyle=o.last?INK:RED;c.fillRect(-PW/2,0,PW,205);T('WEAR '+o.n,0,122,140,AN,'#fff',{ls:4});
 c.strokeStyle='rgba(22,19,15,.1)';c.lineWidth=3;for(let y=290;y<PH-30;y+=80){c.beginPath();c.moveTo(-PW/2+30,y);c.lineTo(PW/2-30,y);c.stroke()}
 pic('shorts_black',0,478,540*pop,{sh:22,shc:'rgba(0,0,0,.35)',r:.02*sin(t*3)});
 T(o.s,0,787,o.s.length>16?88:112,HW,'#2450B8',{r:-.03});
 T(o.p,0,960,205*pop,AN,o.n==1?INK:RED);T('PER WEAR',0,1105,54,AN,INK,{ls:8})}
function render(t){let k=0;ALL.forEach((q,i)=>{if(t>=q.t)k=i});const o=ALL[k],lt=t-o.t,fast=k>=S.length&&!o.last;
 const[sx,sy]=shake(t,[...S.slice(1).map(q=>q.t),END],12);c.save();c.translate(sx,sy);c.drawImage(wall,-40,-40);
 const g=c.createRadialGradient(540,820,300,540,900,1250);g.addColorStop(0,'rgba(255,240,200,.22)');g.addColorStop(1,'rgba(0,20,25,.55)');c.fillStyle=g;c.fillRect(-40,-40,W+80,H+80);
 const e=E.inOutCubic(pr(t,END+.35,.45)),Y=205-e*60,Z=1-e*.13;
 at(PX,Y,.006*sin(t*2),Z,()=>{const thick=Math.max(1,9-Math.floor(k/2));for(let i=thick;i>0;i--){c.fillStyle=i%2?'#E3DBC6':'#F4EDDB';c.fillRect(-PW/2+i,i*5,PW,PH)}
  page(o,t,1+(fast?0:.07*Math.exp(-lt*9)*cos(lt*24))*(k?1:0));
  c.fillStyle='#2B2B31';c.beginPath();c.roundRect(-PW/2-18,-46,PW+36,74,14);c.fill();for(const x of[-300,-100,100,300]){c.fillStyle='#C9CCD3';c.beginPath();c.arc(x,-10,15,0,7);c.fill()}
  // the page just torn off, falling away
  for(let j=1;j<=(fast||o.last?3:1);j++){const q=ALL[k-j+1],b=ALL[k-j];if(!b||!q)continue;const u=(t-q.t)/.46;if(u>=1)continue;const d=(k-j)%2?1:-1;at(d*u*u*900+d*u*60,u*u*1500-u*160,d*(u*.9),1-u*.12,()=>page(b,q.t),1)}});
 if(t<1.55){const a=1-pr(t,1.4,.15);T('THESE SHORTS GET',540,1480,96,AN,'#FFE14A',{a,st:INK,sw:20});T('CHEAPER EVERY WEAR',540,1590,96,AN,'#FFE14A',{a,st:INK,sw:20})}
 if(t>=END){const b=E.outCubic(pr(t,END+.75,.3));c.save();c.globalAlpha=b;c.translate(0,(1-b)*40);pic('logo_white',540,1275,430);T('BAGGY SHORTS · $29.99',540,1400,78,AN,'#fff',{st:INK,sw:16});T('SALE ENDS 25 JAN',540,1490,54,AN,'#FFE14A',{st:INK,sw:14,ls:2});c.restore()}
 c.restore();drawGrain(gr,t)}
scene(9.8,['shorts_black','logo_white'],["400 100px 'Anton'","400 60px 'Patrick Hand'"],build,render);
