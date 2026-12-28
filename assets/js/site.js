import {FONTS} from './letters.js';
import {ART} from './drawings.js';

const $=(s,r=document)=>[...r.querySelectorAll(s)],calm=matchMedia('(prefers-reduced-motion: reduce)'),touch=matchMedia('(hover: none)').matches;
let PEN,INK,night=document.documentElement.dataset.mode==='dark';
// by day ink on white paper. at night soft chalk on charcoal paper: the paper is the middle tone, most lines are a quiet grey,
// what is far away and what is shaded sinks into the paper, and only the lettering comes near white
const TONE={day:{pen:'#1f1c22',ink:'#29292d',dim:'#1f1c22',lamp:'#1f1c22',hair:'#1f1c22',face:'#1f1c22',far:'#1f1c22',paper:'#fbfbf9'},dark:{pen:'#a5a298',ink:'#c9c5b9',dim:'#5f5f60',lamp:'#94714a',hair:'#6b5c50',face:'#2d2425',far:'#6c6c6b',paper:'#292a2e'}},now_=()=>TONE[night?'dark':'day'],inked=()=>{PEN=now_().pen;INK=now_().ink};inked();
const DPR=Math.min(devicePixelRatio||1,2),RED='#c93a2b',BLUE='#6fb0de';
const hand='Allure';FONTS.Allure.L=[617,[[262,300,330,322,440,380,560,466,652,566,704,664,690,718,640,724,566,676,484,574,414,440,356,300,300,160,244,30,190,-58,122,-104,52,-92,14,-44,34,12,96,34,176,16,276,-44,392,-112,506,-164,622,-186,728,-172,806,-122,848,-44]]];FONTS.Allure['k.']=[356,[...FONTS.Allure.k[1].slice(0,2),[139,249,186,44,258,-85,362,-148,448,-150,530,-110,592,-34]]];

/* ---------- pencil: every line is thousands of specks caught on paper tooth ---------- */
let seed=7;const rnd=()=>(seed=(seed*16807)%2147483647)/2147483647;
const N=256,tooth=new Float32Array(N*N);
{const a=new Float32Array(N*N).map(()=>rnd());for(let y=0;y<N;y++)for(let x=0;x<N;x++){let s=0;for(let j=-1;j<2;j++)for(let i=-1;i<2;i++)s+=a[((y+j)&255)*N+((x+i)&255)]*(i||j?.09:.28);tooth[y*N+x]=Math.max(0,Math.min(1,(s-.27)*2.5))}}
const wave=(s,k)=>Math.sin(s*.021+k)*.6+Math.sin(s*.053+k*2.3)*.4;
function specks(c,x,y,w,p,ox=0,oy=0){const n=Math.ceil(w*1.9+.6);for(let i=0;i<n;i++){const r=(rnd()+rnd()-1)*w*.52,t=rnd()*6.283,X=x+Math.cos(t)*r,Y=y+Math.sin(t)*r,g=tooth[(((Y+oy)*DPR)&255)*N+(((X+ox)*DPR)&255)];if(g<.07)continue;c.globalAlpha=Math.min(1,p*(.38+g*.75));const z=.75+rnd()*.6;c.fillRect(X,Y,z,z)}}
// smooth a rough polyline, keeping real corners, and resample every pixel
function smooth(P,wob=.7){const n=P.length;if(n<2)return n?[[P[0][0],P[0][1]],[P[0][0]+1,P[0][1]+1]]:[];
 const cor=i=>{if(i<=0||i>=n-1)return true;const a=P[i-1],b=P[i],c=P[i+1],u=[b[0]-a[0],b[1]-a[1]],v=[c[0]-b[0],c[1]-b[1]];return (u[0]*v[0]+u[1]*v[1])/((Math.hypot(...u)*Math.hypot(...v))||1)<-.05};
 const tan=i=>cor(i)?null:[(P[i+1][0]-P[i-1][0])/2,(P[i+1][1]-P[i-1][1])/2];
 const o=[],k=rnd()*9;let s=0;
 for(let i=0;i<n-1;i++){const a=P[i],b=P[i+1],L=Math.hypot(b[0]-a[0],b[1]-a[1]),d=[b[0]-a[0],b[1]-a[1]];const cl=t=>{if(!t)return d;const m=Math.hypot(...t)||1,q=Math.min(m,L*1.1)/m;return[t[0]*q,t[1]*q]};const A=cl(tan(i)),B=cl(tan(i+1)),m=Math.max(1,Math.ceil(L));
  for(let j=i?1:0;j<=m;j++){const t=j/m,t2=t*t,t3=t2*t,h=2*t3-3*t2+1,g=t3-2*t2+t,e=3*t2-2*t3,f=t3-t2,S=s+t*L;o.push([a[0]*h+A[0]*g+b[0]*e+B[0]*f+wave(S,k)*wob,a[1]*h+A[1]*g+b[1]*e+B[1]*f+wave(S,k+4)*wob])}s+=L}
 return o}

/* ---------- drawing kit ---------- */
function kit(){const S=[],add=(p,o={})=>{const T=K.T;S.push({p:p.map(a=>[a[0]*T[0]+T[2],a[1]*T[1]+T[3]]),w:1.5,a:.8,...o});return K};const K={S,T:[1,1,0,0],
 l(p,o={}){const q=[];for(let i=0;i<p.length;i+=2)q.push([p[i],p[i+1]]);for(let i=0;i<q.length-1;i++){const[a,b]=[q[i],q[i+1]],L=Math.hypot(b[0]-a[0],b[1]-a[1])||1,e=(o.e??5)/L,x=(b[0]-a[0])*e,y=(b[1]-a[1])*e;add([[a[0]-x,a[1]-y],[(a[0]+b[0])/2+rnd()*2-1,(a[1]+b[1])/2+rnd()*2-1],[b[0]+x,b[1]+y]],o);if(o.twice)add([[a[0]+1.5,a[1]-1.5],[b[0]-x*.5+1,b[1]+2]],{...o,a:.4,w:1})}return K},
 c(p,o){const q=[];for(let i=0;i<p.length;i+=2)q.push([p[i],p[i+1]]);return add(q,o)},
 e(x,y,rx,ry,o={}){const q=[],t0=o.t??-2,turn=o.turn??1.12,r=o.r||0;for(let i=0;i<=22*turn;i++){const t=t0+i/22*6.283,j=1+(i/22-.5)*.035,a=Math.cos(t)*rx*j,b=Math.sin(t)*ry*j;q.push([x+a*Math.cos(r)-b*Math.sin(r),y+a*Math.sin(r)+b*Math.cos(r)])}return add(q,o)},
 h(p,ang,gap,o={}){const P=[];for(let i=0;i<p.length;i+=2)P.push([p[i],p[i+1]]);const c=Math.cos(ang),s=Math.sin(ang),R=P.map(([x,y])=>[x*c+y*s,-x*s+y*c]);const ys=R.map(q=>q[1]);let f=0;for(let y=Math.min(...ys)+gap/2;y<Math.max(...ys);y+=gap*(.7+rnd()*.6)){const X=[];for(let i=0;i<R.length;i++){const a=R[i],b=R[(i+1)%R.length];if((a[1]<=y)!==(b[1]<=y))X.push(a[0]+(y-a[1])/(b[1]-a[1])*(b[0]-a[0]))}X.sort((a,b)=>a-b);for(let i=0;i+1<X.length;i+=2){let u=X[i]+rnd()*4-1,v=X[i+1]-rnd()*5+2;if(f)[u,v]=[v,u];const y2=y+rnd()*2;add([[u*c-y*s,u*s+y*c],[v*c-y2*s,v*s+y2*c]],{w:1.1,a:.42,...o})}f^=1}return K},
 m(p){const T=K.T;S.push({mask:p.map((v,i)=>i%2?v*T[1]+T[3]:v*T[0]+T[2])});return K},sh(dx,dy,i=0){for(const s of S.slice(i))if(s.mask)s.mask=s.mask.map((v,j)=>v+(j%2?dy:dx));else s.p=s.p.map(a=>[a[0]+dx,a[1]+dy]);return K},rub(p){const q=[];for(let i=0;i<p.length;i+=2)q.push([p[i],p[i+1]]);return add(q,{rub:1,w:17,a:.5})}};return K}
