# Browser integration
Read `source.md` for provenance and limitations. The assets contain math and session support, not a UI. Keep the target project's visual design.

Use HTTPS or localhost and start camera acquisition from the user's explicit enable control. Importing a helper must not activate the camera. Call `stop()` on disable/unmount; stop when hidden if tracking is not needed. Explain camera denial and retain pointer/keyboard operation.

Resolve and pin an actual `@mediapipe/tasks-vision` version in the consuming project's lockfile. Match its WASM version. Supply a reviewed/self-hosted face-landmarker model URL. Model/SDK assets may involve network requests; these helpers do not upload frames. Do not promise offline operation merely because inference is local.

Copy `assets/camera-session.mjs` once into the target project. When combining skills, share one session/model and fan each fresh detection result out to consumers; do not open three cameras or run three detectors. Identical session copies here allow each skill to be installed independently.

```js
import { FaceLandmarker, FilesetResolver } from '@mediapipe/tasks-vision';
import { CameraSession } from './camera-session.mjs';
const session = new CameraSession(video, async () => {
  const fileset = await FilesetResolver.forVisionTasks(pinnedWasmUrl);
  const options = delegate => ({
    baseOptions: {modelAssetPath: modelUrl, delegate},
    runningMode: 'VIDEO', numFaces: 1,
    outputFaceBlendshapes: true,
    outputFacialTransformationMatrixes: true,
  });
  try { return await FaceLandmarker.createFromOptions(fileset, options('GPU')); }
  catch { return await FaceLandmarker.createFromOptions(fileset, options('CPU')); }
});
// From the enable handler: await session.start().
// On each animation frame: const sample = session.update(performance.now()).
// sample === null means no new frame, not a fresh observation.
// sample.result.faceLandmarks.length === 0 means a fresh no-face observation.
// Track last valid observation time separately; expire input even if video freezes.
// On cleanup: cancel your animation loop; session.stop().
```

`detectForVideo` is synchronous. Measure frame cost on target hardware; throttle detection or move supported inference into a worker if needed, while rendering independently. Use monotonic timestamps; detection takes milliseconds and OneEuro filtering takes seconds. Reusing old observations must never reset their age.

Required integration checks: denial, start failure, stop while starting, duplicate starts, no face, frozen video, reacquisition, unmount cleanup, reduced motion and pointer/keyboard fallback. Fixture tests do not prove live camera tracking accuracy. Do not activate the user's camera merely to claim validation.
