// Adapted from biomwalk/TrackerView-site-; see references/source.md.
export function headPosition(result, width, height, {hfovDeg=60, ipdMetres=0.063}={}) {
  const lm=result?.faceLandmarks?.[0], m=result?.facialTransformationMatrixes?.[0]?.data;
  if (!lm?.[468] || !lm?.[473] || !(width>0 && height>0 && hfovDeg>0 && hfovDeg<180 && ipdMetres>0)) return null;
  const yaw=m ? Math.atan2(m[8],m[10]) : 0;
  const pitch=m ? Math.asin(Math.max(-1,Math.min(1,-m[9]))) : 0;
  const a={x:lm[468].x*width,y:lm[468].y*height}, b={x:lm[473].x*width,y:lm[473].y*height};
  const ipdPx=Math.hypot(b.x-a.x,b.y-a.y)/Math.max(Math.cos(yaw),0.5);
  if (!(ipdPx>1e-6)) return null;
  const f=width/2/Math.tan(hfovDeg*Math.PI/360), z=f*ipdMetres/ipdPx;
  const head={x:-((a.x+b.x)/2-width/2)*z/f,y:-((a.y+b.y)/2-height/2)*z/f,z,yaw,pitch};
  return Object.values(head).every(Number.isFinite) ? head : null;
}
export function offAxisFrustum(eye,width,height,near=0.01,far=200) {
  if (![eye?.x,eye?.y,eye?.z,width,height,near,far].every(Number.isFinite) || !(eye.z>0 && width>0 && height>0 && near>0 && far>near)) return null;
  const d=Math.max(eye.z,0.05);
  return {left:(-width/2-eye.x)*near/d,right:(width/2-eye.x)*near/d,top:(height/2-eye.y)*near/d,bottom:(-height/2-eye.y)*near/d,near,far,distance:d};
}
