# Atelier

A master design suite for directing, building, reviewing and refining digital experiences. Atelier routes each request to the right design role, drawing on a growing library of specialist skills, reusable components and personal references.

## How it works

Start with `/atelier` and describe the work. The coordinator selects a lead role and only the supporting skills the task needs, while preserving the project's design system and the scope of your request.

| Role | Owns |
|---|---|
| Art Director | Visual direction, composition, typography and imagery |
| Experience Designer | Task flow, controls, recovery and feedback |
| Builder | Implementation, prototypes and scoped changes |
| Critic | Rendered visual critique, taste and coherence |
| Auditor | Evidence-backed accessibility, performance and other measurable checks |
| System Steward | Design tokens and reusable component contracts |
| Curator | Library intake, provenance, duplicates and retrieval |

Animator and Prototype provide supporting expertise. Critic keeps visual opinions separate from Auditor's checkable findings.

## A library that grows with you

Atelier maintains two distinct collections:

- **Personal references:** individually selected designs, with captures and your reasons for liking them. These shape your taste within their recorded context.
- **Reference libraries:** reusable skills, components, techniques and imported packs. These supply implementation options and inspiration.

The project's design system takes precedence over personal taste, which takes precedence over general library defaults. Inferred preferences stay separate from preferences you have confirmed.

“Save this” stores a design you like in one step: Atelier screenshots it at three widths and records your reason (`library.py save`). Only screenshots qualify, so nothing needs review. “Ingest this” routes other new material through classification, duplicate checks, source pinning, review and routing evaluations before making it available. Browse the [organised library](library/INDEX.md) for foundations, specialists, reusable features, recipes and workflows. The [catalogue](skills/atelier/INDEX.md) records routing and provenance; [library notes](docs/library.md) explain how to choose between overlapping resources.

## Use

Copy the coordinator and role directories under `skills/` into your agent's skills directory. Add supporting specialists as needed. Supporting capabilities live under `library/<collection>/<category>/`; copy each selected skill folder into the same flat installed skills directory for discovery. Merge existing installations deliberately rather than overwriting a curated library.

Example requests:

- `/atelier critique this site`
- `/atelier build a pricing page using our design system`
- `/atelier prototype this onboarding flow`
- `/atelier refine the spacing in this component`
- `/atelier ingest this`

This repository contains the framework, 336 imported skills, six adapted specialists, a ThreeUI package reference and reusable tracking features. Your local catalogue can extend it with personal captures and private preferences. Inclusion records availability, not endorsement or exhaustive security review; select only the resources relevant to the task.

## Validation

```sh
node --test tests/*.test.mjs
python3 skills/atelier/scripts/test_library.py
python3 skills/atelier/scripts/test_capture.py   # skips without a browser
python3 skills/atelier/scripts/library.py validate
```

Rendered evidence for Critic and Auditor: `python3 skills/atelier/scripts/capture.py <url-or-file> --out <dir>` (needs `pip install playwright` and `python3 -m playwright install chromium`, or an installed Chrome).

[Baseline evaluations](skills/atelier/evals/README.md) check role routing, scope, precedence and evidence requirements. Component tests check their specific behavior; neither substitutes for verification in the target application.

## Attribution and rights

Source provenance and implementation limitations live with the relevant library items. Original framework material has no broad reuse licence declared. Imported resources retain their own licences and attribution; see the [source registry](library/sources/registry.json). Personal captures remain local.
