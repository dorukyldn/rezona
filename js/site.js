{
const root=document.documentElement,bt={tr:document.getElementById('l-tr'),en:document.getElementById('l-en')};
const set=l=>{root.dataset.lang=l;root.lang=l;for(const k in bt)if(bt[k])bt[k].setAttribute('aria-pressed',k===l);try{localStorage.setItem('rz-lang',l)}catch(e){}document.dispatchEvent(new Event('rz-lang'))};
let s0='tr';try{s0=localStorage.getItem('rz-lang')||((navigator.language||'').startsWith('tr')?'tr':'en')}catch(e){}
set(s0);
if(bt.tr)bt.tr.addEventListener('click',()=>set('tr'));if(bt.en)bt.en.addEventListener('click',()=>set('en'));
}
