---
name: head-coupled-perspective
description: "Estimate webcam head position and implement head-coupled parallax or off-axis perspective. Use for a screen-as-window effect; gaze target selection belongs to eye tracking."
---

# Head-Coupled Perspective

Reusable tracking mechanics from Trackerview. Preserve the user's requested design; its original UI is explicitly excluded. Under Atelier, Builder leads implementation, Experience Designer owns intentional controls and recovery, and Auditor owns measured validation. This skill works independently too; it does not require the other trackers.

Use `assets/head.mjs` for iris-midpoint/IPD geometry and an asymmetric frustum; `assets/one-euro.mjs` provides smoothing. Read [browser integration](references/integration.md) before wiring the detector and [source](references/source.md) for assumptions.

- `headPosition(result, videoWidth, videoHeight, options)` returns metres with x toward the viewer's right, y up, z away from camera, plus yaw/pitch radians; invalid geometry returns null. It assumes unmirrored detector input. A mirrored preview does not mean detector coordinates should be flipped twice. Verify physical left/right against the target camera.
- IPD defaults to 0.063 m and horizontal FOV to 60 degrees, both estimates. Do not claim measured metric accuracy. Recenter x/y from a neutral valid pose, preserve distance z, and account for the webcam offset relative to the screen.
- Smooth x/y with OneEuro(1.2, 0.8), z with (0.8, 0.3) as tunable source defaults. Reset filters on reacquisition; clamp movement to application-safe bounds. Expire stale input within a chosen short interval (source head fallback was 500 ms).
- Use measured physical screen/canvas dimensions in metres, screen plane z=0, world behind it at negative z. For a subviewport, derive its physical size and centre offset from the display; do not treat the entire display width as a small canvas's width.
- `offAxisFrustum(eye, width, height)` yields near-plane edges. Set camera position `(eye.x, eye.y, frustum.distance)`, identity rotation in screen-local coordinates, then `projectionMatrix.makePerspective(left,right,top,bottom,near,far)` and update its inverse. Do not overwrite with ordinary `updateProjectionMatrix()` afterward. Do not aim the camera at the scene centre: that breaks the window constraint.
- Reduced motion uses a static or reduced-amplitude view. Pointer fallback must be labelled simulated head position. Check centred symmetry, opposite edge movement, resize and loss/recovery without copying Trackerview's scene.
