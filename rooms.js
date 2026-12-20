(()=>{
const $=s=>document.querySelector(s), all=s=>[...document.querySelectorAll(s)]
const {web,warm}=window.tourPhotos
function setPhoto(a,file){
 const src=web(file)
 a.href=src.replace(/\.webp$/,'')
 if(a.firstElementChild.src!==new URL(src,location.href).href)a.firstElementChild.src=src
}
const full=$('dialog'), image=full.querySelector('img')
document.addEventListener('click',e=>{
 const a=e.target.closest('a.photo')
 if(!a||e.metaKey||e.ctrlKey||e.shiftKey)return
 e.preventDefault()
 image.src=a.querySelector('img').src;image.alt=a.querySelector('img').alt
 full.showModal()
})
full.onclick=e=>{if(e.target===full||e.target.closest('button'))full.close()}
all('.strip').forEach((rail,index)=>{
 const title=rail.previousElementSibling
 const head=document.createElement('div'),actions=document.createElement('div')
 head.className='rail-head';actions.className='rail-actions'
 title.before(head);head.append(title,actions)
 rail.id='inspiration-'+index
 const buttons=[-1,1].map(direction=>{
  const b=document.createElement('button')
  b.type='button';b.setAttribute('aria-label',direction<0?'Previous inspiration photos':'Next inspiration photos')
  b.setAttribute('aria-controls',rail.id)
  b.innerHTML='<svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M3 12h18m-7-7 7 7-7 7"/></svg>'
  b.onclick=()=>{
   const step=rail.children[1].offsetLeft-rail.children[0].offsetLeft
   const distance=Math.max(1,Math.floor(rail.clientWidth/step))*step
   rail.scrollBy({left:direction*distance,behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'instant':'smooth'})
  }
  actions.append(b);return b
 })
 function refresh(){
  const end=rail.scrollWidth-rail.clientWidth
  actions.hidden=end<=1
  buttons[0].disabled=rail.scrollLeft<=1
  buttons[1].disabled=rail.scrollLeft>=end-1
 }
 rail.addEventListener('scroll',refresh,{passive:true})
 new ResizeObserver(refresh).observe(rail);refresh()
})
const stage=$('.stage')
if(!stage)return
const tip=$('.tip'),pins=all('.pin')
let active=null,timer
function place(){
 const w=stage.clientWidth,h=stage.clientHeight
 const img=stage.querySelector("img"),ratio=img.naturalHeight/img.naturalWidth||.8
 const focus=stage.classList.contains("desk-view")?0:.48
 pins.forEach(b=>{
  b.style.left=b.dataset.x+'%'
  b.style.top=Math.max(18,Math.min(h-18,h*focus+(b.dataset.y/100-focus)*w*ratio))+'px'
 })
 if(!active)return
 let x=active.offsetLeft,y=active.offsetTop
 tip.style.left=Math.max(5,Math.min(w-tip.offsetWidth-5,x-tip.offsetWidth/2))+'px'
 tip.style.top=(y>tip.offsetHeight+26?y-tip.offsetHeight-19:y+19)+'px'
}
function close(){clearTimeout(timer);tip.hidden=true;active=null;pins.forEach(b=>b.setAttribute('aria-expanded','false'))}
function show(b){
 close();active=b;b.setAttribute('aria-expanded','true')
 const a=tip.querySelector('a')
 a.href=b.dataset.link;a.textContent=b.getAttribute('aria-label')+' ↗'
 tip.querySelector('span').textContent=b.dataset.note
 tip.hidden=false;place()
}
function delay(){clearTimeout(timer);timer=setTimeout(close,260)}
pins.forEach(b=>{
 b.onpointerenter=e=>{if(e.pointerType==='mouse')show(b)}
 b.onpointerleave=e=>{if(e.pointerType==='mouse')delay()}
 b.onfocus=()=>{if(b.matches(':focus-visible'))show(b)}
 b.onclick=e=>{if(e.detail===0){show(b);tip.querySelector('a').focus()}else if(active===b&&e.pointerType==='touch')close();else show(b)}
})
tip.onpointerenter=()=>clearTimeout(timer);tip.onpointerleave=delay
tip.onclick=close
document.addEventListener('keydown',e=>{if(e.key==='Escape'&&active){active.focus();close()}})
document.addEventListener('pointerdown',e=>{if(!e.target.closest('.pin,.tip'))close()})
stage.onfocusout=()=>setTimeout(()=>{if(!stage.contains(document.activeElement))close()},0)
stage.querySelector('img').addEventListener('load',place)
new ResizeObserver(place).observe(stage);place()
const state={art:0,lamp:0,wall:0,entry:0}
function entryView(){
 const desk=state.entry===1
 const photo=stage.querySelector('a.photo')
 const caption=desk?'The desk nook on the right':'From the front door'
 stage.classList.toggle('desk-view',desk)
 setPhoto(photo,desk?'Desk.png':'Entry.png')
 photo.firstElementChild.alt=caption
 $('.tour .row span').textContent=caption
 pins.forEach(pin=>pin.hidden=!desk)
 place()
}
const wallImages=all('[data-shelves]').map(a=>[a,a.getAttribute('href'),a.firstElementChild.alt])
function dining(){
 const painting=state.wall===0
 wallImages.forEach(([a,src,alt])=>{
  setPhoto(a,painting?src:a.dataset.shelves)
  a.firstElementChild.alt=alt+(painting?' · Painting':' · Bar shelves')
 })
 all('[data-variant]').forEach(el=>el.hidden=Number(el.dataset.variant)!==state.wall)
 const pin=$('[data-link="#painting"]')
 pin.setAttribute('aria-label',painting?'Painting':'Bar shelves')
 pin.dataset.note=painting?'A dog, a beer and a slim white frame.':'Brushed steel, glassware and a money tree.'
 place()
}
function swap(){
 close()
 const art=state.art?'Greyhounds':'Bull',light=state.lamp?'265 Small':'Tolomeo'
 all('[data-pick]').forEach(group=>[...group.querySelectorAll('button')].forEach((b,i)=>b.setAttribute('aria-pressed',i===state[group.dataset.pick])))
 if(wallImages.length)return dining()
 if($('[data-pick="entry"]'))return entryView()
 all('[data-camera]').forEach(a=>{
  let path='Living/'+a.dataset.camera+' - '+(state.art||state.lamp?art+' - '+light:'Tolomeo lamp')+'.png'
  setPhoto(a,path);a.firstElementChild.alt=a.dataset.camera+' · '+art+' · '+light
 })
 const lamp=$('[data-link="#lighting"]'),print=$('[data-link="#art"]')
 if(!lamp)return
 lamp.dataset.x=state.lamp?28:18.7;lamp.dataset.y=state.lamp?30.9:45
 lamp.dataset.note=state.lamp?'A 150 cm black arm swings over the sofa.':'A slim chrome lamp lights the end seat.'
 print.dataset.note=state.art?'Blue greyhounds in a black frame.':'The bull in a white frame.'
 const pic=$('#print')
 setPhoto(pic,'../../refs/furniture items/art/'+(state.art?'drool blue greyhounds.jpg':'drool bull.jpg'))
 pic.firstElementChild.alt=art
 const lampref=$('#lampref')
 setPhoto(lampref,state.lamp?'Living/Sofa - '+art+' - 265 Small.png':'../../refs/furniture items/living room/chrome floor lamp crop.jpg')
 lampref.firstElementChild.alt=state.lamp?'Wall lamp':'Chrome floor lamp'
 lampref.firstElementChild.style.objectPosition=state.lamp?'left top':'center'
 $('#framing').textContent=state.art?'Blue greyhounds · black frame':'Bull · white frame'
 $('#lightname').textContent=state.lamp?'265 Small wall lamp':'Tolomeo floor lamp'
 $('#lightnote').textContent=state.lamp?'The shorter arm keeps the shade over the sofa and leaves more of the window open.':'A slim chrome stem keeps the artwork in view.'
 $('#wallbuy').hidden=!state.lamp;$('#floorbuy').hidden=!!state.lamp
 place()
}
all('[data-pick]').forEach(g=>g.querySelectorAll('button').forEach((b,i)=>b.onclick=()=>{state[g.dataset.pick]=i;swap()}))
stage.querySelector('img').addEventListener('load',()=>{
 if(wallImages.length)warm(web(state.wall?wallImages[0][1]:wallImages[0][0].dataset.shelves))
 if($('[data-pick="entry"]'))warm(web(state.entry?'Entry.png':'Desk.png'))
 if($('[data-camera]')){
  for(const variant of ['Tolomeo lamp','Greyhounds - Tolomeo','Bull - 265 Small','Greyhounds - 265 Small'])
   warm(web('Living/From the kitchen - '+variant+'.png'))
 }
})
if($('[data-camera]'))swap()
if(location.hash==='#coffee-bar')location.hash='coffee'
})()
