// 11. price per wear on an airport split-flap board
const MO='JetBrains Mono',AN='Anton',NC=19,CWD=54,RH=104,X0=540-CWD*(NC-1)/2,Y0=905;
const row=(n,p,c)=>String(n).padStart(3,'0')+' '+p.padEnd(9)+' '+c.padStart(5),mid=s=>{const l=Math.floor((NC-s.length)/2);return(' '.repeat(l)+s).padEnd(NC)};
const A=[[0,row(1,'DAY ONE','24.99')],[1.25,row(2,'BRUNCH','12.50')],[2.2,row(5,'CINEMA','5.00')],[3.1,row(10,'GROCERIES','2.50')],[4,row(20,'HER PLACE','1.25')],[5,row(100,'STILL ON','0.25')]],END=6.6;
const Z=['25 CENTS A WEAR','AFTER 100 WEARS','','STAY DIFFERENT TEE','$24.99 ON SALE NOW','OUTCASTCLOTHINGS'].map(mid);
const CH_=' ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789.$';let gr;const build=()=>{gr=grainTile(5,26)};
// what one flap shows: old letter, spinning letters, new letter
function flap(x,y,from,to,t,t0,dl,col){const d=.12+dl,u=(t-t0)/(d+.22);let ch=u<=0?from:u>=1?to:null,k=1;if(ch===null){const q=(t-t0)*26+dl*90,i=Math.floor(q);ch=CH_[(i*7+Math.floor(x))%CH_.length];k=Math.abs(1-2*(q-i))}
 c.fillStyle='#26272B';c.beginPath();c.roundRect(x-25,y-45,50,90,7);c.fill();c.fillStyle='rgba(255,255,255,.05)';c.fillRect(x-25,y-45,50,44);
 if(ch!==' ')T(ch,x,y+3,70,MO,col,{w:700,sy:Math.max(.12,k)});c.fillStyle='#0c0c0f';c.fillRect(x-25,y-2,50,4)}
function render(t){const g=c.createLinearGradient(0,0,0,H);g.addColorStop(0,'#F4B860');g.addColorStop(.42,'#E9724C');g.addColorStop(1,'#3B1F3F');c.fillStyle=g;c.fillRect(0,0,W,H);
 // terminal window and a plane far away
 c.fillStyle='rgba(255,240,200,.75)';c.beginPath();c.arc(810,400,120,0,7);c.fill();
 at(lerp(-150,1250,(t%9.8)/9.8),lerp(560,170,(t%9.8)/9.8),-.24,.7,()=>{c.fillStyle='rgba(50,22,45,.8)';c.beginPath();c.ellipse(0,0,150,22,0,0,7);c.fill();poly([[-10,0],[45,0],[-50,95],[-85,95]]);c.fill();poly([[-145,0],[-105,0],[-150,-62],[-178,-62]]);c.fill()});
 c.strokeStyle='rgba(45,20,40,.5)';c.lineWidth=16;for(const x of[180,900]){c.beginPath();c.moveTo(x,0);c.lineTo(x,840);c.stroke()}
 const end=t>=END,hit=[...A.slice(1).map(a=>a[0]),END].reduce((m,h)=>t>=h?h:m,-9),q=1+.05*Math.exp(-(t-hit)*8)*cos((t-hit)*24);
 pic('stay-different-back',540,530,600*q,{r:.025*sin(t*2.2),sh:46,shc:'rgba(40,10,30,.55)'});
 T(end?'25¢ A WEAR':'THIS TEE COSTS $24.99',540,170,(end?120:92)*q,AN,end?'#FFE14A':'#fff',{st:'#2a1228',sw:18});
 c.save();c.shadowColor='rgba(0,0,0,.6)';c.shadowBlur=50;c.fillStyle='#131317';c.beginPath();c.roundRect(12,808,1056,712,22);c.fill();c.restore();
 if(end)T('NOW BOARDING',540,832,30,MO,'#9a9ca6',{w:700});else for(const[s,i,al]of[['WEAR',0,'left'],['WORN TO',4,'left'],['COST $',18,'right']])T(s,X0+i*CWD+(al=='left'?-25:25),832,30,MO,'#9a9ca6',{w:700,al});
 for(let j=0;j<6;j++){const a=A[j],y=Y0+j*RH+5;for(let i=0;i<NC;i++){const x=X0+i*CWD,co=a[1][i],cz=Z[j][i],gold=!end?(i>13):j<2||j==4;
  if(!end)flap(x,y,j==0?co:' ',co,j==0?9:t,a[0],i*.016,gold?'#FFD23F':'#F5F2E9');else flap(x,y,co,cz,t,END,i*.018+j*.05,gold?'#FFD23F':'#F5F2E9')}}
 drawGrain(gr,t)}
scene(10.2,['stay-different-back'],["400 100px 'Anton'","700 70px 'JetBrains Mono'"],build,render);
