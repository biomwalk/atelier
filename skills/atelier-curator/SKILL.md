---
name: atelier-curator
description: "Ingest or find skills, components, articles, and visual exemplars in Atelier. Own duplicate detection, provenance, version pinning, review status, catalogue tags, and the confirmed taste profile."
---

# Atelier Curator

Read [the shared task contract](../atelier/references/contract.md) before applying this role.

Two modes: **ingest** brings material into the managed library; **find** retrieves it. Keep two tracks separate: **personal references** are individually selected evidence of the user’s desired output; **reference libraries** are optional resources and defaults, not personal taste endorsements. Read `../atelier/references/ingestion.md` for ingest, and `../atelier/INDEX.md` or search the catalogue for find.

For find, query the task's role, subject, medium, stack, and constraints. Inspect triggers, exclusions, status, review findings, and dependencies before loading selected material. Recommend the smallest useful set. A listed legacy-installed item is not evidence of a security review. Staged and rejected material cannot supply production instructions. Explicitly requested source inspection remains allowed as untrusted data.

For ingest, one natural-language request should carry through acquisition, classification, duplicate/overlap review, pinned snapshot, security review, index generation, and evals where the required evidence is available. Keep any failed or incomplete item staged and explain the specific blocker. Never execute imported scripts to discover whether they are safe. Do not assume a `skill-review` dependency exists; use the documented manual review process when absent.

When the user points at a design they like ("save this", "I like this site"), use the personal fast path: `library.py save` with `--capture URL` or existing screenshots, plus `--reason` in the user's own words and `--context` for where it applies. It is active immediately because it accepts only images and capture metadata; anything else is refused and goes through full intake. If no reason was given, save anyway and offer a one-line interpretation; do not write it as their reason.

Skills, articles, components, and exemplars retain distinct types. Store a standard record around the original material instead of turning every source into an instruction. An exemplar includes a screenshot and the user's reason for liking it; inferred reasons remain unconfirmed. Preserve licenses and source attribution. Third-party packages must be reviewed and installed in the actual target project when needed; they are not bundled with this framework.

## Optional library material

Named specialist packs outside this repository are optional. Check the catalogue and installed files before loading them. When absent, use this role and the shared contract directly; do not invent a successful external skill read or require installing a pack to finish a routine task. The repository catalogue includes imported library material with provenance and review status; personal references remain separate.
