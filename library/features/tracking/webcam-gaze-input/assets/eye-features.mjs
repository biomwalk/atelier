// Adapted from Trackerview tracker.js; see references/source.md.
export function eyeFeatures(result,width,height,head) {
  const lm=result?.faceLandmarks?.[0];
  const indices=[33,133,159,145,468,263,362,386,374,473];
  if (!head || !lm || !(width>0 && height>0) || indices.some(i=>!lm[i])) return null;
  const P=i=>({x:lm[i].x*width,y:lm[i].y*height});
  const a=P(33),b=P(263),len=Math.hypot(b.x-a.x,b.y-a.y);
  if (!(len>1e-6)) return null;
  const ax=(b.x-a.x)/len,ay=(b.y-a.y)/len;
  const feat=([outer,inner,top,bottom,iris])=>{
    const o=P(outer),i=P(inner),t=P(top),b=P(bottom),c=P(iris);
    const w=Math.hypot(i.x-o.x,i.y-o.y);
    if (!(w>1e-6)) return null;
    const dx=c.x-(o.x+i.x)/2,dy=c.y-(o.y+i.y)/2;
    return {u:(dx*ax+dy*ay)/w,v:(-dx*ay+dy*ax)/w,open:Math.hypot(t.x-b.x,t.y-b.y)/w};
  };
  const r=feat(indices.slice(0,5)),l=feat(indices.slice(5));
  if (!r||!l) return null;
  const f={u:(r.u+l.u)/2,v:(r.v+l.v)/2,open:(r.open+l.open)/2,yaw:head.yaw,pitch:head.pitch,hx:head.x,hy:head.y,hz:head.z};
  return Object.values(f).every(Number.isFinite)?f:null;
}
