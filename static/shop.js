const $ = (selector, root=document) => root.querySelector(selector);
const motion = matchMedia('(prefers-reduced-motion: reduce)');
const hero = $('.hero');
if (hero) {
  const stories = [
    ['Miền <i>gió</i>', 'Những lớp vải nhẹ, những gam màu của đất.', '#collection'],
    ['Dạo <i>phố</i>', 'Điểm nhấn nhỏ cho những lần xuống phố.', '/?category=phu-kien#collection'],
    ['Sắc <i>mộc</i>', 'Trang phục thường ngày, dễ phối theo cách riêng.', '/?category=trang-phuc#collection']
  ];
  const scenes = [...hero.querySelectorAll('.scene')];
  const pause = $('.pause');
  let index = 0, timer, paused = motion.matches, visible = true;
  function schedule() {
    clearTimeout(timer);
    const play = visible && !paused && !document.hidden;
    $('.rail div').style.animationPlayState = play ? 'running' : 'paused';
    if (play) timer = setTimeout(() => move(1),8500);
    pause.textContent = paused ? '▷' : 'Ⅱ';
    pause.setAttribute('aria-label',paused?'Tiếp tục trình chiếu':'Tạm dừng trình chiếu');
  }
  function move(step) {
    index=(index+step+stories.length)%stories.length;
    hero.dataset.slide=index;
    const n=String(index+1).padStart(2,'0');
    scenes.forEach((s,i)=>{s.classList.toggle('visible',i===index);s.setAttribute('aria-hidden',i!==index)});
    $('.copy h1').innerHTML=stories[index][0];
    $('.copy p').textContent=stories[index][1];
    $('.copy a').href=stories[index][2];
    $('.eyebrow').textContent='Mộc Studio  /  Bộ sưu tập '+n;
    $('.slides output').textContent=n;
    if (!motion.matches) $('.copy').animate([{opacity:0,transform:'translateY(16px)'},{opacity:1,transform:'none'}],{duration:660});
    const fill=$('.rail div');
    fill.style.animation='none';
    void fill.offsetWidth;
    fill.style.animation='';
    schedule();
  }
  const [prev,next]=hero.querySelectorAll('.slides button');
  prev.onclick=()=>move(-1);
  next.onclick=()=>move(1);
  pause.onclick=()=>{paused=!paused;pause.blur();schedule()};
  let start;
  hero.addEventListener('touchstart', e=>{start=e.touches[0]}, {passive:true});
  hero.addEventListener('touchend', e=>{
    const end=e.changedTouches[0], dx=end.clientX-start.clientX;
    if(Math.abs(dx)>55 && Math.abs(dx)>Math.abs(start.clientY-end.clientY)) move(dx<0?1:-1);
  }, {passive:true});
  document.addEventListener('visibilitychange',schedule);
  hero.addEventListener('focusin',e=>{if(e.target.matches(':focus-visible') && e.target!==pause){paused=true;schedule()}});
  hero.addEventListener('focusout',()=>setTimeout(schedule,0));
  new IntersectionObserver(([e])=>{visible=e.isIntersecting;schedule()}).observe(hero);
  schedule();
}
if (!motion.matches && 'IntersectionObserver' in window) {
  const reveal=new IntersectionObserver(entries=>entries.forEach(e=>{
    if(!e.isIntersecting)return;
    e.target.animate([{opacity:0,transform:'translateY(28px)'},{opacity:1,transform:'none'}],
      {duration:620,delay:(e.target.offsetLeft/window.innerWidth)*240,easing:'cubic-bezier(.22,.7,.3,1)',fill:'backwards'});
    reveal.unobserve(e.target);
  }));
  document.querySelectorAll('.tile').forEach(tile=>reveal.observe(tile));
}
const drawer=$('#drawer');
if(drawer){
  const form=$('form',drawer), qty=form.elements.quantity, send=$('[type=submit]',drawer);
  const error=$('[role=alert]',drawer);
  let timer;
  document.querySelectorAll('[data-show]').forEach(btn=>btn.onclick=()=>{
    const tile=[...document.querySelectorAll('.tile')].find(t=>t.dataset.sku===btn.dataset.show);
    if(!tile)return;
    $('.preview',drawer).src=$('img',tile).src;
    $('#item-name').textContent=$('h3',tile).textContent;
    $('.description',drawer).textContent=tile.dataset.description;
    $('.cost',drawer).textContent=$('.price',tile).textContent;
    $('.more',drawer).href=$('a',tile).href;
    form.elements.sku.value=tile.dataset.sku;
    qty.max=tile.dataset.stock;
    qty.value=1;
    send.disabled=+qty.max===0;
    send.textContent=send.disabled?'Hết hàng':'Thêm vào giỏ';
    error.textContent='';
    drawer.showModal();
    drawer.scrollTop=0;
  });
  $('.close',drawer).onclick=()=>drawer.close();
  drawer.onclick=e=>{if(e.clientX<drawer.getBoundingClientRect().left)drawer.close()};
  const [minus,plus]=form.querySelectorAll('button');
  minus.onclick=()=>qty.stepDown();
  plus.onclick=()=>qty.stepUp();
  form.onsubmit=async e=>{
    e.preventDefault();
    const data=new FormData(form);
    data.set('action','add');
    send.disabled=true;
    send.textContent='Đang thêm…';
    try{
      const res=await fetch(form.action,{method:'POST',body:data,headers:{Accept:'application/json'}});
      if(!res.ok){error.textContent='Vui lòng kiểm tra số lượng còn lại và giỏ hàng.';return}
      const bag=$('.bag b');
      bag.textContent=(await res.json()).count;
      drawer.close();
      if(!motion.matches)bag.animate([{transform:'scale(1)'},{transform:'scale(1.5)'},{transform:'scale(1)'}],400);
      $('.toast').classList.add('shown');
      clearTimeout(timer);
      timer=setTimeout(()=>$('.toast').classList.remove('shown'),3800);
    }catch{error.textContent='Vui lòng kiểm tra kết nối và giỏ hàng trước khi thử lại.'}
    finally{send.disabled=false;send.textContent='Thêm vào giỏ'}
  };
}
