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
    ['Bathroom',null]
  ];
  var studies=[
    ['Kitchen, living and bedroom','Layout studies/Jonathan/Compare Jonathan.html'],
    ['Room views','Layout studies/Jonathan/Height study/Room views/Kitchen and living.html'],
    ['Four interiors','Layout studies/Styles/Compare styles.html'],
    ['Three directions','Layout studies/Three directions/Compare interiors.html'],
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
  var H=52,here=decodeURIComponent(location.pathname);
  function url(p){return root+encodeURI(p)}
  function cur(p){return here.endsWith('/'+p)}
  function link(l,cls){
    if(!l[1])return '<span class="soon" title="Not started">'+l[0]+'</span>';
    return '<a class="'+(cls||'')+'" href="'+url(l[1])+'"'+(cur(l[1])?' aria-current="page"':'')+'>'+l[0]+'</a>';
  }
  var inStudies=studies.some(function(l){return cur(l[1])});
  var css=':host{all:initial;position:fixed;top:0;left:0;right:0;z-index:2147483000;display:block}'+
  '*{box-sizing:border-box;margin:0}'+
  '.bar{height:'+H+'px;display:flex;align-items:center;gap:28px;padding:0 28px;background:#27281f;color:#f2f0e8;font:500 13px/1 -apple-system,BlinkMacSystemFont,"Helvetica Neue",Arial,sans-serif;letter-spacing:0;white-space:nowrap}'+
  'a,span.soon,button{color:inherit;text-decoration:none;font:inherit;display:flex;align-items:center;height:'+H+'px;border:0;border-bottom:2px solid transparent;background:none;padding:2px 0 0;cursor:pointer}'+
  'a{opacity:.72}a:hover{opacity:1}a[aria-current]{opacity:1;border-bottom-color:#f2f0e8}'+
  '.home{opacity:1;font-weight:650}.soon{opacity:.32;cursor:default}'+
  '.rooms{display:flex;gap:22px;flex:1;min-width:0;overflow-x:auto;scrollbar-width:none}.rooms::-webkit-scrollbar{display:none}'+
  '.end{display:flex;gap:22px;position:relative}'+
  'button{opacity:.72}button:hover,button.on,button[aria-expanded=true]{opacity:1}'+
  '.menu{display:none;position:absolute;right:0;top:'+H+'px;min-width:210px;background:#27281f;padding:6px 18px 10px;border-radius:0 0 8px 8px;box-shadow:0 10px 24px rgba(0,0,0,.25)}'+
  '.menu.open{display:block}.menu a{height:34px}'+
  '@media(max-width:700px){.bar{gap:18px;padding:0 16px}.rooms,.end{gap:16px}.home{display:none}}';
  var host=document.createElement('div');host.id='aptnav';
  var sh=host.attachShadow({mode:'open'});
  sh.innerHTML='<style>'+css+'</style><div class="bar">'+
    link(["August’s apartment",'Start here.html'],'home')+
    '<div class="rooms">'+rooms.map(function(l){return link(l)}).join('')+'</div>'+
    '<div class="end"><button class="'+(inStudies?'on':'')+'" aria-expanded="false">Earlier studies ▾</button>'+
    link(['Site notes','Reference board.html'])+
    '<div class="menu">'+studies.map(function(l){return link(l)}).join('')+'</div></div></div>';
  var spacer=document.createElement('div');spacer.style.cssText='height:'+H+'px;display:block';
  document.body.insertBefore(spacer,document.body.firstChild);
  document.body.insertBefore(host,document.body.firstChild);
  document.documentElement.style.scrollPaddingTop=(H+12)+'px';
  var btn=sh.querySelector('button'),menu=sh.querySelector('.menu');
  btn.onclick=function(e){e.stopPropagation();var o=menu.classList.toggle('open');btn.setAttribute('aria-expanded',o)};
  document.addEventListener('click',function(){menu.classList.remove('open');btn.setAttribute('aria-expanded','false')});
  var c=sh.querySelector('.rooms [aria-current]');if(c)c.scrollIntoView({inline:'center',block:'nearest'});
})();
