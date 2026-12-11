---
name: atelier-eye-tracking
description: "Implement calibrated webcam gaze estimation from iris features, including blink gating and dwell input. Use for approximate gaze targets; head parallax alone belongs to head tracking."
---

# Atelier Eye Tracking

Reusable tracking mechanics from Trackerview. Preserve the user's requested design; its original UI is explicitly excluded. Under Atelier, Builder leads implementation, Experience Designer owns intentional controls and recovery, and Auditor owns measured validation. This skill works independently too; it does not require the other trackers.

Read [browser integration](references/integration.md) and [source](references/source.md). Reuse `assets/head-features.mjs`, `eye-features.mjs`, and `gaze-model.mjs`; head features here are regression inputs, not a head-controlled UI.

Compute head features from a fresh result, then `eyeFeatures(result, width, height, head)`. This returns normalized iris offsets in a face-aligned frame, openness, yaw/pitch, and head position. Missing or degenerate input yields null. Average `eyeBlinkLeft`/`eyeBlinkRight` scores and reject calibration samples at blink >=0.4; do not infer open eyes when scores are unavailable.

Calibration uses a fresh `GazeModel`: clear old calibration first, cover the viewport with a 3x3 grid at 0.06/0.5/0.94 and four interior points at 0.28/0.72, allow roughly 750 ms settling and collect roughly 900 ms per point. Use unique decoded frames and require coverage of every target, not just the model's minimum 20 total samples. Copy no calibration UI from Trackerview; use the target project's design and an accessible cancel path.

`addSample(features, {x,y})` takes normalized targets; `fit()` standardizes 13 features and fits ridge regression (lambda 0.5, unpenalized intercept). Its returned error is training error, not accuracy. Validate held-out targets separately. Recalibrate on camera position, viewport or seating changes; centre-offset correction is only short-term drift compensation. Cancellation must leave a clear uncalibrated state or deliberately restore a previously valid model for the same context.

`predict(features, seconds)` applies OneEuro smoothing and returns normalized x/y with a small overscan [-0.05,1.05]. Convert to the calibrated viewport and reject out-of-bounds hits. During blinks or stale data, pause/reset dwell; holding a cursor for visual continuity never authorizes selecting a stale target. Expire tracking on frozen video even if no new result arrives.

For dwell, use a stable target and roughly 900 ms as a tunable starting point. Reset on target change/loss, allow activation once, then require leaving/rearming; never accumulate time on held samples. Keep ordinary pointer/keyboard selection. Test calibration coverage, invalid samples, drift, head motion, blinking, stale input and repeat activation. This is coarse webcam gaze, not precise eye-tracker hardware or a medical measurement.
