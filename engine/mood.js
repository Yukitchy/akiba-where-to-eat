(function(){var chips=document.querySelectorAll('.mood button[data-mood]');if(!chips.length)return;var mn=document.getElementById('mn');
function has(el,k){return (' '+(el.getAttribute('data-k')||'')+' ').indexOf(' '+k+' ')>-1}
function apply(k){document.querySelectorAll('[data-k]').forEach(function(el){el.classList.toggle('mf',!!k&&!has(el,k))});
document.querySelectorAll('section').forEach(function(sec){if(sec.querySelector('.tile'))sec.classList.toggle('mf',!!k&&!sec.querySelector('.tile:not(.mf)'))});
document.querySelectorAll('.bar').forEach(function(b){if(b.parentElement.tagName==='SECTION')return;var n=b.nextElementSibling,any=false;while(n&&!n.classList.contains('bar')&&n.tagName==='ARTICLE'){if(!n.classList.contains('mf'))any=true;n=n.nextElementSibling}b.classList.toggle('mf',!!k&&!any)});
var mo=document.querySelector('details.more');if(mo)mo.classList.toggle('mf',!!k&&!mo.querySelector('li:not(.mf)'));
if(k){var c=document.querySelectorAll('.card:not(.mf)').length+document.querySelectorAll('details.more li:not(.mf)').length;mn.hidden=false;mn.textContent=c+' places. Tap again to see all.'}else mn.hidden=true}
chips.forEach(function(b){b.addEventListener('click',function(){var on=b.getAttribute('aria-pressed')!=='true';chips.forEach(function(x){x.setAttribute('aria-pressed','false')});if(on)b.setAttribute('aria-pressed','true');apply(on?b.dataset.mood:'');if(on){var t=document.querySelector('.maphd');if(t)t.scrollIntoView({behavior:'smooth',block:'start'})}})})})();
