import * as THREE from './lib/vendor/three.module.js';
// 5. 3D corner billboard: the hoodie climbs out of the screen and over the street
let R,S,C,hood,cap,room=[],L1,L2,refl,glow,bits=[],DUR=8;
const OUT=2.75,win=(seed,lit,w=512,h=1024,nx=8,ny=16)=>{const r=rng(seed);const t=new THREE.CanvasTexture(mk(w,h,g=>{g.fillStyle='#1b1626';g.fillRect(0,0,w,h);for(let y=0;y<ny;y++)for(let x=0;x<nx;x++){const v=r();g.fillStyle=v<lit?(v<lit*.7?'#f2c877':'#bcd3f7'):'#2c2540';const cw=w/nx,ch=h/ny;g.fillRect(x*cw+cw*.2,y*ch+ch*.18,cw*.6,ch*.62)}}));t.colorSpace=THREE.SRGBColorSpace;return t};
const wallTex=()=>{const t=new THREE.CanvasTexture(mk(1024,1024,g=>{const q=g.createLinearGradient(0,0,0,1024);q.addColorStop(0,'#5b1fd6');q.addColorStop(.55,'#e2338f');q.addColorStop(1,'#ff9a3d');g.fillStyle=q;g.fillRect(0,0,1024,1024);g.strokeStyle='rgba(255,255,255,.28)';g.lineWidth=5;for(let i=0;i<=8;i++){g.beginPath();g.moveTo(i*128,0);g.lineTo(i*128,1024);g.moveTo(0,i*128);g.lineTo(1024,i*128);g.stroke()}}));t.colorSpace=THREE.SRGBColorSpace;return t};
const box=(w,h,d,m,x,y,z,ry=PI/4)=>{const e=new THREE.Mesh(new THREE.BoxGeometry(w,h,d),m);e.position.set(x,y,z);e.rotation.y=ry;S.add(e);return e};
const Bm=(col,o={})=>new THREE.MeshBasicMaterial({color:col,...o});
function build(){R=gl3(THREE,W,H);S=new THREE.Scene();S.background=new THREE.Color('#120b20');S.fog=new THREE.Fog('#1a0f2c',26,75);C=new THREE.PerspectiveCamera(60,W/H,.1,200);
 const s=6.4,d=s/Math.SQRT2,y0=4.2,h=7.4,y1=y0+h;const side=win(3,.32);
 box(s,18,s,new THREE.MeshBasicMaterial({map:side}),0,y1+9.35,-d);box(s,y0-.35,s,Bm('#1d1729'),0,(y0-.35)/2,-d);
 const wt=wallTex();for(const q of[-1,1]){const e=new THREE.Mesh(new THREE.PlaneGeometry(s,h),new THREE.MeshBasicMaterial({map:wt,side:2}));e.position.set(q*d/2,y0+h/2,-d*1.5);e.rotation.y=q*-PI/4;S.add(e);room.push(e.material)}
 const fl=box(s,.06,s,Bm('#ffb25e'),0,y0+.03,-d);const ce=box(s,.06,s,Bm('#7a3cff'),0,y1-.03,-d);room.push(fl.material,ce.material);
 for(const q of[-1,1]){const fr=Bm('#fff6e6');for(const y of[y0-.18,y1+.18]){box(s+.2,.36,.22,fr,q*d/2,y,-d/2,q*PI/4)}box(.3,h+.7,.3,fr,q*d,y0+h/2,-d)}
 for(let i=0;i<4;i++)box(1.35,2.6,.1,Bm(['#ffd9a0','#ff7fb0','#8fd6ff','#ffd9a0'][i]),[-3.3,-1.3,1.3,3.3][i],1.5,[-3.1,-1.1,-1.1,-3.1][i],i<2?PI/4+PI/2:-PI/4+PI/2);
 const r=rng(8);for(let i=0;i<12;i++){const x=(i%2?1:-1)*(9+r()*13),hh=12+r()*22;box(6,hh,6,new THREE.MeshBasicMaterial({map:win(20+i,.22+r()*.2)}),x,hh/2,-12-r()*26,r()*.5)}
 const gr=new THREE.Mesh(new THREE.PlaneGeometry(120,120),Bm('#17111f'));gr.rotation.x=-PI/2;S.add(gr);
 S.add(new THREE.HemisphereLight('#ffffff','#cfc2ff',1.75));L1=new THREE.DirectionalLight('#fff8f0',2.1);L1.position.set(-5,16,14);S.add(L1);L2=new THREE.DirectionalLight('#8f6bff',.7);L2.position.set(9,6,4);S.add(L2);
 hood=puff(THREE,'hoodie_white_back',5.6,{back:'hoodie_white_front',depth:.13});S.add(hood);cap=puff(THREE,'cap_red',3.3,{depth:.3,soft:9});S.add(cap);
 for(let i=0;i<26;i++){const e=new THREE.Mesh(new THREE.OctahedronGeometry(.1+r()*.16),Bm(['#fff','#ffd23f','#7fe0ff'][i%3]));S.add(e);bits.push([e,r(),r(),r(),r()])}
 glow=mk(W,H,g=>{const q=g.createRadialGradient(540,880,120,540,880,1000);q.addColorStop(0,'rgba(255,120,190,.2)');q.addColorStop(1,'rgba(255,90,160,0)');g.fillStyle=q;g.fillRect(0,0,W,H)});refl=mk(W/4,H/4)}
