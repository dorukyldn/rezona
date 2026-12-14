{
const $=id=>document.getElementById(id),num=id=>parseFloat($(id).value);
const en=()=>document.documentElement.dataset.lang==='en';
const fmt=(v,u)=>{const a=Math.abs(v);const p=[[1e-12,'p'],[1e-9,'n'],[1e-6,'µ'],[1e-3,'m'],[1,'']];let s='',d=1;for(const[q,k]of p)if(a>=q){s=k;d=q}return (v/d).toPrecision(3)+' '+s+u};
const el=(X,w)=>X>0?{k:'L',v:fmt(X/w,'H')}:{k:'C',v:fmt(-1/(w*X),'F')};
const elB=(B,w)=>B>0?{k:'C',v:fmt(B/w,'F')}:{k:'L',v:fmt(-1/(w*B),'H')};
/* Smith grid */
const ns='http://www.w3.org/2000/svg',g=$('msm-g');
if(g){const R=100;const c=(t,a,p)=>{const e=document.createElementNS(ns,t);for(const k in a)e.setAttribute(k,a[k]);(p||g).appendChild(e);return e};
[0.2,0.5,1,2,5].forEach(r=>c('circle',{cx:R*r/(1+r),cy:0,r:R/(1+r)}));c('line',{x1:-R,y1:0,x2:R,y2:0});
const cp=document.createElementNS(ns,'clipPath');cp.id='mc';c('circle',{r:R},cp);g.appendChild(cp);const xg=c('g',{'clip-path':'url(#mc)'});
[0.2,0.5,1,2,5].forEach(x=>[1,-1].forEach(s=>c('circle',{cx:R,cy:-s*R/x,r:R/x},xg)));}
function match(){
 const RL=num('m-r'),XL=num('m-x'),Z0=num('m-z0'),f=num('m-f')*1e6,w=2*Math.PI*f,out=$('m-out');
 if(!(RL>0&&Z0>0&&f>0)){out.innerHTML='';return}
 const zr=RL/Z0,zx=XL/Z0,d=(zr+1)**2+zx**2,gr=((zr*zr+zx*zx-1)/d),gi=(2*zx/d);
 const p=$('msm-p');p.setAttribute('cx',(100*gr).toFixed(1));p.setAttribute('cy',(-100*gi).toFixed(1));
 const G=Math.hypot(gr,gi),sols=[];
 if(RL>Z0){const q=Math.sqrt(RL/Z0)*Math.sqrt(RL*RL+XL*XL-Z0*RL);
  for(const s of[1,-1]){const B=(XL+s*q)/(RL*RL+XL*XL),X=1/B+XL*Z0/RL-Z0/(B*RL);sols.push({a:elB(B,w),b:el(X,w),t:en()?'shunt at load, series at source':'yükte paralel, kaynakta seri'})}}
 else{const q=Math.sqrt(RL*(Z0-RL));for(const s of[1,-1]){const X=s*q-XL,B=s*Math.sqrt((Z0-RL)/RL)/Z0;sols.push({a:el(X,w),b:elB(B,w),t:en()?'series at load, shunt at source':'yükte seri, kaynakta paralel'})}}
 const ser=en()?'series':'seri',sh=en()?'shunt':'paralel';
 out.innerHTML=`<div><span>|Γ|, VSWR</span><b>${G.toFixed(3)} · ${((1+G)/(1-G)).toFixed(2)}</b><small>RL = ${(-20*Math.log10(G)).toFixed(2)} dB</small></div>`+
 sols.map((s,i)=>{const l1=RL>Z0?sh:ser,l2=RL>Z0?ser:sh;return `<div><span>${en()?'Solution':'Çözüm'} ${i+1}</span><b>${s.a.k} ${s.a.v} · ${s.b.k} ${s.b.v}</b><small>${s.a.k} ${l1}, ${s.b.k} ${l2} (${s.t})</small></div>`}).join('');
}
['m-r','m-x','m-z0','m-f'].forEach(i=>$(i).addEventListener('input',match));
/* cascade */
const body=$('c-body');
function row(n,gdb,nf,oip){const tr=document.createElement('tr');tr.innerHTML=`<td><input value="${n}" aria-label="name"></td><td><input type="number" step="any" value="${gdb}" aria-label="gain"></td><td><input type="number" step="any" value="${nf}" aria-label="NF"></td><td><input type="number" step="any" value="${oip}" aria-label="OIP3"></td><td><button type="button" aria-label="remove">×</button></td>`;
 tr.querySelector('button').addEventListener('click',()=>{tr.remove();cas()});tr.querySelectorAll('input').forEach(i=>i.addEventListener('input',cas));body.appendChild(tr)}
function ex(){body.innerHTML='';[['Filtre / Filter',-1.5,1.5,''],['LNA',18,0.9,30],['Mikser / Mixer',-7,8,20],['IF amp',20,3,35]].forEach(r=>row(...r));cas()}
function cas(){
 const rs=[...body.rows].map(r=>{const v=[...r.querySelectorAll('input')].map(i=>i.value);return{g:parseFloat(v[1])||0,nf:parseFloat(v[2])||0,o:v[3]===''?NaN:parseFloat(v[3])}});
 let G=1,F=1,inv=0;const gl=rs.map(r=>10**(r.g/10));
 rs.forEach((r,i)=>{const f=10**(r.nf/10);F+= i===0?f-1:(f-1)/G;G*=gl[i]});
 let after=1;for(let i=rs.length-1;i>=0;i--){if(!isNaN(rs[i].o))inv+=1/(10**(rs[i].o/10)*after);after*=gl[i]}
 const Gdb=10*Math.log10(G),NF=10*Math.log10(F),O=inv>0?-10*Math.log10(inv):Infinity;
 $('c-out').innerHTML=rs.length?`<div><span>${en()?'Total gain':'Toplam kazanç'}</span><b>${Gdb.toFixed(2)} dB</b></div><div><span>${en()?'Total NF':'Toplam NF'}</span><b>${NF.toFixed(2)} dB</b></div><div><span>OIP3 · IIP3</span><b>${isFinite(O)?O.toFixed(1)+' · '+(O-Gdb).toFixed(1)+' dBm':'—'}</b></div>`:'';
}
$('c-add').addEventListener('click',()=>{row(en()?'Stage':'Kademe',10,2,30);cas()});$('c-ex').addEventListener('click',ex);ex();
/* microstrip (Hammerstad) */
function ms(er,h,W){const u=W/h;let ee=(er+1)/2+(er-1)/2*(1+12/u)**-0.5;if(u<1)ee+=(er-1)/2*0.04*(1-u)**2;
 const z=u<=1?60/Math.sqrt(ee)*Math.log(8/u+u/4):120*Math.PI/(Math.sqrt(ee)*(u+1.393+0.667*Math.log(u+1.444)));return{z,ee}}
function strip(){const er=num('s-er'),h=num('s-h'),W=num('s-w'),f=num('s-f')*1e9,zt=num('s-z');if(!(er>=1&&h>0&&W>0)){$('s-out').innerHTML='';return}
 const a=ms(er,h,W);let lo=h*0.01,hi=h*30;for(let k=0;k<80;k++){const m=Math.sqrt(lo*hi);if(ms(er,h,m).z>zt)lo=m;else hi=m}
 const Ws=Math.sqrt(lo*hi),es=ms(er,h,Ws).ee,lq=f>0?3e8/(f*Math.sqrt(a.ee))/4*1e3:NaN;
 $('s-out').innerHTML=`<div><span>Z0 (W = ${W} mm)</span><b>${a.z.toFixed(2)} Ω</b><small>ε<sub>eff</sub> = ${a.ee.toFixed(3)}</small></div><div><span>${en()?'Width for':'Genişlik,'} ${zt} Ω</span><b>${Ws.toFixed(3)} mm</b><small>ε<sub>eff</sub> = ${es.toFixed(3)}</small></div><div><span>λ<sub>g</sub>/4 @ ${num('s-f')} GHz</span><b>${lq.toFixed(3)} mm</b><small>${en()?'for W above':'üstteki W için'}</small></div>`}
['s-er','s-h','s-w','s-f','s-z'].forEach(i=>$(i).addEventListener('input',strip));
const all=()=>{match();cas();strip()};document.addEventListener('rz-lang',all);all();
}
