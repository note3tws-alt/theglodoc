/* THEGLODOC site script (source: seo/app.js, copied to /app.js by seo/build.py). No dependencies. */
(function(){
  var d=document,root=d.documentElement,S=window.SITE||{};
  var reduce=window.matchMedia&&matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* values from data/site.json (config.js) */
  d.querySelectorAll("[data-site]").forEach(function(el){var v=S[el.getAttribute("data-site")];if(v)el.textContent=v;});
  d.querySelectorAll("[data-site-href]").forEach(function(el){var v=S[el.getAttribute("data-site-href")];if(v)el.href=v;});
  d.querySelectorAll("[data-site-mailto]").forEach(function(el){var v=S[el.getAttribute("data-site-mailto")];if(v)el.href="mailto:"+v;});

  /* header state on scroll */
  var head=d.querySelector(".site-head");
  function onScroll(){if(head)head.classList.toggle("is-scrolled",window.scrollY>12);}
  onScroll();window.addEventListener("scroll",onScroll,{passive:true});

  /* mobile menu */
  var mb=d.querySelector(".menu-btn"),mn=d.getElementById("mobile-nav");
  function setMenu(open){
    root.classList.toggle("menu-open",open);if(!mb)return;
    mb.setAttribute("aria-expanded",open?"true":"false");mb.querySelector(".mb-t").textContent=open?"Close":"Menu";
    if(mn){mn.setAttribute("aria-hidden",open?"false":"true");if(open){mn.removeAttribute("inert");}else{mn.setAttribute("inert","");}}
    if(open){var f=mn&&mn.querySelector("a");if(f)setTimeout(function(){f.focus();},60);}
  }
  if(mb){
    mb.addEventListener("click",function(){setMenu(!root.classList.contains("menu-open"));});
    d.addEventListener("keydown",function(e){if(e.key==="Escape"&&root.classList.contains("menu-open")){setMenu(false);mb.focus();}});
    if(mn)mn.addEventListener("click",function(e){if(e.target.closest("a"))setMenu(false);});
    window.addEventListener("resize",function(){if(window.innerWidth>1040&&root.classList.contains("menu-open"))setMenu(false);});
  }

  /* per-letter reveal for the name in the home hero (runs once) */
  var c=0;
  d.querySelectorAll(".nm").forEach(function(w){
    var t=w.textContent;w.setAttribute("aria-label",t);w.textContent="";
    t.split("").forEach(function(ch){var s=d.createElement("span");s.className="l";s.setAttribute("aria-hidden","true");s.style.setProperty("--c",c++);s.textContent=ch===" "?" ":ch;w.appendChild(s);});
  });

  /* gentle reveal on scroll */
  var rv=d.querySelectorAll("[data-reveal]");
  if("IntersectionObserver" in window&&!reduce){
    var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting||e.boundingClientRect.top<0){e.target.classList.add("is-in");io.unobserve(e.target);}});},{rootMargin:"0px 0px -8% 0px",threshold:.08});
    rv.forEach(function(el){io.observe(el);});
  }else{rv.forEach(function(el){el.classList.add("is-in");});}

  /* count-up for the consultations figure (1 -> 4,000+), once */
  var big=d.querySelector(".bignum");
  if(big&&!reduce&&"IntersectionObserver" in window){
    var full=big.textContent.trim(),target=parseInt(full.replace(/[^0-9]/g,""),10),suffix=full.replace(/^[0-9,]+/,"");
    if(target>1){
      var bo=new IntersectionObserver(function(es){
        if(!es[0].isIntersecting)return;bo.disconnect();
        var t0=null,dur=1500;
        function step(t){if(t0===null)t0=t;var k=Math.min(1,(t-t0)/dur),e=1-Math.pow(1-k,3);
          big.textContent=Math.max(1,Math.round(1+(target-1)*e)).toLocaleString("en-US")+(k===1?suffix:"");
          if(k<1)requestAnimationFrame(step);else big.textContent=full;}
        big.textContent="1";requestAnimationFrame(step);
      },{threshold:.4});
      bo.observe(big);
    }
  }

  /* FAQ: smooth open and close, one at a time within a list */
  d.querySelectorAll(".faq").forEach(function(det){
    var sum=det.querySelector("summary"),ans=det.querySelector(".ans");if(!sum||!ans)return;
    sum.addEventListener("click",function(e){
      if(reduce)return;e.preventDefault();
      if(det.open){
        var h=ans.scrollHeight;ans.style.height=h+"px";ans.offsetHeight;ans.style.transition="height .45s cubic-bezier(.22,.61,.36,1)";ans.style.height="0px";
        setTimeout(function(){det.open=false;ans.style.cssText="";},450);
      }else{
        var list=det.parentElement;list.querySelectorAll(".faq[open]").forEach(function(o){if(o!==det)o.querySelector("summary").click();});
        det.open=true;var h2=ans.scrollHeight;ans.style.height="0px";ans.offsetHeight;ans.style.transition="height .5s cubic-bezier(.22,.61,.36,1)";ans.style.height=h2+"px";
        setTimeout(function(){ans.style.cssText="";},500);
      }
    });
  });

  /* video lightbox: YouTube Shorts (privacy-enhanced embed) and self-hosted brand videos.
     Without JS the cards stay plain links to YouTube. */
  var lastFocus=null;
  function closeBox(box){box.classList.remove("is-open");setTimeout(function(){box.remove();},300);d.removeEventListener("keydown",box._k);if(lastFocus)lastFocus.focus();}
  function openBox(inner,label,outHref){
    lastFocus=d.activeElement;
    var box=d.createElement("div");box.className="lightbox";box.setAttribute("role","dialog");box.setAttribute("aria-modal","true");box.setAttribute("aria-label",label);
    box.innerHTML='<div class="box"></div><button class="x" type="button" aria-label="Close video">×</button>'+(outHref?'<a class="out link" href="'+outHref+'" target="_blank" rel="noopener">Open on YouTube</a>':"");
    box.querySelector(".box").appendChild(inner);d.body.appendChild(box);
    requestAnimationFrame(function(){box.classList.add("is-open");});
    box.querySelector(".x").focus();
    box.addEventListener("click",function(e){if(e.target===box||e.target.closest(".x"))closeBox(box);});
    box._k=function(e){if(e.key==="Escape")closeBox(box);};d.addEventListener("keydown",box._k);
  }
  d.addEventListener("click",function(e){
    var a=e.target.closest&&e.target.closest("a[data-yt]");
    if(a&&!e.metaKey&&!e.ctrlKey&&!e.shiftKey){
      e.preventDefault();var id=a.getAttribute("data-yt");
      var f=d.createElement("iframe");f.src="https://www.youtube-nocookie.com/embed/"+encodeURIComponent(id)+"?autoplay=1&rel=0&playsinline=1";
      f.title=a.getAttribute("data-title")||"Video";f.allow="autoplay; encrypted-media; picture-in-picture; fullscreen";f.setAttribute("allowfullscreen","");
      openBox(f,f.title,a.href);track("video_open",{video_id:id});return;
    }
    var w=e.target.closest&&e.target.closest("[data-bvideo]");
    if(w){
      e.preventDefault();var v=d.createElement("video");v.src=w.getAttribute("data-bvideo");v.poster=w.getAttribute("data-poster")||"";v.controls=true;v.playsInline=true;v.autoplay=true;
      openBox(v,w.getAttribute("data-title")||"Brand video",null);track("brand_video_open",{video:w.getAttribute("data-bvideo")});
    }
  });
  d.addEventListener("keydown",function(e){
    if((e.key==="Enter"||e.key===" ")&&e.target.matches&&e.target.matches("[data-bvideo]")){e.preventDefault();e.target.click();}
  });

  /* videos page filters */
  var fl=d.querySelector(".filters");
  if(fl){
    fl.addEventListener("click",function(e){
      var b=e.target.closest("button");if(!b)return;var k=b.getAttribute("data-f");
      fl.querySelectorAll("button").forEach(function(x){x.setAttribute("aria-pressed",x===b?"true":"false");});
      d.querySelectorAll(".vlib .vcard").forEach(function(v){v.hidden=!(k==="all"||(v.getAttribute("data-cat")||"").indexOf(k)>-1);});
    });
  }

  /* contact page: enquiry type picker shows the right form */
  var picker=d.querySelector("[data-paths]");
  if(picker){
    function show(k){
      d.querySelectorAll("[data-pane]").forEach(function(p){p.hidden=p.getAttribute("data-pane")!==(k==="brand"?"brand":"contact");});
      var r=d.getElementById("c-reason");if(r&&k!=="brand"){r.value=k==="patient"?"A consultation (online or offline)":"Something else";}
      picker.querySelectorAll("input").forEach(function(i){i.checked=i.value===k;});
    }
    picker.addEventListener("change",function(e){if(e.target.name==="path")show(e.target.value);});
    var h=(location.hash||"").replace("#","");show(h==="brand"||h==="patient"||h==="general"?h:"patient");
    d.querySelectorAll('a[href="#brand"],a[href="#patient"],a[href="#general"]').forEach(function(a){a.addEventListener("click",function(){show(a.getAttribute("href").slice(1));});});
  }

  /* table of contents highlight on topic pages */
  var toc=d.querySelectorAll(".toc a");
  if(toc.length&&"IntersectionObserver" in window){
    var map={};toc.forEach(function(a){map[a.getAttribute("href").slice(1)]=a;});
    var to=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){toc.forEach(function(a){a.classList.remove("is-active");});var a=map[e.target.id];if(a)a.classList.add("is-active");}});},{rootMargin:"-30% 0px -60% 0px"});
    Object.keys(map).forEach(function(id){var s=d.getElementById(id);if(s)to.observe(s);});
  }
})();