const PPL=[[70,1.15,0],[235,.95,1],[900,1.05,1],[1030,1.2,0],[430,.8,0],[690,.84,1]];
function render(t){const o=E.outBack(pr(t,OUT,.55)),back=E.inOutCubic(pr(t,5.5,.7)),out=o*(1-back),dark=t>2.25&&t<OUT?(Math.floor(t*22)%3?.05:.7):1;
 room.forEach((m,i)=>m.color.set(i<2?'#fff':i==2?'#ffb25e':'#7a3cff').multiplyScalar(dark));L1.intensity=2.1*lerp(.25,1,dark);
 C.position.set(.35*sin(t*.5),1.7,17.5-.12*t);C.lookAt(0,7.1,0);const hit=t-OUT;if(hit>.2&&hit<.9){const e=Math.exp(-(hit-.2)*8);C.position.x+=.22*e*sin(hit*70);C.position.y+=.18*e*cos(hit*61)}
 // the hoodie: front, turns round, then out through the frame
 const spin=E.inOutCubic(pr(t,.35,1.1));hood.visible=!(t>2.25&&t<OUT);hood.position.set(0,lerp(7.3,7.4,out)+.12*sin(t*2.2),lerp(-4.2,5.2,out));hood.scale.setScalar(lerp(1.06,1.16,out)*lerp(.55,1,E.outBack(pr(t,-.4,.5))));hood.rotation.set(lerp(-.02,.24,out),PI*(1-spin)+.3*sin(t*1.5)*(1-.25*out)+(t>OUT?PI*2*(1-E.outCubic(pr(t,OUT,.8))):0),.05*sin(t*1.9));
 const cd=pr(t,5.75,.5),b=cd<.7?1-(cd/.7)**2:.12*sin((cd-.7)/.3*PI);cap.visible=t>5.75;cap.position.set(0,lerp(10.35,19,b),-3.0+.6);cap.scale.setScalar(.72);cap.rotation.set(-.12,.45*sin(t*1.6),0);if(t>5.75){const q=E.inOutCubic(pr(t,5.75,.3));hood.position.y-=.75*q;hood.scale.multiplyScalar(1-.16*q)}
 bits.forEach(([e,a,b2,c2,d2],i)=>{const u=pr(t,OUT+.05,.9+a*.5);e.visible=u>0&&u<1;const q=a*PI*2;e.position.set(cos(q)*(1+u*6*b2+2*u),7+sin(q)*(1+u*7*c2)-3*u*u,-1+u*11*d2);e.rotation.set(t*5*a,t*6,0)});
 R.render(S,C);const g=refl.getContext('2d');g.drawImage(R.domElement,0,0,W/4,H/4);c.drawImage(R.domElement,0,0);
 // wet street: the picture upside down, broken into ripples
 const Y=1500;c.fillStyle='#120c1c';c.fillRect(0,Y,W,H-Y);c.save();c.globalAlpha=.62;for(let y=0;y<H-Y;y+=6){const sy=(Y-y*1.9)/4,dx=sin(y*.16+t*4)*(3+y*.035);c.drawImage(refl,0,Math.max(0,sy),W/4,1.6,dx-10,Y+y,W+20,6)}c.restore();const q=c.createLinearGradient(0,Y,0,H);q.addColorStop(0,'rgba(12,8,20,.15)');q.addColorStop(1,'rgba(12,8,20,.92)');c.fillStyle=q;c.fillRect(0,Y,W,H-Y);
 c.save();c.globalCompositeOperation='screen';c.globalAlpha=dark<1?dark*.6:.8+.2*sin(t*3);c.drawImage(glow,0,0);c.restore();
 // a car goes by
 const cx=lerp(-700,1900,pr(t,.6,2.6));if(cx<1700){c.save();c.translate(cx,1640);c.fillStyle='#07050b';c.beginPath();c.moveTo(-230,60);c.lineTo(-230,0);c.quadraticCurveTo(-150,-14,-110,-70);c.lineTo(60,-74);c.quadraticCurveTo(120,-20,230,-2);c.lineTo(236,60);c.closePath();c.fill();for(const x of[-140,140]){c.beginPath();c.arc(x,60,40,0,7);c.fill()}const l=c.createLinearGradient(230,0,620,0);l.addColorStop(0,'rgba(255,244,200,.75)');l.addColorStop(1,'rgba(255,244,200,0)');c.fillStyle=l;poly([[230,10],[640,-40],[640,110],[230,40]]);c.fill();c.fillStyle='#ff3040';c.fillRect(-236,8,14,24);c.restore()}
 // people stop and film it
 PPL.forEach(([x,s,ph],i)=>{const j=hit>0?Math.abs(sin(t*9+i))*20*Math.exp(-hit*.7):3*sin(t*2+i);at(x,1870-j,0,s,()=>{c.fillStyle='#07050b';c.beginPath();c.arc(0,-196,40,0,7);c.fill();c.beginPath();c.roundRect(-66,-152,132,330,46);c.fill();const up=E.outCubic(pr(t,OUT+.1+i*.06,.3));if(ph||up>0){c.save();c.translate(50,-120);c.rotate(-.5-1.9*(ph?1:up));c.fillRect(-14,0,28,-10);c.fillRect(-14,-0,28,120);c.restore();if(ph||up>.6){c.fillStyle='#07050b';c.fillRect(72,-300,58,96);c.fillStyle=`rgba(255,170,210,${.75+.2*sin(t*6+i)})`;c.fillRect(78,-292,46,80)}}})});
 if(t<2.25){const k=E.outBack(pr(t,-.2,.3));T('WAIT FOR IT',540,185,120,"'Anton'",'#fff',{ls:4,st:'#120b20',sw:22,sx:k,sy:k})}
 if(t>6.3){const s=slap(t,6.3,.18,1.5);at(540,185,0,s.s,()=>pic('logo_white',0,0,560,{sh:26,shc:'#120b20',shy:4}));if(t>6.6)T('CLASSIC HOODIE + CLASSIC CAP',540,330,54,"'Anton'",'#ffd23f',{ls:3,st:'#120b20',sw:16,a:pr(t,6.6,.2)})}
 const f=1-pr(t,OUT+.02,.22);if(t>OUT&&f>0){c.fillStyle=`rgba(255,255,255,${f*.7})`;c.fillRect(0,0,W,H)}}
scene(8,['hoodie_white_back','hoodie_white_front','cap_red','logo_white'],["400 100px 'Anton'"],build,render);
