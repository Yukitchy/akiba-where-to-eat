(function(){if(!matchMedia('(min-width:1024px)').matches)return;
var $=function(s,r){return (r||document).querySelector(s)},$$=function(s,r){return [].slice.call((r||document).querySelectorAll(s))};
function el(t,c){var e=document.createElement(t);e.className=c;return e}
var head=$('.top').parentElement,heroC=$('.hero').parentElement,mood=$('.col.mood'),main=mood.nextElementSibling;
var map=$('#map').parentNode,maphd=$('.maphd',main),gp=maphd.nextElementSibling,nowl=$('#nowlist'),leg=$(':scope>.lg',main);
var secs=$$(':scope>section',main),cards=$$(':scope>article',main),know=$('.know'),crd=$('.crd');
document.body.classList.add('pc');
var sb=el('aside','sb');sb.append($('.top',head),$('h1',head));head.style.display='none';gp.style.display='none';
var mb=el('div','mapbox');mb.append(maphd,nowl,map,leg);var svg=$('#map',map);
var T={};$$('.tile').forEach(function(t){var n=t.getAttribute('href').slice(2);T[n]={n:n,r:t.classList.contains('r'),k:t.dataset.k||'',no:t.querySelector('.no').textContent,nm:t.querySelector('.tn').textContent,tt:t.querySelector('.tt').textContent,img:t.querySelector('img').getAttribute('src')}});
function mkIx(){var h=el('p','ixh');h.textContent='Index · 40 places';var ix=el('ol','ix');Object.keys(T).forEach(function(n){var t=T[n],li=document.createElement('li');li.dataset.n=n;li.dataset.k=t.k;if(t.r)li.className='r';
 li.innerHTML='<a href="#p'+n+'"><b>'+t.no+'</b><span>'+t.nm+'</span><i>'+t.tt+'</i></a>';li.addEventListener('mouseenter',function(){hl(n)});ix.append(li)});ix.addEventListener('mouseleave',function(){hl(cur)});return [h,ix]}
var cur=null;function pin(n){return svg.querySelector('.pin[data-n="'+n+'"]')}
function hl(n){$$('.pin.on',svg).forEach(function(p){p.classList.remove('on')});var p=n&&pin(n);if(p){p.classList.add('on');p.parentNode.appendChild(p)}}
function go(n){var c=document.getElementById('p'+n);if(!c)return;c.scrollIntoView({behavior:'smooth',block:'start'});c.classList.add('hit');setTimeout(function(){c.classList.remove('hit')},1600)}
svg.addEventListener('click',function(ev){var a=ev.target.closest('.pin');if(!a)return;ev.preventDefault();ev.stopImmediatePropagation();go(a.dataset.n)},true);
function onPin(f){$$('.pin',svg).forEach(function(p){p.addEventListener('mouseenter',function(){f(p.dataset.n)})})}
function fit(){dispatchEvent(new Event('resize'))}
var x=mkIx(),pv=el('a','pv');pv.innerHTML='<img alt="" referrerpolicy="no-referrer"><div><b></b><span></span><i></i></div>';mb.append(pv);sb.append(mood,mb,x[0],x[1]);
function show(n){var t=T[n];pv.href='#p'+n;pv.querySelector('img').src=t.img;pv.querySelector('b').textContent=t.no;pv.querySelector('span').textContent=t.nm;pv.querySelector('i').textContent=t.tt;$$('.ix li.cur',sb).forEach(function(l){l.classList.remove('cur')});var li=$('.ix li[data-n="'+n+'"]',sb);if(li)li.classList.add('cur')}
$$('.ix li',sb).forEach(function(li){li.addEventListener('mouseenter',function(){show(li.dataset.n)})});onPin(function(n){show(n);hl(n)});show('1');
document.body.prepend(sb);fit();setTimeout(fit,300);
})();