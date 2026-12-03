(function creditLabs(doc,raf){
  const ids=["ca-w","ca-k","ca-m","ca-ow","ca-ok","ca-om","ca-full","ca-tail","ca-ratio","ca-state","ca-gap","ca-target","ca-ogap","ca-otarget","ca-p","ca-out","ca-grad","ca-a1","ca-a2","ca-g1","ca-g2","ca-glabel1","ca-glabel2",...Array.from({length:12},(_,i)=>"ca-bar"+i),...Array.from({length:12},(_,i)=>"ca-num"+i)];
  const e=Object.fromEntries(ids.map(id=>[id,doc.getElementById(id)]));if(ids.some(id=>!e[id]))throw Error("Credit lab node missing");
  const n=id=>Number(e[id].value), text=(id,v)=>{const s=String(v);if(e[id].textContent!==s)e[id].textContent=s}, at=(id,k,v)=>{const s=String(v);if(e[id].getAttribute(k)!==s)e[id].setAttribute(k,s)},fmt=x=>Number(x).toPrecision(4);
  function recurrence(){
    const w=n("ca-w"),k=n("ca-k"),m=Math.min(k,n("ca-m"));e["ca-m"].max=k;if(n("ca-m")!==m)e["ca-m"].value=m;
    let h=1;const states=[h];for(let i=0;i<k;i++){h=w*h+1;states.push(h)}
    const g=states.slice(0,k).map((v,i)=>v*w**(k-1-i)),total=g.reduce((s,v)=>s+v,0),tail=g.slice(k-m).reduce((s,v)=>s+v,0),norm=g.reduce((s,v)=>s+Math.abs(v),0),scale=Math.max(1e-12,...g.map(Math.abs));
    for(let i=0;i<12;i++){const active=i<k,v=active?g[i]:0,dy=82*v/scale;at("ca-bar"+i,"y",105-Math.max(0,dy));at("ca-bar"+i,"height",Math.abs(dy));at("ca-bar"+i,"opacity",active?(i>=k-m?1:.35):0);text("ca-num"+i,active?fmt(v):"");}
    text("ca-ow",w.toFixed(2));text("ca-ok",k);text("ca-om",m);text("ca-full",fmt(total));text("ca-tail",fmt(tail));text("ca-ratio",norm? (100*Math.abs(total)/norm).toFixed(1)+"%":"undefined");text("ca-state",fmt(h));
  }
  function attention(){const s=n("ca-gap"),y=n("ca-target"),a=1/(1+Math.exp(-s)),o=2*a-1,g=(o-y)*a*(1-o),scale=Math.max(.5,Math.abs(g)),dy=65*g/scale;
    text("ca-ogap",s.toFixed(2));text("ca-otarget",y.toFixed(2));text("ca-p",(100*a).toFixed(1)+"%");text("ca-out",fmt(o));text("ca-grad",fmt(g));
    at("ca-a1","width",220*a);at("ca-a2","width",220*(1-a));at("ca-g1","x",520+Math.min(0,dy));at("ca-g1","width",Math.abs(dy));at("ca-g2","x",520+Math.min(0,-dy));at("ca-g2","width",Math.abs(dy));text("ca-glabel1",fmt(g));text("ca-glabel2",fmt(-g));
  }
  let dirty=0,queued=false;const jobs=[recurrence,attention];function flush(){queued=false;const b=dirty;dirty=0;jobs.forEach((f,i)=>{if(b&(1<<i))f()})}
  [["ca-w","ca-k","ca-m"],["ca-gap","ca-target"]].forEach((group,i)=>group.forEach(id=>e[id].addEventListener("input",()=>{dirty|=1<<i;if(!queued){queued=true;raf(flush)}})));
  dirty=3;flush();
})(document,window.requestAnimationFrame.bind(window));
