{
const $=(s,e=document)=>e.querySelector(s),$$=(s,e=document)=>[...e.querySelectorAll(s)];
const root=document.documentElement.dataset.root,{products:C,free:FREE,fee:FEE,wa:WA}=window.SHOP;
const inr=n=>'₹'+n.toLocaleString('en-IN'),KEY='silao-cart';
let cart=[];
try{cart=JSON.parse(localStorage.getItem(KEY))||[]}catch{}
if(!Array.isArray(cart))cart=[];
cart=cart.filter(l=>l&&C[l.p]?.sizes[l.s]&&Number.isInteger(l.q)&&l.q>0&&l.q<100);
const sub=()=>cart.reduce((t,l)=>t+C[l.p].sizes[l.s][1]*l.q,0);
const known=FEE!=null,ship=()=>!known||!cart.length||(FREE&&sub()>=FREE)?0:FEE;
const lines=()=>cart.map((l,i)=>`<div class="line"><img src="${root}assets/img/${l.p}.svg" alt="" width="76" height="76"><div><b>${C[l.p].name}</b><small>${C[l.p].sizes[l.s][0]}</small><span class="qty"><button data-i="${i}" data-d="-1" aria-label="Remove one ${C[l.p].name}">−</button><output>${l.q}</output><button data-i="${i}" data-d="1" aria-label="Add one ${C[l.p].name}">+</button></span></div><b>${inr(C[l.p].sizes[l.s][1]*l.q)}</b></div>`).join('');
const totals=()=>`<dl><dt>Subtotal</dt><dd>${inr(sub())}</dd><dt>Delivery</dt><dd>${!known?'Confirmed on WhatsApp':ship()?inr(ship()):'Free'}</dd><dt class="t">${known?'Total':'Total before delivery'}</dt><dd class="t">${inr(sub()+ship())}</dd></dl>`;
function draw(){
  try{localStorage.setItem(KEY,JSON.stringify(cart))}catch{}
  $$('.count').forEach(e=>e.textContent=cart.reduce((t,l)=>t+l.q,0));
  const left=FREE-sub();
  $('#cart-body').innerHTML=cart.length?`${!(known&&FREE)?'':`<p style="margin:12px 0 0">${left>0?`Add ${inr(left)} more for free delivery`:'You have free delivery'}</p><div class="bar"><i style="width:${Math.min(100,sub()/FREE*100)}%"></i></div>`}<div class="lines">${lines()}</div>${totals().replace('<dl>','<dl class="cdl">')}<a class="btn" href="${root}checkout/">Go to checkout</a>`:`<p style="margin-top:24px">Your cart is empty.</p><a class="btn" href="${root}shop/">Shop khaja</a>`;
  const co=$('#co-sum');
  if(co){co.innerHTML=`<h2>Your order</h2>${cart.length?lines()+totals():`<p>Your cart is empty.</p><a class="btn" href="${root}shop/">Shop khaja</a>`}`;$('#co-btn').disabled=!cart.length}
}
function send(text,el,order){
  const u=`https://wa.me/${WA}?text=${encodeURIComponent(text)}`;
  window.open(u,'_blank','noopener');
  el.textContent='WhatsApp should now be open. Press send there to finish. ';
  const a=document.createElement('a');a.href=u;a.target='_blank';a.rel='noopener';a.textContent='Open WhatsApp again';el.append(a);
  if(order){const b=document.createElement('button');b.type='button';b.className='btn o';b.style.cssText='display:flex;margin-top:12px';b.textContent='I have sent it, clear my cart';b.onclick=()=>{cart=[];draw();el.textContent='Thank you. We will reply to you on WhatsApp.';el.focus()};el.append(b)}
}
const dlg=$('#cart');
function add(p,s,q){const l=cart.find(l=>l.p===p&&l.s===s);l?l.q=Math.min(99,l.q+q):cart.push({p,s,q});draw();if(!dlg.open)dlg.showModal()}
document.addEventListener('click',e=>{
  const t=e.target.closest('button');
  if(e.target===dlg)return dlg.close();
  if(!t)return;
  if(t.dataset.add)add(t.dataset.add,0,1);
  if(t.dataset.d){const i=+t.dataset.i,d=t.dataset.d,box=t.closest('dialog,#co-sum');cart[i].q=Math.min(99,cart[i].q+ +d);if(cart[i].q<1)cart.splice(i,1);draw();($(`[data-i="${i}"][data-d="${d}"]`,box)||$('a,button',box))?.focus()}
  if(t.matches('.cartb'))dlg.showModal();
  if(t.matches('.x'))dlg.close();
  if(t.matches('.menu')){const o=$('#nav').classList.toggle('open');t.setAttribute('aria-expanded',o)}
});
document.addEventListener('keydown',e=>{if(e.key==='Escape'&&$('#nav').classList.contains('open')){$('#nav').classList.remove('open');$('.menu').setAttribute('aria-expanded',false);$('.menu').focus()}});
const pd=$('#buy');
if(pd){
  const p=pd.dataset.p;let q=1;
  const size=()=>+$('[name=size]:checked',pd).value;
  const show=()=>{$$('.now').forEach(e=>e.textContent=inr(C[p].sizes[size()][1]*q));$('#q').textContent=q};
  pd.addEventListener('change',show);
  $('#less').onclick=()=>{q=Math.max(1,q-1);show()};$('#more').onclick=()=>{q=Math.min(99,q+1);show()};
  pd.addEventListener('submit',e=>{e.preventDefault();add(p,size(),q)});
  $$('[data-now]').forEach(b=>b.onclick=()=>{const s=size(),l=cart.find(l=>l.p===p&&l.s===s);l?l.q=q:cart.push({p,s,q});draw();location.href=root+'checkout/'});
  $('#pinf').addEventListener('submit',e=>{e.preventDefault();const v=$('#pin').value.trim(),o=$('#pino');
    if(!/^[1-9]\d{5}$/.test(v)){o.textContent='Enter a 6-digit PIN code.';return}
    send(`Hello! Do you deliver ${C[p].name} to PIN code ${v}? What would delivery cost and how long would it take?`,o)});
}
const chips=$$('.chip');
if(chips.length){
  const g=$('#all'),cards=$$('.card',g);
  chips.forEach(c=>c.onclick=()=>{chips.forEach(x=>x.setAttribute('aria-pressed',x===c));let n=0;cards.forEach(k=>{k.hidden=c.dataset.t!=='All'&&k.dataset.t!==c.dataset.t;k.style.display=k.hidden?'none':'';n+=!k.hidden});$('#n').textContent=n+(n===1?' product':' products')});
  $('#sort').onchange=e=>{const v=e.target.value;[...cards].sort((a,b)=>v==='low'?a.dataset.p-b.dataset.p:v==='high'?b.dataset.p-a.dataset.p:0).forEach(c=>g.append(c))};
}
$$('form.wa').forEach(f=>f.addEventListener('submit',e=>{
  e.preventDefault();
  const co=f.id==='co';if(co&&!cart.length)return;
  const out=[`*${f.dataset.head}*`,''];
  if(co){cart.forEach(l=>{const [n,p]=C[l.p].sizes[l.s];out.push(`${l.q} x ${C[l.p].name} (${n}) = ${inr(p*l.q)}`)});out.push(known?`Delivery: ${ship()?inr(ship()):'Free'}`:'Delivery: please confirm',`${known?'Total':'Total before delivery'}: ${inr(sub()+ship())}`,'')}
  $$('input,select,textarea',f).forEach(i=>{const v=i.value.trim();if(v)out.push(`${i.labels[0].firstChild.textContent.replace(' (optional)','')}: ${v}`)});
  const m=$('.msg',f);m.hidden=false;send(out.join('\n'),m,co);m.focus();
}));
draw();
}
