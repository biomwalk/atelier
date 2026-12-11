# Atelier task contract

Read this before applying a role or local specialist. It defines their shared scope; role documents define the particular judgment to apply. For third-party material, select applicable recommendations rather than adopting its entire workflow.

## Precedence

Within the system and developer rules that govern this session:
1. The user's explicit task instructions and existing authorization.
2. The project's design system, product truth, and repository constraints.
3. The user's confirmed taste profile and relevant exemplars.
4. The selected specialist's applicable guidance.
5. General defaults.

Aesthetic preferences are not permission to hide measured accessibility or usability failures. Report a conflict and propose a compatible correction. Only user-confirmed preferences enter the durable taste profile; agent inferences remain labelled hypotheses. Individually selected personal references shape desired output in their recorded context. Bulk library imports provide optional templates, defaults, and inspiration; importing a pack is never endorsement of its style. Heuristic colour ratios, timing values, fonts, and composition patterns are starting points, not universal requirements.

## Task envelope

Identify the mode, requested surface and scope, platform/stack, established direction, permitted changes, and evidence needed for completion. Keep this brief; do not require a form or approval for routine work.

- **Critique:** inspect rendered evidence and return opinions with reasons and suggested fixes. No edits to the target, live-page CSS injection, or automatic implementation.
- **Audit:** check named requirements and report pass, fail, or untested with evidence. No fixes unless requested. Automated checks do not establish complete accessibility conformance.
- **Tweak:** implement the requested local change, preserve the surrounding design, and verify affected states. A bounded correction to existing tokens across known consumers is also a tweak; the number of consumers does not itself make it a build. Do not start a redesign, generation batch, or project-wide audit.
- **Prototype:** build an isolated runnable exploration of a stated question. Mark simulated data and missing integrations. Finish with the experiment and findings; integration, commits, and publishing require authorization in the task.
- **Build/redesign:** implement the requested surface using a concise direction, existing stack, and relevant requirements. A plan does not introduce an approval gate unless the user requested one or a consequential unresolved choice requires input.
- **Ingest/find:** follow Curator's intake or retrieval path. New material stays staged until review and eval requirements pass.

An explicit mixed request such as “review and fix” permits both phases. Direct use of a role or specialist infers this envelope from the user's request too.

## Ownership and handoffs

Choose one lead for the central question and supporting roles only for distinct questions. Roles are perspectives, not automatic subagents. A handoff carries the same envelope, evidence, and unresolved question; it does not restart the whole process. Builder implements authorized changes; a specialist can guide the implementation without another mandatory role-loading loop.

Critic owns taste judgments; Auditor owns measured checks. Keep their conclusions separate even when one agent performs both. Experience Designer owns task comprehension and flow, not a claim to speak for real users. Stop once the requested question is answered or change is verified; expand only for a directly relevant defect or the user's broader request.

## Evidence and tools

Critic must inspect rendered output. A full responsive page critique normally uses narrow, medium, and wide screenshots (for example 390, 768, 1440 px), plus relevant states. A component uses its actual container sizes. Provided screenshots are valid evidence within their limits. If rendering is unavailable, return a provisional assessment and list what is unverified; code inspection is not a visual verdict.

`python3 <atelier>/scripts/capture.py TARGET --out DIR` produces this evidence in one call: fold and full-page screenshots at 390, 768 and 1440 px, plus `capture.json` with target, time, browser, file hashes, console errors and horizontal overflow per width. Add `--dark` or `--reduced-motion` for those states. Prefer it to ad-hoc browser steps when Playwright is available; another browser tool is fine when it is not. Console errors and overflow are measured facts for Auditor, not taste.

Auditor records target/revision, environment, method/tool version where available, criterion, evidence, and pass/fail/untested. Test viewport, input, and state behavior that the scope actually changes. Use current authoritative requirements when making conformance claims. Never turn a missing tool into a pass.

Use available browser and generation tools according to their instructions. Do not require a particular browser library or seek API credentials merely because a source skill prescribes them. Screenshot/image edits use the available image-editing workflow. For reduced motion, preserve state and information with minimal movement; indicate ongoing work with text or static progress where animation would be distracting.

