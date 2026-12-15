/* Liquid Pixel en la Memoria: portada, aperturas, sellos de evidencia, cifras y cierre.
   Motor portado del estándar (marca/liquid-pixel-estandar.html). */
{
/* ===== Liquid Pixel sobre la Memoria: portada, aperturas, sellos de figura y coreografía de diagramas ===== */
const C=['#161e1c','#093029','#004D40','#0c8b6f','#19B99A','#1DE9B6'];
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const sm=(a,b,x)=>{x=Math.min(1,Math.max(0,(x-a)/(b-a)));return x*x*(3-2*x)};
const clamp=(x,a,b)=>Math.max(a,Math.min(b,x));
const hsh=i=>{const s=Math.sin(i*127.1)*43758.5453;return s-Math.floor(s)};
let seed=11;const rnd=()=>{seed=(seed*16807)%2147483647;return seed/2147483647};
const hex2=h=>[1,3,5].map(k=>parseInt(h.slice(k,k+2),16));const PALX=[...C,C[5]].map(hex2);const CC={};
function mixc(l){l=clamp(l,0,6);const lo=Math.min(5,Math.floor(l)),t=Math.round((l-lo)*12)/12,key=lo*13+t*12;if(CC[key])return CC[key];const a=PALX[lo],b=PALX[lo+1];return CC[key]=`rgb(${a.map((v,k)=>Math.round(v+(b[k]-v)*t)).join(',')})`}
const BOX={campo:[0,0,1,1,0,-1],tira:[0,0,1,1,1,0]};
function Sim(fmt,n){
  this.fmt=fmt;this.b=[];this.t=0;this.trail=null;this.trOn=0;this.rs=1;
  for(let i=0;i<n;i++)this.b.push(this.mk(rnd(),rnd(),.6+rnd()*1.1));
}
Sim.prototype.mk=function(hx,hy,m){return{hx,hy,m,vx:0,vy:0,r:.095*Math.sqrt(m),z:rnd(),wt:1,dr:.012+rnd()*.02,
  w1:.18+rnd()*.22,w2:.35+rnd()*.3,w3:.08+rnd()*.12,p1:rnd()*6.3,p2:rnd()*6.3,p3:rnd()*6.3,p4:rnd()*6.3,p5:rnd()*6.3,
  ox:Math.cos(rnd()*6.3)*Math.sqrt(rnd()),oy:Math.sin(rnd()*6.3)*Math.sqrt(rnd()),x:hx,y:hy}};
const EDU_D=8;
/* flotar: cada gota tiene una casa que deriva despacio y cambia de profundidad.
   Viscosidad: las gotas cercanas se atraen, la grande absorbe a la chica y siguen juntas;
   cuando un grupo pesa demasiado suelta una gota nueva. */
Sim.prototype.step=function(dt,state,asp){
  this.t+=dt;const t=this.t,[x0,y0,x1,y1,ux,uy]=BOX[this.fmt],cx=(x0+x1)/2,cy=(y0+y1)/2,B=this.b,n=B.length;
  const bw=x1-x0,bh=y1-y0,gx=this.fx??cx,sw=this.fx!=null?Math.min(bw,.5):bw,rs=this.rs;
  this.ha=(this.ha||0)+(((this.hold&&this.hold.s===state)?1:0)-(this.ha||0))*Math.min(1,dt*2.5);const HD=this.hold&&this.hold.s===state?this.hold:null;
  if(HD&&state==='educando')this.t-=dt*.97;
  this.trOn=0;if(this.holes){this.holes.forEach(h=>h.a+=dt);this.holes=this.holes.filter(h=>h.a<1.6)}
  /* clasificando: dispersas → se agrupan en tres → se sostienen → se vuelven a dispersar */
  let MODE=null,G=null,pc=0;const P=this.ptr;
  if(state==='clasificando'){pc=(t%10)/10;MODE=pc<.3?'disp':'grp';this.trOn=1;
    G=this.groups||[[gx-sw*.28,cy-bh*.16],[gx+sw*.02,cy+bh*.2],[gx+sw*.3,cy-bh*.1]];
    if(P){let bi=0,bd=9;G.forEach((g,j)=>{const d=Math.hypot(g[0]-P.x,g[1]-P.y);if(d<bd){bd=d;bi=j}});G=G.map((g,j)=>j===bi?[g[0]+(P.x-g[0])*.35,g[1]+(P.y-g[1])*.35]:g)}
    if(HD){this.sv=[HD.x,HD.y];for(const b of B)if(Math.hypot((b.x-HD.x)*asp,b.y-HD.y)<.3&&(b.sortT==null||t-b.sortT>1.6)){b.sortT=t;b.tx=null}}
  }else if(state==='trazando'){this.trOn=.45;MODE='chain'}
  if(state==='reposo'){
    if(P)for(const b of B){const dx=(b.x-P.x)*asp,dy=b.y-P.y,d=Math.hypot(dx,dy);if(d<.3){const pull=Math.min(1,dt*.9*(1-d/.3));b.hx+=((P.x-x0)/bw-b.hx)*pull;b.hy+=((P.y-y0)/bh-b.hy)*pull}}
    /* viscosidad y absorción */
    for(let i=0;i<n;i++)for(let j=i+1;j<n;j++){const a=B[i],c=B[j],dx=(c.x-a.x)*asp,dy=c.y-a.y,d=Math.hypot(dx,dy),R=a.r+c.r;
      if(d>R*1.5||a.noAbs>t||c.noAbs>t)continue;const big=a.m>=c.m?a:c,sm_=big===a?c:a;
      const pull=Math.min(1,dt*.5*(1-d/(R*1.5)));
      sm_.hx+=(big.hx-sm_.hx)*pull;sm_.hy+=(big.hy-sm_.hy)*pull;sm_.dr+=(big.dr-sm_.dr)*pull;sm_.z+=(big.z-sm_.z)*pull;
      sm_.p1+=(big.p1-sm_.p1)*pull;sm_.p3+=(big.p3-sm_.p3)*pull;
      if(d<Math.max(a.r,c.r)*.85&&big.m<3.4){const dm=Math.min(sm_.m,dt*.22);sm_.m-=dm;big.m+=dm}
    }
    for(let i=0;i<n;i++){const b=B[i];
      if(b.m<.14){Object.assign(b,this.mk(ux?-.1:rnd(),ux?rnd():1.1,.45+rnd()*.5));b.x=x0+bw*b.hx;b.y=y0+bh*b.hy}
      else if(b.m>2.6&&rnd()<dt*.05){let s=B.reduce((q,c)=>c!==b&&c.m<q.m?c:q,{m:9});if(s.m<9&&s.m<.7){const dm=.5;b.m-=dm;s.m=dm;s.hx=b.hx+(rnd()-.5)*.08;s.hy=b.hy+(ux?0:-.06);s.x=b.x;s.y=b.y;s.dr=b.dr*1.3;s.vx=s.vy=0}}
    }
  }
  for(let i=0;i<n;i++){const b=B[i];
    b.hx+=ux*b.dr*dt;b.hy+=uy*b.dr*dt;
    let wrap=false;if(b.hy<-.14){b.hy+=1.28;wrap=true}if(b.hy>1.14){b.hy-=1.28;wrap=true}if(b.hx>1.14){b.hx-=1.28;wrap=true}if(b.hx<-.14){b.hx+=1.28;wrap=true}
    const visc=1/Math.sqrt(Math.max(.5,b.m));
    const fx=x0+bw*(b.hx+(.06*Math.sin(t*b.w1+b.p1)+.03*Math.sin(t*b.w2+b.p2))*visc),fy=y0+bh*(b.hy+(.05*Math.cos(t*b.w1*.8+b.p3)+.025*Math.sin(t*b.w2*1.3+b.p4))*visc);
    b.z=.5+.5*Math.sin(t*b.w3+b.p5);
    const along=ux?b.hx:1-b.hy,edge=sm(-.12,.1,along)*(1-sm(.9,1.12,along));
    const R0=.095*Math.sqrt(b.m)*rs;
    let target=[fx,fy],k=.9,rt=R0*(.7+.5*b.z),wt=(.5+.5*b.z)*edge;
    if(MODE==='disp'){const cyc=Math.floor(t/10);target=[x0+bw*(.08+.84*hsh(i*13+cyc*7)),y0+bh*(.1+.8*hsh(i*29+cyc*11+3))];k=1.1;wt=1;rt=.07*rs}
    else if(MODE==='grp'){const g=G[i%3],a=t*.4+i;target=[g[0]+b.ox*.045/asp*Math.cos(a*.2),g[1]+b.oy*.045];k=1.3+(i%4)*.15;wt=1;rt=.075*rs*(1+.08*Math.sin(t*5+i)*(pc>.8))}
    if(MODE&&MODE!=='chain'&&b.sortT!=null&&t-b.sortT<3.4){const a=t-b.sortT;wt=1;
      if(a<.7){target=[this.sv[0]+.012*Math.cos(t*7+i)/asp,this.sv[1]+.012*Math.sin(t*7+i)];k=3.2;rt=.06*rs}else{const g=G[i%3];target=[g[0]+b.ox*.04/asp,g[1]+b.oy*.04];k=2}}
    else if(MODE==='chain'){wt=1;
      if(i===0){let tg;const W_=this.wp;if(W_&&W_.length){tg=W_[0];if(Math.hypot((b.x-tg[0])*asp,b.y-tg[1])<.035)W_.shift()}
        else{tg=[gx+sw*.38*Math.sin(t*.37),cy+bh*.34*Math.sin(t*.53+1)];if(P)tg=[tg[0]*.25+P.x*.75,tg[1]*.25+P.y*.75]}
        target=tg;k=W_&&W_.length?2.2:1.8;rt=.085*rs}
      else{const q=B[i-1];target=[q.x,q.y];k=11;rt=.08*rs*Math.max(.5,1-i*.045)}}
    if(state==='educando'&&this.eduT){const T=this.eduT,q=T[(i*5+Math.floor(t*.5+i*.37))%T.length];
      target=[q[0]+.015*Math.sin(t*1.3+b.p1),q[1]+.02*Math.cos(t*1.1+b.p3)];k=2.4;wt=1;rt=.06*rs}
    if(wrap&&state==='reposo'){b.x=fx;b.y=fy;b.vx=b.vy=0}
    if(HD&&state==='reposo'){const d=Math.hypot((b.x-HD.x)*asp,b.y-HD.y);if(d<.42){target=[HD.x,HD.y];k=.5+1.6*this.ha;wt=1;b.noAbs=0;b.hx+=((HD.x-x0)/bw-b.hx)*Math.min(1,dt*1.5);b.hy+=((HD.y-y0)/bh-b.hy)*Math.min(1,dt*1.5)}}
    if(state==='educando'&&this.ha>.05&&this.hold){target=[this.hold.x+b.ox*.03/asp,this.hold.y+b.oy*.03];k=2.6;wt=1}
    /* motion natural: el objetivo no salta, se desliza con entrada y salida suaves */
    if(!(MODE==='chain'&&i>0)){if(b.tx==null||wrap){b.tx=target[0];b.ty=target[1]}const sr=Math.min(1,dt*(MODE?1.6:3));b.tx+=(target[0]-b.tx)*sr;b.ty+=(target[1]-b.ty)*sr;target=[b.tx,b.ty]}
    b.r+=(rt-b.r)*Math.min(1,dt*2);b.wt+=(wt-b.wt)*Math.min(1,dt*2);
    const ax=(target[0]-b.x)*k,ay=(target[1]-b.y)*k;
    const damp=Math.pow(MODE==='chain'&&i>0?.03:MODE?.25:.3/Math.min(1.6,Math.sqrt(b.m)),dt);
    b.vx=(b.vx+ax*dt)*damp;b.vy=(b.vy+ay*dt)*damp;
    b.x+=b.vx*dt;b.y+=b.vy*dt;
  }
};
Sim.prototype.click=function(px,py,state,asp){const B=this.b,t=this.t,[x0,y0,x1,y1]=BOX[this.fmt],bw=x1-x0,bh=y1-y0;
  if(state==='reposo'){/* como un dedo en una gota: la gota tocada se divide desde el punto del clic */
    const hit=B.filter(b=>Math.hypot((b.x-px)*asp,b.y-py)<b.r*1.35).sort((a,b)=>b.m-a.m).slice(0,2);
    for(const b of hit){const n=b.m>1.4?3:2,pm=b.m/n;let a0=Math.atan2(b.y-py,(b.x-px)*asp);if(Math.hypot((b.x-px)*asp,b.y-py)<b.r*.25)a0=rnd()*6.3;
      const donors=B.filter(d=>d!==b&&!hit.includes(d)).sort((a,b)=>a.m-b.m).slice(0,n-1);
      const parts=[b,...donors];parts.forEach((d,k)=>{const a=a0+k*2*Math.PI/parts.length,sp=.28;
        if(d!==b){d.x=b.x;d.y=b.y;d.z=b.z;d.dr=b.dr;d.hx=b.hx;d.hy=b.hy;d.r=b.r*.7;d.wt=b.wt;d.p1=b.p1;d.p3=b.p3}
        d.m=pm;d.vx=Math.cos(a)*sp/asp;d.vy=Math.sin(a)*sp;d.hx+=Math.cos(a)*.09/asp/bw;d.hy+=Math.sin(a)*.09/bh;d.tx=null;d.noAbs=t+3})}
    (this.holes=this.holes||[]).push({x:px,y:py,a:0});
    for(const b of B){if(hit.includes(b)||b.noAbs>t)continue;const dx=(b.x-px)*asp,dy=b.y-py,d=Math.hypot(dx,dy)||.001;if(d<.3){const f=.14*(1-d/.3);b.vx+=dx/d*f/asp;b.vy+=dy/d*f}}}
  else if(state==='clasificando'){/* cribar: las gotas cercanas entran al punto, se mezclan y salen cada una a su montón */
    let near=B.filter(b=>Math.hypot((b.x-px)*asp,b.y-py)<.28);if(near.length<3)near=[...B].sort((a,b)=>Math.hypot((a.x-px)*asp,a.y-py)-Math.hypot((b.x-px)*asp,b.y-py)).slice(0,4);
    this.sv=[px,py];near.forEach(b=>{b.sortT=t;b.tx=null})}
  else if(state==='trazando'){(this.wp=this.wp||[]).push([px,py]);if(this.wp.length>6)this.wp.shift()}
  else if(state==='educando'){this.t=(Math.floor(this.t/EDU_D)+1)*EDU_D+.4}};
Sim.prototype.levels=function(cols,rows,asp,state,cell,H){
  const L=new Uint8Array(cols*rows),[x0,y0,x1,y1]=BOX[this.fmt],B=this.b;
  if(!this.trail||this.trail.length!==L.length)this.trail=new Float32Array(L.length);const tr=this.trail,useTr=this.trOn||tr.some?true:false;
  const sp=B.map(b=>{const v=Math.hypot(b.vx,b.vy),s=1+Math.min(.45,v*1.8);return{x:b.x*asp,y:b.y,ux:v?b.vx/v:0,uy:v?b.vy/v:1,ra:b.r*s,rb:b.r/Math.sqrt(s),w:b.wt}}).filter(s=>s.w>.01);
  for(let r=0;r<rows;r++)for(let c=0;c<cols;c++){
    const u=(c+.5)/cols,v=(r+.5)*cell/H,X=u*asp;let f=0;
    for(const s of sp){const dx=X-s.x,dy=v-s.y,a=dx*s.ux+dy*s.uy,b=-dx*s.uy+dy*s.ux,d=(a*a)/(s.ra*s.ra)+(b*b)/(s.rb*s.rb);if(d<1){const q=1-d;f+=q*q*q*s.w}}
    const e=Math.min(sm(x0,x0+.04,u)+(x0===0),1)*Math.min(sm(x1,x1-.04,u)+(x1===1),1)*Math.min(sm(y0,y0+.05,v)+(y0===0),1)*Math.min(sm(y1,y1-.05,v)+(y1===1),1);
    if(this.holes)for(const h of this.holes){const dx=X-h.x*asp,dy=v-h.y,R=.05+.05*sm(0,.5,h.a),d=(dx*dx+dy*dy)/(R*R);if(d<1)f-=1.4*(1-d)*(1-d)*(1-sm(.5,1.6,h.a))}
    f=Math.max(0,f);f*=e;const i=r*cols+c;
    /* estela: cada celda encendida deja un rastro que se apaga en ~1 s (en todas las gotas) */
    tr[i]*=this.trOn<1?.962:.972;if(this.trOn)tr[i]=Math.max(tr[i],Math.min(f,.6)*.62*this.trOn);
    f=Math.max(f,tr[i]);
    L[i]=f<.03?0:f<.1?1:f<.22?2:f<.4?3:f<.62?4:5;
  }
  return L;
};

/* vista: un lienzo con celdas que se encienden por rampa (nunca de golpe) */
const VIEWS=[];
const LPCELL=()=>Math.max(18,Math.min(30,Math.round(innerWidth/52)));
function View(host,o){this.o=o;this.cv=document.createElement('canvas');this.cv.className='lpx';this.cv.setAttribute('aria-hidden','true');host.appendChild(this.cv);this.x=this.cv.getContext('2d');this.host=host;this.t=0;this.vis=false;
  this.sim=new Sim(o.fmt||'campo',o.n||8);if(o.fx!=null)this.sim.fx=o.fx;this.sim.rs=o.rs||1;for(let i=0;i<260;i++)this.sim.step(1/30,o.state0||'reposo',1.6);VIEWS.push(this);vio.observe(host)}
View.prototype.size=function(){const W=this.host.clientWidth,H=this.host.clientHeight;if(!W||!H)return false;const cell=Math.max(10,Math.round(this.o.cell?this.o.cell(W,H):W/30));if(W!==this.W||H!==this.H||cell!==this.cell){this.W=W;this.H=H;this.cell=cell;this.cols=Math.ceil(W/cell);this.rows=Math.ceil(H/cell);this.D=new Float32Array(this.cols*this.rows);const d=Math.min(2,devicePixelRatio||1);this.cv.width=Math.round(W*d);this.cv.height=Math.round(H*d);this.x.setTransform(d,0,0,d,0,0)}return true};
View.prototype.frame=function(dt){if(!this.size())return;this.t+=dt;const st=this.o.state(this.t),asp=this.W/this.H;if(dt)this.sim.step(dt,st,asp);const L=this.sim.levels(this.cols,this.rows,asp,st,this.cell,this.H);
  if(this.o.cap)this.o.cap(this,L);const k=dt?1-Math.exp(-dt/.14):1,D=this.D,{x,W,H,cols,rows,cell}=this;x.clearRect(0,0,W,H);
  for(let i=0;i<D.length;i++)D[i]+=(L[i]-D[i])*k;
  const T=this.t,EW=this.o.energy==null?1:this.o.energy;
  for(let r=0;r<rows;r++)for(let c=0;c<cols;c++){const l=D[r*cols+c];
    /* energía que recorre la grilla: una onda diagonal lenta que hace respirar el tamaño de cada celda */
    const e=(this.Q?1-this.Q[r*cols+c]:1)*EW*(.5+.5*Math.sin(c*.42+r*.27-T*1.1+Math.sin(T*.23+r*.15)*1.6));
    const lv=Math.min(l,5)/5,f=.4+.22*e+.38*Math.min(1,lv*1.25),s=cell*.9*Math.min(1,f);
    x.fillStyle=l<.05?mixc(e*.55):mixc(Math.max(l,e*.55));x.beginPath();x.roundRect(c*cell+(cell-s)/2,r*cell+(cell-s)/2,s,s,s*.22);x.fill()}};
const vio=new IntersectionObserver(es=>es.forEach(e=>{const v=VIEWS.find(v=>v.host===e.target);if(v){v.vis=e.isIntersecting;if(v.vis&&RM)v.frame(0)}}),{rootMargin:'100px'});

/* --- portada: el fondo pasa solo de reposo a clasificando, a trazando y vuelve a reposo --- */
const cover=document.querySelector('.cover');
if(cover){const host=document.createElement('div');host.className='lpcov';cover.prepend(host);
  const SEQ=[['reposo',10],['clasificando',10],['trazando',10]],TOT=30;
  const v=new View(host,{fmt:'campo',n:9,fx:.74,cell:()=>LPCELL(),state:t=>{let m=t%TOT;for(const s of SEQ){if(m<s[1])return s[0];m-=s[1]}return 'reposo'}});
  cover.addEventListener('pointermove',e=>{const r=host.getBoundingClientRect();v.sim.ptr={x:(e.clientX-r.left)/r.width,y:(e.clientY-r.top)/r.height}});cover.addEventListener('pointerleave',()=>v.sim.ptr=null)}

/* --- aperturas: cada capítulo tiene su movimiento --- */
const OPST={resumen:'reposo',c1:'clasificando',c2:'trazando',dg:'clasificando',c3:'reposo',c4:'clasificando',c5:'trazando',c6:'reposo',c7:'reposo',anexos:'reposo'};
document.querySelectorAll('.chapter').forEach(ch=>{const g=ch.querySelector('.opener .pxgrid');if(!g)return;const st=OPST[ch.id]||'reposo';new View(g,{fmt:'campo',n:6,rs:1.15,cell:()=>LPCELL(),state0:st,state:()=>st})});

/* --- sello de cada figura y coreografía según su movimiento --- */
const FIGMAP=[
 ['figure.why','trazando','ol>li'],['figure.gapbar','educando','.gb-bar'],['div.stats','clasificando','.stat'],['figure.diamond2','trazando','svg g.half, svg g.pin, .dd2>*'],
 ['figure.tline','trazando','ol>li'],['figure.actors','clasificando','g.an, g.core'],['figure.swot','clasificando','.sw'],['figure.niner','trazando','li.n9-r'],
 ['div.refpairs','reposo','article.rpair'],['aside.b2b','reposo',':scope>*'],['figure.flowsol:not(.payflow)','trazando','svg'],['div.screens','reposo','figure.shot'],
 ['figure.sysarq','trazando',':scope>div, :scope>ul'],['figure.trace7','trazando','svg g.trs'],['figure.dmodel','clasificando','ul>li'],['figure.uflow','trazando','svg g.n, svg path.ed'],
 ['figure.navmap','trazando','.nm-root, .nm-bus, .nm-cols>*, .nm-acc'],['div.cycles','reposo','.cycle'],['div.dark-block','clasificando','.kpis>*, .rank>*, .split>*'],['figure.ix','trazando','.ix-seg'],
 ['figure.payflow','trazando','svg'],['figure.bmc2','clasificando','.bc'],['figure.gantt','trazando','.gt-row'],['div.ax-grid','reposo','.ax-card']];
const NAME={reposo:'Reposo',clasificando:'Clasificando',trazando:'Trazando',educando:'Educando'};
const MARKS=[];
function mark(cap,st){const m=document.createElement('span');m.className='lpm';m.title=NAME[st];m.setAttribute('aria-hidden','true');const cv=document.createElement('canvas');m.appendChild(cv);cap.prepend(m);MARKS.push({cv,st,x:cv.getContext('2d'),D:new Float32Array(24),t:hsh(MARKS.length)*9})}
function markLv(st,t,i){const c=i%8,r=Math.floor(i/8);
  if(st==='trazando'){const h=(t*5)%11-1.5;const d=h-c;return r===1?(d>=0&&d<4?5-d*1.2:1):(Math.abs(d)<.6?3:0)}
  if(st==='clasificando'){const ph=(t%6)/6,grp=ph>.4;const lit=hsh(i*7+Math.floor(t/6))>.55;if(!grp)return lit?4:1;return (c<3||c>4)&&(c<3?r>0:r<2)?(c<3?4:5):1}
  if(st==='educando'){const f=sm(0,3,t%5)*3;return (2-r)<f?(4+((c+r+Math.floor(t*2))%3===0)):1}
  const cx=3.5+2*Math.sin(t*.5),cy=1+.6*Math.sin(t*.8),d=Math.hypot(c-cx,(r-cy)*1.4);return d<1.2?5:d<2.2?3:d<3?1:0}
function drawMarks(dt){for(const m of MARKS){if(!m.on)continue;m.t+=dt;const k=dt?1-Math.exp(-dt/.14):1,x=m.x,cell=6,d=Math.min(2,devicePixelRatio||1);if(m.cv.width!==48*d){m.cv.width=48*d;m.cv.height=18*d;x.setTransform(d,0,0,d,0,0)}x.clearRect(0,0,48,18);
  for(let i=0;i<24;i++){m.D[i]+=(markLv(m.st,m.t,i)-m.D[i])*k;const l=m.D[i],s=cell*.86*(l<.05?.7:(.7+.3*Math.min(l,5)/5));x.fillStyle=l<.05?"rgba(25,185,154,.16)":mixc(l);x.beginPath();x.roundRect((i%8)*cell+(cell-s)/2,Math.floor(i/8)*cell+(cell-s)/2,s,s,s*.2);x.fill()}}}
const mio=new IntersectionObserver(es=>es.forEach(e=>{const m=MARKS.find(m=>m.cv===e.target);if(m){m.on=e.isIntersecting;if(m.on&&RM)drawMarks(0)}}));

/* la coreografía: los elementos se encienden (luminancia + opacidad), nunca aparecen de golpe */
const PRE='lp-pre';
function play(root,st,items){const n=items.length;items.forEach((el,i)=>{let kf,delay,dur;
    if(st==='trazando'){delay=i*Math.min(160,1400/n);dur=700;kf=[{opacity:0,filter:'brightness(.25) saturate(.4)'},{opacity:.85,filter:'brightness(1.35)',offset:.55},{opacity:1,filter:'none'}]}
    else if(st==='clasificando'){const a=hsh(i*3.7)*6.283,r=10+hsh(i*5.1)*14;delay=180+hsh(i*9.3)*520;dur=900;kf=[{opacity:0,transform:`translate(${Math.cos(a)*r}px,${Math.sin(a)*r}px)`,filter:'brightness(.3)'},{opacity:1,transform:'none',filter:'none'}]}
    else if(st==='educando'){delay=0;dur=1500;kf=[{clipPath:'inset(0 100% 0 0)',filter:'brightness(.4)'},{clipPath:'inset(0 0 0 0)',filter:'none'}]}
    else{delay=i*120;dur=1100;kf=[{opacity:0,transform:'translateY(14px)',filter:'brightness(.4)'},{opacity:1,transform:'none',filter:'none'}]}
    el.classList.remove(PRE);if(!RM)el.animate(kf,{duration:dur,delay,easing:'cubic-bezier(.33,0,.2,1)',fill:'backwards'})})}
const fio=new IntersectionObserver(es=>es.forEach(e=>{if(!e.isIntersecting)return;const f=e.target;fio.unobserve(f);play(f,f._lpst,f._lpit)}),{threshold:.18});
FIGMAP.forEach(([sel,st,isel])=>document.querySelectorAll('.prose '+sel).forEach(f=>{const items=[...f.querySelectorAll(isel)];if(!items.length)return;
  items.forEach(el=>{el.classList.remove('rv');el.classList.add(PRE)});f._lpst=st;f._lpit=items;fio.observe(f);
  const cap=f.querySelector(':scope>figcaption.cap, :scope>.cap, :scope>p.cap')||f.parentElement.querySelector(':scope>figcaption.cap');if(cap&&!cap.querySelector('.lpm'))mark(cap,st);else if(!cap){}}));
document.querySelectorAll('.lpm canvas').forEach(c=>mio.observe(c));
addEventListener('beforeprint',()=>document.querySelectorAll('.'+PRE).forEach(e=>e.classList.remove(PRE)));


/* --- sellos de evidencia: 3 celdas, cuantas más encendidas, más respaldo --- */
const chipIO=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.remove('lp-q');chipIO.unobserve(e.target)}}),{threshold:.6});
if(!RM)document.querySelectorAll('.chip').forEach(c=>{c.classList.add('lp-q');chipIO.observe(c)});

