const inspect = document.querySelector('#inspect');
const panel = document.querySelector('output');
inspect.onclick = () => {
 const elements = document.querySelectorAll('main *');
 const counts = new Map();
 for (const {tagName} of elements) counts.set(tagName, (counts.get(tagName)||0)+1);
 let bits=0;
 for (const n of counts.values()) {const p=n/elements.length; bits-=p*Math.log2(p)}
 panel.textContent=`DAEMON v1 / ${elements.length} elements under main (incl. SVG) / tag entropy ${bits.toFixed(3)} bits`;
 panel.hidden=!panel.hidden;
};