const B={k:BLUE,w:1.1,a:.6},D={w:2.3,a:.95},F={w:1,a:.5};
// tool logos, redrawn by hand; X is the coloured pencil that goes on when you touch one
function LOGOS(){const go=f=>()=>{const k=kit(),x=kit(),col=(p,c,a=-.8,o={})=>x.h(p,a,3.4,{k:c,w:3.2,a:.75,...o});f(k,x,col);return{w:120,h:124,S:k.S,X:x.S}};
 const hex=[60,14,102,38,102,88,60,113,18,88,18,38],E={...D,e:2},turn=p=>p.map((v,i)=>i%2?128-v:120-v),close=p=>[...p,p[0],p[1]];
 const block=(k,c,L,col)=>{k.l([14,30,94,30,94,118,14,118,14,30],E).l([14,30,26,18,106,18,94,30],{w:1.7,e:0}).l([106,18,106,106,94,118],{w:1.7,e:0}).h([95,30,106,19,106,105,95,117],-1.2,5);L(k);col([15,31,93,31,93,117,15,117],c)};
 const S_=(x,y)=>[x+22,y+7,x+13,y,x+3,y+4,x+3,y+13,x+12,y+19,x+21,y+25,x+21,y+36,x+11,y+41,x,y+35],J_=(x,y)=>[x+12,y,x+12,y+30,x+8,y+40,x-2,y+40,x-6,y+34],W={w:3.6,a:1};
 return{
 python:go((k,x,col)=>{const a=[34,38,34,24,40,16,58,12,76,15,84,24,84,46,80,56,70,60,46,60,34,63,29,72,29,84,20,84,11,78,8,62,11,46,20,39,60,39];k.c(a,D).l([60,39,60,34,34,34],{w:1.6,e:0}).e(46,24,3.6,3.6,{w:2}).c(turn(a),D).l(turn([60,39,60,34,34,34]),{w:1.6,e:0}).e(74,104,3.6,3.6,{w:2});col(a,'#3f7cb4');col(turn(a),'#f0bf2e')}),
 cpp:go((k,x,col)=>{k.l(close(hex),E).c([58,48,48,41,36,46,31,62,36,78,48,83,58,76],W).l([67,62,77,62],{w:2.6,e:0}).l([72,57,72,67],{w:2.6,e:0}).l([83,62,93,62],{w:2.6,e:0}).l([88,57,88,67],{w:2.6,e:0});col(hex,'#4f86c6')}),
 java:go((k,x,col)=>{k.c([50,57,45,50,47,43,54,36,57,29,53,21,54,13,60,7],{w:2.6,a:.95}).c([67,57,63,51,66,44,73,38,75,31,71,24],{w:2.4,a:.95}).e(56,68,32,7,D).c([24,69,27,92,38,102,56,103,74,102,85,92,88,69],D).c([87,74,104,70,108,82,98,92,83,93],D).c([14,108,36,118,78,118,100,107],{...D}).h([66,76,86,74,82,92,72,101,60,102],-1,5);col([25,72,87,72,83,94,72,101,40,101,29,92],'#4c7fb0');x.c([50,57,45,50,47,43,54,36,57,29,53,21,54,13,60,7],{k:'#e2712b',w:5,a:.8}).c([67,57,63,51,66,44,73,38,75,31,71,24],{k:'#e2712b',w:5,a:.8})}),
 jar:go((k)=>{k.l([42,62,34,20],{w:1.8,e:0}).l([50,62,43,18],{w:1.8,e:0}).c([34,20,36,10,43,18],{w:1.8}).l([58,62,58,14],{w:1.8,e:0}).l([66,62,66,14],{w:1.8,e:0}).l([58,14,62,3,66,14],{w:1.8,e:0}).l([73,62,82,24],{w:1.8,e:0}).l([80,62,90,27],{w:1.8,e:0}).l([82,24,90,14,90,27],{w:1.8,e:0}).h([58,16,66,16,66,60,58,60],1.4,4).e(60,66,32,6,D).l([28,67,32,117],{...D,e:0}).l([92,67,88,117],{...D,e:0}).c([32,117,48,121,74,121,88,117],D).h([72,75,90,73,87,115,68,119],-1.1,6)}),
 torch:go((k,x,col)=>{const q=[];for(let i=0;i<=20;i++){const t=-.72+i/20*4.7;q.push(60+Math.cos(t)*38,78+Math.sin(t)*38)}k.c([...q,46,40,62,24,62,10],{w:3.4,a:1}).e(76,36,5,5,{w:3,turn:1.6});x.c([...q,46,40,62,24,62,10],{k:'#e8532f',w:7,a:.7}).e(76,36,5,5,{k:'#e8532f',w:6,a:.8,turn:2})}),
 tf:go((k,x,col)=>{const a=[56,10,12,35,12,54,29,44,29,96,56,112],b=[64,10,108,35,108,54,81,39,81,56,97,65,97,83,81,74,81,102,64,112];k.l(close(a),E).l(close(b),E).h([40,50,56,40,56,110,40,101],-1,5);col(a,'#ef8a22');col(b,'#f5b02f')}),
 numpy:go((k,x,col)=>{k.l([60,8,106,32,60,56,14,32,60,8],E).l([14,32,14,88,60,114,106,88,106,32],E).l([60,56,60,114],E).l([37,20,83,44],{w:1.4,e:0}).l([83,20,37,44],{w:1.4,e:0}).l([60,85,106,60],{w:1.4,e:0}).l([83,44,83,101],{w:1.4,e:0}).l([26,86,26,56,48,96,48,66],{w:3.2,a:1,e:0}).h([61,57,105,34,105,87,61,112],-1,7);col([60,10,104,32,60,54,16,32],'#7ab6e6');col([15,34,59,57,59,112,15,87],'#4a86d0');col([61,57,105,34,105,87,61,112],'#5f9bdc')}),
 plant:go((k)=>{k.l([34,76,86,75],{...D}).l([34,76,42,117],{...D,e:0}).l([86,75,79,117],{...D,e:0}).c([42,117,60,121,79,117],D).h([66,80,84,79,77,115,64,117],-1,6).c([60,75,59,50,62,28],{w:1.8});for(const[a,b,c,d]of[[60,58,22,40],[60,58,98,38],[61,42,34,14],[61,42,92,10]]){const m=(a+c)/2,n=(b+d)/2,u=(b-d)*.32,v=(c-a)*.32;k.c([a,b,m-u,n-v,c,d,m+u,n+v,a,b],{w:1.9,a:.9}).l([a,b,c,d],{w:1.1,a:.6,e:-4})}}),
 js:go((k,x,col)=>block(k,'#f1c935',k=>k.c(J_(40,66),W).c(S_(62,66),W),col)),
 ts:go((k,x,col)=>block(k,'#4b84c9',k=>k.l([26,67,54,67],{...W,e:0}).l([40,67,40,107],{...W,e:0}).c(S_(62,66),W),col)),
 react:go((k,x,col)=>{for(const t of[0,1.047,2.094]){k.e(60,64,51,19,{...D,r:t});x.e(60,64,51,19,{k:'#35b5d8',w:5,a:.65,r:t})}k.e(60,64,6,6,{w:3.4,a:1,turn:2});x.e(60,64,6,6,{k:'#35b5d8',w:7,a:.9,turn:2})}),
 node:go((k,x,col)=>{k.l(close(hex),E).c(J_(46,44),W).c(S_(66,44),W);col(hex,'#5a9e4b')}),
 fire:go((k,x,col)=>{k.l([20,96,38,12,54,44],E).l([20,96,68,26,80,48],E).l([20,96,88,40,101,96],E).c([20,96,40,108,61,118,82,108,101,96],D).h([72,56,88,44,99,94,64,114],-1,6);col([20,96,38,12,54,44,68,26,80,48,88,40,101,96,61,117],'#f3a92c');col([22,96,86,44,99,96,61,115],'#e9762b',.6)}),
 git:go((k,x,col)=>{const p=[60,12,111,63,60,114,9,63];k.l(close(p),{...D,e:-3}).l([42,31,56,46],{w:2.8,e:0}).l([60,57,60,83],{w:2.8,e:0}).l([65,56,77,67],{w:2.8,e:0}).e(60,51,6,6,{w:2.8,a:1}).e(60,89,6,6,{w:2.8,a:1}).e(82,71,6,6,{w:2.8,a:1});col(p,'#e8573a')}),
 linux:go((k,x,col)=>{k.c([40,38,38,14,60,5,82,14,80,38],D).c([40,38,36,54,22,74,24,98,34,108],D).c([80,38,84,54,98,74,96,98,86,108],D).c([44,42,38,64,34,84,42,104,60,109,78,104,86,84,82,64,76,42],{w:1.8}).e(52,28,5.500,7,{w:1.8}).e(68,28,5.500,7,{w:1.8}).e(53,30,1.800,2,{w:2.6,turn:1.6}).e(67,30,1.800,2,{w:2.6,turn:1.6}).c([47,42,60,35,73,42,60,51,47,42],{w:2}).c([48,43,60,45,72,43],{w:1.3}).c([34,102,20,110,18,118,34,120,50,118,48,108,34,102],D).c([86,102,100,110,102,118,86,120,70,118,72,108,86,102],D).h([42,22,48,12,60,7,72,12,78,22,60,18],-.6,3.400,{a:.8}).h([38,50,43,48,34,84,40,102,26,98,24,76],-1,3.600,{a:.75}).h([82,50,77,48,86,84,80,102,94,98,96,76],-1,3.600,{a:.75});col([47,42,60,35,73,42,60,51],'#f0b32c');col([34,102,20,110,18,118,34,120,50,118,48,108],'#f0b32c');col([86,102,100,110,102,118,86,120,70,118,72,108],'#f0b32c')}),
 llm:go((k,x,col)=>{const p=[16,18,104,16,106,82,58,84,38,106,38,84,14,84,16,18];k.l(p,{...D,e:0}).l([32,38,88,37],{w:2.4,e:0}).l([32,52,74,51],{w:2.4,e:0}).l([32,66,58,65],{w:2.4,e:0}).l([68,57,68,72],{w:3,e:0});col([17,19,103,17,104,81,40,83,16,83],'#8f7cc9')}),
 rag:go((k,x,col)=>{k.l([22,10,78,10,92,26,92,60],{...D,e:0}).l([22,10,22,112,62,112],{...D,e:0}).l([78,10,78,26,92,26],{w:1.7,e:0}).l([36,36,76,36],{w:2,e:0}).l([36,52,60,52],{w:2,e:0}).l([36,68,50,68],{w:2,e:0}).e(74,80,20,20,{w:2.8,a:1}).l([88,95,106,115],{w:5,a:1,e:0});col([34,46,64,46,64,58,34,58],'#f0b52b')}),
 embed:go((k,x,col)=>{k.l([18,12,18,108,108,108],{...D,e:2});const g=(L,c)=>{for(const[a,b]of L){k.e(a,b,5.5,5.5,{w:2,turn:1.1});x.e(a,b,4,4,{k:c,w:7,a:.8,turn:2})}};g([[38,32],[52,24],[50,44],[66,36]],'#d4432f');g([[78,72],[94,64],[90,86],[74,90]],'#3b6fb0');k.l([72,44,82,60],{w:1.5,e:0})}),
 evals:go((k,x,col)=>{k.l([26,18,94,18,94,114,26,114,26,18],E).l([46,24,46,10,74,10,74,24,46,24],{w:2,e:0});for(const y of[42,64,86]){k.l([36,y,41,y+6,50,y-6],{w:3,a:1,e:0}).l([58,y,84,y],{w:2,e:0});x.l([36,y,41,y+6,50,y-6],{k:'#2f8064',w:7,a:.8,e:0})}}),
 chroma:go((k,x,col)=>{const c=(X,Y,R)=>{const p=[];for(let i=0;i<=22;i++)p.push(X+Math.cos(i*.2856)*R,Y+Math.sin(i*.2856)*R);return p};k.e(42,62,30,30,D).e(78,62,30,30,D);col(c(42,62,28),'#e2574c');col(c(78,62,28),'#3b7de0',.8);k.l([60,38,60,86],{w:1.6,e:0})}),
 fast:go((k,x,col)=>{const c=[];for(let i=0;i<=26;i++)c.push(60+Math.cos(i*.2417)*47,62+Math.sin(i*.2417)*47);k.e(60,62,48,48,D).l([68,24,38,68,57,68,51,100,83,54,63,54,68,24],{w:2.6,a:1,e:0});col(c,'#1f9a84')}),
 nginx:go((k,x,col)=>{k.l(close(hex),E).l([44,84,44,43,76,84,76,43],{w:4,a:1,e:0});col(hex,'#2f9a4a')}),
 mqtt:go((k,x,col)=>{k.l([16,16,104,16,104,108,16,108,16,16],E);for(const R of[24,48,70]){const p=[];for(let i=0;i<=8;i++){const t=-i*.1963;p.push(24+Math.cos(t)*R,100+Math.sin(t)*R)}k.c(p,{w:4,a:1})}k.e(28,96,4,4,{w:4,turn:2});col([17,17,103,17,103,107,17,107],'#8a4fa3')}),
 actions:go((k,x,col)=>{k.e(30,26,15,15,D).e(30,96,15,15,D).e(90,61,15,15,D).l([30,42,30,80],{...D,e:0}).c([30,46,36,60,52,61,74,61],D).l([23,26,28,31,37,20],{w:2.6,e:0}).l([23,96,28,101,37,90],{w:2.6,e:0}).l([83,61,88,66,97,55],{w:2.6,e:0});for(const[a,b]of[[30,26],[30,96],[90,61]])x.e(a,b,8,8,{k:'#3b7de0',w:12,a:.55,turn:2})}),
 docker:go((k,x,col)=>{const p=[8,66,92,66,98,54,112,58,104,72,96,72,88,96,66,108,38,108,18,96,8,66];k.c([92,66,98,54,112,58,104,71,95,73,88,94,66,107,38,107,18,95,8,66],D).l([8,66,92,66],{...D,e:0});for(const[a,b]of[[18,50],[33,50],[48,50],[63,50],[33,35],[48,35],[63,35],[63,20]])k.l([a,b,a+13,b,a+13,b+14,a,b+14,a,b],{w:1.7,e:0});k.e(34,80,2,2,{w:3,turn:1.5});col([10,68,96,68,88,94,66,106,38,106,18,94],'#3b8fd4');col([33,36,75,36,75,63,33,63],'#7dbbea')}),
 esp:go((k,x,col)=>{k.l([28,14,92,14,92,112,28,112,28,14],E).l([38,52,82,52,82,98,38,98,38,52],{w:2,e:0}).l([38,42,38,24,50,24,50,38,62,38,62,24,74,24,74,38,82,38],{w:2.2,e:0});for(let i=0;i<5;i++){const y=48+i*13;k.l([18,y,28,y],{w:2.4,e:0}).l([92,y,102,y],{w:2.4,e:0})}col([39,53,81,53,81,97,39,97],'#e2574c')}),
 ino:go((k,x,col)=>{const L=[];for(let i=0;i<=40;i++){const t=.785+i/40*6.6,n=1+Math.sin(t)*Math.sin(t);L.push(60+Math.cos(t)*51/n*1.02,64+Math.sin(t)*Math.cos(t)*68/n)}k.c(L,{w:4.4,a:1}).l([24,64,40,64],{w:2.8,e:0}).l([80,64,96,64],{w:2.8,e:0}).l([88,56,88,72],{w:2.8,e:0});x.c(L,{k:'#1f9aa3',w:8,a:.75})})}}
