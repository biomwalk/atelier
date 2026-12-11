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

“Ingest this” routes new material through classification, duplicate checks, source pinning, review and routing evaluations before making it available. The [catalogue](skills/atelier/INDEX.md) is the entry point for finding supporting capabilities; [library notes](docs/library.md) explain how they fit together.

## Use

Copy the coordinator and role directories under `skills/` into your agent's skills directory. Add supporting specialists as needed. Reusable features live under `library/features/<category>/`; copy each selected feature folder into the same flat installed skills directory for discovery. Merge existing installations deliberately rather than overwriting a curated library.

Example requests:

- `/atelier critique this site`
- `/atelier build a pricing page using our design system`
- `/atelier prototype this onboarding flow`
- `/atelier refine the spacing in this component`
- `/atelier ingest this`

This repository contains the public framework and selected reusable resources. Your local catalogue can extend it with personal captures, private preferences and separately acquired third-party packs. Optional skills named in role documents are discovery suggestions, not bundled dependencies.

## Validation

```sh
node --test tests/*.test.mjs
python3 skills/atelier/scripts/test_library.py
python3 skills/atelier/scripts/library.py validate
```

[Baseline evaluations](skills/atelier/evals/README.md) check role routing, scope, precedence and evidence requirements. Component tests check their specific behavior; neither substitutes for verification in the target application.

## Attribution and rights

Source provenance and implementation limitations live with the relevant library items. No broad reuse licence is granted by this repository. Third-party resources retain their own terms; personal captures and externally acquired packs are not redistributed here.
