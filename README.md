# Atelier

A design-skill coordinator with seven roles, a curated library, and three reusable webcam-tracking skills extracted from Trackerview. Design opinions and measurable checks stay separate.

## Roles

| Role | Owns |
|---|---|
| Art Director | Visual direction before implementation |
| Experience Designer | Task flow, controls, recovery and feedback |
| Builder | Implementation and scoped changes |
| Critic | Rendered visual critique and taste judgments |
| Auditor | Evidence-backed pass/fail/untested checks |
| System Steward | Tokens and reusable component contracts |
| Curator | Intake, provenance, duplicates and retrieval |

Animator and Prototype are supporting specialists. Project design systems outrank personal taste; confirmed personal references outrank optional template libraries. Individually selected exemplars and bulk imports remain separate catalogue tracks.

## Tracking skills

- `atelier-head-tracking`: estimated head position, smoothing and off-axis screen-as-window projection.
- `atelier-eye-tracking`: iris features, calibrated regression, blink gating and gaze/dwell integration guidance.
- `atelier-mouth-tracking`: smile/jaw coefficients, smoothing, hysteresis and stale-input release.

Each includes UI-free ES modules and integration instructions. Combine them with one camera/model session. Camera activation requires an explicit enable action. No Trackerview UI, scene, CSS or media is included. These are implementation resources, not style references.

Source pin: [TrackerView-site-](https://github.com/biomwalk/TrackerView-site-/tree/3c43be7c6a89a38f68d639b488392cbac8da2cfd). SDK/model binaries are not bundled. Pure math and mocked lifecycle tests are not live-camera accuracy measurements.

## Use

Copy the desired directories under `skills/` into your agent's skills directory. The three tracking skills work independently. Install the coordinator and role folders together for full Atelier routing. Existing skill directories should be merged deliberately rather than overwritten.

Examples: `/atelier critique this site`, `/atelier ingest this`, `use atelier-head-tracking to add a window-like perspective effect`, `use atelier-mouth-tracking to drive this animation with a smile`.

The portable catalogue describes this public core only. Personal captures, private preference history, imported third-party packs, legacy renderers and local run logs are not published. Optional skill names in role docs are discovery suggestions, not bundled dependencies. Your installed full catalogue remains separate.

## Checks

```sh
node --test tests/*.test.mjs
python3 skills/atelier/scripts/test_library.py
python3 skills/atelier/scripts/library.py validate
```

For independent routing evaluations, follow `skills/atelier/evals/README.md`. The 20-case public suite keeps behavioral checks while allowing core-role fallbacks for optional packs.

## Publication and rights

Published at the owner's request. No broad reuse licence is granted by this repository; the upstream Trackerview repository had no declared licence at extraction. Vendor SDKs/models have their own terms. Source attribution is preserved in each tracking skill. No personal website screenshot or third-party skill pack is redistributed.
