// Shared top bar for every page. Edit the lists below to add or rename pages.
// Drawn in a shadow root and fixed to the top, so no page's own styles can change it.
(function(){
  var root=document.currentScript.src.replace(/nav\.js(\?.*)?$/,'');
  // Rooms in the order you walk through the apartment. A room with no page yet shows dimmed.
  var rooms=[
    ['Entry','Layout studies/Selections/desk.html'],
    ['Kitchen','Layout studies/Selections/kitchen.html'],
    ['Dining nook','Layout studies/Selections/index.html'],
    ['Living room','Layout studies/Selections/living.html'],
    ['Bedroom',null],
    ['Bathrooms',null],
    ['Design notes','Notes.html'],
  ];
  var studies=[
    ['Kitchen, living and bedroom','Layout studies/Jonathan/Compare Jonathan.html'],
    ['Room views','Layout studies/Jonathan/Height study/Room views/Kitchen and living.html'],
    ['Four interiors','Layout studies/Styles/Compare styles.html'],
    ['Ceiling heights','Layout studies/Jonathan/Height study/Review heights.html'],
    ['Sofa orientations','Layout studies/Compare layouts.html'],
    ['Sofa alternatives','Layout studies/Archive - sofa alternatives/Compare Jonathan.html'],
    ['Selected sofa','Layout studies/Archive - selected sofa/Compare Jonathan.html'],
    ['Facing chairs','Layout studies/Facing chairs/Sofa orientations.html'],
    ['Earlier sofa study','Layout studies/Earlier studies/Sofa orientations.html'],
    ['Earlier floor plans','Layout studies/Earlier floor plans.html'],
    ['Before white kitchen','Layout studies/Jonathan/Before white kitchen.html'],
    ['Acorn dining chairs','Layout studies/Selections/Acorn/index.html']
  ];
  const pages=[['Unfurnished tour','Unfurnished.html'],['Reference board','Reference board.html'],['Copenhagen, Kyoto &amp; Manhattan','Layout studies/Three directions/Compare interiors.html']]
  const current=decodeURIComponent(location.pathname)
  const link=([label,path])=>!path?'<span class="soon" role="link" aria-disabled="true" aria-label="'+label+', coming soon" title="Coming soon">'+label+'</span>':'<a href="'+root+encodeURI(path)+'"'+(current.endsWith('/'+path)?' aria-current="page"':'')+'>'+label+'</a>'
  const host=document.createElement('div')
  host.id='aptnav'
  const el=host.attachShadow({mode:'open'})
  el.innerHTML=`<style>
  :host{all:initial;position:fixed;inset:0 0 auto;z-index:9999;background:#faf9f5;color:#24261f;border-bottom:1px solid #26271e20}
  nav,a,button{font:500 14px/1.3 -apple-system,BlinkMacSystemFont,Arial,sans-serif;color:inherit}
  nav{height:64px;max-width:1480px;margin:auto;padding:0 4vw;display:flex;align-items:center;justify-content:space-between}
  a{text-decoration:none;padding:8px 0}a:hover,button:hover,a[aria-current]{text-decoration:underline;text-underline-offset:6px}
  nav>a{font:normal 22px Georgia,serif;letter-spacing:-.8px;text-decoration:none!important}
  button{border:none;cursor:pointer;background:none;padding:12px 0}button:after{content:" ＋"}button[aria-expanded=true]:after{content:" −"}
  nav a[href$="/Notes.html"]{font-weight:650;white-space:nowrap}
  nav a[href$="/Notes.html"]::before{content:"✦";color:#69764b;margin-right:5px}
  .rooms{display:flex;gap:clamp(15px,2.15vw,42px)}
  .soon{display:block;color:#92938b;cursor:default;padding:8px 0}.mobile .soon:after{content:"Coming soon";font-size:11px;margin-left:12px}
  aside{position:absolute;right:3vw;top:100%;background:#faf9f5;padding:14px 27px 26px;box-shadow:0 18px 32px #1112;max-height:73vh;overflow:auto}
  aside a{display:block}aside .mobile{display:none}summary{cursor:pointer;margin-top:10px;padding:12px 0;border-top:1px solid #ddd}
  @media(max-width:960px){.rooms{display:none}aside .mobile{display:block;margin-bottom:10px;border-bottom:1px solid #ddd;padding-bottom:10px}aside{inset:100% 0 auto}nav{height:54px}}
  .right{display:flex;align-items:center;gap:clamp(14px,1.6vw,28px)}
  .light{display:flex;border:1px solid #26271e30;border-radius:99px;padding:2px}
  .light button{padding:5px 11px;border-radius:99px;font-size:13px;color:#6b6c64}.light button:after{content:none}
  .light button[aria-pressed=true]{background:#24261f;color:#faf9f5;text-decoration:none}
  </style><nav aria-label="Apartment">${link(['August’s apartment','Start here.html'])}<div class="rooms">${rooms.map(link).join('')}</div><div class="right"><div class="light" role="group" aria-label="Lighting"><button type="button" data-light="day" aria-pressed="true">☀ Day</button><button type="button" data-light="night" aria-pressed="false">☾ Night</button></div><button aria-expanded="false" aria-controls="menu">Menu</button></div><aside id="menu" hidden><div class="mobile">${rooms.map(link).join('')}</div>${pages.map(link).join('')}<details><summary>Earlier studies</summary>${studies.map(link).join('')}</details></aside></nav>`
  // Day / night switch. Swaps every render for its copy in Selections/Night; the page itself stays light.
  const lights=[...el.querySelectorAll('[data-light]')]
  const sel=new URL('Layout studies/Selections/',root).href, night=sel+'Night/'
  function swap(url,mode){
    if(!url||!/\.png(?:\.webp)?$/i.test(url))return url
    const u=new URL(url,location.href).href
    if(!u.startsWith(sel))return url
    // Reference photos live alongside the renders and have no night versions.
    const file=u.slice(u.startsWith(night)?night.length:sel.length)
    const render=/^(?:(?:Dining|Living|Kitchen)\/[^/]+|Bistro|Entry|Desk|Detail|Espresso|Lamp|Nook|Office|Setup)\.png(?:\.webp)?$/.test(file)
    return (render&&mode==='night'?night:sel)+file}
  // Only warm the visible hero and immediately reachable choices.
  const warmed=new Set()
  function warm(src){
    if(!src||navigator.connection?.saveData||document.hidden)return
    const url=new URL(src,location.href).href
    if(warmed.has(url))return
    warmed.add(url)
    const img=new Image()
    img.fetchPriority='low';img.decoding='async';img.src=url
  }
  function web(url){
    return swap(/\.(png|jpe?g)$/i.test(url)?url+'.webp':url,document.documentElement.dataset.light)
  }
  window.tourPhotos={web,warm}
  document.addEventListener('load',event=>{
    const img=event.target
    if(!img.matches?.('.stage img, #featured .photo img'))return
    const other=document.documentElement.dataset.light==='night'?'day':'night'
    if(img.src.endsWith('.png.webp'))warm(swap(img.src,other))
  },true)
  function fix(node){
    const mode=document.documentElement.dataset.light
    for(const [tag,attr] of [['img','src'],['a','href']]){
      const list=node.matches&&node.matches(tag)?[node]:[...(node.querySelectorAll?node.querySelectorAll(tag):[])]
      list.forEach(n=>{const v=n.getAttribute(attr),w=swap(v,mode);if(v&&w!==v&&new URL(w,location.href).href!==new URL(v,location.href).href)n.setAttribute(attr,w)})}}
  new MutationObserver(ms=>ms.forEach(m=>m.type==='attributes'?fix(m.target):m.addedNodes.forEach(fix))).observe(document.documentElement,{subtree:true,childList:true,attributes:true,attributeFilter:['src','href']})
  function setLight(mode){lights.forEach(b=>b.setAttribute('aria-pressed',b.dataset.light===mode));document.documentElement.dataset.light=mode;try{localStorage.aptLight=mode}catch(e){};fix(document)}
  lights.forEach(b=>b.onclick=()=>setLight(b.dataset.light))
  try{setLight(localStorage.aptLight||'day')}catch(e){setLight('day')}
  const bar=el.querySelector('[aria-controls=menu]'), panel=el.querySelector('aside')
  function open(show){panel.hidden=!show;bar.setAttribute('aria-expanded',show)}
  bar.onclick=()=>open(panel.hidden)
  document.addEventListener('click',e=>{if(!e.composedPath().includes(host))open(false)})
  document.addEventListener('keydown',e=>{if(e.key==='Escape'&&!panel.hidden){open(false);bar.focus()}})
  host.addEventListener('focusout',()=>setTimeout(()=>{if(!el.activeElement)open(false)},0))
  const pad=document.createElement('div');pad.style.height='64px';document.body.prepend(host,pad)
  document.documentElement.style.scrollPaddingTop='78px'
})();
