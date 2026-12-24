{
const {A,draw,at}=FIG,{EX,VID}=F15,PG=document.body.dataset;
// pages carry only the parts they need: a missing element becomes a detached stand-in
const spare={},$=i=>document.getElementById(i)||(spare[i]??=document.createElement('div'));
const lang=document.documentElement.lang==='ar'?'ar':'en',AR=window.F15AR||{};
const t=(k,...a)=>(AR[k]||k).replace(/\{(\d)\}/g,(_,i)=>a[i]),loc=()=>lang==='ar'?'ar-u-ca-gregory-nu-latn':'en',minW=n=>lang==='ar'?(n%100>=3&&n%100<=10?'دقائق':'دقيقة'):'minutes';
// ---------- analytics: sent to Google Analytics (GA4). No weights, waist or other personal values ----------
const track=(name,p)=>{if(typeof gtag==='function')gtag('event',name,{...p})},WHERE=PG.where||'home',PLAN={A:'strength_a',B:'strength_b',C:'cardio',E:'easy'};
const KIND={A:{n:'Strength A',why:'Whole body, three rounds. You switch muscles each time, so one rests while the next works.',ex:['push','squat','lunge','plank'],db:['gob','press','row','plank']},
 B:{n:'Strength B',why:'Whole body, three rounds, with different moves from Strength A.',ex:['pike','split','bridge','pull'],db:['rdl','ohp','dlun','row']},
 C:{n:'Cardio',why:'Five one-minute efforts with easy marching between, like the session that raised fitness 7% in six weeks.',ex:['burpee','knees','sjump','jump']},
 E:{n:'Easy day',why:'Gentle mobility. A good day for a longer walk.',ex:['cat','bug','hipf','fold']}};
// a plan page shows its own goal and equipment without touching the saved plan
const V={goal:PG.goal||'',gear:PG.gear?+PG.gear:null},goalNow=()=>V.goal||S.set.goal||'lose',exOf=k=>(V.gear??S.set.gear)&&KIND[k].db||KIND[k].ex,WK={lose:['A','C','B','C','A','E','C'],gain:['A','E','B','C','A','E','B'],both:['A','C','B','E','A','C','B']},week=()=>WK[goalNow()];
const FOOD={both:['Have protein at each meal: eggs, fish, chicken, yoghurt or lentils.','Eat a little less, not a lot. A big cut stops muscle growth.','Fill half your plate with vegetables or salad.','Aim to lose about 0.25–0.5 kg a week. Your waist and strength show progress better than the scale.'],lose:['Fill half your plate with vegetables or salad.','Have protein at each meal: eggs, fish, chicken, yoghurt or lentils.','Drink water, not juice or soft drinks.','Serve one plate, and skip seconds.'],gain:['Have protein at each meal: eggs, fish, chicken, yoghurt or lentils.','Eat three meals and one or two snacks. Skipped meals cost muscle.','Weight should creep up slowly. If it stalls for weeks, eat a little more.']};
const DN=['Sun','Mon','Tue','Wed','Thu','Fri','Sat'],SH={A:'Str A',B:'Str B',C:'Cardio',E:'Easy'};
const key=d=>d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0'),parse=k=>{const[a,b,c]=k.split('-');return new Date(a,b-1,c)};
// ---------- storage: this browser only ----------
const KEY='fifteen-v1',ZERO=()=>({log:{},tests:{},day:{},set:{lv:{},kg:{},up:{},base:0,pace:40,quiet:0,snd:1}});let S=ZERO(),ok=1;
const obj=x=>x&&typeof x==='object'&&!Array.isArray(x)?x:{},num=(x,a,b)=>Number.isFinite(+x)&&+x>=a&&+x<=b?+x:0;
const load=x=>{const z=ZERO(),t=obj(x.set);const isD=k=>/^\d{4}-\d\d-\d\d$/.test(k);for(const k in obj(x.log))if(isD(k))z.log[k]={date:k,at:+x.log[k]?.at||0};for(const k in obj(x.tests))if(isD(k)){const v=obj(x.tests[k]);z.tests[k]={date:k};for(const f of['kg','waist','push','squat','plank'])if(num(v[f],.1,4000))z.tests[k][f]=+v[f]}for(const k in obj(x.day))if(isD(k)){const v=obj(x.day[k]);z.day[k]={walk:num(v.walk,0,1440),food:v.food?1:0}}
 if(['lose','gain','both'].includes(t.goal))z.set.goal=t.goal;for(const f of['base','quiet','gear'])if(t[f]!=null)z.set[f]=num(t[f],0,2);if(t.snd===0)z.set.snd=0;z.set.cm=num(t.cm,120,230);for(const f of['lv','kg','up'])for(const k in obj(t[f]))if(Object.hasOwn(EX,k))z.set[f][k]=num(t[f][k],0,200);return z};
try{const x=JSON.parse(localStorage.getItem(KEY));if(x)S=load(x)}catch{}
const keep=()=>{try{localStorage.setItem(KEY,JSON.stringify(S));ok=1}catch{ok=0}};
const put=(col,id,v)=>{S[col][id]=v;keep()},del=(col,id)=>{delete S[col][id];keep()};
const setS=o=>{Object.assign(S.set,o);keep();all()};
// ---------- helpers ----------
const lvOf=id=>Math.min(EX[id].lv.length-1,S.set.lv[id]??(EX[id].wt?0:S.set.base)),kgT=id=>!EX[id].wt?'':S.set.up[id]?(S.set.kg[id]?t('Go heavier than {0} kg',S.set.kg[id]):t('Try a heavier dumbbell')):S.set.kg[id]?t('{0} kg',S.set.kg[id]):t('Pick a weight you can lift 8–15 times'),cur=(id,l)=>(S.set.quiet&&EX[id].q)?EX[id].q:EX[id].lv[l??lvOf(id)];
const plan=k=>{const r=[],w=+S.set.pace,add=(id,sec,o)=>r.push({id,sec,...o});
 if(k==='C'){add('jacks',60,{lab:t('Warm-up')});['burpee','knees','sjump','knees','jump'].forEach((x,i)=>{add(x,60,{lab:t('Effort {0} of 5',i+1),hard:1});add('march',60,{lab:t(i<4?'Recover':'Cool-down'),rest:i<4,next:i<4?['knees','sjump','knees','jump'][i]:0})});return r}
 if(k==='E'){add('march',60,{lab:t('Warm-up')});exOf('E').forEach(x=>add(x,60,{lab:t('Mobility'),half:EX[x].alt}));return r}
 add('jacks',60,{lab:t('Warm-up')});for(let q=1;q<4;q++)exOf(k).forEach((x,i)=>{add(x,w,{lab:t('Round {0} of 3',q),hard:1,half:x==='split'||(x==='bridge'&&lvOf(x)===2)||(x==='row'&&!lvOf(x))});const nx=exOf(k)[i+1]||(q<3?exOf(k)[0]:'fold');add(nx,60-w,{lab:t('Round {0} of 3',q),rest:1,next:nx})});add('fold',60,{lab:t('Cool-down')});return r};
const mins=k=>Math.round(plan(k).reduce((a,b)=>a+b.sec,0)/60);
// ---------- animation loop: only canvases on screen ----------
const scenes=new Map(),vis=new Set(),io=new IntersectionObserver(e=>e.forEach(x=>x.isIntersecting?vis.add(x.target):vis.delete(x.target)));
const scene=(cv,id,l,slow=1)=>{const c=cur(id,l);if(!scenes.has(cv))io.observe(cv);scenes.set(cv,{an:A[c[1]],sp:c[2]*slow,m:EX[id].m})};
let t0=performance.now();const loop=now=>{{for(const cv of vis){const s=scenes.get(cv);if(s&&cv.isConnected)draw(cv,s.an,at(s.an,(now-t0)/1000,s.sp),s.m)}
 const k=Math.floor(Math.max(0,now-t0)/5200)%4;if(k!==hi){hi=k;scene($('heroC'),exOf(kind())[k]);$('heroC').setAttribute('aria-label',t(EX[exOf(kind())[k]].d))}}requestAnimationFrame(loop)};
// ---------- today ----------
let day=new Date().getDay(),hi=0;const kind=()=>week()[day];
const esc=s=>String(s).replace(/[&<>"']/g,c=>'&#'+c.charCodeAt(0)+';');
function today(){const now=new Date().getDay(),k=kind();$('days').innerHTML=week().map((x,i)=>`<button data-d="${i}" class="${i===now?'now':''}" aria-pressed="${i===day}"><b>${t(DN[i])}</b>${t(SH[x])}</button>`).join('');
 $('dayName').textContent=t('{0}: {1}, {2} {3}',t(day===now?'Today':DN[day]),t(KIND[k].n),mins(k),minW(mins(k)));$('dayWhy').textContent=t(KIND[k].why);$('listH').textContent=t('{0} exercises',t(KIND[k].n));
 for(const c of $('grid').querySelectorAll('canvas')){io.unobserve(c);vis.delete(c);scenes.delete(c)}
 $('grid').innerHTML=exOf(k).map(id=>`<button data-x="${id}"><canvas role="img" aria-label="${esc(t(EX[id].d))}"></canvas><b>${t(cur(id)[0])}</b><span>${t(EX[id].mt)}</span>${EX[id].wt?`<span>${kgT(id)}</span>`:''}</button>`).join('');
 $('grid').querySelectorAll('button').forEach(b=>scene(b.firstChild,b.dataset.x));scene($('heroC'),exOf(k)[hi]);
 daily();$('start').textContent=t(V.goal||S.set.goal?'Start':'Set up my plan');$('plan').hidden=!S.set.goal;document.querySelectorAll('#gearV button').forEach(b=>b.setAttribute('aria-pressed',+b.dataset.v===+V.gear))}
const td=()=>key(new Date()),dayO=()=>S.day[td()]||{walk:0,food:0},tick2=(id,on)=>{$(id).textContent=on?'✓':'';$(id).setAttribute('aria-pressed',!!on)};
function daily(){const n=new Date(),g=goalNow(),w=dayO(),goalW=g==='gain'?90:150,per=g==='gain'?15:25;let sum=0;for(let i=0;i<=n.getDay();i++){const k=key(new Date(n.getFullYear(),n.getMonth(),n.getDate()-i));sum+=S.day[k]?.walk||0}
 tick2('markDone',S.log[td()]);tick2('food',w.food);tick2('wkT',w.walk>=per);$('tW').textContent=t('{0}, {1} {2}. Ticks itself when you finish.',t(KIND[week()[n.getDay()]].n),mins(week()[n.getDay()]),minW(mins(week()[n.getDay()])));
 $('tK').textContent=t('{0} of {1} minutes today',w.walk,per);($('wk').firstElementChild||$('wkx')).style.width=Math.min(100,sum/goalW*100)+'%';$('tK2').textContent=t('{0} of {1} minutes this week. Fast enough to talk but not sing.',sum,goalW);$('wU').disabled=!w.walk;
 const last=Object.values(S.tests).filter(x=>x.kg).sort((a,b)=>a.date<b.date?-1:1).at(-1);$('tF').innerHTML=(g!=='lose'&&last?[t('Aim for about {0} g of protein today, unless you have kidney disease.',Math.round(last.kg*1.6/5)*5)]:[]).concat(FOOD[g].map(x=>t(x))).map(x=>`<li>${x}</li>`).join('')}
const setDay=o=>{put('day',td(),{...dayO(),...o});daily()};
const spark=(v,f)=>{const W=300,H=90,a=v.map(x=>x[f]),lo=Math.min(...a),hi=Math.max(...a),t0=+parse(v[0].date),t1=+parse(v.at(-1).date),p=v.map(x=>[(+parse(x.date)-t0)/(t1-t0||1)*W,hi===lo?H/2:10+(hi-x[f])/(hi-lo)*(H-20)]);return`<svg viewBox="0 0 ${W} ${H}" preserveAspectRatio="none" aria-hidden="true"><polyline points="${p.map(q=>q.map(z=>z.toFixed(1)).join()).join(' ')}" fill="none" stroke="var(--red)" stroke-width="3" vector-effect="non-scaling-stroke" stroke-linejoin="round"/></svg>`};
function prog(){const n=new Date(),end=new Date(n.getFullYear(),n.getMonth(),n.getDate()+6-n.getDay());let h=DN.map(d=>`<span>${t(d)}</span>`).join(''),c=0;for(let i=27;i>=0;i--){const d=new Date(end.getFullYear(),end.getMonth(),end.getDate()-i),k=key(d),on=!!S.log[k];h+=`<button data-k="${k}" aria-pressed="${on}" aria-label="${k}" ${d>n?'disabled':''}>${d.getDate()}</button>`;c+=on}
 $('cal').innerHTML=h;$('cnt').textContent=c;
 const ts=Object.values(S.tests).sort((a,b)=>a.date<b.date?-1:1),l=ts.at(-1);let m=t('Do your first check-in today. It is the number you will beat.');
 if(l){const x=parse(l.date);x.setDate(x.getDate()+7);m=x<=n?t('Your next check-in is due.'):t('Next check-in: {0}, in the morning before eating.',x.toLocaleDateString(loc(),{weekday:'long',day:'numeric',month:'long'}))}$('due').textContent=m;
 const D=d=>parse(d).toLocaleDateString(loc(),{day:'numeric',month:'short'}),big=(f,nm,u,tgt)=>{const v=ts.filter(x=>x[f]>0);if(!v.length)return'';const a=v[0],z=v.at(-1),d=Math.round((z[f]-a[f])*10)/10;return`<div class="mt"><b>${nm}</b><div class="chg">${z[f]} ${u}</div><p>${v.length>1?t('{0} {1} since {2}','\u200e'+(d>0?'+':d<0?'−':'')+Math.abs(d)+'\u200e',u,D(a.date)):t('Starting point, {0}',D(a.date))}${tgt||''}</p>${v.length>1?spark(v,f):''}</div>`};
 const cm=S.set.cm;$('tests').innerHTML=big('kg',t('Weight'),t('kg'))+big('waist',t('Waist'),t('cm'),cm?t('. Healthy target: under {0} cm, half your height',cm/2):'')+[['push',t('Push-ups'),''],['plank',t('Plank'),' '+t('s')]].map(([k,nm,u])=>{const v=ts.filter(x=>x[k]>0).slice(-6);if(!v.length)return'';const mx=Math.max(...v.map(x=>x[k]));return`<div class="mt"><b>${nm}</b>${v.map(x=>`<div class="bar"><span>${D(x.date)}</span><i style="width:${x[k]/mx*100}%"></i><span>${x[k]}${u}</span></div>`).join('')}</div>`}).join('')+(l?'<button id="undoT">'+t('Delete latest check-in')+'</button>':'');
 let w='';const kv=ts.filter(x=>x.kg);if(kv.length){const z=kv.at(-1),old=kv.filter(x=>parse(z.date)-parse(x.date)>=13*864e5).at(-1);if(old&&(old.kg-z.kg)/((parse(z.date)-parse(old.date))/6048e5)>Math.max(1,old.kg*.01))w=t('You are losing weight faster than advised. Eat a bit more, and see a doctor if you did not intend this.');if(cm&&z.kg/(cm/100)**2<18.5)w=t('Your weight is below the healthy range for your height. Please don\'t try to lose more, and talk to a doctor.')}$('warn').textContent=w;daily()}
const all=()=>{today();prog()};
const done=(k,kd)=>put('log',k,{date:k,at:Date.now()});
const logged=p=>track('progress_logged',{progress_type:p,ui_location:WHERE});
$('food').onclick=()=>{setDay({food:dayO().food?0:1});if(dayO().food)logged('food')};$('w10').onclick=()=>addW(10);$('w30').onclick=()=>addW(30);let ws=[];const addW=n=>{logged('walk');ws.push(n);setDay({walk:Math.min(1440,dayO().walk+n)})};$('wU').onclick=()=>setDay({walk:Math.max(0,dayO().walk-(ws.pop()||10))});
const toggle=k=>{if(S.log[k])del('log',k);else done(k);prog()};
$('days').onclick=e=>{const b=e.target.closest('button');if(b){day=+b.dataset.d;today()}};
$('markDone').onclick=()=>toggle(key(new Date()));$('cal').onclick=e=>{const k=e.target.dataset.k;if(k)toggle(k)};
// ---------- setup and data ----------
let dr={};const drawS=()=>document.querySelectorAll('#setup .o').forEach(o=>o.querySelectorAll('button').forEach(b=>b.setAttribute('aria-pressed',String(dr[o.dataset.s])===b.dataset.v)));
const openS=()=>{const q=S.set;dr={goal:q.goal||'lose',gear:q.gear??1,base:q.base,quiet:q.goal?q.quiet:1};$('s-cm').value=q.cm||'';drawS();if(!$('setup').open)$('setup').showModal();$('setup').scrollTop=0};
document.querySelectorAll('#setup .o').forEach(o=>o.onclick=e=>{const v=e.target.dataset.v;if(v!=null){dr[o.dataset.s]=o.dataset.s==='goal'?v:+v;drawS()}});
$('sOK').onclick=()=>{const o={...dr,cm:num($('s-cm').value,120,230)};if(o.base!==S.set.base)o.lv={};$('setup').close();hi=0;setS(o);track('plan_created',{goal:o.goal,equipment:o.gear?'dumbbells':'none',ui_location:'setup'});scrollTo(0,0)};$('plan').onclick=openS;
const show=()=>{if(!document.getElementById('v-progress'))return;const v=location.hash==='#progress'?'progress':'today';for(const x of['today','progress'])$('v-'+x).hidden=x!==v;document.querySelectorAll('#nav [data-n]').forEach(a=>a.dataset.n===v?a.setAttribute('aria-current','page'):a.removeAttribute('aria-current'));if(location.hash==='#tips')$('how').scrollIntoView();else scrollTo(0,0)};addEventListener('hashchange',show);show();
$('bk').onclick=async()=>{const t=JSON.stringify(S);try{await navigator.clipboard.writeText(t);$('dm').textContent=t('Backup copied. Paste it into a note to keep it.')}catch{$('rsIn').value=t;$('rsIn').select();$('dm').textContent=t('Copy the text in the box and keep it in a note.')}};
$('rsB').onclick=()=>{try{const x=JSON.parse($('rsIn').value);if(!x.set||!x.log)throw 0;S=load(x);keep();all();$('rsIn').value='';$('dm').textContent=t('Backup restored.')}catch{$('dm').textContent=t('That text is not a backup from this page.')}};
let sure=0;$('er').onclick=()=>{if(!sure){sure=1;$('er').textContent=t('Tap again to erase');setTimeout(()=>{sure=0;$('er').textContent=t('Erase everything')},4000);return}S=ZERO();keep();all();$('dm').textContent=t('Everything erased.');openS()};
$('tf').onsubmit=e=>{e.preventDefault();const o={date:key(new Date())};let any=0;for(const k of['kg','waist','push','plank']){const v=parseFloat($('t-'+k).value);if(v>0){o[k]=v;any=1}}if(!any){$('msg').textContent=t('Enter at least one number.');return}put('tests',o.date,{...S.tests[o.date],...o});$('tf').reset();logged('check_in');$('msg').textContent=t(ok?'Saved in this browser.':'Your browser is blocking storage, so this will be lost when you close the page.');prog()};
$('tests').onclick=e=>{if(e.target.id==='undoT'){del('tests',Object.keys(S.tests).sort().at(-1));$('msg').textContent=t('Check-in deleted.');prog()}};
// ---------- guide ----------
// one checked video per movement, keyed by animation
const vids=c=>`<a class="btn vid" target="_blank" rel="noopener" href="https://www.youtube.com/watch?v=${VID[c[1]]}">${t('▶ Watch the video')}</a>`;
let gid,slow=0;const showG=()=>{const x=EX[gid],c=cur(gid);$('gname').textContent=t(c[0]);$('gm').textContent=t(x.mt)+(x.wt?'. '+kgT(gid):'');$('gC').setAttribute('aria-label',t('Animated {0}',t(c[0])));scene($('gC'),gid,undefined,slow?2.5:1);$('slow').setAttribute('aria-pressed',!!slow);
 $('gs').innerHTML=x.s.map(q=>`<li>${t(q)}</li>`).join('');$('gw').textContent=t(x.w);$('gv').innerHTML=vids(c);$('gl').innerHTML=x.lv.length>1?'<h3 style="margin:20px 0 8px">'+t('Your level, easiest first')+'</h3><div class="row">'+x.lv.map((q,i)=>`<button data-l="${i}" aria-pressed="${i===lvOf(gid)}">${t(q[0])}</button>`).join('')+'</div>':''};
$('grid').onclick=e=>{const b=e.target.closest('button');if(b){gid=b.dataset.x;slow=0;showG();track('exercise_viewed',{exercise:EX[gid].slug,ui_location:'guide'});$('guide').showModal();$('guide').scrollTop=0}};
$('gx').onclick=()=>$('guide').close();$('slow').onclick=()=>{slow=!slow;showG()};$('gl').onclick=e=>{const l=e.target.dataset.l;if(l!=null){setS({lv:{...S.set.lv,[gid]:+l}});showG()}};
// ---------- player ----------
let pl=null,ac,lock;const beep=(f,d=.12)=>{if(!S.set.snd||!ac)return;try{const o=ac.createOscillator(),g=ac.createGain();o.frequency.value=f;g.gain.setValueAtTime(.25,ac.currentTime);g.gain.exponentialRampToValueAtTime(.001,ac.currentTime+d);o.connect(g).connect(ac.destination);o.start();o.stop(ac.currentTime+d)}catch{}};
const awake=async()=>{try{lock=await navigator.wakeLock.request('screen')}catch{}};
const left=()=>pl.paused?pl.left:(pl.end-Date.now())/1000;
const spent=()=>{if(pl.i!=null)pl.act+=Math.max(0,pl.st[pl.i].sec-Math.max(0,left()))};
function seg(i,rem){spent();pl.i=i;const s=pl.st[i];pl.left=rem??s.sec;pl.end=Date.now()+pl.left*1000;pl.sec=-1;scene($('pC'),s.id);$('play').classList.toggle('rest',!!s.rest);$('pround').textContent=s.lab;
 $('pname').textContent=s.rest?t('Rest. Next: {0}',t(cur(s.next)[0])):t(cur(s.id)[0]);$('pcue').textContent=s.rest?(EX[s.next].wt?kgT(s.next)+'. ':'')+t(EX[s.next].s[0]):s.hard?t(EX[s.id].hold?'Hold a straight line. Breathe.':kindP()==='C'?'Challenging pace you can keep for the full minute.':EX[s.id].alt&&!s.half?'Change legs every rep. Stop with 1–3 good reps left.':'Stop with 1–3 good reps left.'):t(EX[s.id].s[1]);tick()}
const kindP=()=>pl.k;
function tick(){if(!pl)return;const l=left(),s=pl.st[pl.i];if(l<=0){beep(s.rest?1100:600,.3);if(pl.i+1<pl.st.length){const over=l;seg(pl.i+1);if(over>-2){pl.end+=over*1000}}else fin();return}
 const n=Math.ceil(l);if(n!==pl.sec){pl.sec=n;$('clock').textContent=n;if(n<=3&&!pl.paused)beep(800);if(s.half&&n===Math.ceil(s.sec/2)&&!pl.paused){beep(1000,.4);$('pcue').textContent=t(s.id==='row'?'Change sides now.':'Change legs now.')}}
 const T=pl.st.reduce((a,b)=>a+b.sec,0),d=pl.st.slice(0,pl.i).reduce((a,b)=>a+b.sec,0)+s.sec-l;$('pbar').firstElementChild.style.width=d/T*100+'%'}
setInterval(()=>pl&&!pl.paused&&tick(),100);
const pp=v=>{if(v===pl.paused)return;if(v)pl.left=left();else pl.end=Date.now()+pl.left*1000;pl.paused=v;$('pp').textContent=v?t('Resume'):t('Pause')};
const begin=(k,i=0,rem,paused=false)=>{pl={k,st:plan(k),paused,act:0};track('workout_started',{plan:PLAN[k],goal:goalNow(),ui_location:WHERE});$('pp').textContent=paused?t('Resume'):t('Pause');$('snd').setAttribute('aria-pressed',!!S.set.snd);if(!$('play').open)$('play').showModal();seg(Math.min(i,pl.st.length-1),rem);awake()};
$('start').onclick=()=>{if(!V.goal&&!S.set.goal){openS();return}try{ac=ac||new(window.AudioContext||webkitAudioContext)();ac.resume()}catch{}begin(kind());beep(1100,.3)};
const quit=()=>{pl=null;$('play').close();try{lock?.release()}catch{}};
$('px').onclick=quit;$('play').addEventListener('cancel',e=>{e.preventDefault();pp(!pl.paused)});$('pp').onclick=()=>{try{ac=ac||new(window.AudioContext||webkitAudioContext)();ac.resume()}catch{}pp(!pl.paused)};
$('pn').onclick=()=>pl.i+1<pl.st.length?seg(pl.i+1):fin();$('pb').onclick=()=>seg(Math.max(0,pl.i-1));$('snd').onclick=()=>{setS({snd:S.set.snd?0:1});$('snd').setAttribute('aria-pressed',!!S.set.snd)};
document.addEventListener('visibilitychange',()=>{if(pl&&document.visibilityState==='visible')awake()});
let rk,ra={};function fin(){spent();rk=pl.k;track('workout_completed',{plan:PLAN[rk],minutes:Math.round(pl.act/60),ui_location:WHERE});quit();done(key(new Date()),rk);ra={};prog();if(rk==='A'||rk==='B'){drawR();$('rate').showModal()}}
const drawR=()=>$('rq').innerHTML=exOf(rk).map(id=>`<div class="q"><b>${t(EX[id].lv[lvOf(id)][0])}</b><div class="row" style="margin-top:8px">${[['1',EX[id].hold?'Easy hold':'Easy, 4+'],['0','1–3, right'],['-1','Too hard']].map(([v,x])=>`<button data-i="${id}" data-v="${v}" aria-pressed="${(ra[id]??0)==v}">${t(x)}</button>`).join('')}</div>${EX[id].wt?`<div class="kg"><button data-g="${id}" data-d="-1" aria-label="${t('Less weight')}">−</button><b>${S.set.kg[id]?t('{0} kg',S.set.kg[id]):t('Weight?')}</b><button data-g="${id}" data-d="1" aria-label="${t('More weight')}">+</button></div>`:''}</div>`).join('');
$('rq').onclick=e=>{const{i,v}=e.target.dataset;if(i){ra[i]=+v;drawR()}const{g,d}=e.target.dataset;if(g){S.set.kg[g]=Math.max(0,Math.min(100,(S.set.kg[g]||(d>0?3:1))+ +d));S.set.up[g]=0;keep();drawR()}};
$('rs').onclick=()=>{const lv={...S.set.lv},up={...S.set.up};for(const id of exOf(rk))if(EX[id].wt){up[id]=ra[id]===1?1:0;if(ra[id]===-1){lv[id]=Math.max(0,lvOf(id)-1);if(S.set.kg[id]>1)S.set.kg[id]--}}else lv[id]=Math.max(0,Math.min(EX[id].lv.length-1,lvOf(id)+(ra[id]||0)));setS({lv,up});$('rate').close()};
// ---------- language link: the other language is its own page ----------
document.querySelectorAll('a.lang').forEach(a=>a.addEventListener('click',()=>track('language_switch',{to_language:a.lang,ui_location:'header'})));
// ---------- plan pages ----------
$('gearV').onclick=e=>{const v=e.target.dataset.v;if(v!=null){V.gear=+v;hi=0;today()}};
$('use').onclick=()=>{setS({goal:V.goal,gear:V.gear,...(S.set.goal?{}:{quiet:1})});track('plan_created',{goal:V.goal,equipment:V.gear?'dumbbells':'none',ui_location:WHERE});$('used').hidden=false};
// ---------- figures placed in the page, and the single-exercise page ----------
const place=(cv,id,v,sl=1)=>{io.observe(cv);scenes.set(cv,{an:A[v[1]],sp:v[2]*sl,m:EX[id].m})};
document.querySelectorAll('canvas[data-fig]').forEach(c=>{const x=EX[c.dataset.fig];place(c,c.dataset.fig,x.lv[x.v||0])});
if(PG.ex){const x=EX[PG.ex],vs=[...x.lv,...(x.q?[x.q]:[])];let n=x.v||0,sl=0;const c=$('xC');
 const go=()=>{place(c,PG.ex,vs[n],sl?2.5:1);$('xs').setAttribute('aria-pressed',!!sl);$('xl').querySelectorAll('button').forEach((b,i)=>b.setAttribute('aria-pressed',i===n));$('xv').href='https://www.youtube.com/watch?v='+VID[vs[n][1]]};
 $('xs').onclick=()=>{sl=!sl;go()};$('xl').onclick=e=>{const i=[...$('xl').children].indexOf(e.target);if(i>=0){n=i;go()}};go();track('exercise_viewed',{exercise:x.slug,ui_location:'exercise_page'})}
all();requestAnimationFrame(loop);
}
