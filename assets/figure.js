// The animated figure: a 2D skeleton drawn on canvas
{ // ---------- figure: 2D skeleton with IK, y up, ground at 0, facing right ----------
const D=Math.PI/180,L={t:52,ua:30,fa:27,th:44,sh:42};
const ik=(a,b,l1,l2,s)=>{let dx=b[0]-a[0],dy=b[1]-a[1],d=Math.hypot(dx,dy)||.01,m=l1+l2-.3;if(d>m){dx*=m/d;dy*=m/d;d=m}
 const q=(l1*l1-l2*l2+d*d)/(2*d),h=Math.sqrt(Math.max(0,l1*l1-q*q))*s;return{k:[a[0]+dx/d*q-dy/d*h,a[1]+dy/d*q+dx/d*h],e:[a[0]+dx,a[1]+dy]}};
const line=(px,py,len,sy)=>{const s=Math.asin((sy-py)/(len+52));return{h:[px+len*Math.cos(s),py+len*Math.sin(s)],t:s/D}};
// pose: h hip, t torso angle, b spine bend, hd head angle, n/f hands, N/F ankles, an/af foot angles
const base={h:[0,93],t:88,b:0,hd:90,n:[4,88],f:[0,88],N:[0,8],F:[-4,8],an:0,af:0,d:1,w:.15,ln:0,lf:0};
const P=(o)=>({...base,...o}),R=1; // rel: hands relative to shoulder
const down={n:[5,-55],f:[1,-55]},fwd={n:[54,4],f:[52,7]},hip={n:[12,-36],f:[9,-36]};
const pl=(o,ax,ay,len,sy)=>P({...line(ax,ay,len,sy),N:[ax,ay],F:[ax-3,ay],an:-65,af:-65,...o});
const kn=(o,kx,sy)=>{const l=line(kx,6,44,sy);return P({...l,N:[kx-36,27],F:[kx-39,25],an:-120,af:-120,...o})};
const hngS=P({h:[-26,86],t:14,hd:28,N:[4,8],F:[-14,8]});const swapp=p=>({...p,N:p.F,F:p.N,an:p.af,af:p.an,n:p.f,f:p.n,ln:p.lf,lf:p.ln});
const both=(x,y)=>({n:[x,y],f:[x+3,y+1]});
const stand=P({...down}),sqB=P({h:[-31,46],t:56,hd:72,...fwd}),lunge=P({h:[-38,50],t:86,F:[-82,20],af:-60,...hip,lf:9});
const lunS=P({h:[-28,66],t:87,F:[-60,20],af:-60,...hip,lf:9});
const run=(y,ay,hp)=>P({h:[0,93+hp],N:[y,ay],F:[0,8+hp],an:-25,af:hp?-15:0,n:[-14,-34],f:[26,-14],d:.26,w:.04});
const A={
 inc:{fr:[pl({...both(52,49),hd:32},-70,20,86,103),pl({...both(52,49),hd:26},-70,20,86,70)],box:[42,46,40]},
 knp:{fr:[kn({...both(44,3),hd:22},-42,60),kn({...both(44,3),hd:8},-42,23)]},
 psh:{fr:[pl({...both(38,3),hd:20},-95,20,86,60),pl({...both(38,3),hd:4},-95,20,86,23)]},
 dec:{fr:[pl({...both(40,3),hd:5},-96,56,86,59),pl({...both(40,3),hd:-8},-94,56,86,23)],box:[-122,37,38]},
 chr:{fr:[P({...down}),P({h:[-40,51],t:62,hd:76,...fwd})],rel:1,box:[-74,38,46]},
 sqt:{fr:[stand,sqB],rel:1},
 ls:{fr:[P({...hip}),lunS],rel:1},
 rl:{fr:[P({...hip,lf:9}),lunge],rel:1},
 kd:{fr:[P({h:[0,94],...hip,F:[36,54],af:-10}),lunge],rel:1},
 ss:{fr:[P({h:[-38,81],F:[-82,20],af:-60,...hip}),P({h:[-38,51],F:[-82,20],af:-60,...hip})],rel:1},
 bul:{fr:[P({h:[-32,80],F:[-88,46],af:172,...hip}),P({h:[-33,51],t:80,F:[-88,46],af:172,...hip})],rel:1,box:[-124,40,46]},
 plk:{fr:[pl({n:[62,4],f:[64,5],hd:10},-100,20,86,35),pl({n:[62,4],f:[64,5],hd:10},-100,20,86,36.5)]},
 plkk:{fr:[kn({n:[70,4],f:[72,5],hd:8},-46,35),kn({n:[70,4],f:[72,5],hd:8},-46,36.5)]},
 plkl:{fr:[pl({n:[75,4],f:[77,5],hd:6},-100,20,86,31),pl({n:[75,4],f:[77,5],hd:6},-100,20,86,32.5)]},
 pkh:{fr:[P({h:[-8,95],t:-60,hd:-66,...both(45,3),N:[-35,18],F:[-38,18],an:-55,af:-55}),P({h:[-4,92],t:-61,hd:-68,...both(45,3),N:[-35,18],F:[-38,18],an:-55,af:-55})]},
 pk:{fr:[P({h:[-8,95],t:-60,hd:-66,...both(45,3),N:[-35,18],F:[-38,18],an:-55,af:-55}),P({h:[15,81],t:-64,hd:-52,...both(45,3),N:[-35,18],F:[-38,18],an:-60,af:-60})]},
 pke:{fr:[P({h:[3,105],t:-68,hd:-74,...both(45,3),N:[-62,54],F:[-65,54],an:-60,af:-60}),P({h:[17,81],t:-68,hd:-52,...both(45,3),N:[-62,54],F:[-65,54],an:-60,af:-60})],box:[-92,35,42]},
 gb:{fr:[P({h:[0,13],t:180,hd:178,n:[7,4],f:[7,5],N:[42,8],F:[45,8]}),P({h:[-6,41],t:213,hd:178,n:[7,4],f:[7,5],N:[42,8],F:[45,8],w:.5})]},
 gb1:{fr:[P({h:[0,13],t:180,hd:178,n:[7,4],f:[7,5],N:[42,8],F:[64,66],af:60}),P({h:[-6,41],t:213,hd:178,n:[7,4],f:[7,5],N:[42,8],F:[62,90],af:60,w:.5})]},
 sup:{fr:[P({h:[0,11],t:6,hd:12,n:[55,2],f:[54,4],N:[-84,10],F:[-84,11],an:-165,af:-165}),P({h:[0,11],t:15,hd:20,b:-3,n:[3,6],f:[5,6],N:[-84,13],F:[-84,14],an:-165,af:-165,w:.6})],rel:1,eb:1},
 bur:{fr:[P({n:[6,90],f:[2,90],d:.5}),P({h:[-23,43],t:21,hd:40,...both(28,3),N:[-2,14],F:[-5,14],an:-25,af:-25,d:.35,w:.05}),pl({...both(28,3),hd:20,d:.35},-108,20,86,60),P({h:[-23,43],t:21,hd:40,...both(28,3),N:[-2,14],F:[-5,14],an:-25,af:-25,d:.35,w:.05}),P({h:[0,112],N:[-2,28],F:[-5,28],an:-45,af:-45,n:[14,218],f:[10,218],d:.35,w:0})]},
 burq:{fr:[P({n:[6,90],f:[2,90],d:.8}),P({h:[-23,43],t:21,hd:40,...both(28,3),N:[-2,14],F:[-5,14],an:-25,af:-25,d:.5,ln:6}),P({h:[-26,50],t:11,hd:26,...both(28,3),N:[-2,14],F:[-104,20],an:-25,af:-65,d:.5,ln:6}),pl({...both(28,3),hd:20,d:.5},-108,20,86,60),P({h:[-26,50],t:11,hd:26,...both(28,3),N:[-2,14],F:[-104,20],an:-25,af:-65,d:.5}),P({h:[-23,43],t:21,hd:40,...both(28,3),N:[-2,14],F:[-5,14],an:-25,af:-25,d:.7})]},
 hk:{fr:[run(34,58,3),swapp(run(34,58,3))],rel:1},
 mar:{fr:[{...run(30,42,0),d:.55,w:.08},swapp({...run(30,42,0),d:.55,w:.08})],rel:1},
 ssj:{fr:(()=>{const a=P({h:[-14,53],t:84,N:[26,8],F:[-58,20],af:-60,n:[-10,-38],f:[24,-20],d:.34}),b=P({h:[-12,114],N:[4,34],F:[-22,36],an:-40,af:-40,n:[8,-40],f:[8,-40],d:.34,w:0});return[a,b,swapp(a),b]})(),rel:1},
 alt:{fr:(()=>{const a=P({...lunge,d:1}),s=P({...hip,d:1,lf:9});return[s,a,{...s,ln:9,lf:9},swapp(a)]})(),rel:1},
 sqj:{fr:[P({...sqB,n:[-20,-44],f:[-22,-42],d:.32}),P({h:[-1,118],N:[-1,34],F:[-4,34],an:-52,af:-52,n:[16,52],f:[12,52],d:.42,w:0})],rel:1},
 sqc:{fr:[P({...sqB,d:.9}),P({h:[4,103],N:[0,18],F:[-3,18],an:-34,af:-34,...down,d:.9,w:.3})],rel:1},
 gob:{fr:[P({n:[17,-13],f:[17,-11]}),P({h:[-27,46],t:66,hd:78,n:[17,-13],f:[17,-11]})],rel:1,db:90},
 row:{fr:[P({...hngS,n:[2,-55],f:[15,-49]}),P({...hngS,n:[-14,-14],f:[15,-49]})],rel:1,db:0,one:1,box:[16,49,42]},
 row2:{fr:[P({h:[-22,84],t:26,hd:42,n:[0,-55],f:[3,-54]}),P({h:[-22,84],t:26,hd:42,n:[-13,-16],f:[-10,-15]})],rel:1,db:0},
 rdl:{fr:[P({n:[8,-53],f:[11,-52]}),P({h:[-23,87],t:20,hd:34,n:[-10,-54],f:[-7,-53]})],rel:1,db:'e'},
 dfp:{fr:[P({h:[0,13],t:180,hd:178,N:[42,8],F:[45,8],n:[9,23],f:[11,24]}),P({h:[0,13],t:180,hd:178,N:[42,8],F:[45,8],n:[1,56],f:[3,56]})],rel:1,db:'e'},
 ohp:{fr:[P({n:[12,4],f:[15,5]}),P({n:[3,56],f:[6,56]})],rel:1,db:'e'},
 dlu:{fr:[P({n:[2,-55],f:[5,-54],lf:9}),P({...lunge,n:[2,-55],f:[5,-54]})],rel:1,db:0},
 cat:{fr:[P({h:[0,49],t:12,b:11,hd:-50,...both(52,3),N:[-42,7],F:[-44,7],an:-170,af:-170,d:1.8}),P({h:[0,49],t:12,b:-9,hd:50,...both(52,3),N:[-42,7],F:[-44,7],an:-170,af:-170,d:1.8})]},
 bug:{fr:(()=>{const s=P({h:[0,13],t:180,hd:178,n:[0,56],f:[2,56],N:[45,54],F:[47,52],an:60,af:60,d:1.3}),a={...s,N:[84,18],an:75,f:[-55,3]};return[s,a,s,{...s,F:[84,18],af:75,n:[-55,3]}]})(),rel:1},
 fld:{fr:[P({n:[8,56],f:[4,56],d:2.4}),P({h:[-14,91],t:-58,b:7,hd:-80,n:[-4,-43],f:[-1,-42],d:2.4,w:1.4})],rel:1},
 hfs:{fr:[P({h:[-6,49],N:[38,8],F:[-50,8],af:-172,n:[24,-34],f:[20,-34],d:2.2}),P({h:[8,46],t:92,N:[38,8],F:[-50,8],af:-172,n:[20,-36],f:[16,-36],d:2.2,w:1.2})],rel:1},
 jj:{front:1,fr:[P({h:[0,94],n:[12,-54],N:[7,8],d:.24,w:.03}),P({h:[0,97],n:[56,8],N:[22,12],d:.24,w:0}),P({h:[0,90],n:[14,54],N:[34,8],d:.24,w:.03}),P({h:[0,97],n:[56,8],N:[22,12],d:.24,w:0})]},
 sj:{front:1,fr:[P({h:[0,94],n:[12,-54],N:[7,8],F:[7,8],f:[12,-54],d:.4}),P({h:[8,92],n:[52,20],f:[52,20],N:[34,8],F:[12,8],d:.4}),P({h:[0,94],n:[12,-54],N:[7,8],F:[7,8],f:[12,-54],d:.4}),P({h:[-8,92],n:[52,20],f:[52,20],N:[12,8],F:[34,8],d:.4})],two:1}
};
const mix=(a,b,u)=>{const o={};for(const k in a)o[k]=Array.isArray(a[k])?[a[k][0]+(b[k][0]-a[k][0])*u,a[k][1]+(b[k][1]-a[k][1])*u]:a[k]+(b[k]-a[k])*u;
 const s=Math.sin(Math.PI*u);o.N[1]+=a.ln*s;o.F[1]+=a.lf*s;return o};
// the movement is the instruction, so it always plays smoothly
const at=(an,time,slow=1)=>{const f=an.fr,seg=f.map(x=>x.d*slow+x.w),T=seg.reduce((a,b)=>a+b);let t=time%T,i=0;while(t>seg[i]&&i<f.length-1)t-=seg[i++];
 const u=Math.min(1,Math.max(0,(t-f[i].w)/(f[i].d*slow)));return mix(f[i],f[(i+1)%f.length],(1-Math.cos(Math.PI*u))/2)};
const solve=(an,p)=>{if(an.front){const h=p.h,s=[h[0],h[1]+52],o={h,s};for(const[k,sg,ha,an2]of[['n',1,p.n,p.N],['f',-1,an.two?p.f:p.n,an.two?p.F:p.N]]){
  o['sh'+k]=[s[0]+17*sg,s[1]-3];o['hp'+k]=[h[0]+8*sg,h[1]];o['a'+k]=ik(o['sh'+k],[o['sh'+k][0]+ha[0]*sg,o['sh'+k][1]+ha[1]],30,27,-sg);o['l'+k]=ik(o['hp'+k],[an2[0]*sg,an2[1]],44,42,sg)}return o}
 const c=Math.cos(p.t*D),q=Math.sin(p.t*D),s=[p.h[0]+52*c,p.h[1]+52*q],r=v=>an.rel?[s[0]+v[0],s[1]+v[1]]:v,e=an.eb?1:-1;
 return{h:p.h,s,an:ik(s,r(p.n),30,27,e),af:ik(s,r(p.f),30,27,e),ln:ik(p.h,p.N,44,42,1),lf:ik(p.h,p.F,44,42,1)}};
const fit=an=>{if(an.bb)return an.bb;let a=1e9,b=-1e9,c=0;for(const p of an.fr){const o=solve(an,p),pts=[o.h,o.s,...['an','af','ln','lf'].flatMap(k=>[o[k].k,o[k].e])];const hd=an.front?90:p.hd;pts.push([o.s[0]+30*Math.cos(hd*D),o.s[1]+30*Math.sin(hd*D)]);for(const q of pts){a=Math.min(a,q[0]);b=Math.max(b,q[0]);c=Math.max(c,q[1])}}
 if(an.box){a=Math.min(a,an.box[0]+12);b=Math.max(b,an.box[0]+an.box[2]-12)}return an.bb=[a-22,b+22,c+16]};
// profiles: [position along bone, front width, back width]
const TH=[[-.06,9,10],[.2,12,11.5],[.55,10.5,9.5],[.88,7.6,7],[1.04,6,5]],SH=[[-.05,6.5,5],[.1,6.6,7.5],[.3,5.4,9.8],[.6,4.4,6.6],[.88,3.8,3.9],[1.03,4,4.4]],
UA=[[-.16,5,6],[.05,8.6,8.4],[.42,7.2,7.8],[.82,5,5.4],[1.02,4.6,4.8]],FA=[[-.04,4.8,4.8],[.22,6,5.4],[.65,4.1,4],[1,3,3]],
TO=[[-.16,6,7],[-.02,9.5,13],[.12,9.5,13],[.36,9,8],[.58,11,10],[.8,15,12],[.97,11,11],[1.1,5,6]];
const smooth=(c,p)=>{const n=p.length,m=(a,b)=>[(a[0]+b[0])/2,(a[1]+b[1])/2];let s=m(p[n-1],p[0]);c.beginPath();c.moveTo(...s);for(let i=0;i<n;i++)c.quadraticCurveTo(...p[i],...m(p[i],p[(i+1)%n]));c.closePath()};
// side s: front = s*90deg from bone direction
const prof=(a,b,pr,s,bend=0,lo=1,hi=1)=>{const dx=b[0]-a[0],dy=b[1]-a[1],l=Math.hypot(dx,dy)||1,nx=-dy/l*s,ny=dx/l*s,F=[],B=[];for(const[u,f,k]of pr){const o=-bend*4*Math.max(0,u*(1-u)),x=a[0]+dx*u+nx*o,y=a[1]+dy*u+ny*o;F.push([x+nx*f*hi,y+ny*f*hi]);B.push([x-nx*k*lo,y-ny*k*lo])}return F.concat(B.reverse())};
const foot=(e,ang)=>{const c=Math.cos(ang*D),s=Math.sin(ang*D);return[[-7,-8],[-8,-2],[-4,5],[4,5],[9,-1],[18,-4],[20,-8],[8,-8.4]].map(([x,y])=>[e[0]+x*c-y*s,e[1]+x*s+y*c])};
const hand=(k,e,flat)=>{let a=Math.atan2(e[1]-k[1],e[0]-k[0]);if(flat)a=0;const c=Math.cos(a),s=Math.sin(a);return[[-3,-3],[-3,3.4],[5,3.6],[11,1.6],[11,-2],[5,-3.2]].map(([x,y])=>[e[0]+x*c-y*s,e[1]+x*s+y*c])};
const head=(n,ang)=>{const u=[Math.cos(ang*D),Math.sin(ang*D)],f=[u[1],-u[0]],q=(x,y)=>[n[0]+u[0]*y+f[0]*x,n[1]+u[1]*y+f[1]*x];return{sh:[[-5,6],[-10,12],[-11,21],[-5,29],[4,29],[10,23],[10.5,18],[13,14.5],[10.5,12.5],[10.5,6],[5,3]].map(a=>q(...a)),neck:[[-6,-6],[-6,8],[5,8],[6,-6]].map(a=>q(...a)),ear:q(-1.5,15)}};
let hat={},hs=1;const hatch=(c,col)=>{const k=col;if(!hat[k]){const o=document.createElement('canvas');o.width=o.height=6;const x=o.getContext('2d');x.strokeStyle=col;x.lineWidth=1.1;x.beginPath();for(const i of[-6,0,6]){x.moveTo(i-1,7);x.lineTo(i+7,-1)}x.stroke();hat[k]=o}const p=c.createPattern(hat[k],'repeat');p.setTransform(new DOMMatrix().scale(.85*hs));return p};
const INK='#1b1d21',SK='#fffdf8',FAR='#d9dbdd',RED='#e5341d',SHO='#2b4f86',SHOF='#1f3a63';
function draw(cv,an,p,mus){const dpr=2,w=cv.clientWidth,h=cv.clientHeight;if(!w||!h)return;if(cv.width!==Math.round(w*dpr)||cv.height!==Math.round(h*dpr)){cv.width=Math.round(w*dpr);cv.height=Math.round(h*dpr)}
 const c=cv.getContext('2d'),bb=fit(an),pad=h*.09,S=Math.min(w/(bb[1]-bb[0]),(h-pad*1.6)/bb[2],h/165),gy=h-pad,ox=w/2-(bb[0]+bb[1])/2*S;c.setTransform(dpr,0,0,dpr,0,0);c.clearRect(0,0,w,h);
 const col=getComputedStyle(cv).color;c.save();c.strokeStyle=col;c.globalAlpha=.8;c.lineWidth=1.5;c.beginPath();c.moveTo(0,gy);c.lineTo(w,gy);c.stroke();c.globalAlpha=.22;c.lineWidth=1;c.beginPath();for(let i=1;i<4;i++){const y=gy+pad*i*i/11;c.moveTo(0,y);c.lineTo(w,y+1)}c.stroke();c.restore();
 c.setTransform(dpr*S,0,0,-dpr*S,dpr*ox,dpr*gy);const lw=Math.max(1.15,1.7/S);c.lineJoin=c.lineCap='round';
 hs=1/S;const o=solve(an,p),group=(ps,fill)=>{c.strokeStyle=INK;c.lineWidth=lw*2;for(const q of ps){smooth(c,q);c.stroke()}c.fillStyle=fill;for(const q of ps){smooth(c,q);c.fill()}};
 const shade=(q,k)=>{smooth(c,q);c.globalAlpha=k||.5;c.fillStyle=hatch(c,INK);c.fill();c.globalAlpha=1};
 const red=(q)=>{smooth(c,q);c.globalAlpha=.5;c.fillStyle=RED;c.fill();c.globalAlpha=.75;c.fillStyle=hatch(c,RED);c.fill();c.globalAlpha=1};
 const M=k=>mus.includes(k),sub=(pr,a,b)=>pr.filter(x=>x[0]>=a&&x[0]<=b);
 // floor shadow
 c.fillStyle='rgba(10,20,35,.2)';c.beginPath();const hx=an.front?o.h[0]:(o.h[0]+o.s[0]+o.ln.e[0]+o.lf.e[0])/4;c.ellipse(hx,-3,an.front?34:Math.max(30,Math.abs(o.s[0]-Math.min(o.ln.e[0],o.lf.e[0]))*.55),4,0,0,7);c.fill();
 if(an.box){const[x,y,W]=an.box;c.fillStyle='#f3f6f8';c.strokeStyle=INK;c.lineWidth=lw;c.beginPath();c.roundRect(x,y-9,W,9,3);c.fill();c.stroke();c.beginPath();c.rect(x+3,0,4,y-9);c.rect(x+W-7,0,4,y-9);c.fill();c.stroke();c.globalAlpha=.4;c.fillStyle=hatch(c,INK);c.fillRect(x+7,y-16,W-14,7);c.globalAlpha=1}
 if(an.front){const leg=(k,sg)=>{const H=o['hp'+k],l=o['l'+k],q=[prof(H,l.k,TH,sg,0,.95,.85),prof(l.k,l.e,SH,sg,0,.75,1.15)],f=[[-5,2],[-7,-5],[-5,-8],[5,-8],[7,-5],[5,2]].map(([x,y])=>[l.e[0]+x+sg*2,l.e[1]+y]);group([...q,f],SK);shade(prof(l.k,l.e,SH,sg,0,.75,-.1),.4);if(M('quad'))red(prof(H,l.k,sub(TH,.2,.9),sg,0,.6,.5));if(M('calf'))red(prof(l.k,l.e,sub(SH,.1,.6),sg,0,.5,.7));
   smooth(c,prof(H,l.k,[[-.2,8,9],[.2,12,12],[.42,12.5,12]],sg,0,.95,.9));c.fillStyle=SHO;c.fill();c.strokeStyle=INK;c.lineWidth=lw;c.stroke()};
  leg('f',-1);leg('n',1);const s=o.s,b=o.h,X=(x,u)=>[b[0]+(s[0]-b[0])*u+x,b[1]+(s[1]-b[1])*u],hd=[s[0],s[1]+2];
  const arm=(k,sg)=>{const a=o['a'+k],q=o['sh'+k];group([prof(q,a.k,UA,-sg),prof(a.k,a.e,FA,-sg),hand(a.k,a.e)],SK);shade(prof(q,a.k,UA,-sg,0,1,-.2),.4);if(M('del'))red(prof(q,a.k,sub(UA,-.2,.45),-sg,0,.9,.8))};
  const to=[[14,-.06],[14,.1],[12,.36],[16,.62],[20,.82],[19,.96],[8,1.05]],T=[...to.map(a=>X(...a)),...to.slice().reverse().map(([x,u])=>X(-x,u))];
  group([T,[[-5,-4],[-5,10],[5,10],[5,-4]].map(q=>[hd[0]+q[0],hd[1]+q[1]]),[[-6,6],[-9,14],[-9,23],[-4,30],[4,30],[9,23],[9,14],[6,6],[0,3]].map(q=>[hd[0]+q[0],hd[1]+q[1]])],SK);
  shade([X(-14,.1),X(-12,.36),X(-20,.82),X(-9,.8),X(-7,.4),X(-8,.1)],.45);c.strokeStyle=INK;c.globalAlpha=.65;c.lineWidth=lw*.7;c.beginPath();c.moveTo(...X(0,.16));c.lineTo(...X(0,.86));for(const u of[.3,.43,.55]){c.moveTo(...X(-7,u));c.lineTo(...X(7,u))}c.moveTo(...X(-15,.68));c.quadraticCurveTo(...X(-7,.58),...X(0,.66));c.quadraticCurveTo(...X(7,.58),...X(15,.68));c.stroke();c.globalAlpha=1;
  smooth(c,[X(-15,-.14),X(-14.5,.12),X(14.5,.12),X(15,-.14),X(0,-.2)]);c.fillStyle=SHO;c.fill();arm('f',-1);arm('n',1);return}
 const legS=(l,ang,near)=>{const t=prof(o.h,l.k,TH,1),s=prof(l.k,l.e,SH,1);group([t,s,foot(l.e,ang)],near?SK:FAR);shade(prof(l.k,l.e,SH,1,0,1,-.15),near?.45:.7);shade(prof(o.h,l.k,TH,1,0,1,-.3),near?.4:.7);
  if(M('quad'))red(prof(o.h,l.k,[[.2,11.5,-1],[.5,10.3,-1],[.75,8.5,-1.5],[.93,6,-3]],1));if(M('ham'))red(prof(o.h,l.k,[[.25,-2,10.5],[.55,-1.5,9],[.85,-2,6.6]],1));if(M('calf'))red(prof(l.k,l.e,[[.08,-1,7],[.3,-1,9.4],[.6,-1,6]],1));
  c.strokeStyle=INK;c.globalAlpha=.6;c.lineWidth=lw*.7;smooth;c.beginPath();const kx=l.k;c.arc(kx[0],kx[1],3.4,0,2.4);c.stroke();c.globalAlpha=1;
  smooth(c,prof(o.h,l.k,[[-.12,9,11.5],[.15,12.6,12.6],[.4,12.6,11.8]],1));c.fillStyle=near?SHO:SHOF;c.fill();c.strokeStyle=INK;c.lineWidth=lw;c.stroke()};
 const armS=(a,near)=>{const fl=!an.rel&&a.e[1]<8||(!an.rel&&an.box&&an.box[0]>0);group([prof(o.s,a.k,UA,1),prof(a.k,a.e,FA,1),hand(a.k,a.e,fl)],near?SK:FAR);shade(prof(o.s,a.k,UA,1,0,1,-.2),near?.45:.7);
  if(M('tri'))red(prof(o.s,a.k,[[.15,-1,7.8],[.45,-1,7.4],[.8,-1,5]],1));if(M('del'))red(prof(o.s,a.k,[[-.12,5,6],[.08,8,8],[.36,4,4]],1))};
 const bell=(e,far)=>{const a=an.db,x=e[0],y=e[1],pl=far?'#8b939b':'#3b4249';c.strokeStyle=INK;c.lineWidth=lw;if(a==='e'){c.beginPath();for(let i=0;i<6;i++)c.lineTo(x+4+8.5*Math.cos(i*Math.PI/3),y+8.5*Math.sin(i*Math.PI/3));c.closePath();c.fillStyle=pl;c.fill();c.stroke();c.beginPath();c.arc(x+4,y,2.6,0,7);c.fillStyle='#c9ced3';c.fill();c.stroke();return}
  c.save();c.translate(x+(a===90?4:0),y-(a===0?6:0));c.rotate(a*D);c.fillStyle='#c9ced3';c.beginPath();c.rect(-9,-1.8,18,3.6);c.fill();c.stroke();c.fillStyle=pl;for(const q of[-16,9]){c.beginPath();c.roundRect(q,-8,7,16,2);c.fill();c.stroke()}c.restore()};
 const B='db'in an;if(B&&!an.one&&an.db!==90){if(an.db===0)bell(o.af.e,1);armS(o.af,0);if(an.db==='e')bell(o.af.e,1)}else armS(o.af,0);legS(o.lf,p.af,0);
 const hd=head([o.s[0]+4*Math.cos(p.hd*D),o.s[1]+4*Math.sin(p.hd*D)],p.hd),T=(pr,lo,hi)=>prof(o.h,o.s,pr,-1,-p.b*-1,lo,hi);
 group([hd.neck,T(TO),hd.sh],SK);shade(T(TO,1,-.35),.45);
 if(M('chest'))red(T([[.6,10.5,-3],[.8,14,-3],[.94,10.5,-4]]));if(M('abs'))red(T([[.14,8.8,-2],[.36,8.4,-1],[.56,10,-3]]));if(M('back'))red(T([[.42,-1,8],[.62,-1,9.8],[.82,-2,11.2],[.95,-3,10]]));
 c.strokeStyle=INK;c.globalAlpha=.6;c.lineWidth=lw*.7;c.beginPath();c.arc(hd.ear[0],hd.ear[1],2.6,0,5);c.stroke();
 {const q=T([[.3,9,0],[.42,9.4,0],[.54,10.6,0],[.64,12,0]]);for(let i=0;i<4;i++){const a=q[i],b=q[7-i];c.beginPath();c.moveTo(...a);c.lineTo(a[0]+(b[0]-a[0])*.6,a[1]+(b[1]-a[1])*.6);c.stroke()}}c.globalAlpha=1;
 legS(o.ln,p.an,1);smooth(c,T([[-.22,7,9],[-.1,9.6,13.2],[.04,10,13.6],[.18,9.8,12]]));c.fillStyle=SHO;c.fill();if(M('glute'))red(T([[-.16,-4,7],[0,-3,12.8],[.14,-4,12]]));if(B&&an.db!=='e')bell(o.an.e);armS(o.an,1);if(B&&an.db==='e')bell(o.an.e)}
window.FIG={A,draw,at};
}
