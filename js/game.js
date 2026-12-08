(function(root){class Game{
 constructor(data,mode,config,rng=Math.random){this.mode=mode;this.config=config;this.rng=rng;this.pool=Difficulty.pool(data,mode,config);this.score=0;this.used=new Set();this.pairs=new Set();this.phase='ready';this.ref=Difficulty.pick(this.pool,rng);if(!this.ref){this.phase='complete';return}this.used.add(this.ref.id);this.advanceCandidate()}
 advanceCandidate(){this.candidate=Difficulty.next(this.ref,this.pool,this.used,this.pairs,this.score,this.config,this.rng);if(!this.candidate){this.phase='complete';return}this.used.add(this.candidate.id);this.pairs.add(Difficulty.pair(this.ref,this.candidate));this.phase='ready'}
 answer(direction){if(this.phase!=='ready'||!['higher','lower'].includes(direction))return null;let correct=(this.candidate.value>this.ref.value)===(direction==='higher');this.last={ref:this.ref,candidate:this.candidate,correct,direction};this.phase=correct?'revealing':'lost';if(correct)this.score++;return this.last}
 advance(){if(this.phase!=='revealing')return;this.ref=this.candidate;this.advanceCandidate()}
}root.Game=Game;})(typeof window==='undefined'?globalThis:window);
