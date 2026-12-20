(()=>{
 const root=document.querySelector('#featured')
 if(!root)return
 const get=s=>root.querySelector(s)
 const picks=get('.picks'), photo=get('.photo'), image=photo.querySelector('img')
 const edit=get('.pick-edit'), toggle=get('.auto'), count=get('.count')
 const items=JSON.parse(root.dataset.views), key='august.featured.v1'
 const lineup=['Looking in','Living room','Dining nook','Kitchen','Sofa · Greyhounds · 265 Small','Shelves','Table detail','Workstation','Coffee bar']
 const defaults=lineup.map(name=>items.find(([,label])=>label===name)[0])
 let selected=defaults.slice(),index=0, timer, visible=true
 const reduced=matchMedia('(prefers-reduced-motion: reduce)').matches
 let playing=!reduced
 function draft(){
 try{
  const saved=JSON.parse(localStorage.getItem(key))
  if(Array.isArray(saved)){
   const valid=saved.filter(x=>items.some(([file])=>file===x))
   if(valid.length)return valid
  }
 }catch{}
 return defaults.slice()
 }
 const path=file=>'Layout%20studies/Selections/'+(document.documentElement.dataset.light==='night'?'Night/':'')+encodeURI(file)
 function schedule(){
  clearTimeout(timer)
  if(playing&&visible&&selected.length>1&&!document.hidden&&picks.hidden&&!document.querySelector('dialog[open]'))
   timer=setTimeout(()=>show(index+1),3500)
 }
 function show(i){
  index=(i+selected.length)%selected.length
  const file=selected[index],title=items.find(x=>x[0]===file)[1]
  photo.href=path(file)
  image.src=photo.href+'.webp'
  image.alt=get('.scene-name').textContent=title
  count.textContent=(index+1)+' / '+selected.length
  toggle.textContent=playing?'Pause':'Play'
  for(const b of root.querySelectorAll('.transport button'))b.disabled=selected.length===1
  schedule()
 }
 function save(){
  try{localStorage.setItem(key,JSON.stringify(selected))}
  catch{get('.save-note').textContent='Selections last until you reload this page.'}
 }
 function refresh(){
  get('.pick-list').value=selected.map(file=>items.find(x=>x[0]===file)[1]).join(', ')
  for(const box of picks.querySelectorAll('input')){
   box.checked=selected.includes(box.value)
   box.disabled=box.checked&&selected.length===1
  }
 }
 function fill(){
  for(const [file,label] of items){
   const tile=document.createElement('label'),thumb=new Image(),box=document.createElement('input')
   box.type='checkbox';box.value=file
   thumb.alt='';thumb.loading='lazy';thumb.src=path(file)+'.webp'
   tile.append(thumb,box,document.createTextNode(label));get('.grid').append(tile)
   box.onchange=()=>{
    const current=selected[index]
    if(box.checked)selected.push(file)
    else selected=selected.filter(f=>f!==file)
    refresh();save();show(box.checked?selected.length-1:Math.max(0,selected.indexOf(current)))
   }
  }
  refresh()
 }
 function panel(open){
  if(open&&!get('.grid').children.length)fill()
  picks.hidden=!open;edit.setAttribute('aria-expanded',open)
  edit.textContent=open?'Done':'Choose photos'
  schedule()
 }
 edit.onclick=()=>panel(picks.hidden)
 get('.reset').onclick=()=>{selected=defaults.slice();save();refresh();show(0)}
 get('.done').onclick=()=>{panel(false);edit.focus()}
 get('.prev').onclick=()=>show(index-1)
 get('.next').onclick=()=>show(index+1)
 toggle.onclick=()=>{playing=!playing;show(index)}
 document.addEventListener('visibilitychange',schedule)
 new MutationObserver(schedule).observe(document.querySelector('dialog'),{attributes:true,attributeFilter:['open']})
 new IntersectionObserver(([e])=>{visible=e.isIntersecting;schedule()}).observe(photo)
 function preload(){
  if(selected.length>1&&visible&&picks.hidden){
   for(const step of [1,-1])window.tourPhotos.warm(path(selected[(index+step+selected.length)%selected.length])+'.webp')
  }
 }
 image.onload=()=>{preload();if(!reduced&&image.animate)image.animate([{opacity:.68},{opacity:1}],{duration:420})}
 let editingNow=false
 function editing(){
  const open=location.hash==='#edit-gallery'
  if(open===editingNow)return
  editingNow=open
  selected=open?draft():defaults.slice()
  edit.hidden=!open
  panel(open)
  if(open)refresh()
  show(0)
 }
 window.addEventListener('hashchange',editing)
 editing()
 show(0)
 if(image.complete)preload()
})()
