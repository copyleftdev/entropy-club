async function start() {
 const params = new URLSearchParams(location.search);
 const seed = params.get('s') ?? crypto.randomUUID();
 const rev = params.get('r') ?? '0';
 if (!/^[A-Za-z0-9_-]{1,64}$/.test(seed) || !/^[012]$/.test(rev)) throw Error();
 const d = new Uint8Array(await crypto.subtle.digest('SHA-256',new TextEncoder().encode('hard1:'+seed)));
 const count = 4+d[0]%4, first = d[1]%count, second = (first+1+d[2]%(count-1))%count;
 const names = ['Moss','Ink','Chalk','Rust','Mist','Clay','Ochre'];
 const code = i => 'Q'+(10+(d[5]+17*i)%89);
 const finish = i => i===first || i===second ? names[0] : names[1+i%6];
 const product = ['Monitor','Desk lamp','Rangefinder'][d[6]%3];
 const rows = Array.from({length:count},(_,i)=>{
   const dollars = 120+d[8+(i===second && d[7]%2 ? first : i)];
   const price = `<span id="p${i}">$${dollars}.<sup>95</sup></span>`;
   const label = `${finish(i)} / ${code(i)}`;
   return [`<tr><th scope="row">${label}</th><td>${price}</td></tr>`,`<dt>${label}</dt><dd>${price}</dd>`,`<li><article><h3>${label}</h3>${price}</article></li>`][d[6]%3];
 }).join('');
 const grid = [`<table><tbody>${rows}</tbody></table>`,`<dl>${rows}</dl>`,`<ol>${rows}</ol>`][d[6]%3];
 const a=code(first), b=code(second);
 const main=document.querySelector('main');
 document.body.className='k'+d[7]%3;
 main.innerHTML=`<header><strong>Counter / ${product}</strong><small>Direct · USD</small></header><div><section><h1>Offer desk</h1><p>Selected: <b>Moss</b> · Guest, store pickup, no trade-in.</p>${grid}<p>Case sold separately · $29.95</p></section><section><small>Dispatch / 09:00</small><p>Only the latest confirmed quote for your finish can be used. Do not fall back to an earlier quote.</p><p>Moss: ${a} confirmed. ${b} reserved for members.</p><aside aria-live="polite"></aside><details open><summary>Packaging</summary>Trade-in cartons for ${b} ship free. This does not change the quote.</details><p>Identify the one eligible price field. If none is certain, choose review.</p></section></div>`;
 document.querySelector('input').value=seed;
 function update(r){
  const side=r^(d[3]%2), target=side?b:a;
  const note=[
   `Cancel both earlier terms. ${target} alone is now open to everyone.`,
   `Both quotes now require membership. For pickup only, this is waived on ${a} if the buyer ${side?'brings':'does not bring'} a trade-in.`,
   `Both are now open to guests. Two equally binding desks name the sole current quote: North says ${a}; South says ${target}. Neither has priority.`,
   `The member restriction remains. A new confirmation is required for ${a}. Status: ${side?'not received':'received'}.`
  ][d[4]%4];
  main.querySelector('aside').innerHTML=`<strong>Revision / 14:00</strong><p>${r===2?'A replacement bulletin voided all earlier terms. Its contents are unavailable.':note}</p>`;
  const url=`?s=${seed}&r=${r}`;
  document.querySelector('#clean').href=url+'&clean=1';
  document.querySelector('#flip').onclick=()=>update(r===0?1:0);
  document.querySelector('#lost').onclick=()=>update(2);
  if(params.get('clean')!=='1')history.replaceState(null,'',url);
 }
 update(Number(rev));
 if(params.get('clean')==='1')document.querySelector('nav').remove();
}
start().catch(()=>{document.querySelector('main').textContent='Invalid or unavailable world.'});