/* only one inline video plays at a time */
document.addEventListener("play",function(e){if(e.target.tagName!=="VIDEO")return;document.querySelectorAll("video").forEach(function(v){if(v!==e.target)v.pause();});},true);

/* Analytics: GA4 loads only when data/site.json has a ga4Id. Events are pushed to dataLayer either way. */
window.dataLayer=window.dataLayer||[];
function gtag(){dataLayer.push(arguments);}
function track(name,params){try{gtag("event",name,params||{});}catch(e){}}
(function(){
  var id=(window.SITE||{}).ga4Id;
  if(id){var s=document.createElement("script");s.async=true;s.src="https://www.googletagmanager.com/gtag/js?id="+encodeURIComponent(id);document.head.appendChild(s);
    gtag("js",new Date());gtag("config",id);}
  document.addEventListener("click",function(e){
    var a=e.target.closest&&e.target.closest("a[href]");if(!a)return;var h=a.getAttribute("href")||"";
    if(h.indexOf("mailto:")===0)track("email_click",{link_url:h});
    else if(/instagram\.com/.test(h))track("instagram_click",{link_url:h});
    else if(/youtube\.com|youtu\.be/.test(h))track("youtube_click",{link_url:h});
    else if(/\.pdf($|\?)/.test(h))track("file_download",{file_name:h.split("/").pop(),link_url:h,content_type:"media_kit"});
    if(a.closest(".vcard"))track("portfolio_video_click",{link_url:h});
  });
})();

