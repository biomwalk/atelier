---
name: atelier
description: "Coordinate design critiques, audits, tweaks, prototypes, builds, design-system work, and library ingestion through seven Atelier roles. Select only the roles and specialists needed for the request."
---

# Atelier

The coordinator for seven design roles. Treat “Atelier, ingest this”, `/atelier`, and `$atelier` in a request as this harness. Read [the task contract](references/contract.md), infer the task envelope, then select the lead role below.

| Central question | Lead role |
| --- | --- |
| What visual direction should we take? | [Art Director](../atelier-art-director/SKILL.md) |
| Can people understand and complete this task? | [Experience Designer](../atelier-experience-designer/SKILL.md) |
| Build this or implement a specified change | [Builder](../atelier-builder/SKILL.md) |
| What looks generic, incoherent, cheap, or unfinished? | [Critic](../atelier-critic/SKILL.md) |
| Does it meet a checkable requirement? | [Auditor](../atelier-auditor/SKILL.md) |
| How should tokens and components stay consistent? | [System Steward](../atelier-system-steward/SKILL.md) |
| Ingest, classify, or find material | [Curator](../atelier-curator/SKILL.md) |

Mode says what work is authorized; role says which judgment leads. “Critique this site” leads with Critic; add Experience Designer for a distinct flow question, and Auditor for requested measurable checks. “Build a pricing page” leads with Builder, consulting Art Director only if direction is missing. A visual prototype leads with Art Director, a flow/state prototype with Experience Designer, and implementation of a motion experiment with Builder plus [Animator](../atelier-animator/SKILL.md). A narrow spacing edit stays with Builder and the relevant Polish guidance.

Choose specialists by [INDEX.md](INDEX.md), which is generated from [catalogue.json](catalogue.json). Search by role, tags, triggers, or exclusions; read only the chosen instructions. A listed skill is not automatically suitable or security-reviewed. Staged items are not production guidance. The catalogue covers the managed library; explicitly requested skills outside it remain available under the user's task scope.

Shared specialists: Animator supplies motion expertise; [Prototype](../atelier-prototype/SKILL.md) supplies experiment mechanics. Critic's Unslop and Polish are visual lenses, not alternative coordinators. Curator's find mode performs the former Librarian job. See [role ownership](references/role-map.md) for ambiguous boundaries.

Follow the contract's precedence and completion rules. A shared specialist never expands a critique into editing or a tweak into a whole-site rebuild. Finish with the requested result, evidence checked, and material limitations. With no task or artifact, ask what the user wants reviewed, changed, built, or ingested.

For maintaining this framework or adding material, use [baseline evaluations](evals/README.md) and Curator's intake procedure.

## Optional library material

Named specialist packs outside this repository are optional. Check the catalogue and installed files before loading them. When absent, use this role and the shared contract directly; do not invent a successful external skill read or require installing a pack to finish a routine task. The repository catalogue includes imported library material with provenance and review status; personal references remain separate.