/* ---------- the drawings, stored as pen strokes (made by store.py and things.py) ---------- */

const DIG={};[...'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_'].forEach((c,i)=>DIG[c]=i);
function reader(t){let i=0;const f=()=>{let v=0,m=1,d;do{d=DIG[t[i++]];v+=(d&31)*m;m*=32}while(d>31);return v&1?-(v+1)/2:v/2};f.more=()=>i<t.length;return f}
function unfold(o,solid){const num=reader(o.S),S=[];while(num.more()){const w=num()/10,n=num(),p=[];let x=0,y=0;for(let k=0;k<n;k++){x+=num();y+=num();p.push(x/5,y/5)}S.push({w,p})}
 // what each stroke is for: a line, shading, or lamplight
 if(!solid){const m=S.length-(o.P?.at(-1)[0]||0);for(let i=m;i<S.length;i++)S[i].z='dim';
  // the houses behind the shop
  if(o.P?.length>5)for(let n=o.P[4][0],i=m-n;i<m;i++)S[i].z='far'}{let i=0;for(let r=o.K||[],j=0;j<r.length;j+=2)for(let k=0;k<r[j+1];k++,i++)if(r[j])S[i].z=['','lamp','hair','face'][r[j]]}
 return{w:o.w,h:o.h,S,...Object.fromEntries([['day',o.C],['dark',[...(o.N||[]).map(([c,t])=>[c,t,1]),...[...o.C].reverse()]]].map(([m,L])=>[m,L.map(([c,t,own])=>{const n=reader(t),q=new Path2D;let x0=1e9,x1=-1e9,y0=1e9,y1=-1e9;while(n.more()){let x=0,y=0;for(let k=n(),i=0;i<k;i++){x+=n();y+=n();q[i?'lineTo':'moveTo'](x/2,y/2);x0=Math.min(x0,x/2);x1=Math.max(x1,x/2);y0=Math.min(y0,y/2);y1=Math.max(y1,y/2)}q.closePath()}return{c,own,q,x0,x1,y0,y1}})])),get C(){return night?tinted?this.dark:this.dark.filter(a=>a.own):tinted?this.day:[]}}}
// watercolour: pigment settles unevenly, and gathers at the edge of a patch
const washes={};// at night the same paints, only deeper
const dusk={};function shade(c){if(!night)return c;return dusk[c]||(dusk[c]=(()=>{let[h,s,v]=toHsv(c);return toHex(h,s*.68,.36+v*.24)})())}
function pigment(c,col){let p=washes[col];if(!p){const n=N*2,g=document.createElement('canvas');g.width=g.height=n;const x=g.getContext('2d'),m=document.createElement('canvas');m.width=m.height=9;const y=m.getContext('2d'),d=y.createImageData(9,9);for(let i=0;i<81;i++)d.data[i*4+3]=95+rnd()*150;for(let i=0;i<9;i++){d.data[(i*9+8)*4+3]=d.data[i*36+3];d.data[(72+i)*4+3]=d.data[i*4+3]}y.putImageData(d,0,0);x.imageSmoothingQuality='high';x.drawImage(m,.5,.5,8,8,0,0,n,n);const e=x.getImageData(0,0,n,n);for(let i=0;i<n*n;i++)e.data[i*4+3]=Math.min(255,e.data[i*4+3]*(.86+tooth[(i%N)+(Math.floor(i/n)%N)*N]*.26));x.putImageData(e,0,0);x.globalCompositeOperation='source-in';x.fillStyle=col;x.fillRect(0,0,n,n);p=washes[col]=c.createPattern(g,'repeat')}return p}
const DRAW={
...LOGOS(),
};

