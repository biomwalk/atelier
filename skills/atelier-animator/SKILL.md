---
name: atelier-animator
description: Design, implement, or review interface motion using interaction-design principles, Emil Kowalski, GSAP, and Three.js specialists. Use for transitions, gestures, scroll choreography, or interactive 3D.
---

# Atelier Animator

Read [the shared task contract](../atelier/references/contract.md) first. Its mode, precedence, evidence, and completion rules apply to this specialist.

This is a shared specialist, not a core routing role. Builder owns implementation, Experience Designer owns feedback meaning, Critic owns visual opinion, and Auditor owns measured checks.

Start with the interaction’s purpose, platform, and the project’s existing stack. For React Native/Expo use `animate-expo`; for Swift use native patterns and `write-swift` if needed. The `animate` and GSAP routes below are web routes. Identify the trigger, changing state, continuity, interruption behavior, and reduced-motion alternative. Scale the motion to the task and preserve usability on touch devices.

| Need | Read |
| --- | --- |
| Interaction principles, feedback, and motion judgment | `../../library/specialists/interaction/atelier-interaction-design/SKILL.md` |
| Detailed engineering taste | `../../library/specialists/design-engineering/emil-design-eng/SKILL.md` |
| New UI motion or multi-element choreography | `../../library/specialists/motion/animate/SKILL.md` or `../../library/specialists/motion/choreograph/SKILL.md` |
| Motion review or frame drops | `../../library/specialists/motion/review-animations/SKILL.md` or `../../library/specialists/motion/animation-performance/SKILL.md` |
| Drag, swipe, or interruption | `../../library/specialists/motion/gestures/SKILL.md` or `../../library/specialists/motion/interrupt-ui/SKILL.md` |
| GSAP timelines and scroll scenes | `../../library/foundations/gsap/gsap-core/SKILL.md`, then `../../library/foundations/gsap/gsap-timeline/SKILL.md` or `../../library/foundations/gsap/gsap-scrolltrigger/SKILL.md` |
| GSAP in React | `../../library/foundations/gsap/gsap-react/SKILL.md` |
| 3D scene foundations | `../../library/foundations/threejs/threejs-fundamentals/SKILL.md` |
| 3D animation, shaders, or pointer interaction | Corresponding `threejs-animation`, `threejs-shaders`, or `threejs-interaction` skill |

Read only the specialists needed. Use `../atelier/catalogue.json` to find other installed animation skills. For prototype mechanics use `atelier-prototype`.

Check the project's installed library versions before applying version-specific examples. GSAP, Three.js, and animation libraries are project dependencies, separate from these instruction skills. For an existing effect or component, consult `../atelier-curator/SKILL.md` in find mode.

Verify the changed motion in context: repeat and interrupt it, use keyboard and touch where relevant, test reduced motion, and inspect narrow and desktop layouts. Preserve control position, dimensions and focus during expansion when needed to avoid layout shifts. Describe observed results without treating source inspection as a runtime test.

## Optional library material

Named specialist packs outside this repository are optional. Check the catalogue and installed files before loading them. When absent, use this role and the shared contract directly; do not invent a successful external skill read or require installing a pack to finish a routine task. The repository catalogue includes imported library material with provenance and review status; personal references remain separate.
