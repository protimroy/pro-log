(function labs(doc, raf) {
  "use strict";
  const ids="d l k t wd wl wk wt np up depth flops ratio tiedbar w g ow og mult regime ymax ymin trajectory hop oh node0 node1 node2 node3 node4 node5 nodeanswer pathtext".split(" ");
  const el=Object.fromEntries(ids.map(id=>[id,doc.getElementById(id)]));
  if(ids.some(id=>!el[id])) throw Error("Missing lab node");
  const n=id=>Number(el[id].value), fmt=new Intl.NumberFormat("en-US");
  const write=(id,v)=>{const s=String(v);if(el[id].textContent!==s)el[id].textContent=s};
  const attr=(id,key,v)=>{const s=String(v);if(el[id].getAttribute(key)!==s)el[id].setAttribute(key,s)};
  function budget(){
    const d=n("d"),l=n("l"),k=n("k"),t=n("t"),b=12*d*d+4*d,e=(256+t)*d+2*d,p=e+l*b,u=e+l*k*b,f=l*k*(24*t*d*d+4*t*t*d)+2*t*256*d;
    write("wd",d);write("wl",l);write("wk",k);write("wt",t);write("np",fmt.format(p));write("up",fmt.format(u));write("depth",l*k);write("flops",(f/1e9).toFixed(3)+"G");write("ratio",(100*p/u).toFixed(1)+"%");attr("tiedbar","width",550*p/u);
  }
  const xs=Array.from({length:17},(_,i)=>65+585*i/16),v=new Float64Array(17);
  function dynamics(){
    const w=n("w"),g=n("g"),m=1+g*w;let scale=1;v[0]=1;
    for(let i=1;i<17;i++){v[i]=m*v[i-1];scale=Math.max(scale,Math.abs(v[i]));}
    let points="";for(let i=0;i<17;i++)points+=(i?" ":"")+xs[i]+","+(118-100*v[i]/scale).toFixed(2);
    write("ow",w.toFixed(2));write("og",g.toFixed(2));write("mult",m.toFixed(2));
    write("regime",Math.abs(m)<1-1e-9?"Contracting":Math.abs(m)>1+1e-9?"Expanding":m<0?"Periodic":"Stationary");
    write("ymax",scale.toPrecision(3));write("ymin",(-scale).toPrecision(3));attr("trajectory","points",points);
  }
  const a=["A","D","B","F","C","E"];let previous=-1;
  function hop(){const h=n("hop"),i=h%6;write("oh",h);if(previous!==i){if(previous>=0)attr("node"+previous,"fill-opacity",".08");else for(let j=0;j<6;j++)if(j!==i)attr("node"+j,"fill-opacity",".08");attr("node"+i,"fill-opacity",".65");previous=i;}write("nodeanswer",a[i]);write("pathtext",Array.from({length:h+1},(_,j)=>a[j%6]).join(" → "));}
  const jobs=[budget,dynamics,hop];let dirty=0,queued=false;
  function flush(){queued=false;const mask=dirty;dirty=0;for(let i=0;i<jobs.length;i++)if(mask&(1<<i))jobs[i]();}
  function schedule(i){dirty|=1<<i;if(!queued){queued=true;raf(flush);}}
  [["d","l","k","t"],["w","g"],["hop"]].forEach((group,i)=>group.forEach(id=>el[id].addEventListener("input",()=>schedule(i))));
  dirty=7;flush();
})(document,window.requestAnimationFrame.bind(window));
(function navigation(doc,win) {
  const toc=doc.querySelector(".article-toc"), advanced=doc.getElementById("advanced-notes");
  if(!toc)return;
  const links=[...toc.querySelectorAll('.table-of-contents a[href^="#"]')];
  const headings=links.map(link=>doc.getElementById(decodeURIComponent(link.hash.slice(1))));
  const desktop=win.matchMedia("(min-width: 1024px)");
  const sync=()=>{toc.open=desktop.matches};sync();desktop.addEventListener("change",sync);
  function reveal(){let target;try{target=doc.getElementById(decodeURIComponent(win.location.hash.slice(1)))}catch(_){return}if(target&&advanced.contains(target)){const closed=!advanced.open;advanced.open=true;if(closed)win.requestAnimationFrame(()=>target.scrollIntoView());}}
  links.forEach((link,i)=>link.addEventListener("click",()=>{if(headings[i]&&advanced.contains(headings[i]))advanced.open=true;if(!desktop.matches)toc.open=false;}));
  let queued=false,previous=-1;
  function update(){queued=false;let active=0;for(let i=0;i<headings.length;i++){const h=headings[i];if(h&&(!advanced.contains(h)||advanced.open)&&h.getBoundingClientRect().top<=96)active=i;}if(active===previous)return;if(previous>=0)links[previous].removeAttribute("aria-current");links[active]?.setAttribute("aria-current","location");previous=active;}
  function schedule(){if(!queued){queued=true;win.requestAnimationFrame(update);}}
  win.addEventListener("scroll",schedule,{passive:true});win.addEventListener("resize",schedule,{passive:true});win.addEventListener("hashchange",()=>{reveal();schedule()});advanced.addEventListener("toggle",schedule);reveal();schedule();
})(document,window);