/* ---------- one sketch on one canvas ---------- */
const all=[],PAD=36;let tinted=true;
function text(t,size,f){const G=FONTS[f],k=size/1000,L=[];let W=0,y=0,x0=1e9,x1=-1e9,y0=1e9,y1=-1e9;for(const line of t.split('|')){let x=0;for(let i=0;i<line.length;i++){const c=line[i],g=(i===line.length-1&&G[c+'.'])||G[c]||G[' '];for(const d of g[1]){const p=[];for(let i=0;i<d.length;i+=2){const X=(x+d[i])*k,Y=y-d[i+1]*k;p.push([X,Y]);x0=Math.min(x0,X);x1=Math.max(x1,X);y0=Math.min(y0,Y);y1=Math.max(y1,Y)}L.push(p)}x+=g[0]}y+=size*.94}return{L,x0,x1,y0,y1}}
const tiny=Object.assign(document.createElement('canvas'),{width:80,height:80}).getContext('2d',{willReadFrequently:true});
class Sketch{
 constructor(el){this.el=el;this.t=el.dataset.t;all.push(this);if(this.t){if(!el.querySelector('span')){const s=document.createElement('span');s.textContent=this.t.replace('|',' ');el.append(s)}}
  this.cv=el.appendChild(document.createElement('canvas'));this.cx=this.cv.getContext('2d');if(!this.t)this.d=DRAW[el.dataset.d](el.clientWidth);const host=this.host=el.closest('.logo')||el;this.logo=host!==el
  if(this.d?.X){this.xv=el.appendChild(document.createElement('canvas'));this.xx=this.xv.getContext('2d')}
  host.addEventListener('pointerenter',()=>this.over(1));host.addEventListener('pointerleave',()=>this.over(0));if(this.logo){host.addEventListener('focus',()=>host.matches(':focus-visible')&&this.color(1));host.addEventListener('blur',()=>this.color(0));host.addEventListener('click',()=>{if(tool==='rub')return;this.pin=!this.pin;host.setAttribute('aria-pressed',this.pin);this.color(this.pin||this.hot);wake()})}this.size()}
 size(){const w=this.el.parentElement.tagName==='UL'?9e9:(e=>{const c=getComputedStyle(e);return e.clientWidth-parseFloat(c.paddingLeft)-parseFloat(c.paddingRight)})(this.el.parentElement);let S,W,H,ox=0,oy=0,k=1;
  if(this.t&&this.el.dataset.m)this.t=innerWidth<760?this.el.dataset.m:this.el.dataset.t;
  if(this.t){const z0=Math.min(+this.el.dataset.z,innerHeight*(+this.el.dataset.v||9))*(innerWidth<760?.78:1);let z=z0,q=text(this.t,z,hand);const room=(this.el.tagName==='LI'?innerWidth-60:w);if(q.x1-q.x0>room-6){z*=(room-6)/(q.x1-q.x0);q=text(this.t,z,hand)}
   const lw=+this.el.dataset.w||2.2;W=q.x1-q.x0;H=q.y1-q.y0;ox=PAD-q.x0;oy=PAD-q.y0;S=[];for(const p of q.L)S.push({p,w:lw*1.1,a:1,press:1});if(this.el.dataset.fix){q.y0=-z0*.66;q.y1=z0*.3;H=q.y1-q.y0;oy=PAD-q.y0}
  }else{if(this.el.dataset.d==='plank')this.d=DRAW.plank(this.el.clientWidth);k=this.el.clientWidth/this.d.w;W=this.el.clientWidth;H=this.d.h*k;S=this.d.S;ox=oy=PAD}
  this.el.style.height=H+'px';if(this.t)this.el.style.width=W+'px';this.k=k;this.ox=ox;this.oy=oy;this.W=W;
  const lwk=Math.max(.72,Math.min(1.15,k));const prep=L=>L.map(s=>s.mask?{mask:s.mask.map(v=>v*k),n:1}:{...s,w:s.w*(this.t?1:s.rub?k:lwk),p:smooth(s.p.map(a=>[a[0]*k,a[1]*k]),this.t?.35:.75)});
  this.S=prep(S);this.X=this.d?.X&&prep(this.d.X);this.xl=this.X?this.X.reduce((a,x)=>a+x.p.length,0):0;this.S.forEach(s=>s.n=s.p?s.p.length:1);this.len=this.S.reduce((a,s)=>a+(s.k===BLUE?0:s.n),0);this.wt=this.len;
  for(const c of[this.cv,this.xv])if(c){c.width=(W+PAD*2)*DPR;c.height=(H+PAD*2)*DPR;c.style.cssText=`width:${W+PAD*2}px;height:${H+PAD*2}px;left:${-PAD}px;top:${-PAD}px`}
  this.reset()}
 reset(){const c=this.cx;c.setTransform(1,0,0,1,0,0);c.clearRect(0,0,this.cv.width,this.cv.height);c.setTransform(DPR,0,0,DPR,this.ox*DPR,this.oy*DPR);this.i=0;this.j=0;this.done=false;this.base=null;this.xon=this.pin=false;if(this.logo)this.host.setAttribute('aria-pressed',false);if(this.xv)this.xv.style.opacity=0;this.cv.style.opacity=1;this.cv.style.transition='';this.gone=this.reg=null;this.hot=0;this.full=0;this.part=0;
  while(this.S[this.i]&&(this.S[this.i].k===BLUE)){this.dab(this.S[this.i],0,1e9,c);this.i++}}
 dab(s,a,b,c){if(s.mask){c.save();c.globalCompositeOperation='destination-out';c.globalAlpha=1;c.beginPath();for(let i=0;i<s.mask.length;i+=2)c.lineTo(s.mask[i],s.mask[i+1]);c.fill();c.restore();return}
  const P=s.p;c.fillStyle=s.k||INK;if(s.rub){c.save();c.globalCompositeOperation='destination-out'}
  for(let i=a;i<Math.min(b,P.length);i++){const q=P[i],r=P[Math.min(i+3,P.length-1)],t=i/P.length;let w=s.w,al=s.a;if(s.rub){c.globalAlpha=.075;c.beginPath();c.arc(q[0]+rnd()*4-2,q[1]+rnd()*4-2,w*(.6+rnd()*.4),0,7);c.fill();continue}
   const e=Math.min(1,t*9+.35,(1-t)*7+.3);w*=.55+.45*e;al*=.55+.45*e;if(s.press){const d=(r[1]-q[1])/3;w*=.72+.5*Math.max(0,Math.min(1,d+.15))}
      specks(c,q[0],q[1],w,al)}
  if(s.rub)c.restore()}
 step(n){while(n>0&&this.i<this.S.length){const s=this.S[this.i],m=Math.min(Math.ceil(n),s.n-this.j);this.dab(s,this.j,this.j+m,this.cx);this.j+=m;n-=s.rub?m*.6:m;if(s.p)this.tip=s.p[Math.min(this.j,s.n)-1];if(this.j>=s.n){this.i++;this.j=0}}if(this.i>=this.S.length)this.done=true}
  rect(){return this.el.getBoundingClientRect()}
 // colour (logos) or red notes (sketches) on a sheet of their own
 color(v){if(!this.X)return;if(v&&!this.xon){this.sheet();this.xi=this.xj=0;this.xv.style.transition='';this.xv.style.opacity=1;this.xon=true}
  if(!v&&this.xon&&!this.pin){this.xv.style.transition='opacity .6s';this.xv.style.opacity=0;this.xon=false}wake()}
 over(v){if(v&&tool==='rub')return;this.hot=v;this.color(v||this.pin);if(!v&&this.base){this.warp(-1);this.base=null}wake()}
 sheet(){const x=this.xx;x.setTransform(1,0,0,1,0,0);x.clearRect(0,0,this.xv.width,this.xv.height);x.setTransform(DPR,0,0,DPR,this.ox*DPR,this.oy*DPR)}
 retone(){if(this.base){this.warp(-1);this.base=null}const c=this.cx;c.save();c.setTransform(1,0,0,1,0,0);c.globalCompositeOperation='source-atop';c.globalAlpha=1;c.fillStyle=INK;c.fillRect(0,0,this.cv.width,this.cv.height);c.restore()}
 // whatever was rubbed out stays rubbed out
 hide(c){if(!this.gone)return;c.save();c.setTransform(1,0,0,1,0,0);c.globalAlpha=1;c.globalCompositeOperation='destination-out';c.drawImage(this.gone,0,0);c.restore()}
 ink(){const n=80;tiny.clearRect(0,0,n,n);tiny.drawImage(this.cv,0,0,n,n);const d=tiny.getImageData(0,0,n,n).data;let a=0;for(let i=3;i<d.length;i+=4)a+=d[i];return a}
 rub(x,y,R){if(!this.done)this.step(1e9);if(this.base){this.warp(-1);this.base=null}this.hot=0;if(!this.full)this.full=this.ink()||1;if(!this.gone){const g=this.gone=document.createElement('canvas');g.width=this.cv.width;g.height=this.cv.height;g.getContext('2d').setTransform(DPR,0,0,DPR,PAD*DPR,PAD*DPR)}
  for(const c of[this.gone.getContext('2d'),this.cx,this.xx]){if(!c)continue;c.save();c.setTransform(DPR,0,0,DPR,PAD*DPR,PAD*DPR);if(c.canvas!==this.gone)c.globalCompositeOperation='destination-out';c.fillStyle='#000';for(let i=0;i<4;i++){c.globalAlpha=.42;c.beginPath();c.arc(x+(rnd()-.5)*R*.3,y+(rnd()-.5)*R*.3,R*(.82+rnd()*.2),0,7);c.fill()}c.restore()}this.stale=true}
 // a hovered sketch "boils": the same drawing traced again, slightly off
warp(f){const c=this.cx,b=this.base,z=5*DPR,w=b.width,h=b.height;c.save();c.setTransform(1,0,0,1,0,0);c.globalAlpha=1;c.globalCompositeOperation='source-over';c.clearRect(0,0,w,h);if(f<0)c.drawImage(b,0,0);else for(let y=0;y<h;y+=z){const g=Math.min(z,h-y);c.drawImage(b,0,y,w,g,Math.round((Math.sin(y*.031/DPR+f*2.1)*1.1+Math.sin(y*.083/DPR+f*4.4)*.8)*DPR),y,w,g)}c.restore()}
 live(now){let busy=false;if(this.xon&&this.xi<this.X.length){busy=true;let n=calm.matches?1e9:Math.max(16,this.xl/(this.logo?42:75));while(n>0&&this.xi<this.X.length){const s=this.X[this.xi],m=Math.min(Math.ceil(n),s.p.length-this.xj);this.dab(s,this.xj,this.xj+m,this.xx);this.xj+=m;n-=m;if(this.xj>=s.p.length){this.xi++;this.xj=0}}this.hide(this.xx)}
  if(!this.hot||calm.matches)return busy;if(this.done){if(!this.base){const b=this.base=document.createElement('canvas');b.width=this.cv.width;b.height=this.cv.height;b.getContext('2d').drawImage(this.cv,0,0)}const f=Math.floor(now/150)%4;if(f!==this.f){this.f=f;this.warp(f)}}return true}
}
/* ---------- the ink drawings: lines first, colour after ---------- */
const places=[],SC=Math.min(DPR,2);
class Place{
 constructor(el){this.el=el;this.act=[];this.n=el.dataset.n;this.big=this.n==='store';this.cv=el.appendChild(document.createElement('canvas'));this.cx=this.cv.getContext('2d');this.place=true;all.push(this);places.push(this);el.addEventListener('pointerenter',()=>{if(tool!=='rub'&&!this.big){this.hot=1;wake()}});el.addEventListener('pointerleave',()=>this.calm());this.size()}
 calm(){this.hot=0;if(this.base){this.warp(-1);this.base=null}}
 size(){const o=ART[this.n];this.W=this.el.clientWidth;if(this.big){this.H=this.el.clientHeight;[this.k,this.mx,this.my]=seat(this.W,this.H)}else{const k=this.k=Math.max(this.W/o.w,+this.el.dataset.k||0);this.H=Math.round(o.h*k);this.mx=/wires|road/.test(this.n)?0:(this.W-o.w*k)/2;this.my=0;this.el.style.height=this.H+'px'}this.wt=this.W*this.H/900;this.free();this.reset()}
 free(){this.base=null;this.cv.width=this.cv.height=1;this.live_=false}
 open(){if(this.live_)return;this.live_=true;if(!this.d)this.d=unfold(ART[this.n],this.n==='github');this.cv.width=this.W*SC;this.cv.height=this.H*SC;if(this.done)this.whole();else if(this.inked){this.i=0;this.inks(1e9)}}
 wide(){this.cx.setTransform(1,0,0,1,0,0);this.cx.globalAlpha=1;this.cx.globalCompositeOperation='source-over'}
 set(){const c=this.cx;c.setTransform(SC*this.k,0,0,SC*this.k,SC*this.mx,SC*this.my);c.lineCap=c.lineJoin='round';c.globalAlpha=1;return c}
 reset(){this.done=false;this.inked=false;this.act=[];this.si=0;this.gd&&(this.gd.remove(),this.gd=null);this.i=this.j=this.jq=0;this.full=this.part=this.ms=this.hot=0;this.stale=false;this.gone=this.base=null;this.wide();this.cx.clearRect(0,0,this.cv.width,this.cv.height)}
 inks(n){const c=this.set(),S=this.d.S,lw=Math.max(.74,Math.min(1.5,this.k))/this.k;c.globalCompositeOperation='source-over';c.strokeStyle=PEN;while(this.i<Math.min(n,S.length)){const s=S[this.i++],p=s.p;c.strokeStyle=now_()[s.z]||PEN;c.lineWidth=s.w*lw;c.beginPath();c.moveTo(p[0],p[1]);for(let i=2;i<p.length;i+=2)c.lineTo(p[i],p[i+1]);c.stroke()}}
 // each patch is pulled across in one direction, like a loaded brush
 paints(f){const c=this.set(),C=this.d.C;c.globalCompositeOperation=night?'destination-over':'multiply';while(this.j<C.length&&f>0){const m=Math.min(1-this.jq,f),a=C[this.j],w=a.x1-a.x0;c.save();if(this.jq||m<1){c.beginPath();c.rect(a.x0-3+(w+6)*this.jq,a.y0-3,(w+6)*m,a.y1-a.y0+6);c.clip()}const col=a.own?a.c:shade(a.c);c.fillStyle=a.own?col:pigment(c,col);c.globalAlpha=a.own?1:night?.8:.86;c.fill(a.q,'evenodd');c.strokeStyle=col;c.globalAlpha=.3;c.lineWidth=1.6/this.k;c.stroke(a.q);c.restore();this.jq+=m;f-=m;if(this.jq>.999){this.j++;this.jq=0}}c.globalCompositeOperation='source-over'}
 whole(){this.base=null;this.act=[];if(this.gd)this.gd.classList.add('off');this.wide();this.cx.clearRect(0,0,this.cv.width,this.cv.height);this.i=this.j=this.jq=0;this.inks(1e9);this.paints(1e9);this.done=true;if(this.gone){this.wide();this.cx.globalCompositeOperation='destination-out';this.cx.drawImage(this.gone,0,0);this.wide()}}
 step(){if(this.live_)this.whole();this.done=true}
 // day to night: what is on the paper already is put down again in the other tones
 retone(){this.calm();if(!this.live_)return;if(this.done){this.whole();return}const n=this.i,f=this.j+this.jq;this.act=[];this.wide();this.cx.clearRect(0,0,this.cv.width,this.cv.height);this.i=this.j=this.jq=0;this.inks(n);if(f)this.paints(f)}
 // The order somebody would really draw it in: the generator sorts the lines into stages (big shapes, details,
 // people, what is behind, shading) and every line is pulled from end to end. Colour starts with the shading.
 sched(){const S=this.d.S,P=ART[this.n].P;let i=0,t=this.big?420:0;for(const[n,ms]of P){let sum=0;const L=S.slice(i,i+=n);for(const s of L){let l=0;const p=s.p;for(let q=2;q<p.length;q+=2)l+=Math.hypot(p[q]-p[q-2],p[q+1]-p[q-1]);s.l=l||1;sum+=s.c=(l+24)**.6}this.dim=t;let a=0;for(const s of L){s.t=t+ms*a/(sum||1);a+=s.c;s.dur=Math.min(620,70+s.l*1.15)}t+=ms}this.d.t=t+200}
 pull(){const c=this.set(),S=this.d.S,lw=Math.max(.74,Math.min(1.5,this.k))/this.k,now=this.ms;c.strokeStyle=PEN;while(this.i<S.length&&S[this.i].t<=now)this.act.push({s:S[this.i++],l:0,q:2,x:0});
  this.act=this.act.filter(a=>{const s=a.s,p=s.p,u=Math.min(1,(now-s.t)/s.dur),to=s.l*(1-(1-u)**1.6);c.strokeStyle=now_()[s.z]||PEN;c.lineWidth=s.w*lw;c.beginPath();let first=true;while(a.q<p.length){const x=p[a.q-2],y=p[a.q-1],X=p[a.q],Y=p[a.q+1],l=Math.hypot(X-x,Y-y)||1e-6,f=a.x/l,g=Math.min(1,(to-a.l)/l);if(first){c.moveTo(x+(X-x)*f,y+(Y-y)*f);first=false}if(u<1&&g<1){const h=Math.max(f,g);c.lineTo(x+(X-x)*h,y+(Y-y)*h);a.x=h*l;break}c.lineTo(X,Y);a.l+=l;a.q+=2;a.x=0}c.stroke();return u<1})}
 // two or three faint pencil lines first, gone once the ink is down
 guides(){const G=ART[this.n].G;if(!G)return;if(!this.gd){const g=this.gd=document.createElement('canvas');g.className='guide';g.width=this.W*SC;g.height=this.H*SC;this.el.append(g);const c=g.getContext('2d');c.setTransform(SC*this.k,0,0,SC*this.k,SC*this.mx,SC*this.my);c.strokeStyle='#8b8f9c';c.lineWidth=1.3/this.k;c.lineCap='round';this.gi=0}
  const c=this.gd.getContext('2d'),u=Math.min(1,this.ms/900),n=u*G.length;c.globalAlpha=.5;while(this.gi<n&&this.gi<G.length){const p=G[this.gi++];c.beginPath();c.moveTo(p[0],p[1]);for(let i=2;i<p.length;i+=2)c.lineTo(p[i],p[i+1]);c.stroke()}if(this.ms>this.dim*.55)this.gd.classList.add('off')}
 // colour switched back on: it is brushed in again, patch by patch
 again(){this.calm();this.done=false;this.inked=true;this.act=[];this.i=this.d?this.d.S.length:0;this.j=this.jq=0;this.ms=0}
 run(dt){if(this.done)return false;this.ms+=dt;if(this.d.t===undefined)this.sched();const ms=this.big?2600:1100;if(!this.inked){this.guides();this.pull();if(this.ms>this.dim+(this.big?500:150))this.paints(this.d.C.length*dt/ms)}else this.paints(this.d.C.length*dt/ms);
  if(this.gone&&this.inked){this.wide();this.cx.globalCompositeOperation='destination-out';this.cx.drawImage(this.gone,0,0);this.wide()}
  if((this.inked||this.ms>=this.d.t&&!this.act.length)&&this.j>=this.d.C.length){this.done=true;return false}return true}
 rect(){return this.el.getBoundingClientRect()}
 rub(x,y,R){if(!this.live_)this.open();if(!this.done)this.step();this.calm();if(!this.full)this.full=this.ink()||1;if(!this.gone){const g=this.gone=document.createElement('canvas');g.width=this.cv.width;g.height=this.cv.height}for(const c of[this.gone.getContext('2d'),this.cx]){c.save();c.setTransform(SC,0,0,SC,0,0);if(c===this.cx)c.globalCompositeOperation='destination-out';c.fillStyle='#000';c.globalAlpha=1;c.beginPath();c.arc(x,y,R*.98,0,7);c.fill();c.restore()}this.stale=true}
 live(now){if(!this.hot||!this.done||!this.live_||calm.matches)return false;if(!this.base){const b=this.base=document.createElement('canvas');b.width=this.cv.width;b.height=this.cv.height;b.getContext('2d').drawImage(this.cv,0,0)}const f=Math.floor(now/150)%4;if(f!==this.f){this.f=f;this.warp(f)}return true}
}
for(const m of['ink','warp'])Place.prototype[m]=Sketch.prototype[m];
// only what is near the screen is kept in memory; it starts drawing when you reach it
function tend(dt){let busy=false,fresh=0;for(const p of places){const r=p.rect();if(!r.width)continue;if(r.top<vh*1.5&&r.bottom>-vh*.6){
 // what is not on the screen yet is put down one drawing at a time, so nothing stutters
 if(!p.live_&&fresh++&&!calm.matches&&(r.top>vh||r.bottom<0)){busy=true;continue}p.open();if(!p.done&&!blank){if(calm.matches||r.bottom<0)p.step();else if(due(p.el,r))busy=p.run(dt)||busy}}else if(!touch){if(!p.live_){busy=true;if(!fresh++&&performance.now()-still>250&&store.done)p.open()}}else if(p.live_&&!p.gone&&(r.top>vh*3||r.bottom<-vh*2)){if(!p.done&&r.bottom<0)p.done=true;p.free()}}return busy}
