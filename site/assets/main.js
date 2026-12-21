(()=>{const d=document,root=d.documentElement,$=(s,c=d)=>[...c.querySelectorAll(s)];
const calm=root.classList.contains('calm');
const save=(k,v)=>{try{localStorage.setItem(k,v)}catch(e){}};
const langBtn=d.getElementById('lang');
const paint=()=>{langBtn.textContent=root.lang==='vi'?'EN':'VI';langBtn.setAttribute('aria-label',root.lang==='vi'?'Switch to English':'Chuyển sang tiếng Việt')};
langBtn.onclick=()=>{root.lang=root.lang==='vi'?'en':'vi';save('lang',root.lang);paint()};
paint();
const clock=d.getElementById('clock');
const tick=()=>clock.textContent='TP.HCM '+new Intl.DateTimeFormat('en-GB',{hour:'2-digit',minute:'2-digit',timeZone:'Asia/Ho_Chi_Minh'}).format(new Date());
tick();setInterval(tick,30000);
const mo=d.getElementById('motion');
if(mo){mo.innerHTML=calm?'<span data-l="vi">Bật hiệu ứng</span><span data-l="en">Turn motion on</span>':'<span data-l="vi">Tắt hiệu ứng</span><span data-l="en">Turn motion off</span>';
 mo.onclick=()=>{save('motion',calm?'on':'off');location.reload()}}
// hiện dần khi cuộn + số chạy
const count=el=>{const n=+el.dataset.n,s=performance.now();if(calm){el.textContent=n;return}
 const step=t=>{const k=Math.min(1,(t-s)/1200);el.textContent=Math.round(n*(1-Math.pow(1-k,3)));if(k<1)requestAnimationFrame(step)};requestAnimationFrame(step)};
const io=new IntersectionObserver(es=>es.forEach(e=>{if(!e.isIntersecting)return;e.target.classList.add('in');$('[data-n]',e.target).forEach(count);io.unobserve(e.target)}),{rootMargin:'0px 0px -8% 0px'});
$('.rv').forEach(e=>io.observe(e));
// video chỉ chạy khi đang nhìn thấy
const vo=new IntersectionObserver(es=>es.forEach(e=>{const v=e.target;if(e.isIntersecting&&!calm)v.play().catch(()=>{});else v.pause()}),{threshold:.35});
$('video[data-auto]').forEach(v=>{if(calm)v.controls=true;vo.observe(v)});
// hình nét xoay theo cuộn
const art=d.getElementById('spin');
if(art&&!calm){const rects=$('rect',art);const turn=()=>{const y=scrollY/18;rects.forEach((r,i)=>r.setAttribute('transform',`rotate(${i*(4+Math.sin(y/20)*3)+y} 200 200)`))};addEventListener('scroll',turn,{passive:true});turn()}
// xem trước hình khi rê chuột vào danh sách
const peek=d.querySelector('.peek');
if(peek&&matchMedia('(hover:hover)').matches){$('.list a').forEach(a=>{a.onmouseenter=()=>{peek.src=a.dataset.img;peek.classList.add('on')};a.onmouseleave=()=>peek.classList.remove('on');
 a.onmousemove=e=>{peek.style.left=Math.min(e.clientX+24,innerWidth-264)+'px';peek.style.top=Math.min(e.clientY-120,innerHeight-264)+'px'}})}
// xếp so le: giữ tỉ lệ ảnh, ô mới vào cột đang thấp nhất, mép cột luôn thẳng
$('.masonry').forEach(g=>{let wait;
 const lay=()=>{wait=0;const items=[...g.children].filter(e=>!e.hidden);if(!items.length)return;
  g.classList.remove('on');items.forEach(e=>{e.style.gridColumn=e.style.gridRow=''});
  const cs=getComputedStyle(g),total=cs.gridTemplateColumns.split(' ').length,gx=parseFloat(cs.columnGap),gy=parseFloat(cs.rowGap);
  const n=Math.max(1,Math.round((g.clientWidth+gx)/(items[0].offsetWidth+gx))),span=total/n,top=Array(n).fill(0);
  const rows=items.map(e=>Math.ceil((e.offsetHeight+gy)/8));
  g.classList.add('on');
  items.forEach((e,i)=>{const c=top.indexOf(Math.min(...top));e.style.gridColumn=`${c*span+1} / span ${span}`;e.style.gridRow=`${top[c]+1} / span ${rows[i]}`;top[c]+=rows[i]})};
 const queue=()=>{wait=wait||requestAnimationFrame(lay)};
 const ro=new ResizeObserver(queue);ro.observe(g);[...g.children].forEach(e=>ro.observe(e));
 new MutationObserver(queue).observe(g,{subtree:true,attributeFilter:['hidden']});lay()});
// bộ lọc
const chips=$('.chip[data-f]');
const filter=f=>{chips.forEach(c=>c.setAttribute('aria-pressed',c.dataset.f===f));$('.tile[data-g]').forEach(t=>{t.hidden=f!=='all'&&t.dataset.g!==f;t.classList.add('in')})};
if(chips.length){chips.forEach(c=>c.onclick=()=>{filter(c.dataset.f);history.replaceState(null,'','#'+c.dataset.f)});const h=location.hash.slice(1);filter(chips.some(c=>c.dataset.f===h)?h:'all')}
// xem hình lớn
const dlg=d.querySelector('dialog');
if(dlg){const zooms=$('[data-full]'),img=dlg.querySelector('img');let k=0;
 const show=i=>{k=(i+zooms.length)%zooms.length;img.src=zooms[k].dataset.full;img.alt=zooms[k].querySelector('img').alt};
 zooms.forEach((b,i)=>b.onclick=()=>{show(i);dlg.showModal()});
 dlg.querySelector('[data-prev]').onclick=()=>show(k-1);dlg.querySelector('[data-next]').onclick=()=>show(k+1);
 dlg.querySelector('[data-close]').onclick=()=>dlg.close();dlg.onclick=e=>{if(e.target===dlg)dlg.close()};
 dlg.onkeydown=e=>{if(e.key==='ArrowLeft')show(k-1);if(e.key==='ArrowRight')show(k+1)}}
})();
