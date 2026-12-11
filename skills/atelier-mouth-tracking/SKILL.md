---
name: atelier-mouth-tracking
description: "Extract smile and jaw-open signals from webcam face blendshapes and map them to intentional controls or animation. Use for mouth-expression input, not speech recognition or emotion inference."
---

# Atelier Mouth Tracking

Reusable tracking mechanics from Trackerview. Preserve the user's requested design; its original UI is explicitly excluded. Under Atelier, Builder leads implementation, Experience Designer owns intentional controls and recovery, and Auditor owns measured validation. This skill works independently too; it does not require the other trackers.

Read [browser integration](references/integration.md) and [source](references/source.md). Use `assets/mouth.mjs`; it includes no flight path, interface, or visual treatment.

`mouthSignals(result)` averages mouthSmileLeft/mouthSmileRight and reads jawOpen, clamping finite values to [0,1]. Missing face or required categories returns null rather than a fabricated measurement. These are expression coefficients, not probabilities of happiness or evidence of intent.

For a continuous effect, map the appropriate coefficient to an application parameter with neutral calibration and bounded smoothing. For a discrete state, `MouthGate` uses frame-rate-independent smoothing and hysteresis. Source smile defaults are on=0.45, off=0.2, speed=12; tune per user. Jaw-open control requires its own thresholds; do not pretend source smile defaults validate jaw gestures.

Call `gate.update(freshSignalsOrNull, nowMs)` every render frame, passing real signals only for fresh detections. No observation must not refresh lastSeen. The gate expires after 250 ms by default and releases active state. Never preserve the source's indefinitely held last smile. `available:false` means no fresh valid input: suspend discrete activations. Compare previous active state to trigger a single rising-edge action and require neutral release before rearming. Reset on disable/reacquisition.

Do not automatically connect a mouth gesture to purchases, sending messages, or other consequential actions. Use an explicit confirmation path appropriate to the target task. Provide pointer/keyboard alternatives and test threshold jitter, sustained expression, jaw versus smile isolation, face loss, frozen video and camera cleanup. Mouth animation is not speech recognition, lip-reading, or a general emotion detector.
