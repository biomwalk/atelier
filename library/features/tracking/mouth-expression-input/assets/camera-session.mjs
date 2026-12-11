// Local extraction support: one camera/model session shared by all three consumers.
// Inject createLandmarker; this module does not download assets or activate on import.
export class CameraSession {
  constructor(video,createLandmarker,mediaDevices=globalThis.navigator?.mediaDevices) {
    Object.assign(this,{video,createLandmarker,mediaDevices});
    this.generation=0;this.stream=null;this.model=null;this.pending=null;this.lastVideoTime=-1;this.lastTimestamp=-1;
  }
  start() {
    if (this.model) return Promise.resolve();
    if (this.pending) return this.pending;
    const token=++this.generation;
    const task=this._start(token);
    this.pending=task;
    task.finally(()=>{if(this.pending===task)this.pending=null;}).catch(()=>{});
    return task;
  }
  async _start(token) {
    let stream,model;
    try {
      stream=await this.mediaDevices.getUserMedia({video:{facingMode:'user',width:{ideal:1280},height:{ideal:720}},audio:false});
      if(token!==this.generation)throw new Error('Camera start cancelled');
      this.stream=stream;this.video.muted=true;this.video.playsInline=true;this.video.srcObject=stream;
      await this.video.play();
      if(token!==this.generation)throw new Error('Camera start cancelled');
      model=await this.createLandmarker();
      if(token!==this.generation)throw new Error('Camera start cancelled');
      this.model=model;
    } catch(error) {
      model?.close();stream?.getTracks().forEach(t=>t.stop());
      if(this.video.srcObject===stream)this.video.srcObject=null;
      if(this.stream===stream)this.stream=null;
      throw error;
    }
  }
  update(nowMs) {
    const v=this.video;
    if(!this.model || v.readyState<2 || v.currentTime===this.lastVideoTime || !Number.isFinite(nowMs) || nowMs<=this.lastTimestamp)return null;
    this.lastVideoTime=v.currentTime;this.lastTimestamp=nowMs;
    return {result:this.model.detectForVideo(v,nowMs),timestampMs:nowMs};
  }
  stop() {
    ++this.generation;this.pending=null;
    this.model?.close();this.model=null;
    const stream=this.stream;stream?.getTracks().forEach(t=>t.stop());
    if(this.video.srcObject===stream)this.video.srcObject=null;
    this.stream=null;this.lastVideoTime=-1;this.lastTimestamp=-1;
  }
}