/* Enquiry forms: post to "/" (Hostinger form.php emails them; Netlify Forms also accepts this). */
(function(){
  document.querySelectorAll("form.enq-form").forEach(function(form){
    var btn=form.querySelector("button[type=submit]"),st=form.querySelector(".enq-status"),label=btn.innerHTML;
    form.addEventListener("submit",function(e){
      e.preventDefault();
      st.className="enq-status";
      if(!window.GLODOC_LIVE){st.textContent="Preview only. Enquiries are sent from the live website.";return;}
      btn.disabled=true;btn.textContent="Sending…";st.textContent="";
      fetch("/",{method:"POST",headers:{"Content-Type":"application/x-www-form-urlencoded"},body:new URLSearchParams(new FormData(form)).toString()})
      .then(function(r){if(!r.ok)throw new Error(r.status);form.reset();st.textContent=form.getAttribute("data-ok")||"Thank you. Your message has been sent and the team will be in touch.";
        track("generate_lead",{form_name:form.getAttribute("name")});if(/^partnership/.test(form.getAttribute("name")))track("partnership_enquiry",{form_name:form.getAttribute("name")});})
      .catch(function(){st.className="enq-status err";st.textContent="Your message didn't send. Please try again, or email "+((window.SITE&&SITE.email)||"drathmika999@gmail.com")+".";})
      .then(function(){btn.disabled=false;btn.innerHTML=label;});
    });
  });
})();
