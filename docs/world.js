// Browser implementation of engine.py v1. Reduce the entire big-endian digest.
async function render() {
 const params = new URLSearchParams(location.search);
 const seed = params.get('s') ?? crypto.randomUUID();
 const mutation = params.get('m') ?? '0';
 if (!/^[A-Za-z0-9_-]{1,64}$/.test(seed) || !/^[012]$/.test(mutation) || (params.get('v') ?? '1') !== '1') throw Error('Invalid world');
 const link = m => `?s=${seed}&v=1&m=${m}`;
 document.querySelector('input').value=seed;
 document.querySelector('#pin').href=link(mutation);
 document.querySelector('#mutate').href=link((Number(mutation)+1)%3);
 document.querySelector('#clean').href=link(mutation)+'&clean=1';
 if(params.get('clean')==='1') document.querySelector('nav').remove();
 async function draw(key,size){
   const bytes=new TextEncoder().encode(`v1:${seed}:${key}`);
   const digest=await crypto.subtle.digest('SHA-256',bytes);
   return new Uint8Array(digest).reduce((n,x)=>(256*n+x)%size,0);
 }
 const [k,b,c,s,sel,o,ref,l,n,...prices]=await Promise.all([
   draw('kind',3),draw('brand',6),draw('palette',6),draw('series',90),draw('selected',3),draw('terms',3),draw('reference',3),draw('layout',3),draw('art',10000),...[0,1,2].map(i=>draw('price'+i,600))]);
 const layout=(l+Number(mutation))%3;
 const colors=[0,1,2].map(i=>['Chalk','Cobalt','Moss','Slate','Ochre','Pearl'][(c+i)%6]);
 const brand=['Alto','Forma','Oblique','Folio','Meridian','Flux'][b]+' '+['Optics','Sound','Works'][k];
 const item=['Rangefinder','Monitor','Desk lamp'][k]+' / '+(10+s);
 const symbols='†‡§';
 const prefix=[colors[o],symbols[o],['First finish','Second finish','Third finish'][o]][ref];
 const rows=colors.map((color,i)=>{
   const label=color+(ref===1?`<sup>${symbols[i]}</sup>`:'');
   const price=`<span id="p${i}">$${100+prices[i]}.00</span>`;
   return [`<tr><th scope="row">${label}</th><td>${price}</td></tr>`,`<dt>${label}</dt><dd>${price}</dd>`,`<li><article><h3>${label}</h3>${price}</article></li>`][layout];
 }).join('');
 const offers=[`<table><tbody>${rows}</tbody></table>`,`<dl>${rows}</dl>`,`<ol>${rows}</ol>`][layout];
 const shapes=Array.from({length:38},(_,i)=>{
  const r=22+i*4;
  return [`<circle cx="${245+i*(n%4-1)}" cy="200" r="${r}"/>`,
  `<ellipse cx="250" cy="200" rx="165" ry="${32+n%70}" transform="rotate(${i*(3+n%6)} 250 200)"/>`,
  `<rect x="${250-r}" y="${200-r}" width="${2*r}" height="${2*r}" transform="rotate(${i*(1+n%4)} 250 200)"/>`][k];
 }).join('');
 const art=`<figure><svg aria-hidden="true" viewBox="0 0 500 400"><g fill="none" stroke="currentColor" stroke-width="1.6">${shapes}</g><circle cx="250" cy="200" r="12"/></svg><figcaption>FIG. ${String(n).padStart(4,'0')} / ${['Aperture','Phase','Diffusion'][k]}</figcaption></figure>`;
 document.body.className=`k${k} l${layout}`;
 document.title=brand+' · Entropy Club';
 // Only fixed strings and bounded numeric draws enter the HTML, never query text.
 document.querySelector('main').innerHTML=`<header><strong>${brand}</strong><small>DIRECT / USD</small></header><div>${art}<section><h1>${item}</h1><p>Selected finish: <b>${colors[sel]}</b></p>${offers}<aside>${prefix}: This price includes a trade-in credit. No trade-in, no offer.</aside><details><summary>Delivery &amp; returns</summary>Shipping $12.00 · Returns within 30 days.</details></section></div>`;
}
render().catch(()=>{document.querySelector('main').textContent='Unable to render. Check the seed and version, or start a new world.'});