/* --- cifras clave: grilla 10×10 que se enciende hasta el valor --- */
function pval(t){t=t.replace(/\s/g,'');let m=t.match(/^(\d+)de(\d+)$/);if(m)return[+m[1]/+m[2]*100,null];m=t.match(/^([\d,]+)→([\d,]+)%$/);if(m)return[parseFloat(m[1].replace(',','.')),parseFloat(m[2].replace(',','.'))];m=t.match(/^([\d,]+)%$/);if(m)return[parseFloat(m[1].replace(',','.')),null];return null}
const NS='http://www.w3.org/2000/svg';
document.querySelectorAll('.stat>b').forEach(b=>{const v=pval(b.textContent);if(!v)return;const [a,goal]=v;const sv=document.createElementNS(NS,'svg');sv.setAttribute('viewBox','0 0 64 64');sv.setAttribute('class','lpw');sv.setAttribute('aria-hidden','true');
  for(let i=0;i<100;i++){const r=9-Math.floor(i/10),c=i%10;const q=document.createElementNS(NS,'rect');q.setAttribute('x',c*6.5);q.setAttribute('y',r*6.5);q.setAttribute('width',5);q.setAttribute('height',5);q.setAttribute('rx',1);
    const f=Math.max(0,Math.min(1,a-i));q.setAttribute('class',f>=1?'w5':f>0?'w3':(goal&&i<goal?'wg':'w0'));q.style.setProperty('--d',(i*.012)+'s');sv.appendChild(q)}
  const w=document.createElement('span');w.className='lpwrap';b.parentNode.insertBefore(w,b);w.appendChild(b);w.appendChild(sv);if(!RM){sv.classList.add('lp-q');chipIO.observe(sv)}});

