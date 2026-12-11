# The design library

Browse the [library index](../library/INDEX.md) for capabilities, or search the [catalogue](../skills/atelier/INDEX.md) by role and task. Read only the selected skill and its required references. The coordinator and seven roles live under `skills/`; supporting material lives under `library/`.

| Collection | Contents |
|---|---|
| Foundations | Stack and API guidance: Three.js, GSAP, web libraries and component packages |
| Specialists | Focused judgment and methods: critique, polish, interaction, motion, native design and prototyping |
| Features | Reusable behaviors and effects: scroll, pointer input, typography, camera, backgrounds and tracking |
| Recipes | Complete compositions or domain examples: page layouts, illustration, materials, environments, games and procedural film |
| Workflows | Capture, curation, verification, asset production, filmmaking and explicitly requested publishing |

Each item has one primary home and may serve multiple roles. Names remain upstream capability names where possible. Collection/category metadata is searchable; source provenance records the pack and pinned revision independently of the folder structure.

## Choosing between overlapping skills

- **General design:** Art Director sets direction. `frontend-design`, `design-taste-frontend`, `impeccable` and `ui-ux-pro-max` are alternative or narrowly complementary resources. Choose the smallest useful set; do not load four competing full workflows. The project system wins over their defaults.
- **Motion:** Animator owns supporting motion judgment; choose the platform first. Native Expo guidance does not route through web GSAP. `gsap` is a broad recipe; the `gsap-*` foundation skills answer specific API/integration questions.
- **Three.js:** Foundation skills supply mechanics. Scene/game recipes supply examples. Do not import an entire scene to implement one shader or camera behavior.
- **Critique and checks:** Generic-design judgment belongs to Critic even if an upstream name starts with “audit”. Measured performance, accessibility and reproducible failures belong to Auditor. Keep opinions and check results distinct.
- **Prototype:** Atelier Prototype owns the task envelope; `emil-prototype` supplies a technique when applicable. The older local `prototype` source is not republished because its licence/provenance is unresolved.
- **Publishing and social workflows:** Select only for an explicitly requested publication or external action. Installing the library does not authorize posting, deployment or sending messages.
- **Tracking:** Head-coupled perspective, webcam gaze input and mouth-expression input are complementary feature components. Share one camera session when combined. They supply no visual style.

## Provenance and review

This migration adds 336 existing imported skills, six adapted specialists and one pinned ThreeUI package reference. Existing reviewed tracking components remain in `features/tracking`. Each added item includes `PROVENANCE.json`; upstream licences/notices are retained with the source and under [sources](../library/sources/registry.json). Local cache files and node_modules are excluded.

The import is an organisation of existing installed snapshots, not a claim that all 636 bundled executable-source files have been audited or run. No upstream installer or helper ran during sorting. Read applicable code, dependencies and network/file effects before executing an unfamiliar helper. Existing source and binaries may carry their own licences; a pack's MIT label does not relicense third-party content.

The [migration inventory](../library/migration.json) records every placement and the single excluded local prototype. Personal captures and taste-profile history were not imported. ThreeUI is a pinned dependency reference, not vendored node_modules or Pro code.

## Using the repository

The catalogue paths resolve relative to `skills/atelier/`. Browse in place, or install selected skill folders into your agent's flat skills directory with the role/coordinator folders. A selected skill's supporting files must stay together. Use the catalogue to resolve sibling skills that now live in other categories; do not assume adjacent folders imply installation.

Source examples may mention other agents, paths, credentials or third-party tools. They remain examples, not overrides of Atelier's scope, authorization and available-tool rules. Adapt them to the target project, then verify the actual changed behavior.
