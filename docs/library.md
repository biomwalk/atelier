# Library notes

Use the [generated catalogue](../skills/atelier/INDEX.md) to find a capability by role, tags and task. Read its entrypoint only when it applies. Supporting skills supply techniques and components; they do not define Atelier's overall visual direction or replace its roles.

## Interaction components

The current collection includes three independent webcam-input utilities:

| Skill | Capability |
|---|---|
| [Head tracking](../skills/atelier-head-tracking/SKILL.md) | Estimated head position and off-axis perspective |
| [Eye tracking](../skills/atelier-eye-tracking/SKILL.md) | Calibrated gaze estimation and dwell integration guidance |
| [Mouth tracking](../skills/atelier-mouth-tracking/SKILL.md) | Smile/jaw signals with smoothing and hysteresis |

These are optional implementation ingredients. Each includes UI-free modules and integration guidance; combined use shares one camera/model session. Camera activation requires an explicit enable action. Their source is [Trackerview at the pinned revision](https://github.com/biomwalk/TrackerView-site-/tree/3c43be7c6a89a38f68d639b488392cbac8da2cfd), with no source UI, styling, scene or media included.

Vendor SDK/model binaries are external dependencies. Synthetic tests do not establish live-camera accuracy. Source attribution, version assumptions and limitations are recorded within each skill. The upstream repository had no declared licence; publication does not invent a permissive reuse licence.