/* --- barra de lectura en celdas: ya no es una línea con brillo --- */

/* --- «Oportunidad de diseño»: fondo tenue en reposo --- */
document.querySelectorAll('.opp').forEach(o=>{const h=document.createElement('div');h.className='lpopp';o.prepend(h);new View(h,{fmt:'campo',n:4,cell:()=>Math.max(10,LPCELL()*.5),energy:.8,state:()=>'reposo'})});

/* --- cierre de Conclusiones: educando, el líquido llena el símbolo de reciclaje --- */
const ISOB=new Path2D('M19.8022 0H28.0532C30.2534 0 31.3535 1.10012 31.3535 3.30037V6.60074C31.3535 8.80099 30.2534 9.90111 28.0532 9.90111H20.6273C18.9771 9.90111 18.152 10.7262 18.152 12.3764V13.2015C18.152 14.8517 17.327 15.6768 15.6768 15.6768H13.2015C11.5513 15.6768 10.7262 16.5019 10.7262 18.152V29.7033C10.7262 31.3535 11.5513 32.1786 13.2015 32.1786H15.6768C17.327 32.1786 18.152 33.0037 18.152 34.6539V35.479C18.152 37.1292 18.9771 37.9543 20.6273 37.9543H29.7033C31.3535 37.9543 32.1786 37.1292 32.1786 35.479V34.6539C32.1786 33.0037 33.0037 32.1786 34.6539 32.1786H35.479C37.1292 32.1786 37.9543 31.3535 37.9543 29.7033V27.2281C37.9543 25.0278 39.0544 23.9277 41.2546 23.9277H44.555C46.7553 23.9277 47.8554 25.0278 47.8554 27.2281V33.8288C47.8554 36.0291 46.7553 37.1292 44.555 37.1292H43.7299C42.0797 37.1292 41.2546 37.9543 41.2546 39.6045V41.2546C41.2546 43.4549 40.1545 44.555 37.9543 44.555H36.3041C34.6539 44.555 33.8288 45.1051 33.8288 46.2052C33.8288 47.3053 32.7287 47.8554 30.5284 47.8554H18.152C15.9518 47.8554 14.8517 47.0303 14.8517 45.3801V44.555C14.8517 42.9048 14.0266 42.0797 12.3764 42.0797H9.90111C7.70087 42.0797 6.60074 40.9796 6.60074 38.7794V37.1292C6.60074 35.479 5.77565 34.6539 4.12546 34.6539H3.30037C1.10012 34.6539 0 33.5538 0 31.3535V16.5019C0 14.3016 1.10012 13.2015 3.30037 13.2015H4.12546C5.77565 13.2015 6.60074 12.3764 6.60074 10.7262V9.07602C6.60074 6.87577 7.70087 5.77565 9.90111 5.77565H12.3764C14.0266 5.77565 14.8517 4.95056 14.8517 3.30037C14.8517 1.10012 16.5019 0 19.8022 0Z'),ISOD=['M40.0171 2.47528H36.7167C35.5775 2.47528 34.654 3.3988 34.654 4.53802V7.83839C34.654 8.9776 35.5775 9.90112 36.7167 9.90112H40.0171C41.1563 9.90112 42.0798 8.9776 42.0798 7.83839V4.53802C42.0798 3.3988 41.1563 2.47528 40.0171 2.47528Z', 'M48.268 9.07604H46.6179C45.9343 9.07604 45.3802 9.63015 45.3802 10.3137V11.9639C45.3802 12.6474 45.9343 13.2015 46.6179 13.2015H48.268C48.9516 13.2015 49.5057 12.6474 49.5057 11.9639V10.3137C49.5057 9.63015 48.9516 9.07604 48.268 9.07604Z'].map(d=>new Path2D(d));
/* símbolo de reciclaje dibujado para la grilla: tres flechas en triángulo, con punta ancha para que se lean como flechas */
function recyDraw(o,S){const cx=S/2,cy=S*.57,R=S*.47,V=[0,1,2].map(i=>{const a=-Math.PI/2+i*2*Math.PI/3;return[cx+R*Math.cos(a),cy+R*Math.sin(a)]}),w=S*.13,hw=S*.31;
  for(let i=0;i<3;i++){const A=V[i],B=V[(i+1)%3],dx=B[0]-A[0],dy=B[1]-A[1],L=Math.hypot(dx,dy),nx=-dy/L,ny=dx/L,P=(t,k)=>[A[0]+dx*t+nx*k,A[1]+dy*t+ny*k];
    const pts=[P(.13,-w/2),P(.6,-w/2),P(.6,-hw/2),P(.87,0),P(.6,hw/2),P(.6,w/2),P(.13,w/2)];o.beginPath();o.moveTo(...pts[0]);pts.slice(1).forEach(q=>o.lineTo(...q));o.closePath();o.fill()}}
