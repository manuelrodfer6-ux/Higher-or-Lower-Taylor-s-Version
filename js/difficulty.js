(function(root){
  function pick(a,rng){return a[Math.floor(rng()*a.length)]}
  function group(v,limits){return limits.filter(x=>v>=x*1000000).length}
  function pool(data,mode,config){let m=config.modes[mode];return data.filter(s=>Number.isSafeInteger(s[m.field])&&s[m.field]>=0).map(s=>({...s,value:s[m.field],group:group(s[m.field],m.limits)}))}
  function pair(a,b){return [a.id,b.id].sort().join(':')}
  function buckets(ref,available,used,pairs){let g=Array.from({length:6},()=>[]);for(let s of available)if(s.id!==ref.id&&!used.has(s.id)&&s.value!==ref.value&&!pairs.has(pair(ref,s)))g[s.group].push(s);return g}
  function distribution(ref,g,score,config){let weights=config.weights.find(w=>score<=w.max).p;let options=weights.map((w,d)=>({d,w,groups:g.map((a,i)=>a.length&&Math.abs(i-ref.group)===d?i:-1).filter(i=>i>=0)})).filter(x=>x.groups.length&&x.w>0);let total=options.reduce((a,b)=>a+b.w,0);return options.map(o=>({...o,prob:o.w/total}))}
  function next(ref,available,used,pairs,score,config,rng=Math.random){let g=buckets(ref,available,used,pairs), opts=distribution(ref,g,score,config);if(!opts.length)return null;let x=rng(),o=opts[opts.length-1];for(let q of opts){x-=q.prob;if(x<0){o=q;break}}return pick(g[pick(o.groups,rng)],rng)}
  const api={pick,group,pool,pair,buckets,distribution,next};if(typeof module!=='undefined')module.exports=api;else root.Difficulty=api;
})(typeof window==='undefined'?globalThis:window);
