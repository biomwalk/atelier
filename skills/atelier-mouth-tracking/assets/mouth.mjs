// Adapted from Trackerview smile/jaw signal and hysteresis; no flight scene or UI.
export function mouthSignals(result) {
  if (!result?.faceLandmarks?.length) return null;
  const c=result.faceBlendshapes?.[0]?.categories;
  if (!c) return null;
  const get=name=>c.find(x=>x.categoryName===name)?.score;
  const l=get('mouthSmileLeft'),r=get('mouthSmileRight'),j=get('jawOpen');
  if (![l,r,j].every(Number.isFinite)) return null;
  const clamp=x=>Math.max(0,Math.min(1,x));
  return {smile:clamp((l+r)/2),jawOpen:clamp(j)};
}
export class MouthGate {
  constructor({signal='smile',on=0.45,off=0.2,speed=12,timeoutMs=250}={}) {
    if (!['smile','jawOpen'].includes(signal) || !(on>off && off>=0 && on<=1 && speed>0 && timeoutMs>=0)) throw new Error('Invalid mouth gate settings');
    Object.assign(this,{signal,on,off,speed,timeoutMs});this.reset();
  }
  reset(){this.value=0;this.target=0;this.active=false;this.lastSeen=null;this.time=null;}
  update(signals,nowMs){
    if (!Number.isFinite(nowMs)) throw new Error('Finite timestamp required');
    if (this.time!==null && nowMs<this.time) this.reset();
    const dt=this.time===null?0:Math.min(0.1,(nowMs-this.time)/1000);this.time=nowMs;
    const raw=signals?.[this.signal];
    if (Number.isFinite(raw)) {this.lastSeen=nowMs;this.target=Math.max(0,Math.min(1,raw));}
    if (this.lastSeen===null || nowMs-this.lastSeen>this.timeoutMs) {this.value=0;this.active=false;return {value:0,active:false,available:false};}
    this.value+=(this.target-this.value)*(1-Math.exp(-this.speed*dt));
    if (!this.active && Number.isFinite(raw) && this.value>this.on) this.active=true;
    else if (this.active && this.value<this.off) this.active=false;
    return {value:this.value,active:this.active,available:Number.isFinite(raw)};
  }
}