const LOGO=[[['python','Python'],['java','Java'],['cpp','C++'],['js','JavaScript'],['ts','TypeScript']],[['llm','LLMs'],['rag','RAG'],['embed','Embeddings'],['evals','Evaluation'],['chroma','ChromaDB']],[['fast','FastAPI'],['react','React'],['node','Node.js'],['nginx','Nginx'],['mqtt','MQTT']],[['git','Git'],['actions','GitHub Actions'],['docker','Docker'],['linux','Linux'],['esp','ESP-IDF']]];
$('.row').forEach((r,i)=>r.innerHTML=LOGO[i].map(([d,n])=>`<button class="logo" aria-pressed="false"><span class="sk" data-d="${d}" data-s="1.5"></span><b>${n}</b></button>`).join(''));
// the longer description waits behind "Read more" and takes the short line's place, so nothing on the page moves
for(const b of $('.tell'))b.addEventListener('click',()=>{const f=b.closest('.say').querySelector('.flip'),o=b.getAttribute('aria-expanded')!=='true';b.setAttribute('aria-expanded',o);f.children[0].setAttribute('aria-hidden',o);f.children[1].setAttribute('aria-hidden',!o);boxes=null;lay()});
// every word of plain text can be rubbed out too
for(const e of $('main p,main h3,main li,summary,.logo b,header a,footer')){const T=document.createTreeWalker(e,4),L=[];while(T.nextNode())L.push(T.currentNode);for(const t of L){if(!t.data.trim()||t.parentElement.closest('.ink'))continue;const f=document.createDocumentFragment();for(const q of t.data.split(/(\s+)/))if(q.trim()){const w=document.createElement('span');w.className='w';w.textContent=q;f.append(w)}else f.append(q);t.replaceWith(f)}}
const mv=document.getElementById('marks'),mx=mv.getContext('2d');let vw=0,vh=0;

/* ---------- visitor's own marks ---------- */
let tool=null,cur=null,strokes=[],my=0,mh=0;
function paint(s,a=0){const y=my;for(let i=Math.max(1,a);i<s.p.length;i++){const p=s.p[i-1],q=s.p[i],L=Math.hypot(q[0]-p[0],q[1]-p[1]);if(Math.min(p[1],q[1])>y+mh+120||Math.max(p[1],q[1])<y-120)continue;const n=Math.max(1,L);
 if(s.t==='rub'){eraseLine(mx,p,q,s.r);continue}
 mx.fillStyle=s.t==='red'?s.c:INK;for(let j=0;j<n;j++)specks(mx,p[0]+(q[0]-p[0])*j/n,p[1]+(q[1]-p[1])*j/n-y,2.4,.85,0,y&~0)}}
function repaint(){if(!strokes.length&&!repaint.on)return;repaint.on=strokes.length>0;my=Math.round(Math.max(0,Math.min(document.documentElement.scrollHeight-mh,scrollY-(mh-vh)/2)));mv.style.top=my+'px';mx.setTransform(DPR,0,0,DPR,0,0);mx.globalAlpha=1;mx.clearRect(0,0,vw,mh);const s0=seed;for(const s of strokes){seed=s.z;paint(s)}seed=s0}
let size=44,boxes=null,lastRub=null,checked=0;const words=$('.w'),ring=document.getElementById('ring'),left=document.getElementById('left');
function eraseLine(c,p,q,w){const y=my;c.save();c.setTransform(DPR,0,0,DPR,0,0);c.globalAlpha=1;c.globalCompositeOperation='destination-out';c.lineCap='round';c.lineWidth=w;c.beginPath();c.moveTo(p[0],p[1]-y);c.lineTo(q[0]+.1,q[1]-y);c.stroke();c.restore()}
function rubArt(x,y){const R=size/2,a=lastRub||[x,y],L=Math.hypot(x-a[0],y-a[1]),n=Math.max(1,Math.ceil(L/(R*.5)));lastRub=[x,y];
 const Y=scrollY;if(!boxes)boxes=words.map(w=>{const b=w.getBoundingClientRect();return[(b.left+b.right)/2,(b.top+b.bottom)/2+Y,b.width]});const S=all.map(s=>[s,s.rect()]);
 for(let i=1;i<=n;i++){const X=a[0]+(x-a[0])*i/n,V=a[1]+(y-a[1])*i/n;for(const[s,r]of S)if(X>r.left-R-PAD&&X<r.right+R+PAD&&V>r.top-R-PAD&&V<r.bottom+R+PAD)s.rub(X-r.left,V-r.top,R);
  boxes.forEach((b,j)=>{if(Math.abs(b[0]-X)<Math.max(R,b[2]*.35)&&Math.abs(b[1]-Y-V)<R+5)words[j].classList.add('gone')})}
 const t=performance.now();if(t-checked>220){checked=t;score()}}
function score(){if(blank)return;let got=0,sum=0;for(const s of all){if(s.stale){s.stale=false;const l=s.ink()/s.full;s.part=l<.1?1:1-l}sum+=s.wt;got+=s.wt*(s.part||0)}for(const w of words){if(w.closest('[aria-hidden=true]'))continue;sum+=70;if(w.classList.contains('gone'))got+=70}const p=got/sum;left.textContent=Math.floor(p*100)+'% rubbed out';if(p>.965)surprise()}
// nothing left on the paper: hand the pencil over
let blank=null;
function surprise(){cur=null;strokes=[];document.body.classList.add('blank');blank=document.createElement('div');blank.className='turn';blank.style.top=scrollY+vh*.26+'px';blank.innerHTML='<div class="ink" data-t="Your turn" data-z="190" data-w="4" data-s="1.8"></div><p role="status">You rubbed out the whole page, so the paper is yours. Draw something, or press Redraw to bring it all back.</p>';document.body.append(blank);setTool('red');repaint();setTimeout(()=>{if(!blank)return;for(const s of all){s.cx.save();s.cx.setTransform(1,0,0,1,0,0);s.cx.clearRect(0,0,s.cv.width,s.cv.height);s.cx.restore();s.done=true}new Sketch(blank.firstChild);wake()},550)}
addEventListener('pointerdown',e=>{if(!tool||e.button||!e.isPrimary||e.target.closest(tool==='rub'?'a,#tray,.turn_':'a,button,#tray')||(e.pointerType==='mouse'&&tool!=='rub'&&e.target.closest('p,small,.when,footer')))return;if(e.clientX>document.documentElement.clientWidth)return;if(e.pointerType!=='touch')e.preventDefault();openInks(false);lastRub=null;boxes=null;cur={t:tool,c:pick,r:size,p:[[e.clientX,e.clientY+scrollY]],z:Math.floor(rnd()*1e9)+1};strokes.push(cur);if(strokes.length===1)repaint();if(tool==='rub')rubArt(e.clientX,e.clientY)});
addEventListener('pointermove',e=>{if(!cur||!e.isPrimary)return;const ev=e.getCoalescedEvents?.()||[e];const a=cur.p.length;for(const v of ev.length?ev:[e]){if(!cur)return;cur.p.push([v.clientX,v.clientY+scrollY]);if(cur.t==='rub')rubArt(v.clientX,v.clientY)}if(!cur)return;mx.setTransform(DPR,0,0,DPR,0,0);paint(cur,a)});
for(const n of['pointerup','pointercancel'])addEventListener(n,()=>{if(cur?.t==='rub')score();cur=null});
function ringAt(e){const on=tool==='rub'&&e.pointerType!=='touch'&&!e.target.closest?.('#tray');ring.style.display=on?'block':'none';if(on){ring.style.width=ring.style.height=size+'px';ring.style.transform=`translate(${e.clientX-size/2}px,${e.clientY-size/2}px)`}}
addEventListener('pointermove',ringAt);document.documentElement.addEventListener('pointerleave',()=>ring.style.display='none');
document.getElementById('eraser').oninput=e=>{size=+e.target.value;ring.style.display='block';ring.style.width=ring.style.height=size+'px';ring.style.transform=`translate(${vw/2-size/2}px,${vh/2-size/2}px)`};
document.getElementById('eraser').onchange=()=>ring.style.display='none';

