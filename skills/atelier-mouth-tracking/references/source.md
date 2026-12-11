# Source and scope
Derived from biomwalk/TrackerView-site- at commit `3c43be7c6a89a38f68d639b488392cbac8da2cfd`.
Source: https://github.com/biomwalk/TrackerView-site-/tree/3c43be7c6a89a38f68d639b488392cbac8da2cfd
Reviewed files: `src/tracker.js`, `src/gaze.js`, and tracking portions of `src/main.js`.
The owner requested extraction and public publication. Upstream has no declared licence; this publication does not invent a permissive licence.
No Trackerview UI, styling, scene, preview, debug panel, or visual assets are included. These are implementation ingredients, not taste references.

Source used MediaPipe Tasks Vision `^1.2.3` and a `1.2.3` WASM URL. This records provenance, not a verified install recommendation. At integration, resolve a released SDK version and pin matching JS/WASM and the face-landmarker model. Model and vendor binaries are not bundled or audited here.
Official integration reference: https://developers.google.com/edge/mediapipe/solutions/vision/face_landmarker?tab=Web

The extracted math is tested with synthetic fixtures; physical-camera accuracy, hardware performance, and real-user calibration remain unverified. Original accuracy comments are not guarantees.