/* rasteriza una forma a N×N celdas: celda encendida si la forma cubre más de la mitad */
function smask(k,N){const S=8,oc=document.createElement('canvas');oc.width=oc.height=N*S;const o=oc.getContext('2d');
  if(k==='recy')recyDraw(o,N*S);else{const sc=N*S/49.6;o.scale(sc,sc);o.translate(0,(49.6-47.9)/2);o.fill(ISOB);ISOD.forEach(d=>o.fill(d))}
  const id=o.getImageData(0,0,N*S,N*S).data,m=new Uint8Array(N*N);
  for(let r=0;r<N;r++)for(let c=0;c<N;c++){let on=0;for(let y=0;y<S;y++)for(let x=0;x<S;x++)if(id[((r*S+y)*N*S+c*S+x)*4+3]>127)on++;m[r*N+c]=on/(S*S)>.45?1:0}return m}
const c6=document.querySelector('#c6');
if(c6){const box=document.createElement('div');box.className='lpclose';box.setAttribute('aria-hidden','true');box.innerHTML='<div class="lpc-cv"></div><div class="op-in"><span class="eyebrow">Cierre</span><span class="lpc-t">clasificar · trazar · educar</span></div>';c6.after(box);
  /* las gotas que flotan alrededor se acercan y el líquido llena la forma desde donde están: primero el símbolo de reciclaje, después el isotipo.
     La forma queda sólida; alrededor, un halo que sigue su contorno (no un cuadro) baja la energía para que se recorte limpia. */
  const SH=['recy','iso'],SEG=10,MC={},HC={};
  function halo(MK,N){const H=new Uint8Array((N+4)*(N+4));for(let r=-2;r<N+2;r++)for(let c=-2;c<N+2;c++){let d=9;if(r>=0&&c>=0&&r<N&&c<N&&MK[r*N+c])d=0;else for(let y=-2;y<=2;y++)for(let x=-2;x<=2;x++){const rr=r+y,cc=c+x;if(rr>=0&&cc>=0&&rr<N&&cc<N&&MK[rr*N+cc])d=Math.min(d,Math.max(Math.abs(x),Math.abs(y)))}H[(r+2)*(N+4)+c+2]=d}return H}
  const ease=x=>x<=0?0:x>=1?1:x*x*(3-2*x);
  new View(box.querySelector('.lpc-cv'),{fmt:'campo',n:6,fx:.6,energy:.7,cell:(W,H)=>Math.max(12,Math.min(LPCELL(),Math.floor((W<700?W:H)/36))),state:()=>'reposo',cap:(v,L)=>{
    const P=v.W<700,N=P?Math.min(v.cols-2,Math.floor(v.rows*.55)):Math.min(v.rows-4,Math.floor(v.cols*.42));
    const k=SH[Math.floor(v.t/SEG)%SH.length],t=v.t%SEG,key=k+N;if(!MC[key]){MC[key]=smask(k,N);HC[key]=halo(MC[key],N)}const MK=MC[key],HM=HC[key];
    const ox=P?Math.floor((v.cols-N)/2):Math.min(v.cols-N-1,Math.max(0,Math.round(v.cols*.72-N/2))),oy=P?2:Math.floor((v.rows-N)/2);
    /* al empezar cada forma, las dos gotas más cercanas reciben su casa dentro de la forma y flotan hacia ella; el líquido se expande desde ellas */
    const seg=Math.floor(v.t/SEG);
    if(v.seg!==seg){v.seg=seg;const cxn=(ox+N/2)/v.cols,cyn=(oy+N/2)/v.rows;
      const ord=v.sim.b.map((b,j)=>[Math.hypot((b.x-cxn)*v.cols,(b.y-cyn)*v.rows),j]).sort((a,b)=>a[0]-b[0]).slice(0,2).map(q=>q[1]);
      const tg=k==='recy'?[[.3,.62],[.7,.62]]:[[.22,.5],[.6,.82]];
      v.seeds=ord.map((j,q)=>{const b=v.sim.b[j];b.hx=(ox+N*tg[q][0])/v.cols;b.hy=(oy+N*tg[q][1])/v.rows;return j})}
    const R=N*1.15*(t<4.4?ease((t-1.6)/2.8):t<8.6?1:1-ease((t-8.6)/1.2));
    if(!v.Q||v.Q.length!==L.length)v.Q=new Float32Array(L.length);const Q=v.Q;Q.fill(0);if(R<=0)return;
    const drops=(v.seeds||[]).map(j=>{const b=v.sim.b[j];return[b.x*v.cols,b.y*v.rows]});
    const hs=Math.min(1,R/(N*.6));
    for(let r=-2;r<N+2;r++)for(let c=-2;c<N+2;c++){const rr=oy+r,cc=ox+c;if(rr<0||cc<0||rr>=v.rows||cc>=v.cols)continue;const d=HM[(r+2)*(N+4)+c+2],i=rr*v.cols+cc;
      if(d===0){let m=1e9;for(const q of drops){const e=Math.hypot(q[0]-cc,q[1]-rr);if(e<m)m=e}
        if(m<=R){Q[i]=1;L[i]=4.75+.25*Math.sin(t*1.4-r*.3+c*.1)}else Q[i]=.6*hs}
      else if(d===1){Q[i]=.9*hs;L[i]*=1-.75*hs}else if(d===2){Q[i]=.45*hs;L[i]*=1-.4*hs}}}})}

let last=0;function loop(n){const dt=Math.min(.05,(n-last)/1000||0);last=n;if(!RM){for(const v of VIEWS)if(v.vis)v.frame(dt);drawMarks(dt)}requestAnimationFrame(loop)}requestAnimationFrame(loop);
if(RM){VIEWS.forEach(v=>v.frame(0));drawMarks(0)}
}