function setTool(t){tool=t;if(t!=='red')openInks(false);if(t!=='rub')ring.style.display='none';for(const b of['point','red','rub'])document.getElementById(b).setAttribute('aria-pressed',b===(t||'point'));document.body.dataset.tool=t||'';document.body.classList.toggle('draw',touch&&!!t)}
document.getElementById('point').onclick=()=>setTool(null);document.getElementById('rub').onclick=()=>setTool(tool==='rub'?null:'rub');
/* ---------- the coloured pencil: hue, strength and brightness, or an exact number ---------- */
let pick='#c93a2b',hsv=[6,.79,.79];const inks=document.getElementById('inks'),redB=document.getElementById('red'),sv=inks.querySelector('canvas'),dot=inks.querySelector('i'),hue=document.getElementById('hue'),hex=document.getElementById('hex'),penRules=[...document.styleSheets].flatMap(s=>{try{return[...s.cssRules]}catch{return[]}}).flatMap(r=>r.media?[...r.cssRules]:[r]).filter(r=>/^(body\[data-tool="?red"?\]|#tray #red)$/.test(r.selectorText)&&r.style.cursor),penCur=penRules[0]?.style.cursor;
const toHex=(h,s,v)=>'#'+[5,3,1].map(n=>{const k=(n+h/60)%6;return Math.round((v-v*s*Math.max(0,Math.min(k,4-k,1)))*255).toString(16).padStart(2,'0')}).join('');
const toHsv=x=>{const[r,g,b]=[1,3,5].map(i=>parseInt(x.slice(i,i+2),16)/255),M=Math.max(r,g,b),d=M-Math.min(r,g,b),h=!d?hsv[0]:M===r?((g-b)/d+6)%6*60:M===g?(b-r)/d*60+120:(r-g)/d*60+240;return[h,M?d/M:0,M]};
function setInk(h,from){hsv=h;pick=toHex(...h);const root=document.documentElement.style;root.setProperty('--pick',pick);dot.style.left=h[1]*100+'%';dot.style.top=(1-h[2])*100+'%';if(from!=='hue')hue.value=h[0];if(from!=='hex')hex.value=pick.toUpperCase();sv.setAttribute('aria-valuetext',pick);
 const c=sv.getContext('2d'),W=sv.width,H=sv.height;let q=c.createLinearGradient(0,0,W,0);q.addColorStop(0,'#fff');q.addColorStop(1,toHex(h[0],1,1));c.fillStyle=q;c.fillRect(0,0,W,H);q=c.createLinearGradient(0,0,0,H);q.addColorStop(0,'#0000');q.addColorStop(1,'#000');c.fillStyle=q;c.fillRect(0,0,W,H);
 if(penCur)for(const r of penRules)r.style.cursor=penCur.replaceAll('%23c93a2b','%23'+pick.slice(1))}
function openInks(o){inks.classList.toggle('open',o);redB.setAttribute('aria-expanded',o)}
redB.onclick=()=>{if(tool!=='red'){setTool('red');openInks(true)}else openInks(!inks.classList.contains('open'));setInk(hsv)};
const drag=e=>{const r=sv.getBoundingClientRect();setInk([hsv[0],Math.max(0,Math.min(1,(e.clientX-r.left)/r.width)),1-Math.max(0,Math.min(1,(e.clientY-r.top)/r.height))])};
sv.addEventListener('pointerdown',e=>{sv.setPointerCapture(e.pointerId);drag(e)});sv.addEventListener('pointermove',e=>{if(sv.hasPointerCapture(e.pointerId))drag(e)});
sv.addEventListener('keydown',e=>{const d={ArrowLeft:[-1,0],ArrowRight:[1,0],ArrowUp:[0,1],ArrowDown:[0,-1]}[e.key];if(!d)return;e.preventDefault();e.stopPropagation();setInk([hsv[0],Math.max(0,Math.min(1,hsv[1]+d[0]*.02)),Math.max(0,Math.min(1,hsv[2]+d[1]*.02))])});
hue.oninput=()=>setInk([+hue.value,hsv[1],hsv[2]],'hue');hex.oninput=()=>{let v=hex.value.trim().replace(/^#?/,'#');if(/^#[0-9a-f]{3}$/i.test(v))v='#'+[...v.slice(1)].map(c=>c+c).join('');if(/^#[0-9a-f]{6}$/i.test(v))setInk(toHsv(v.toLowerCase()),'hex')};hex.onblur=()=>setInk(hsv);
for(const c of['#c93a2b','#ee8a35','#f0b52b','#7da35a','#2f8064','#3b6fb0','#7a4fa3','#d9608f']){const b=document.createElement('button');b.type='button';b.style.background=c;b.setAttribute('aria-label','Colour '+c);b.onclick=()=>setInk(toHsv(c));document.getElementById('pans').append(b)}
addEventListener('keydown',e=>{if(e.key==='Escape')openInks(false)});setInk(hsv);

document.getElementById('tint').onclick=e=>{tinted=!tinted;e.currentTarget.setAttribute('aria-pressed',tinted);for(const p of places)if(p.done&&(!tinted||calm.matches)){if(p.live_)p.whole()}else if(p.done&&p.d)p.again();else if(!tinted&&p.inked&&!p.done){p.done=true;if(p.live_)p.whole()}wake()};
const moon=document.getElementById('night');moon.setAttribute('aria-pressed',night);moon.onclick=()=>{night=!night;inked();moon.setAttribute('aria-pressed',night);if(night)document.documentElement.dataset.mode='dark';else delete document.documentElement.dataset.mode;try{localStorage.setItem('mode',night?'dark':'light')}catch{}grain();for(const s of all){const r=s.rect();if(s.place&&s.done&&s.live_&&!s.gone&&(r.top>vh||r.bottom<0))s.free();else s.retone()}repaint();dirty=true;wake()};
let turns=0;document.getElementById('fresh').onclick=()=>{turns-=360;document.querySelector('#fresh svg').style.transform=`rotate(${turns}deg)`;strokes=[];if(blank){const i=all.findIndex(s=>blank.contains(s.el));if(i>=0)all.splice(i,1);blank.remove();blank=null;document.body.classList.remove('blank')}for(const w of words)w.classList.remove('gone');left.textContent='0% rubbed out';repaint();dirty=true;for(const s of all){s.reset()}for(const b of birds)b.mode='away';title.classList.remove('on');wake()};
setTool(tool);

/* ---------- one part, one page. the page follows the wheel right away and eases into place ---------- */
let pages=[],tops=[],highs=[],here=0,still=0;
const links=$('header a'),kids=new Map;
function lay(){pages=$('.page');const y=scrollY;tops=pages.map(p=>Math.round(p.getBoundingClientRect().top+y));highs=pages.map(p=>p.offsetHeight);for(const p of pages)kids.set(p,[$('.rider',p),$('[data-z]',p).filter(e=>!e.matches('.ink'))]);here=near()}
// which page fills the screen, and how far it is from sitting still: -1 below, 0 in place, 1 gone
function near(){let b=0,d=1e9;tops.forEach((t,i)=>{const o=Math.max(0,highs[i]-innerHeight),e=Math.max(t-scrollY,scrollY-t-o,0);if(e<d){d=e;b=i}});return b}
const off=i=>{const d=scrollY-tops[i],o=Math.max(0,highs[i]-vh);return d<0?d/vh:d>o?(d-o)/vh:0};
// The page moves with the wheel from the first touch, like a weight on a soft spring, so its speed never jumps.
// Every part has its own stop: a scroll carries on by itself until the next part sits whole on the screen, and never past it.
let goal=null,was=0,pos=0,speed=0,pace=9,leg=null,feel=0,last_=0;
const end_=()=>document.documentElement.scrollHeight-innerHeight,extra=i=>highs[i]-vh>40?highs[i]-vh:0;
const stops=()=>[...new Set(tops.flatMap((t,i)=>[t,t+extra(i)]).map(y=>Math.min(y,end_())))].sort((a,b)=>a-b);
// the stop that comes next from y in one direction
const ahead=(y,d)=>{const S=stops();return d>0?S.find(s=>s>y+3)??S.at(-1):S.findLast(s=>s<y-3)??S[0]};
// on a part taller than the screen you may rest anywhere
const whole=y=>tops.some((t,i)=>y>=Math.min(t,end_())-3&&y<=t+extra(i)+3);
function aim(y,p){if(goal===null){pos=was=scrollY;speed=0}goal=Math.max(0,Math.min(end_(),y));pace=p;wake()}
function go(i){if(calm.matches||touch){scrollTo({top:tops[i],behavior:calm.matches?'instant':'smooth'});return}leg=null;aim(tops[i],5)}
addEventListener('wheel',e=>{if(e.defaultPrevented||sheet.open||e.ctrlKey||e.shiftKey||calm.matches||!e.deltaY||Math.abs(e.deltaX)>Math.abs(e.deltaY)||e.target.closest?.('#inks'))return;e.preventDefault();
 const now=performance.now(),d=e.deltaY*(e.deltaMode===1?32:e.deltaMode===2?vh:1),a=Math.abs(d),s=Math.sign(d),gap=now-feel;
 // a new push of the hand, or only the tail of the last one, as trackpads send it?
 const push=gap>150,y=goal===null?scrollY:pos;feel=now;
 if(!leg||leg.s!==s)leg={s,to:ahead(y,s),y,home:0,low:a};
 else if(Math.abs(leg.to-y)<4){leg.home||=now;leg.low=Math.min(leg.low,a);const rest=now-leg.home;
  if(!push&&!(rest>260&&(a>=40&&a===last_||a>leg.low*1.4+4))&&!(rest>700&&a>=6)){last_=a;return}
  leg={s,to:ahead(leg.to,s),y,home:0,low:a}}
 last_=a;
 const g=(goal===null||pace<6?y:goal)+d;aim(s>0?Math.min(leg.to,Math.max(g,y)):Math.max(leg.to,Math.min(g,y)),9);leg.done=false},{passive:false});
// the hand is off the wheel: carry on to the stop. a touch too small to mean anything goes back
function settle(now){if(!leg||now-feel<110)return;if(leg.done){if(goal===null)leg=null;return}leg.done=true;const y=goal===null?scrollY:goal;
 if(whole(y)&&Math.abs(y-leg.to)>3&&whole((y+leg.to)/2))return;
 if(Math.abs(y-leg.y)<12)leg.to=stops().reduce((a,b)=>Math.abs(b-leg.y)<Math.abs(a-leg.y)?b:a);
 if(Math.abs(y-leg.to)>.5||goal!==null)aim(leg.to,8)}
function follow(dt){const now=performance.now();settle(now);if(goal===null)return!!leg;const T=Math.min(dt,50)/1000;if(Math.abs(scrollY-was)>3){goal=leg=null;return false}
 const x=pos-goal,n=Math.exp(-pace*T),c=(speed+pace*x)*T;let p=goal+(x+c)*n;speed=(speed-pace*c)*n;if((p-goal)*x<0){p=goal;speed=0}pos=p;if(Math.abs(p-goal)<.5&&Math.abs(speed)<25){pos=goal;scrollTo({top:goal,behavior:'instant'});was=scrollY;goal=null;speed=0;return!!leg}
 scrollTo({top:p,behavior:'instant'});was=scrollY;return true}
// keys go from stop to stop
addEventListener('keydown',e=>{if(sheet.open||e.ctrlKey||e.metaKey||e.altKey||calm.matches||e.target.closest?.('input,.slider .slides'))return;const k=e.key,b=e.target.closest?.('button,summary,a'),d=k==='ArrowDown'||k==='PageDown'||k===' '&&!e.shiftKey&&!b?1:k==='ArrowUp'||k==='PageUp'||k===' '&&e.shiftKey&&!b?-1:0;if(k==='Home'||k==='End'){e.preventDefault();go(k==='Home'?0:pages.length-1);return}if(!d)return;e.preventDefault();if(goal!==null&&Math.abs(goal-pos)>vh*.12)return;leg=null;aim(ahead(goal??scrollY,d),6.5)});
// after the scroll bar, too, the page comes to rest on a whole part
let rest;function rested(){if(goal!==null||leg||touch||calm.matches||cur||blank||sheet.open||whole(scrollY))return;const S=stops();aim(S.reduce((a,b)=>Math.abs(b-scrollY)<Math.abs(a-scrollY)?b:a),6)}
// tied to the scroll, forwards and back: the next page rises into place, the first one drifts behind, the scooter rides
const bar=document.querySelector('header');
function shift(){let h=near();
 // the cables hang behind the menu, so the menu has no paper of its own while the first projects page sits in place
 bar.classList.toggle('bare',Math.abs(scrollY-yardTop())<vh*.05);pages.forEach((p,i)=>{const q=Math.max(-1,Math.min(1,off(i)));if(p.q_===q)return;p.q_=q;const[ride,parts]=kids.get(p),rest=calm.matches||touch;
  for(const e of ride)e.style.transform=Math.abs(q)<.002||calm.matches?'':`translate3d(${(q*vw*(q<0?.75:1.1)).toFixed(1)}px,0,0)`;
  parts.forEach((e,j)=>{let y=0,o=1;if(!rest){if(q<0){const u=Math.max(0,Math.min(1,(-q-.3-(j%3)*.04)/.6));y=u*u*(+e.dataset.z>0?.16:.1)*vh;o=1-u}else if(!i&&q>0){y=q*(+e.dataset.z>0?.2:.32)*vh;o=Math.max(0,1-q*1.1)}}e.style.transform=y>.2?`translate3d(0,${y.toFixed(1)}px,0)`:'';e.style.opacity=o<.995?o.toFixed(3):''})});
 if(h!==here||!links.lit){here=h;links.lit=true;const id=pages[h].id;for(const a of links)a.hash==='#'+id||pages[h].dataset.nav===a.hash||pages[h].querySelector(a.hash)?a.setAttribute('aria-current','true'):a.removeAttribute('aria-current')}}
const due=(el,r)=>{const p=el.pg||(el.pg=[...pages].reverse().find(p=>p.contains(el)));return(!p||p.getBoundingClientRect().top<vh*.7)&&r.top<vh*1.02};
for(const a of links)a.addEventListener('click',e=>{e.preventDefault();const t=document.querySelector(a.hash),i=pages.findIndex(p=>p===t||p.contains(t));go(i)});
{const u=document.querySelector('.slider .slides'),[a,b]=[document.querySelector('.prev'),document.querySelector('.next')],at=()=>{const i=Math.round(u.scrollLeft/(u.clientWidth-20));a.disabled=i<=0;b.disabled=i>=u.children.length-1};a.onclick=()=>u.scrollBy({left:-u.clientWidth,behavior:calm.matches?'instant':'smooth'});b.onclick=()=>u.scrollBy({left:u.clientWidth,behavior:calm.matches?'instant':'smooth'});u.addEventListener('scroll',at,{passive:true});at();
 // they slide on by themselves until somebody takes over
 let own=true;for(const n of['pointerdown','focusin','wheel'])u.parentElement.addEventListener(n,()=>own=false,{passive:true});let over=false;u.parentElement.addEventListener('pointerenter',()=>over=true);u.parentElement.addEventListener('pointerleave',()=>over=false);setInterval(()=>{const r=u.getBoundingClientRect();if(!own||over||calm.matches||touch||document.hidden||blank||r.top<0||r.bottom>vh)return;const end=u.scrollLeft+u.clientWidth>=u.scrollWidth-4;u.scrollTo({left:end?0:u.scrollLeft+u.clientWidth,behavior:'smooth'})},4800)}


// the resume, as a sheet on top of the page
const sheet=document.getElementById('sheet');for(const b of $('.cv'))b.addEventListener('click',()=>{sheet.showModal();sheet.scrollTop=0});sheet.querySelector('button').addEventListener('click',()=>sheet.close());sheet.addEventListener('click',e=>{if(e.target===sheet)sheet.close()});

/* ---------- birds ---------- */
const sky=document.getElementById('sky'),sc=sky.getContext('2d'),yard=document.getElementById('yard'),yc=yard.getContext('2d'),UPON=220,yardTop=()=>tops[pages.findIndex(p=>p.id==='projects')]||0,birds=[],BODY=[-20,6,-6,3,6,6,12,16,13,23,7,28,1,24,-4,17,-13,11];
class Bird{
 constructor(col,k){this.col=col;this.k=k;this.mode='away';this.x=this.y=0;this.d=1;this.ph=Math.random()*6;this.peck=0;this.sq=0;this.next=null}
 // spot is a function, so a bird on something that moves moves with it
 to(spot,kind){const e=spot(),far=Math.hypot(e.x-this.x,e.y-this.y);this.from={x:this.x,y:this.y};this.spot=spot;this.kind=kind;this.t=0;this.mode='air';this.wait=0;const dx=e.x-this.x;if(Math.abs(dx)>3)this.d=Math.sign(dx);
  if(kind==='hop'){this.ms=250+far*1.1;this.up=Math.min(this===guide?17:48,14+far*.12)}else{this.ms=Math.max(620,Math.min(1700,far*1.55));this.up=Math.min(130,far*.22);this.sway=(Math.random()-.5)*60}}
 arrive(spot,side){const e=spot();this.x=e.x-side*(vw*.24+180);this.y=-60;this.to(spot,'fly')}
 leave(side){if(this.mode==='away'||this.gone)return;const x=this.x+side*(260+Math.random()*340),y=-90;this.to(()=>({x,y}),'fly');this.gone=true;this.ms*=.8}
 sit(spot){this.spot=spot;this.mode='sit';this.gone=false}
 run(dt){if(this.mode==='away')return false;const e=this.spot();if(this.mode==='air'){this.t+=dt/this.ms;const u=Math.min(1,this.t),hop=this.kind==='hop',s=hop?u:this.gone?u*u*.5+u*.5:1-(1-u)**2.2,f=this.from,px=this.x,py=this.y;this.x=f.x+(e.x-f.x)*s+(hop?0:Math.sin(u*3.1416)*this.sway);this.y=f.y+(e.y-f.y)*s-Math.sin(Math.PI*(hop?u:Math.min(1,s)))*this.up*(this.gone?-.3:1);this.vy=(this.y-py)/(dt||16);this.vx=(this.x-px)/(dt||16);this.ph+=dt*(hop?.034:u>.82?.036:.021);
   if(u>=1){if(this.gone){this.mode='away';this.gone=false}else{this.mode='sit';this.sq=1;this.x=e.x;this.y=e.y;if(this.next){const n=this.next;this.next=null;if(n!==this.spot)this.to(n,'hop')}}}return true}
  this.x=e.x;this.y=e.y;const b=this.sq>0||this.peck>0;this.sq=Math.max(0,this.sq-dt/240);this.peck=Math.max(0,this.peck-dt/620);return b}
 draw(c,now){if(this.mode==='away')return;const k=this.k,air=this.mode==='air',hop=air&&this.kind==='hop',j=air?Math.floor(now/90):0;c.save();c.translate(this.x,this.y);c.scale(this.d*k,k*(1-.16*Math.sin(this.sq*3.14)));
  let a=0;if(air)a=hop?-.1:.42+Math.max(-.5,Math.min(.5,this.vy*.55));else if(this.peck)a=.75*Math.sin(this.peck*3.14)*Math.abs(Math.sin(this.peck*9));
  c.translate(-1,-11);c.rotate(a);c.translate(1,11);c.lineJoin=c.lineCap='round';c.strokeStyle=PEN;c.lineWidth=1.35/k*Math.max(1,Math.min(1.25,k));const w=(i)=>air?Math.sin(j*7.3+i*2.1)*.45:0;
  const shape=(p,fill,shut=true)=>{const n=p.length/2,q=i=>[p[(i%n)*2]+w(i),-p[(i%n)*2+1]+w(i+5)];c.beginPath();const s=q(0),t=q(1);c.moveTo((s[0]+t[0])/2,(s[1]+t[1])/2);for(let i=1;i<=n;i++){const m=q(i),o=q(i+1);c.quadraticCurveTo(m[0],m[1],(m[0]+o[0])/2,(m[1]+o[1])/2)}c.closePath();if(fill){c.fillStyle=now_().paper;c.fill();if(tinted&&fill.length){c.globalAlpha=.8;c.fillStyle=shade(fill);c.fill();c.globalAlpha=1}}c.stroke()},line=(...p)=>{c.beginPath();c.moveTo(p[0],-p[1]);for(let i=2;i<p.length;i+=2)c.lineTo(p[i],-p[i+1]);c.stroke()};
  const wing=(o,x,f)=>{const s=Math.sin(this.ph+o),z=hop?.62:1,m=s*17*z,t=s*30*z;shape([6+x,18,3+x,19+m*.7,-6+x,18+m,-17*z+x,15+t,-19*z+x,10+t*.8,-13+x,10+m*.55,-7+x,11],f);if(!f||f===1)return;line(-3+x,15+m*.35,-13*z+x,12+t*.75);line(1+x,15+m*.3,-8*z+x,13+t*.5)};
  if(air)wing(.35,5,1);else{line(0,5,1,0);line(4.500,5,5.500,0)}
  c.beginPath();c.moveTo(-17,-7);const up=this===guide?-13:0;c.lineTo(-31,air?-6:2+up);c.lineTo(-29,air?-2:4.500+up);c.lineTo(-14,-4);c.fillStyle=now_().paper;c.fill();c.stroke();
  shape(BODY,this.col||1);line(12.500,25,18.500,22.500,13,20.500);c.fillStyle=PEN;c.beginPath();c.arc(8.500,-23.500,1.25,0,7);c.fill();
  if(air)wing(0,0,this.col||2);else{c.beginPath();c.moveTo(4,-17);c.quadraticCurveTo(-3,-6,-16,-8.500);c.quadraticCurveTo(-7,-17,4,-17);c.stroke();line(-1,12.500,-9,10);line(1,14.500,-6,13)}
  c.restore()}
}
const guide=new Bird('#7fa9d6',.86),trio=[new Bird(null,1),new Bird('#df6a57',.92),new Bird(null,1)],cable=places=>places.find(p=>p.n==='wires');let bye,bored,startled=0;
// ... on the menu: the first word calls the bird in, the next ones make it hop
const roost=links.map(a=>()=>{const w=a.querySelector('.w'),r=w.getBoundingClientRect(),f=parseFloat(getComputedStyle(a).fontSize);return{x:(r.left+r.right)/2,y:r.top+r.height/2-f*.36-2.5}});
function call(i){clearTimeout(bye);const b=guide,s=roost[i];b.k=Math.max(.72,Math.min(1.15,vw/1920*.95));if(blank)return;if(calm.matches){b.sit(s);wake();return}if(b.mode==='away'||b.gone){b.gone=false;b.next=null;if(b.mode==='away')b.arrive(s,1);else b.to(s,'fly')}else if(b.mode==='air'){b.next=s===b.spot?null:s;if(b.kind==='fly'&&b.t<.7){b.next=null;b.to(s,'fly')}}else if(b.spot!==s)b.to(s,'hop');wake()}
function dismiss(ms){clearTimeout(bye);bye=setTimeout(()=>{if(calm.matches)guide.mode='away';else guide.leave(Math.random()<.5?-1:1);wake()},ms)}
links.forEach((a,i)=>{a.addEventListener('pointerenter',()=>call(i));a.addEventListener('focus',()=>call(i));a.addEventListener('pointerdown',()=>call(i))});
document.querySelector('nav').addEventListener('pointerleave',e=>dismiss(e.pointerType==='touch'?2600:1100));document.querySelector('nav').addEventListener('focusout',()=>dismiss(1100));
// ... on the cables: the same curve the drawing uses
// the birds keep left of the menu; on phones the menu is as wide as the page, so the cable hangs under it and they keep to its lower half
const span=()=>{const w=document.documentElement.clientWidth;if(w<=760)return[.4,1-26/w];const b=document.querySelector('nav').getBoundingClientRect().left-34,a=document.querySelector('#projects h2').getBoundingClientRect().right+34;return[Math.max(30,Math.min(a,b-260))/w,b/w]},spot=i=>{const[a,b]=span();return a+(b-a)*[.12,.42,.86][i]};
const perch=u=>()=>{const p=cable(places),r=p.rect(),n=r.width/p.k,x=u*n;return{x:r.left+x*p.k,y:r.top+scrollY-yardTop()+(2+36*(1-((x-1250)/1250)**2)-1.5)*p.k,u}};
function flock(){birds.push(guide,...trio);for(const b of trio)b.u=0;addEventListener('pointermove',e=>{if(e.pointerType==='touch'||calm.matches)return;for(const b of trio)if(b.mode==='sit'&&Math.hypot(e.clientX-b.x,e.clientY+scrollY-yardTop()-b.y+14)<46){roam(b);wake()}});stir()}
function free(){for(let n=0;n<30;n++){const[a,b]=span(),u=a+Math.random()*(b-a);if(trio.every(b=>Math.abs(b.u-u)*innerWidth>40))return u}return spot(1)}
function roam(b){b.u=free();b.to(perch(b.u),'fly');b.up=60+Math.random()*90;b.ms=Math.max(b.ms,900);b.sway=(Math.random()-.5)*160}
const at_=()=>{const i=pages.findIndex(p=>p.id==='projects');return i<0?1:Math.abs(off(i))};
// now and then one of them hops along, turns round, pecks, or takes a turn in the air
function stir(){clearTimeout(bored);bored=setTimeout(()=>{if(!document.hidden&&!blank&&!calm.matches&&at_()<.5){const L=trio.filter(b=>b.mode==='sit'),b=L[Math.floor(Math.random()*L.length)];if(b){const z=Math.random();if(z<.42)roam(b);else if(z<.72){const u=b.u+(Math.random()<.5?-1:1)*(.018+Math.random()*.02);const[lo,hi]=span();if(u>lo&&u<hi&&trio.every(o=>o===b||Math.abs(o.u-u)*innerWidth>40)){b.u=u;b.to(perch(u),'hop')}else b.peck=1}else if(z<.86)b.d*=-1;else b.peck=1;wake()}}stir()},1100+Math.random()*1900)}
function fly(dt,now){const near=at_(),w=cable(places);const k=Math.max(.8,Math.min(1.3,(w.k||1)*1.02));trio.forEach((b,i)=>{b.k=k*(i===1?.92:1);if(near<.4&&w.done&&!blank&&(b.mode==='away'||b.gone)&&!b.late){if(calm.matches){b.u=spot(i);b.sit(perch(b.u));b.d=i===2?-1:1}else{b.late=setTimeout(()=>{b.late=null;if(at_()<.6&&!blank){b.gone=false;b.u=spot(i);b.arrive(perch(b.u),i===2?-1:1);wake()}},[60,320,700][i])}}
  else if((near>.9||blank)&&b.mode!=='away'&&!b.gone){if(calm.matches)b.mode='away';else b.leave(i===2?1:-1)}});if(blank&&guide.mode!=='away'&&!guide.gone)guide.leave(1);
 let busy=false,any=false;for(const b of birds){if(b.run(dt))busy=true;if(b.mode!=='away')any=true}if(busy||fly.on||dirty||any!==fly.any){sc.setTransform(DPR,0,0,DPR,0,0);sc.clearRect(0,0,vw,vh);guide.draw(sc,now);yard.style.top=yardTop()-UPON+'px';yc.setTransform(DPR,0,0,DPR,0,UPON*DPR);yc.clearRect(0,-UPON,vw,UPON+vh);for(const b of trio)b.draw(yc,now);fly.on=busy;fly.any=any}return busy}


/* ---------- the loop: runs only while something is being drawn ---------- */
const pen=document.getElementById('pen');let penOn=false,px=0,py=0,raf=0,last=0,dirty=true,ly=-1;
function wake(){if(!raf){last=performance.now();raf=requestAnimationFrame(tick)}}
function tick(now){raf=0;const dt=Math.max(0,Math.min(90,now-last));last=now;let busy=false;
 if(calm.matches){shift();fly(0,now);tend(0);title.classList.add('on');for(const s of all){if(!s.place&&!s.done)s.step(1e9);s.live(now)}repaint();return}
 if(follow(dt))busy=true;shift();if(tend(dt))busy=true;const act=[];for(const s of all)if(!s.place&&!s.done&&!(blank&&!blank.contains(s.el))){const r=s.rect();if(s.el.dataset.name&&store.ms<1300&&!store.done){busy=true;continue}if(s.el.dataset.name)title.classList.add('on');if(r.bottom<-80)s.step(1e9);else if(due(s.el,r)&&act.length<5)act.push(s)}
 for(const s of act){const sec=+s.el.dataset.s||1.1;s.step(Math.ceil(s.len/sec*dt/1000*(act.length>2?1.6:1)));busy=true}
 if(dirty||scrollY!==ly&&strokes.length&&(scrollY<my&&my>0||scrollY+vh>my+mh)){if(dirty)fly.on=true;repaint();dirty=false}ly=scrollY;
 // the pencil is only there while it writes
 const s=act.find(a=>a.tip&&a.t);pen.classList.toggle('away',!s);if(s){const r=s.rect(),X=r.left+s.tip[0]+s.ox-PAD,Y=r.top+s.tip[1]+s.oy-PAD,e=penOn?Math.min(1,dt/45):1;px+=(X-px)*e;py+=(Y-py)*e;pen.style.transform=`translate(${Math.min(px,vw-14)}px,${py}px)`}penOn=!!s;
 for(const q of all)if(q.live(now))busy=true;
 if(fly(dt,now))busy=true;
 if(busy)wake()}
function fit(){vw=document.documentElement.clientWidth;vh=innerHeight;mh=Math.round(vh*2.2);mv.width=vw*DPR;mv.height=mh*DPR;mv.style.height=mh+'px';repaint.on=true;sky.width=vw*DPR;sky.height=Math.min(vh,170)*DPR;sky.style.height=Math.min(vh,170)+'px';yard.width=vw*DPR;yard.height=(UPON+vh*.75)*DPR;yard.style.height=UPON+vh*.75+'px';dirty=true}
// paper: the same tooth, as a background
function grain(){const c=document.createElement('canvas');c.width=c.height=N;const x=c.getContext('2d'),d=x.createImageData(N,N);for(let i=0;i<N*N;i++){d.data[i*4]=d.data[i*4+1]=d.data[i*4+2]=night?225:60;d.data[i*4+3]=(1-tooth[i])*7}x.putImageData(d,0,0);document.body.style.backgroundImage=`url(${c.toDataURL()})`;document.body.style.backgroundSize=N/DPR+'px'}grain();
/* the first sheet: the store stands to the right with room around it, the name has the blank corner.
   Upright screens stack them. Returns scale and offset of the drawing. */
const title=$('.title')[0],stage=$('.stage')[0],side=()=>innerWidth/innerHeight>1.15;
function seat(w,h){if(side()){const k=Math.min((h-(h<500?150:118))/856,w*.655/1010);return[k,w*.655-790*k,h-86-846*k]}const n=Math.min(w*.235,h*(w>=760?.105:.14)),k=Math.max(w/(w>=760?1230:1080),Math.min(w/800,(h-n-(w>=760?385:292))/868)),y=52-20*k;return[k,w/2-775*k,y+Math.max(0,h-90-y-888*k-n-125)*.45]}
function heroFit(){const w=stage.clientWidth,h=stage.clientHeight,[k,x,y]=seat(w,h),n=title.querySelector('.ink'),s=side();title.classList.toggle('side',s);const gap=s?Math.min(w*.42,x+(318-Math.max(0,Math.min(1,Math.max((780-innerHeight)/130,(1.6-innerWidth/innerHeight)/.2)))*100)*k-w*.035):w-40;n.dataset.z=(s?Math.min(gap*.345,h*.25):Math.min(w*.235,h*(w>=760?.105:.14)))/(innerWidth<760?.78:1);n.dataset.w=Math.max(2.6,Math.min(6,w*(s?.0027:.007)));title.style.width=gap+'px';title.style.left=s?w*.035+'px':'20px';title.style.top=s?'':y+888*k+'px'}
if(location.hostname==='localhost')Object.assign(window,{__a:all,__b:()=>birds,__n:()=>[here,tops],__t:places});fit();lay();heroFit();$('.ink,.sk').forEach(e=>new Sketch(e));$('.place').forEach(e=>new Place(e));const store=places.find(p=>p.big);flock();wake();
addEventListener('scroll',()=>{still=performance.now();clearTimeout(rest);rest=setTimeout(rested,450);wake()},{passive:true});calm.addEventListener('change',wake);
let rw=innerWidth,rh=innerHeight,rt;addEventListener('resize',()=>{fit();wake();if(innerWidth===rw&&(touch||innerHeight===rh))return;rw=innerWidth;rh=innerHeight;clearTimeout(rt);rt=setTimeout(()=>{const at=(scrollY-tops[here])/highs[here];heroFit();for(const s of all)s.size();const h=here;lay();scrollTo({top:tops[h]+at*highs[h]||0,behavior:'instant'});dirty=true;wake()},180)});
new ResizeObserver(()=>{lay();dirty=true;wake()}).observe(document.querySelector('main'));
