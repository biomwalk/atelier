# Library notes

Use the [generated catalogue](../skills/atelier/INDEX.md) to find a capability by role, tags and task. Read its entrypoint only when it applies. Supporting skills supply techniques and components; they do not define Atelier's overall visual direction or replace its roles.

## Feature library

Reusable features live under `library/features/<category>/<capability>/`. Their catalogue records use `collection: features` and a category such as `tracking`; role skills remain under `skills/`. Installed feature folders remain flat for agent discovery.

The tracking category currently contains:

| Skill | Capability |
|---|---|
| [Head-coupled perspective](../library/features/tracking/head-coupled-perspective/SKILL.md) | Estimated head position and off-axis perspective |
| [Webcam gaze input](../library/features/tracking/webcam-gaze-input/SKILL.md) | Calibrated gaze estimation and dwell integration guidance |
| [Mouth expression input](../library/features/tracking/mouth-expression-input/SKILL.md) | Smile/jaw signals with smoothing and hysteresis |

These are optional implementation ingredients. Each includes UI-free modules and integration guidance; combined use shares one camera/model session. Camera activation requires an explicit enable action. Their source is [Trackerview at the pinned revision](https://github.com/biomwalk/TrackerView-site-/tree/3c43be7c6a89a38f68d639b488392cbac8da2cfd), with no source UI, styling, scene or media included.

Vendor SDK/model binaries are external dependencies. Synthetic tests do not establish live-camera accuracy. Source attribution, version assumptions and limitations are recorded within each skill. The upstream repository had no declared licence; publication does not invent a permissive reuse licence.
