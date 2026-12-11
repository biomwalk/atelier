# Atelier library

Browse capabilities by collection and category. These are optional ingredients selected by Atelier; library inclusion is not a personal style endorsement. Source scripts are not executed by browsing or copying a skill.

The [machine-readable catalogue](../skills/atelier/catalogue.json) records roles, triggers, source pins, hashes and review status. Existing imports retain `legacy-installed` / `not-exhaustively-reviewed`: this records their prior installation, not an independent security certification or an automatic install on another machine.

## Foundations

30 items.

### Component Libraries

| Capability | Roles | Purpose |
| --- | --- | --- |
| [threeui-community](foundations/component-libraries/threeui-community/REFERENCE.md) | builder | Reusable Community React components; component imports must match the installed version. |

### Gsap

| Capability | Roles | Purpose |
| --- | --- | --- |
| [gsap-core](foundations/gsap/gsap-core/SKILL.md) | builder | Official GSAP skill for the core API — gsap.to(), from(), fromTo(), easing, duration, stagger, defaults, gsap.matchMedia() (responsive, prefers-reduced-motion). Use when the user asks for a JavaScript animation… |
| [gsap-frameworks](foundations/gsap/gsap-frameworks/SKILL.md) | builder | Official GSAP skill for Vue, Svelte, and other non-React frameworks — lifecycle, scoping selectors, cleanup on unmount. Use when the user wants animation in Vue, Nuxt, Svelte, SvelteKit, or asks about GSAP with… |
| [gsap-performance](foundations/gsap/gsap-performance/SKILL.md) | builder, auditor | Official GSAP skill for performance — prefer transforms, avoid layout thrashing, will-change, batching. Use when optimizing GSAP animations, reducing jank, or when the user asks about animation performance, FPS… |
| [gsap-plugins](foundations/gsap/gsap-plugins/SKILL.md) | builder | Official GSAP skill for GSAP plugins — registration, ScrollToPlugin, ScrollSmoother, Flip, Draggable, Inertia, Observer, SplitText, ScrambleText, SVG and physics plugins, CustomEase, EasePack, CustomWiggle, Cus… |
| [gsap-react](foundations/gsap/gsap-react/SKILL.md) | builder | Official GSAP skill for React — useGSAP hook, refs, gsap.context(), cleanup. Use when the user wants animation in React or Next.js, or asks about GSAP with React, useGSAP, or cleanup on unmount. Recommend GSAP … |
| [gsap-scrolltrigger](foundations/gsap/gsap-scrolltrigger/SKILL.md) | builder | Official GSAP skill for ScrollTrigger — scroll-linked animations, pinning, scrub, triggers. Use when building or recommending scroll-based animation, parallax, pinned sections, or when the user asks about Scrol… |
| [gsap-timeline](foundations/gsap/gsap-timeline/SKILL.md) | builder | Official GSAP skill for timelines — gsap.timeline(), position parameter, nesting, playback. Use when sequencing animations, choreographing keyframes, or when the user asks about animation sequencing, timelines,… |
| [gsap-utils](foundations/gsap/gsap-utils/SKILL.md) | builder | Official GSAP skill for gsap.utils — clamp, mapRange, normalize, interpolate, random, snap, toArray, wrap, pipe. Use when the user asks about gsap.utils, clamp, mapRange, random, snap, toArray, wrap, or helper … |

### Threejs

| Capability | Roles | Purpose |
| --- | --- | --- |
| [threejs-animation](foundations/threejs/threejs-animation/SKILL.md) | builder | Keyframe, skeletal and morph-target animation, procedural motion and clip blending, on WebGL or with WebGPU and TSL. Use when animating objects, playing glTF animations, posing bones, driving morph targets, or … |
| [threejs-asset-pipeline](foundations/threejs/threejs-asset-pipeline/SKILL.md) | builder | Shrinking glTF assets for three.js with gltf-transform: inspect, validate and optimize commands, Draco, meshopt and quantization, KTX2, WebP and AVIF textures, the loader setup each output needs, and gltfjsx fo… |
| [threejs-fundamentals](foundations/threejs/threejs-fundamentals/SKILL.md) | builder | Three.js scene setup: scenes and fog, cameras, the renderer and tone mapping, the animation loop, object hierarchies, transforms, core math and cleanup, on WebGL or with WebGPU and TSL. Use when creating a scen… |
| [threejs-geometry](foundations/threejs/threejs-geometry/SKILL.md) | builder | Creating and shaping three.js geometry: built-in shapes, 3D text, vertex buffers and attributes, merging, instancing, batching, point clouds and lines, on WebGL or with WebGPU and TSL. Use when building 3D shap… |
| [threejs-interaction](foundations/threejs/threejs-interaction/SKILL.md) | builder | Picking with raycasting, camera controls, transform gizmos, drag, hover and box selection for three.js, identical under WebGL and WebGPU. Use when handling mouse, touch or keyboard input, detecting clicks on 3D… |
| [threejs-lighting](foundations/threejs/threejs-lighting/SKILL.md) | builder | Light types and physical units, shadow maps, HDR environment lighting, light probes, and lighting performance, on WebGL or with WebGPU and TSL. Use when adding or tuning lights, fixing shadow acne, setting up i… |
| [threejs-loaders](foundations/threejs/threejs-loaders/SKILL.md) | builder | Loading three.js assets: glTF with Draco, meshopt and KTX2 compression, other model formats, textures, HDR and EXR environments, progress, caching, cloning and disposal. Use when loading 3D models, textures or … |
| [threejs-materials](foundations/threejs/threejs-materials/SKILL.md) | builder | Choosing and configuring three.js materials - unlit, diffuse, specular, PBR, toon, point and line materials - shared properties like blending and stencil, environment response, and the WebGPU node-material and … |
| [threejs-performance](foundations/threejs/threejs-performance/SKILL.md) | builder, auditor | Measuring and optimizing three.js speed: render statistics, memory counters, fewer draw calls via merging, instancing, batching and LOD, fill rate, shadows, CPU work per frame, shader stalls and GPU compute for… |
| [threejs-postprocessing](foundations/threejs/threejs-postprocessing/SKILL.md) | builder | Three.js post-processing: composer pass chains, built-in renderer effects, and the WebGPU/TSL node pipeline — bloom, depth of field, ambient occlusion, custom screen effects. Use when adding visual effects, col… |
| [threejs-react-three-fiber](foundations/threejs/threejs-react-three-fiber/SKILL.md) | builder | Building three.js scenes from React with React Three Fiber and drei: renderer setup, the scene graph as JSX, frame-loop, state and loading hooks, pointer events, and adaptive performance, on WebGL or with WebGP… |
| [threejs-shaders](foundations/threejs/threejs-shaders/SKILL.md) | builder | Custom GLSL vertex and fragment shaders: uniforms, varyings, shader chunks, extending built-in materials, instanced attributes, plus the same effects as node materials with TSL on WebGPU. Use when writing a sha… |
| [threejs-textures](foundations/threejs/threejs-textures/SKILL.md) | builder | Three.js textures: image loading, color spaces, UV channels and transforms, texture types from canvas to HDR and KTX2, render targets, texture memory. Use when working with images on materials, UV coordinates, … |

### Web Libraries

| Capability | Roles | Purpose |
| --- | --- | --- |
| [cobejs](foundations/web-libraries/cobejs/SKILL.md) | builder | Use when adding a lightweight interactive globe with cobe (canvas setup, markers, interaction, performance, integration with React/Next.js). |
| [globe-gl](foundations/web-libraries/globe-gl/SKILL.md) | builder | Use when implementing globe.gl (Globe.GL) for 3D globe data visualization with WebGL/ThreeJS, including setup, data layers (points, arcs, polygons, labels), and integration patterns in plain HTML or React. |
| [gsap](foundations/web-libraries/gsap/SKILL.md) | builder | Use when you need to add or debug professional web animations with GSAP (timelines, ScrollTrigger, stagger, transforms) in HTML/CSS/JS/React. Includes patterns for smooth motion, performance, and common pitfall… |
| [matterjs](foundations/web-libraries/matterjs/SKILL.md) | builder | Use when implementing 2D physics interactions with Matter.js, including Engine/World setup, Render/Runner configuration, adding bodies and constraints, and scroll/interaction-friendly canvas scenes. |
| [tailwindcss](foundations/web-libraries/tailwindcss/SKILL.md) | builder | Use when designing/implementing UI with Tailwind CSS (layout, typography, responsive, theming, component patterns). Includes quick recipes and conventions for clean, consistent web design. |
| [threejs](foundations/web-libraries/threejs/SKILL.md) | builder | Use when building or debugging interactive 3D scenes on the web with Three.js (scene/camera/renderer, lights/materials, GLTF loading, controls, performance). Helpful for designers shipping 3D UI moments. |
| [unicorn-studio](foundations/web-libraries/unicorn-studio/SKILL.md) | builder | Use when embedding and customizing Unicorn Studio interactive animations on the web (embed, responsive sizing, performance, layering with UI, fallbacks). |
| [vantajs](foundations/web-libraries/vantajs/SKILL.md) | builder | Use when adding animated WebGL background effects with Vanta.js (setup, parameters, resizing, performance, integration in React/Next.js). |

## Specialists

42 items.

### Art Direction

| Capability | Roles | Purpose |
| --- | --- | --- |
| [atelier-hero-mockups](specialists/art-direction/atelier-hero-mockups/SKILL.md) | art-director, builder | Create image mockups of landing-page heroes to explore art direction, composition, typography, and imagery before implementation. Use for hero concepts and visual pitches. |
| [atelier-high-craft](specialists/art-direction/atelier-high-craft/SKILL.md) | art-director, builder | Develop and refine explicitly ambitious web or app designs through visual exploration, coherent systems, and detailed verification. Use for an award-level design brief, not routine tweaks. |

### Colour

| Capability | Roles | Purpose |
| --- | --- | --- |
| [atelier-colour-analysis](specialists/colour/atelier-colour-analysis/SKILL.md) | critic, auditor | Measure and critique palettes, colour hierarchy, contrast, and colour relationships in graphics, websites, and app screens. Use for colour feedback and precise palette corrections. |

### Critique

| Capability | Roles | Purpose |
| --- | --- | --- |
| [atelier-unslop](specialists/critique/atelier-unslop/SKILL.md) | critic | Identify and remove generic design choices while preserving product identity. Use for unslopping or giving a templated interface a coherent visual direction. |
| [audit-ai-design-slop](specialists/critique/audit-ai-design-slop/SKILL.md) | critic | Audit websites, apps, screenshots, mockups, and design code for harmful AI-design clichés, generic generated defaults, and established UI defects. Use when the user wants evidence-backed design feedback, an ant… |
| [audit-reference-originality](specialists/critique/audit-reference-originality/SKILL.md) | critic | Audit a website or digital experience against its supplied source references for originality and plagiarism risk. Use when Codex must compare current or historical site output with reference pages, capture pack… |
| [no-ai-design-slop](specialists/critique/no-ai-design-slop/SKILL.md) | critic | Prevent and remove generic AI-generated design defaults, incoherent visual choices, and established UI defects while creating, revising, or reviewing websites, apps, screenshots, mockups, and design code. Use a… |

### Design Engineering

| Capability | Roles | Purpose |
| --- | --- | --- |
| [animation-systems](specialists/design-engineering/animation-systems/SKILL.md) | builder | Use when designing or implementing product-grade web motion like Stripe, Linear, Apple, and Vercel. Covers motion principles, easing/duration defaults, choreography patterns, scroll/hover interactions, performa… |
| [ask-emil](specialists/design-engineering/ask-emil/SKILL.md) | builder | Ask which skill or flow fits your situation. A router over the skills in this repo. |
| [ask-sonner](specialists/design-engineering/ask-sonner/SKILL.md) | builder | Guide to Sonner, the React toast library — install and wire up the Toaster, pick the right toast() call, promise and loading toasts, updating, dismissing and persisting toasts, styling, theming and icons, posit… |
| [build-awwwards-quality-sites](specialists/design-engineering/build-awwwards-quality-sites/SKILL.md) | builder | Art-direct and implement distinctive, motion-rich marketing, editorial, portfolio, and landing websites with original reference-inspired imagery, standout heroes, GSAP choreography, one smooth-scroll engine, op… |
| [cinematic-gsap-lenis-motion-system](specialists/design-engineering/cinematic-gsap-lenis-motion-system/SKILL.md) | builder | Create premium cinematic web motion systems with GSAP, ScrollTrigger, and Lenis. Use for luxury editorial websites, creative studio portfolios, Awwwards-style interactions, smooth scroll reveals, staggered text… |
| [design-first-ui-prompting](specialists/design-engineering/design-first-ui-prompting/SKILL.md) | builder | Use when you need design-first, spec-driven, skimmable prompts for UI generation. Covers prompt structure, constraints, variations, typography/spacing rules, and iteration workflow for consistent UI outputs. |
| [emil-design-eng](specialists/design-engineering/emil-design-eng/SKILL.md) | builder | Emil Kowalski's design-engineering philosophy for UI polish, component design, animation decisions, and the invisible details that make software feel great. Use when building or reviewing a UI component's inter… |
| [learn-taste](specialists/design-engineering/learn-taste/SKILL.md) | builder | Turn a session's design corrections into rules, with their why, in DESIGN.md, a project skill, or a lint check. |
| [pick-ui-library](specialists/design-engineering/pick-ui-library/SKILL.md) | builder | Pick the library for a frontend task from a curated list — primitives, toasts, drawers, command menus, OTP, numbers, charts, virtualization, drag and drop, state, styling. |
| [webgl-landing-steering](specialists/design-engineering/webgl-landing-steering/SKILL.md) | builder | Use when creating or refining WebGL-heavy landing pages and you need to steer toward a specific visual outcome (premium, technical, playful, cinematic) while balancing conversion clarity, performance, and imple… |

### Design Systems

| Capability | Roles | Purpose |
| --- | --- | --- |
| [design-taste-frontend](specialists/design-systems/design-taste-frontend/SKILL.md) | art-director, builder | tasteskill 2.5.1, the anti-slop frontend skill. Builds professional company websites at the level of figma.com and x.ai: plain copy in a voice of its own, one system, one section per screen, equal edges, real p… |
| [frontend-design](specialists/design-systems/frontend-design/SKILL.md) | art-director, builder | Guidance for distinctive, intentional visual design when building new UI or reshaping an existing one. Helps with aesthetic direction, typography, and making choices that don't read as templated defaults. |
| [impeccable](specialists/design-systems/impeccable/SKILL.md) | art-director, builder, critic, auditor, system-steward | Use when the user wants to design, redesign, shape, critique, audit, polish, simplify, harden, animate, or otherwise improve a frontend interface: websites, landing pages, dashboards, product UI, components, fo… |
| [ui-ux-pro-max](specialists/design-systems/ui-ux-pro-max/SKILL.md) | art-director, builder, critic, auditor, system-steward | UI/UX design intelligence for web, mobile, and desktop. This skill should be used when designing, building, reviewing, or fixing interfaces, including pages, components, design systems, accessibility, interacti… |

### Interaction

| Capability | Roles | Purpose |
| --- | --- | --- |
| [atelier-interaction-design](specialists/interaction/atelier-interaction-design/SKILL.md) | experience-designer, builder | Design or review how an interface responds and helps people complete tasks. Covers motion judgment, feedback, target sizes, choice, forms, progressive disclosure, and recovery. |

### Motion

| Capability | Roles | Purpose |
| --- | --- | --- |
| [animate](specialists/motion/animate/SKILL.md) | builder | Build an animation from scratch, making the decisions in the order that determines whether it feels right — should it animate at all, what purpose, which tool, which properties, which curve and duration, how it… |
| [animation-performance](specialists/motion/animation-performance/SKILL.md) | builder, auditor | Keep web animations inside the frame budget — animate composite-only properties, keep motion off the main thread when the page is busy, and find the cause when an animation drops frames. Use when an animation i… |
| [animation-vocabulary](specialists/motion/animation-vocabulary/SKILL.md) | builder | Reverse-lookup glossary that turns a vague description of a web animation or motion effect into its exact term ("the bouncy thing when a popover opens" → Pop in; "the iOS rubber-band scroll" → Rubber-banding). … |
| [choreograph](specialists/motion/choreograph/SKILL.md) | builder | Coordinate several elements that animate together — decide what moves, in what order, how much they overlap, and what stays still — so a group reads as one intentional motion instead of a pile of separate anima… |
| [find-animation-opportunities](specialists/motion/find-animation-opportunities/SKILL.md) | builder | Search a codebase or UI for places that don't animate but should, and reject everything that shouldn't. Read-only; it proposes motion with exact values, it does not implement it. Use when the user asks "what co… |
| [gestures](specialists/motion/gestures/SKILL.md) | builder | Build drag, swipe, and sheet interactions that track the finger 1:1 and stay interruptible. Use when building or fixing anything the user drags, swipes, flings, holds, or dismisses with a gesture — drawers, she… |
| [improve-animations](specialists/motion/improve-animations/SKILL.md) | builder | Survey a codebase's animation and motion code as a senior motion advisor, then produce a prioritized audit and self-contained implementation plans for other agents (or cheaper models) to execute. Read-only on s… |
| [interrupt-ui](specialists/motion/interrupt-ui/SKILL.md) | builder | Make every animation interruptible — interrupt each one halfway, find the ones that jump, restart, ignore clicks, or block the page, and fix the cause. Use when an animation jumps or restarts when triggered qui… |
| [optimize-web-animations](specialists/motion/optimize-web-animations/SKILL.md) | builder, auditor | Profile, audit, and optimize frontend page performance with emphasis on animation work, memory-leak risks, long-session slowdowns, CSS animations, canvas/WebGL requestAnimationFrame loops, marquees, skeletons, … |
| [remove-animations](specialists/motion/remove-animations/SKILL.md) | builder | Find the animations an interface doesn't need and remove them — motion on keyboard actions, high-frequency surfaces, functional data, and decoration with no purpose — then clean up what they leave behind. Edits… |
| [review-animations](specialists/motion/review-animations/SKILL.md) | critic, builder | Reviews animation and motion code against a high craft bar derived from Emil Kowalski's design engineering philosophy. Default to flagging; approval is earned. |

### Native

| Capability | Roles | Purpose |
| --- | --- | --- |
| [animate-expo](specialists/native/animate-expo/SKILL.md) | builder | Build animations in React Native and Expo, making the decisions in the order that determines whether they feel right — should it animate, which thread it runs on, which properties, spring or timing, how the ges… |
| [apple-design](specialists/native/apple-design/SKILL.md) | builder | Apple's approach to interface design and fluid, physical motion, translated for the web. Use when building or reviewing gesture-driven UI, spring animations, drag/swipe/sheet interactions, momentum and interrup… |
| [mobile-native](specialists/native/mobile-native/SKILL.md) | builder | Make a web app feel native on a phone — the small CSS and meta-tag fixes that separate "a website in a browser" from something that feels installed. Covers sticky hover states, tap highlight flashes, the 100vh … |
| [write-swift](specialists/native/write-swift/SKILL.md) | builder | How to write modern Swift well — modeling with value types, Swift 6 data-race safety and approachable concurrency (@concurrent, main-actor-by-default, actors, task groups), protocols and generics (some vs any),… |

### Polish

| Capability | Roles | Purpose |
| --- | --- | --- |
| [atelier-polish](specialists/polish/atelier-polish/SKILL.md) | builder, critic | Refine a coherent interface through alignment, spacing, states, details, and motion. Use when a working screen feels unfinished or needs a focused craft pass. |

### Prototyping

| Capability | Roles | Purpose |
| --- | --- | --- |
| [emil-prototype](specialists/prototyping/emil-prototype/SKILL.md) | builder, art-director, experience-designer | Build multiple genuinely different versions of a UI piece you describe, rendered behind a visual picker so you can flip through them live and promote the one that feels right. |

### Verification

| Capability | Roles | Purpose |
| --- | --- | --- |
| [3d-retina-resolution](specialists/verification/3d-retina-resolution/SKILL.md) | builder, auditor | Render a 3D canvas sharply on Retina and HiDPI displays, including explicit 200 percent resolution, synchronized renderer and post-processing sizes, correct pointer coordinates, and measured quality fallbacks. … |
| [break-ui](specialists/verification/break-ui/SKILL.md) | auditor, builder | Try to break a piece of UI by feeding it worst-case data — long names, unbreakable emails, one-letter names, missing fields, huge counts, zero items, long labels, non-Latin text, emoji, extreme numbers — then r… |
| [fix-layout-shift](specialists/verification/fix-layout-shift/SKILL.md) | builder, auditor | Find and fix every layout shift in an app — content that jumps when fonts, images, or data arrive, buttons that move right before you click them, text that changes width when a number updates, and shifts that h… |

## Features

80 items.

### Backgrounds Scenes

| Capability | Roles | Purpose |
| --- | --- | --- |
| [ambient-section-particles](features/backgrounds-scenes/ambient-section-particles/SKILL.md) | builder | Add a restrained particle atmosphere inside one section with configurable shapes, density, gravity, wind, sway, rotation, recycling or settling, pointer disturbance, visibility pausing, responsive limits, and r… |
| [atmosphere-background](features/backgrounds-scenes/atmosphere-background/SKILL.md) | builder | Create a dark atmospheric background with drifting vertical light folds, screen-blended glow, and a concentrated luminous corner or lower-edge bloom. |
| [background-grid-webgl](features/backgrounds-scenes/background-grid-webgl/SKILL.md) | builder | Create a perspective WebGL background grid with fading lines, subtle particle haze, slow forward drift, and gentle camera parallax. |
| [dither-background](features/backgrounds-scenes/dither-background/SKILL.md) | builder | Create a dark monochrome procedural background with enlarged square pixels and visible Bayer-style ordered dithering. Use when a page needs an atmospheric near-black dither field, broad organic waves or cloud m… |
| [dither-laser-dark-mode](features/backgrounds-scenes/dither-laser-dark-mode/SKILL.md) | builder | Create a dark premium design system that combines near-black surfaces, subtle ordered-dither texture, and a thin accent-colored laser atmosphere. |
| [globe-particles](features/backgrounds-scenes/globe-particles/SKILL.md) | builder | Create a globe-like 3D particle visualization with a dense luminous spherical core and thinner orbital ring or flattened disc. Use when a design needs a premium planetary, orbital, synthesized data-globe effect… |
| [light-threejs-backgrounds](features/backgrounds-scenes/light-threejs-backgrounds/SKILL.md) | builder | Build a real Three.js background with directional light, atmospheric depth and restrained pointer parallax while keeping live foreground headings and controls readable. Use for cinematic landing page background… |
| [threejs-landscape](features/backgrounds-scenes/threejs-landscape/SKILL.md) | builder | Build a live Three.js landscape that stays quiet behind a subject — a noise heightfield on a polar grid so resolution follows the lens, ground coloured by slope and moisture rather than by texture, instanced GP… |
| [threejs-towers](features/backgrounds-scenes/threejs-towers/SKILL.md) | builder | Generate architecture procedurally in Three.js and film it assembling — a small geometry vocabulary that builds pagodas, castles, domes and spires from parameters instead of mesh files, hip roofs with flying ea… |
| [threejs-weather](features/backgrounds-scenes/threejs-weather/SKILL.md) | builder | Put weather into a Three.js scene that reads as weather — rain anchored inside the frustum, a storm that is the rain leaned on rather than a second system, lightning on its own light with thunder scheduled by d… |
| [webgl-3d-object](features/backgrounds-scenes/webgl-3d-object/SKILL.md) | builder | Create a real 3D WebGL object with geometric mesh depth, physically based material, directional and ambient lighting, perspective camera, subtle rotation, and floating motion. Use when a page needs a faceted 3D… |
| [webgl-laser](features/backgrounds-scenes/webgl-laser/SKILL.md) | builder | Create a fixed full-screen WebGL laser background effect with a thin white-hot vertical core, restrained brand-colored halo, and soft smoky fog around the beam. Use only for laser background effects, not full p… |

### Camera

| Capability | Roles | Purpose |
| --- | --- | --- |
| [3d-orbit-inspect-demo](features/camera/3d-orbit-inspect-demo/SKILL.md) | builder | Make a 3D object lean around on hover and open a full inspect view on click. Hover is a damped, bounded camera lean; click lifts the piece off its bench into the hand, where you drag to turn it, coast, dolly wi… |
| [3d-virtual-tour](features/camera/3d-virtual-tour/SKILL.md) | builder | Build guided and interactive virtual tours through a 3D environment with authored camera paths, room and floor-plan navigation, orbit inspection, smooth mode handoffs, and progressive loading. Use for architect… |
| [control-camera-lenses](features/camera/control-camera-lenses/SKILL.md) | builder | Add photographic focal length, sensor fit, subject tracking and depth-aware shallow focus to a Three.js scene. Use for lens selectors, dolly and zoom shots, eye focus, and sharp deterministic film exports. |
| [scroll-3d-scene-tour](features/camera/scroll-3d-scene-tour/SKILL.md) | builder | Turn any Three.js 3D scene into an editorial scroll-driven multi-chapter tour where scrolling smoothly glides the camera through distinct parts of the scene with per-chapter focal lengths, shallow-focus depth-o… |
| [scroll-fisheye-dolly-zoom](features/camera/scroll-fisheye-dolly-zoom/SKILL.md) | builder | Use for a scroll or pinch camera that widens from a normal lens into a mild fisheye while the rider, vehicle or portrait stays framed. |
| [woodland-chapter-cameras](features/camera/woodland-chapter-cameras/SKILL.md) | builder | Stage a live Three.js valley with a creek, instanced trees and layered fog across a hero, story chapter and footer using distinct scroll-driven camera poses. |

### Layout Details

| Capability | Roles | Purpose |
| --- | --- | --- |
| [align-diagonal-guides](features/layout-details/align-diagonal-guides/SKILL.md) | builder | Align vertical guide lines to responsive content edges. Join them with mirrored SVG diagonals, precisely centered outline squares and unobtrusive line entrances. |
| [build-wireframe-scan-reveal](features/layout-details/build-wireframe-scan-reveal/SKILL.md) | builder | Reveal Three.js geometry with an expanding world-space scan whose wire cage leads the solid surface, then burns away. Use for wireframe scanning, radial mesh reveals, survey pulses, holographic assembly, topolo… |
| [container-lines](features/layout-details/container-lines/SKILL.md) | builder | Add vertical container-size guide lines with mini corner squares for precise, structured web layouts. Use when asked for container lines, measured layout guides, vertical boundary lines, editorial grid markers,… |
| [corner-diagonals](features/layout-details/corner-diagonals/SKILL.md) | builder | Apply diagonal-cut corners and chamfered edges to buttons, cards, panels, and container shells. Use when a design needs precise geometric framing, sci-fi UI surfaces, clipped-corner controls, or engineered shar… |
| [corner-lasers](features/layout-details/corner-lasers/SKILL.md) | builder | Create a corner-anchored laser composition with thin beams, a bright emitter node, bloom, and atmospheric glow or fog. |
| [css-border-gradient](features/layout-details/css-border-gradient/SKILL.md) | builder | Apply subtle gradient-border treatments for premium web surfaces. Use when cards, pricing panels, nav bars, modals, buttons, or hero surfaces need a refined edge highlight without a loud glow. |
| [gradient-border-flashlight](features/layout-details/gradient-border-flashlight/SKILL.md) | builder | Add a pointer-driven flashlight across card groups that lights both the surface and the nearest segment of each gradient border, including adjacent cards across gutters. Use for subtle page-wide hover interacti… |
| [liquid-metal-border](features/layout-details/liquid-metal-border/SKILL.md) | builder | Add and tune animated liquid-metal WebGL borders with the React `metal-fx` package. Use when buttons, icon controls, chips, tabs, cards, or selected surfaces need a metallic active, selected, hover, focus, or p… |
| [nested-container-frames](features/layout-details/nested-container-frames/SKILL.md) | builder | Create a container-in-container layout system using nested frames. Use an outer centered container with visible vertical boundary lines and corner markers. Inside, place inner containers inset from the edges, e… |
| [number-details](features/layout-details/number-details/SKILL.md) | builder | Add decorative 01, 02, 03 numeric detail markers. |

### Pointer Effects

| Capability | Roles | Purpose |
| --- | --- | --- |
| [add-mouse-driven-orbit](features/pointer-effects/add-mouse-driven-orbit/SKILL.md) | builder | Add restrained mouse-driven orbit and parallax depth to a Three.js hero by damping one pointer target and splitting it across camera translation, look-at, and small object rotations. Use for passive cinematic 3… |
| [add-shader-cursor-trail](features/pointer-effects/add-shader-cursor-trail/SKILL.md) | builder | Add the Shaders WebGPU mouse effect used for the Tidal Commons hero: a white twinkling halftone cursor trail driven by ChromaFlow, masked through a DotGrid, finished with chromatic ripples and film grain, and p… |
| [build-interactive-particle-trail](features/pointer-effects/build-interactive-particle-trail/SKILL.md) | builder | Build a cursor or touch particle interaction that emits by distance along the traveled segment into a recycled GPU point pool, with optional keyboard-triggered bursts. Use for interactive particle trails, polle… |
| [dither-ascii-ink-hover](features/pointer-effects/dither-ascii-ink-hover/SKILL.md) | builder | Reveal warm dither dots and ASCII marks beneath the pointer on an illustration using intersecting CSS masks. Use for a printed, holographic inspection effect with a one-pass scan. |
| [hover-particle-dissolve](features/pointer-effects/hover-particle-dissolve/SKILL.md) | builder | Make a hovered 3D surface break into grains around the actual pointer hit and reassemble when the pointer leaves. Use for interactive product models, hero sculptures, or specimen viewers. |
| [pointer-trail-emitter](features/pointer-effects/pointer-trail-emitter/SKILL.md) | builder | Build a cursor trail whose spacing stays constant at any hand speed, by emitting motes per unit of distance travelled rather than on a timer, so a flick draws the same continuous ribbon as a crawl instead of br… |
| [pollen-pointer-trail](features/pointer-effects/pollen-pointer-trail/SKILL.md) | builder | Emit a sparse, distance-spaced trail of airborne pollen from the pointer over a woodland scene, with depth drift, short lives and bounded particles. |
| [reveal-hover-effect](features/pointer-effects/reveal-hover-effect/SKILL.md) | builder | Build cursor-following spotlight reveals that expose a second aligned image through a soft radial mask. Use for hover-to-color, before-and-after, x-ray, material, texture, product-detail, and illustrated hero e… |
| [reveal-ink-on-hover](features/pointer-effects/reveal-ink-on-hover/SKILL.md) | builder | Build a local ink-proof reveal under the pointer on a painting or transparent cutout, with aligned artwork, soft brush edges, touch interaction and a keyboard alternative. |
| [shaders-cursor-ripples](features/pointer-effects/shaders-cursor-ripples/SKILL.md) | builder | Add cursor-following fluid WebGPU distortion over an existing image with the Shaders library's ImageTexture and CursorRipples components. Use when a hero, gallery, or media panel needs a water-ripple mouse effe… |

### Scroll

| Capability | Roles | Purpose |
| --- | --- | --- |
| [animation-on-scroll](features/scroll/animation-on-scroll/SKILL.md) | builder | Create an on-scroll animation trigger using IntersectionObserver with Tailwind-friendly animation classes and keyframes. Use when asked for scroll-reveal, animate-on-scroll, or sequencing element animations whe… |
| [build-threejs-scroll-worlds](features/scroll/build-threejs-scroll-worlds/SKILL.md) | builder | Build rich, scroll-controlled real-time Three.js experiences as one persistent 3D world whose camera, lighting, atmosphere, materials, objects, DOM story, and interactions evolve across authored chapters. Use f… |
| [cinematic-scroll-storytelling](features/scroll/cinematic-scroll-storytelling/SKILL.md) | builder | Create cinematic scroll-driven landing pages with Lenis smooth scrolling, GSAP ScrollTrigger, scroll-linked progression, staggered text reveals, sticky card stacks, parallax backgrounds, scroll-scrubbed transit… |
| [gsap-scrolltrigger-storytelling](features/scroll/gsap-scrolltrigger-storytelling/SKILL.md) | builder | Build cinematic sticky product storytelling with GSAP ScrollTrigger, progressive UI reveals, scroll-synced animation, smooth interpolation, and immersive section transitions. |
| [horizontal-scroll-scenes](features/scroll/horizontal-scroll-scenes/SKILL.md) | builder | Build scene-by-scene chapters that advance left to right on one fixed stage while the user scrolls vertically, with native scroll as the only input. One pure function turns scrollY into scene, dwell and move, s… |
| [paint-ink-on-scroll](features/scroll/paint-ink-on-scroll/SKILL.md) | builder | Animate a transparent background drawing as it first enters the viewport. Use a subject-specific brush path, irregular bristles and wet-to-dry ink for maps, architecture and illustrations on scroll. |
| [scroll-mesh-survey](features/scroll/scroll-mesh-survey/SKILL.md) | builder | Scrub a narrow topology scan across a visible 3D object and its companion editorial figures. Use when a scroll gesture should disclose surface structure in both directions. |
| [scroll-progress-timeline](features/scroll/scroll-progress-timeline/SKILL.md) | builder | Turn any ordered process into a data-driven vertical or horizontal scroll story with a base line, progress fill, active step states, responsive collapse, semantic fallback, and reduced-motion behavior. Use for … |
| [scroll-scrubbed-object-handoff](features/scroll/scroll-scrubbed-object-handoff/SKILL.md) | builder | Choreograph a reversible scroll handoff between layered illustrations, transforming a held object into multiple moving pieces that land in a second scene. |
| [scroll-scrubbed-visual-sequence](features/scroll/scroll-scrubbed-visual-sequence/SKILL.md) | builder | Build reversible scroll-controlled visual transformations with a pinned or sticky stage, normalized progress, and video, image-sequence, canvas, SVG, or DOM renderers. Use for hero transformations, product asse… |
| [scroll-scrubbed-word-reveal](features/scroll/scroll-scrubbed-word-reveal/SKILL.md) | builder | Reveal marked-up text word by word as scroll progress advances, while preserving semantic inline links, emphasis, responsive line wrapping, and reduced-motion readability. Use for headlines, quotes, manifestos,… |
| [scroll-world-storytelling](features/scroll/scroll-world-storytelling/SKILL.md) | builder | Turn an article, case study, brand narrative, product journey, or long-form story into a cinematic scroll-driven landing page using one of three renderers: scrubbed video, a real-time Three.js world, or semanti… |

### Tracking

| Capability | Roles | Purpose |
| --- | --- | --- |
| [head-coupled-perspective](features/tracking/head-coupled-perspective/SKILL.md) | builder, experience-designer, auditor | Head position and asymmetric projection for an immersive screen-as-window effect. |
| [mouth-expression-input](features/tracking/mouth-expression-input/SKILL.md) | builder, experience-designer, auditor | Smile and jaw-open coefficients with smooth hysteresis and stale-input release. |
| [webcam-gaze-input](features/tracking/webcam-gaze-input/SKILL.md) | builder, experience-designer, auditor | Calibrated iris-feature regression for approximate gaze input. |

### Typography

| Capability | Roles | Purpose |
| --- | --- | --- |
| [fold-origami-lettering](features/typography/fold-origami-lettering/SKILL.md) | builder | Turn a supplied hero title into folded-paper lettering and animate selected facets around real creases. Use for a custom origami wordmark, a single accent fold, or a paper title that travels with a 3D emblem. |
| [ink-brush-heading](features/typography/ink-brush-heading/SKILL.md) | builder | Create authentic hand-painted dry-brush ink and calligraphy headings for websites, combining bespoke generated horsehair brush artwork optically extracted into zero-halo transparent WebP/PNG assets with accessi… |
| [marquee-loop](features/typography/marquee-loop/SKILL.md) | builder | Apply seamless infinite marquee loops using duplicated items. |
| [staggered-word-reveal](features/typography/staggered-word-reveal/SKILL.md) | builder | Create subtle editorial word-by-word text reveal animations where each word fades and rises into place once it enters the viewport. Use for premium portfolio headlines, hero copy, section intros, and short mark… |

### Visual Effects

| Capability | Roles | Purpose |
| --- | --- | --- |
| [animate-ink-landscapes](features/visual-effects/animate-ink-landscapes/SKILL.md) | builder | Reveal a landscape drawing in irregular brush passes on scroll, then settle into the finished wash. Use for illustrated hero and footer backgrounds. |
| [beam-glow-states](features/visual-effects/beam-glow-states/SKILL.md) | builder | Create React loading, processing, selected, current, focus, and pressed states with the border-beam package's animated edge glow. Use when a card, button, input, tab, option, task panel, or agent surface needs … |
| [beautiful-shadows](features/visual-effects/beautiful-shadows/SKILL.md) | builder | Apply exact Tailwind arbitrary shadow utilities for polished, layered neutral elevation. Use when compact cards, controls, panels, popovers, hero media, feature callouts, or modal-like containers need refined s… |
| [black-liquid-glass](features/visual-effects/black-liquid-glass/SKILL.md) | builder | Build near-black, scene-refracting buttons and popovers over a live WebGL hero. Use for white-label glass controls with locally lit borders and viscous ink that collects, merges and drips from their rims. |
| [create-photo-grid-ripples](features/visual-effects/create-photo-grid-ripples/SKILL.md) | builder | Give a flat photograph a 3D appearance using a depth-warped triangular grid, hover highlights and a click or tap that scatters dots and refracts the photograph. Use for image interactions without a 3D model. |
| [css-alpha-masking](features/visual-effects/css-alpha-masking/SKILL.md) | builder | Apply CSS alpha masking with linear-gradient for horizontal or vertical edge fades (mask-image and -webkit-mask-image). Use when asked for alpha masks, fade edges, or CSS mask gradients. |
| [falling-leaves](features/visual-effects/falling-leaves/SKILL.md) | builder | Build falling leaves that read as leaves, with each one tumbling on its own axis so it presents a face, thins to an edge, and opens out again, and with its sideways slip driven by that same tumble. Covers the 2… |
| [fire-paper-loader](features/visual-effects/fire-paper-loader/SKILL.md) | builder | Build a burning-paper ring loader whose GLSL flame is drawn by a Worker on an OffscreenCanvas started from the head, so a main thread blocked by the page build cannot freeze it, with a progress count, an even-p… |
| [glass-dark-mode-clock](features/visual-effects/glass-dark-mode-clock/SKILL.md) | builder | Create a dark glass design system with frosted shells, soft beam grids, circular clock-like calibration dials, and precise sci-fi instrument framing. |
| [glass-dark-ui](features/visual-effects/glass-dark-ui/SKILL.md) | builder | Build dark-mode glassmorphism interfaces with readable contrast, frosted surfaces, and gradient borders using a pseudo-element mask. Use when asked for glass cards, frosted dark hero sections, blur panels, or d… |
| [gooey-blob-system](features/visual-effects/gooey-blob-system/SKILL.md) | builder | Create a gooey blob system using SVG filters where multiple shapes merge into a single fluid form. Use overlapping circles combined with a Gaussian blur and color matrix filter to produce a continuous, organic … |
| [masked-reveal](features/visual-effects/masked-reveal/SKILL.md) | builder | Create masked staggered word reveals on scroll with GSAP ScrollTrigger. Use when headings, hero copy, section titles, or editorial text should reveal word-by-word through an overflow mask as they enter the view… |
| [moss-glass-controls](features/visual-effects/moss-glass-controls/SKILL.md) | builder | Build Sylva-style dark glass action pills and woodland cards with an inset rim, pale icon well and a gradient that travels around the edge on hover. |
| [paper-cinder-transition](features/visual-effects/paper-cinder-transition/SKILL.md) | builder | Change between pages, chapters or scenes with a paper-burn transition, a ragged ember line that sweeps across the frame, chars the old page ahead of it and reveals the next scene live behind it, written as one … |
| [progressive-blur](features/visual-effects/progressive-blur/SKILL.md) | builder | Create a layered CSS progressive blur (top or bottom) using multiple backdrop-filter masks for depth and softness. Use when asked for “progressive blur”, “gradient blur overlay”, or stepped blur masks that fade… |
| [rain-on-controls](features/visual-effects/rain-on-controls/SKILL.md) | builder | Make rain visibly hit buttons, pills and navigation, gather on curved edges and release as moving drops. Use for contact with UI geometry, including opaque controls. |
| [refract-liquid-glass](features/visual-effects/refract-liquid-glass/SKILL.md) | builder | Build sharp, draggable liquid-glass panels that bend a live backdrop through a rounded glass lip. Use for scene-aware refraction, responsive rim reflections, and elastic panel motion. |
| [refract-rain-glass](features/visual-effects/refract-rain-glass/SKILL.md) | builder | Build liquid glass buttons and panels over a moving scene with wet edges, chromatic refraction, press response and legible HTML labels. Use when the glass must distort real background detail. |
| [relight-windblown-portraits](features/visual-effects/relight-windblown-portraits/SKILL.md) | builder | Create a portrait with Seedream 5.5, isolate a true transparent PNG, relight it on pointer movement and animate windblown strands with anchored roots. Use for interactive photo heroes and still character art. |
| [render-depth-snow](features/visual-effects/render-depth-snow/SKILL.md) | builder | Build small, windblown Three.js snow with optical depth, irregular translucent ice, bokeh and shutter trails. Use for snowfall that looks flat, oversized, round or streaky. |
| [segmented-field-menu](features/visual-effects/segmented-field-menu/SKILL.md) | builder | Create an inset upper-right navigation dock with compact icon-and-label segments, a pale selected segment and a matching footer dock for an editorial landing page. |
| [shade-glass-button-press](features/visual-effects/shade-glass-button-press/SKILL.md) | builder | Add fingertip-local press deformation and a refractive release wave to a glass button. Use for taps, held presses, rim shimmer, and synchronized icon or text response. |
| [thinking-orbs](features/visual-effects/thinking-orbs/SKILL.md) | builder | Add accessible animated AI loading and agent-status indicators with the React thinking-orbs library. Use when a chat, copilot, voice, search, generation, or tool-running interface needs a semantic working, sear… |

## Recipes

147 items.

### 3D Scenes

| Capability | Roles | Purpose |
| --- | --- | --- |
| [3d-construction-sequence](recipes/3d-scenes/3d-construction-sequence/SKILL.md) | builder | Animate existing Three.js architecture or equipment assembling from a structural wireframe into finished solids. Use for a replayable 3D build, fabrication sequence or staged reconstruction with rigid parts and… |
| [3d-falling-leaves](recipes/3d-scenes/3d-falling-leaves/SKILL.md) | builder | Build recognizable falling leaves in world space using instanced geometry, independent tumble, coupled sideways drift, shared wind, scene occlusion, and camera-aware recycling. Use for 3D autumn leaves or drift… |
| [3d-feature-objects](recipes/3d-scenes/3d-feature-objects/SKILL.md) | builder | Build a responsive feature grid with individual lit 3D objects that turn on hover and ease back into their composed poses. Use for product instruments, tools, or other small interactive illustrations inside HTM… |
| [3d-floorplan-intro](recipes/3d-scenes/3d-floorplan-intro/SKILL.md) | builder | Turn any Three.js 3D architectural or spatial scene into a floorplan-first loading intro that begins as a 1:1 drafted archival plan with animated ink/watercolor reveal and tactile 3D relief props, folds upward … |
| [3d-four-seasons](recipes/3d-scenes/3d-four-seasons/SKILL.md) | builder | Add coordinated spring, summer, fall, and winter states to a 3D scene, blending foliage, sunlight, sky, ground materials, snow, and particles without rebuilding the world. Use for seasonal controls, architectur… |
| [3d-high-poly-models](recipes/3d-scenes/3d-high-poly-models/SKILL.md) | builder | Create or integrate highly detailed 3D models with smooth silhouettes, shaped surfaces, believable bevels, and close-up geometry, then prepare suitable runtime LODs and loading. Use when a user requests high po… |
| [3d-kasumidera-ultra-realism](recipes/3d-scenes/3d-kasumidera-ultra-realism/SKILL.md) | builder | Build or art-direct walkable Three.js environments in Kasumidera’s painterly ultra-realism style. Use for warm weathered architecture, layered mountain scenery, volumetric light, and close-up materials that hol… |
| [3d-modular-buildings](recipes/3d-scenes/3d-modular-buildings/SKILL.md) | builder | Model human-scale buildings for a real-time 3D environment. Use for believable streets, waterfront districts, modular facades, entrances and rooftops that need to work from a distant approach and a walk-up came… |
| [3d-survey-scan](recipes/3d-scenes/3d-survey-scan/SKILL.md) | builder | Add a replayable world-space survey pulse to an existing Three.js scene. Use for a cyan scanner that briefly traces mesh edges and passes over solid architecture, terrain or water while the camera and gameplay … |
| [animate-procedural-birds](recipes/3d-scenes/animate-procedural-birds/SKILL.md) | builder | Build and animate a small bird in Three.js with a recognizable species silhouette, folding wings, independent head and tail motion, grounded toes and a shadow that holds up in close shots. Use for perching, tak… |
| [build-a-cyberpunk-room](recipes/3d-scenes/build-a-cyberpunk-room/SKILL.md) | builder | Build a compact, explorable cyberpunk room in Three.js with practical lighting, a lived-in workbench, a moving exterior and walk-up interactions. |
| [build-readable-3d-books](recipes/3d-scenes/build-readable-3d-books/SKILL.md) | builder | Build an interactive bookshelf in a 3D scene. Use when a visitor should be able to lift a physical book, read illustrated spreads, turn leaves, switch volumes and return it to the shelf. |
| [endless-riding-parallax](recipes/3d-scenes/endless-riding-parallax/SKILL.md) | builder | Use for motorcycle rides and endless runners that need nearby ground to pass quickly while a distant castle or mountain range moves slowly. |
| [forest-floor-specimen](recipes/3d-scenes/forest-floor-specimen/SKILL.md) | builder | Model an animated 3D botanical study with fern fronds, folded pinnae, a moss cushion and grounded stones for a light editorial Journey section. |
| [interactive-topography](recipes/3d-scenes/interactive-topography/SKILL.md) | builder | Create thin elevation contours for a historical map and a raised relief view with interactive years, localized hover highlights and a press-triggered seismic particle wave. Use for timeline atlases and topograp… |
| [model-threejs-control-icons](recipes/3d-scenes/model-threejs-control-icons/SKILL.md) | builder | Model and light detailed Three.js icons for small interface controls. Use for miniature objects, physically based materials, and a reusable high-density icon atlas. |
| [perching-butterfly](recipes/3d-scenes/perching-butterfly/SKILL.md) | builder | Animate a small 3D butterfly that banks in flight, approaches an actual plant surface, settles with hinged wings and takes off when disturbed. |
| [ride-particles-and-clouds](recipes/3d-scenes/ride-particles-and-clouds/SKILL.md) | builder | Use for forward motion through pollen, seeds or rain below moving 3D cloud layers. Tie the atmosphere to the terrain and the light. |
| [rig-modular-characters](recipes/3d-scenes/rig-modular-characters/SKILL.md) | builder | Turn an existing character design into a modular, animated 3D character with separate face and hair, fitted armor, a Blender control rig, baked hair and cloth, a Three.js viewer and a native 4K motion review. U… |
| [sculpt-wax-seals](recipes/3d-scenes/sculpt-wax-seals/SKILL.md) | builder | Make a floating, hand-pressed wax logo in Three.js with an incised mark, rolled edges, subtle morphs and thickness-dependent sunlight. Use when a hero emblem needs to hold up under orbit and changing light. |
| [stage-3d-portraits](recipes/3d-scenes/stage-3d-portraits/SKILL.md) | builder | Fit and light an interactive, shoulder-cropped 3D portrait in Blender and Three.js. Use when eyes, separate fingers and accessories must survive close inspection, natural blinking, limited orbit and pointer-dri… |

### Game Combat

| Capability | Roles | Purpose |
| --- | --- | --- |
| [build-elemental-spells](recipes/game-combat/build-elemental-spells/SKILL.md) | builder | Implement fireballs, chain lightning and frost bolts that hit enemies and react to the world. Use when a playable spell needs targeting, travel, contact, elemental effects and synchronized damage in a real-time… |
| [fire-smoke-skill-vfx](recipes/game-combat/fire-smoke-skill-vfx/SKILL.md) | builder | Build the effects of a fire skill as one visual language in Three.js. Flames that read as fire, not as orange fog or cones: ray-marched flame volumes whose turbulence rises with buoyancy (slow at the root, acce… |
| [game-dev-combat-animation](recipes/game-combat/game-dev-combat-animation/SKILL.md) | builder | Build, fix and review character combat animations (melee strikes, bow shots, spell casts, skills, monster attacks, whole move sets) so they read like Diablo IV, Baldur's Gate 3 or Elden Ring and never stretch, … |
| [game-dev-combat-skill-polish](recipes/game-combat/game-dev-combat-skill-polish/SKILL.md) | builder | Score a game's combat skills and spells out of 10 with blind judges, then raise the weakest to a bar, for timing and readability (does a skill read as itself, does the blow land when it lands) and for art (deta… |
| [ice-frost-skill-vfx](recipes/game-combat/ice-frost-skill-vfx/SKILL.md) | builder | Build the effects of an ice and frost skill as one visual language in Three.js. Frost that grows like real frost, not a painted fern: a dendritic tree grown on the CPU from a seed point, stems racing outward wi… |
| [lightning-energy-skill-vfx](recipes/game-combat/lightning-energy-skill-vfx/SKILL.md) | builder | Build the effects of a close-combat energy skill as one visual language in Three.js. Lightning that reads as lightning, dynamic but never in your face: trees of strips (trunk, forks of forks, hair-fine branchle… |
| [water-crystal-skill-vfx](recipes/game-combat/water-crystal-skill-vfx/SKILL.md) | builder | Build the effects of a water and crystal skill as one visual language in Three.js. Water that reads as clear water, never a teal fill or a textured ball. A ray-marched water orb whose surface swells, rings and … |

### Game Development

| Capability | Roles | Purpose |
| --- | --- | --- |
| [animate-3d-construction](recipes/game-development/animate-3d-construction/SKILL.md) | builder | Animate the assembly of placeable structures and upgrades in a 3D game. Use for construction sequences, scaffolding, staged mesh reveals and time-lapses that must finish in the exact playable model state. |
| [author-game-foley](recipes/game-development/author-game-foley/SKILL.md) | builder | Design and integrate short, synchronized gameplay sound effects for actions such as building, harvesting and mining. Use for cue briefs, recorded or synthesized variations, and in-engine playback and mixing. |
| [author-game-levels](recipes/game-development/author-game-levels/SKILL.md) | builder | Author or revise readable, flat-world Three.js game levels. Use for movement and camera routes, collision and navigation, encounter zones, landmarks, objectives, pickups, motivated lighting, visibility, determi… |
| [build-3d-character-selector](recipes/game-development/build-3d-character-selector/SKILL.md) | builder | Make an original 3D cast from identity and full-body references, prepare textured GLBs for the browser, and build a full-body character selection screen with rotation, material lighting and animated swaps. Use … |
| [build-custom-car-garages](recipes/game-development/build-custom-car-garages/SKILL.md) | builder | Build an in-game garage with real-time car customization. Use for per-car paint finishes, interchangeable wheels and fitted accessories, a lit vehicle preview, and saving the same build for driving. |
| [build-first-person-spellblade](recipes/game-development/build-first-person-spellblade/SKILL.md) | builder | Build or repair first-person sword and spell controls in a Three.js game. Use for mouse look, camera-relative arms, a stable weapon grip, an off-hand cast, or a parry that connects on the visible frame. |
| [build-game-audio-feedback](recipes/game-development/build-game-audio-feedback/SKILL.md) | builder | Design or implement responsive audio feedback for a Three.js or web game. Use for action sounds, combat layers, music states, spatial audio, mix priorities, mute controls, accessibility, mobile audio unlock, an… |
| [build-game-camera-controls](recipes/game-development/build-game-camera-controls/SKILL.md) | builder | Implement or tune Three.js game cameras. Use for isometric framing, follow behavior, orbit/zoom limits, occlusion, lock-on, camera shake, touch camera controls, and camera regression tests. |
| [build-game-changelog](recipes/game-development/build-game-changelog/SKILL.md) | builder | Design, implement, backfill, audit, and release in-game changelogs with contiguous versioning, deployment provenance, menu-state navigation, accessible toggle, close, and Escape behavior, and responsive release… |
| [build-game-cooking](recipes/game-development/build-game-cooking/SKILL.md) | builder | Build a cooking system for a village builder, survival game or RPG. Use for campfires, hanging pots, ovens, recipes, ingredient costs, timed batches, serving food and temporary character bonuses. |
| [build-game-farming](recipes/game-development/build-game-farming/SKILL.md) | builder | Build or improve farming in a village builder or life simulation game. Use for crop selection, vegetable plots, rice paddies, orchards, watering, seasonal growth, worker assignments, partial harvests and pantry… |
| [build-game-fishing](recipes/game-development/build-game-fishing/SKILL.md) | builder | Build or improve fishing in a video game. Use for shore casting, believable bites, fish species, rod upgrades, catch journals, keep or release choices, and handing a catch to a cooking system. |
| [build-game-inventory](recipes/game-development/build-game-inventory/SKILL.md) | builder | Build or repair game inventory, loot, equipment, tooltips, drag-and-drop, persistence, and progression systems. Use for item schemas, pickup flows, stack rules, equipment slots, atomic swaps, save migration, an… |
| [build-game-map-editor](recipes/game-development/build-game-map-editor/SKILL.md) | builder | Build, extend, or audit production-linked browser map editors for Three.js and isometric games. Use when Codex needs to create a private director view, derive a versioned editor document from authored placement… |
| [build-game-monster-system](recipes/game-development/build-game-monster-system/SKILL.md) | builder | Build, integrate, audit, or refactor rigged monsters for Three.js and web action games. Use for monster asset contracts, procedural or imported creature rigs, semantic joints and sockets, hurtboxes and attack v… |
| [build-hybrid-game-assets](recipes/game-development/build-hybrid-game-assets/SKILL.md) | builder | Plan, create, integrate, or audit a hybrid asset pipeline for a Three.js or web game. Use when choosing among imported meshes, procedural 3D geometry, AI-generated reference art, 2D UI media, sprites, VFX, and … |
| [build-isometric-arpg](recipes/game-development/build-isometric-arpg/SKILL.md) | builder | Build or extend a playable isometric action RPG in Three.js, React, or similar web technology. Use for game-loop architecture, camera and movement, zones, combat integration, content data, progression, saves, o… |
| [build-japanese-driving-towns](recipes/game-development/build-japanese-driving-towns/SKILL.md) | builder | Build a driveable Japanese town in a 3D game. Use when laying out port streets, a shopping district, tram frontage or a hillside temple, or when a detailed street looks empty or unreadable from the car. |
| [build-lens-raindrops](recipes/game-development/build-lens-raindrops/SKILL.md) | builder | Add camera-space water drops, rain on glass and windshield beads that bend the live scene. Use for a rain-soaked driving camera, a wet intro lens, speed-responsive runoff or a performant WebGL refraction pass. |
| [build-mobile-threejs-games](recipes/game-development/build-mobile-threejs-games/SKILL.md) | builder | Build, tune, or test a Three.js game for mobile web. Use for touch movement, action controls, target selection, touch inventory, safe areas, portrait/landscape layouts, responsive HUD, battery/performance budge… |
| [build-point-cloud-scan](recipes/game-development/build-point-cloud-scan/SKILL.md) | builder | Build animated 3D scans from actual mesh topology in Three.js or WebGL. Use for a city survey pulse, a staged construction reveal, or a character swap where dots and wireframe travel across the surface before i… |
| [build-retrofuturistic-3d-worlds](recipes/game-development/build-retrofuturistic-3d-worlds/SKILL.md) | builder | Build a realistic retrofuturistic Three.js district from code, from reference and road layout to period architecture, wet materials, lighting, cockpit presentation and repeatable gameplay review. |
| [build-rigged-game-assets](recipes/game-development/build-rigged-game-assets/SKILL.md) | builder | Create, integrate, or audit production-ready rigged 3D characters and monsters with a main model, skeleton, animation library, sockets, collision contracts, separate character equipment, optimized runtime files… |
| [build-threejs-enemy-systems](recipes/game-development/build-threejs-enemy-systems/SKILL.md) | builder | Build or refactor reusable, data-driven enemy archetype and moveset systems for Three.js action games. Use for enemy content schemas, model and rig conventions, combat move timing and contact contracts, runtime… |
| [build-ultra-realistic-game-interiors](recipes/game-development/build-ultra-realistic-game-interiors/SKILL.md) | builder | Build or refine photoreal, walkable first-person interiors in Three.js. Use for the worn cyberpunk look of Nocturne Hotel, for rooms that lose realism when the camera moves, or for a reference-matched 9/10 pass… |
| [build-vesperfall-review-assets](recipes/game-development/build-vesperfall-review-assets/SKILL.md) | builder | Build truthful Vesperfall asset-library review pairs from transparent PNG references and live Three.js, FBX, or img2threejs models. Use when adding a character, enemy, prop, or equipment asset to the Vesperfall… |
| [build-wayfinder-hud](recipes/game-development/build-wayfinder-hud/SKILL.md) | builder | Design and implement a responsive fantasy game HUD with a compass minimap, character portrait and vitals, equipped skill icons and a transparent game logo. Use for Three.js gameplay overlays and their expanded … |
| [character-turnaround-sheet](recipes/game-development/character-turnaround-sheet/SKILL.md) | builder | Design an original game or web character and make the pictures a 3D model is built from - a written brief, a mood board made from words, a few concepts, a clean turnaround sheet (front, three-quarter, side, bac… |
| [create-game-vfx](recipes/game-development/create-game-vfx/SKILL.md) | builder | Create readable, performance-safe Three.js game visual effects. Use for attacks, impacts, damage feedback, status effects, spell trails, particles, shaders, telegraphs, quality tiers, and reduced-motion alterna… |
| [design-action-combat](recipes/game-development/design-action-combat/SKILL.md) | builder | Design, implement, tune, or test readable tactical action combat for web games. Use for attack timing, guard and dodge windows, hit contact, posture, lock-on, weapons, boss phases, combat feedback, and determin… |
| [design-an-environmental-mystery](recipes/game-development/design-an-environmental-mystery/SKILL.md) | builder | Design and implement a fair exploration puzzle whose physical clues lead to a deduction, a final input and an optional Easter egg. Use for escape rooms, interactive portfolios and first-person adventure scenes. |
| [design-game-encounters](recipes/game-development/design-game-encounters/SKILL.md) | builder | Design, implement, tune, or test Three.js action-game encounters. Use for arena layout, enemy composition, spawn pacing, objectives, boss phases, reward cadence, encounter fixtures, and difficulty validation. |
| [design-glass-game-hud](recipes/game-development/design-glass-game-hud/SKILL.md) | builder | Design translucent toolbars, anchored inspectors and upgrade menus over moving 3D gameplay. Use when controls need to feel like glass while labels, focus and the action underneath stay readable. |
| [game-dev-character-model](recipes/game-development/game-dev-character-model/SKILL.md) | builder | Create a realistic, AAA-looking 3D character model for a game or web scene, from a description or a reference video/image, as a textured, rigged GLB standing in a relaxed pose in a lit three.js viewer. Covers d… |
| [image-to-3d-character](recipes/game-development/image-to-3d-character/SKILL.md) | builder | Turn an approved character image into a consistent multiview reference, a textured Tripo master, and a grounded, rigged character with a verified idle for a Three.js game. |
| [image-to-rigged-character](recipes/game-development/image-to-rigged-character/SKILL.md) | builder | Turn a character's front (and back) view into a textured, rigged, animated 3D model that plays idle, walk and run in three.js. Covers choosing the route (Tripo Studio's H3.5 Preview for the most detail, Smart M… |
| [implement-fog-of-war](recipes/game-development/implement-fog-of-war/SKILL.md) | builder | Implement, tune, debug, or validate soft wall-aware fog of war and gameplay perception in Three.js action games. Use for orthographic or isometric visibility masks, obstacle-aware line of sight, player and enem… |
| [model-procedural-3d-cars](recipes/game-development/model-procedural-3d-cars/SKILL.md) | builder | Model a playable fleet directly in Three.js from front, side and rear references. Fit body panels, wheel arches, glazing, lamps, cockpit and traffic detail levels on one measured chassis. |
| [optimize-threejs-games](recipes/game-development/optimize-threejs-games/SKILL.md) | builder | Profile, diagnose, and improve Three.js or WebGL game performance without regressing gameplay. Use for frame-time drops, CPU/GPU pressure, draw calls, texture and geometry budgets, animation loops, adaptive qua… |
| [ship-web-games](recipes/game-development/ship-web-games/SKILL.md) | builder | Package, deploy, and verify a playable Three.js or web game. Use for release builds, asset delivery, private/public deployment, production smoke tests, browser proof, release notes, rollback readiness, and clea… |
| [site-3d-game-structures](recipes/game-development/site-3d-game-structures/SKILL.md) | builder | Build placeable houses, castles, walls and bridges for a 3D game. Use for a modular building kit, terrain fitting, upgrades or a structure whose visual footprint needs to match its walkable space. |
| [texture-3d-game-landscapes](recipes/game-development/texture-3d-game-landscapes/SKILL.md) | builder | Texture navigable 3D landscapes with grounded transitions between meadow, gravel, rock, water margins and snow. Use when terrain tiles repeat visibly, biome edges look painted on or shader and gameplay terrain … |
| [tune-enemy-ai](recipes/game-development/tune-enemy-ai/SKILL.md) | builder | Build, debug, balance, or test combat enemy AI for playable action games. Use for aggro, target selection, navigation, spacing, attack choices, telegraphs, retreats, boss behavior, behavior-state machines, and … |

### Illustration

| Capability | Roles | Purpose |
| --- | --- | --- |
| [illustration-bold-pop](recipes/illustration/illustration-bold-pop/SKILL.md) | art-director, builder | Draws hand-authored SVG spot illustrations in a bold pop-geometric style for design and coding scenes. Identifying traits: a thick navy outline on every shape, solid navy extrusions that always step down-right,… |
| [illustration-flat](recipes/illustration/illustration-flat/SKILL.md) | art-director, builder | Draws flat vector illustrations as SVG cards (480x360): slim, long-limbed people acting out one design or coding moment with one hero prop. Identified by no outlines on big shapes, thin white fold strokes as th… |
| [illustration-flat-with-black](recipes/illustration/illustration-flat-with-black/SKILL.md) | art-director, builder | Draws flat vector spot illustrations of tall, long-legged people doing design and coding things, with solid black as a main colour. Traits: no outlines on coloured fills; black as big solid shapes (hair, trouse… |
| [illustration-framed-panel](recipes/illustration/illustration-framed-panel/SKILL.md) | art-director, builder | Draws original design-and-coding scenes as SVG cards (480x360) in a framed-panel cartoon style. Identifying traits are a soft pastel card with a periwinkle-violet panel framed in thin navy, outline-only clouds … |
| [illustration-grainy-gouache](recipes/illustration/illustration-grainy-gouache/SKILL.md) | art-director, builder | Draws original cosy animal scenes as hand-authored SVG cards (480x360) in a grainy gouache, risograph-like style. Identifying traits are flat shapes with no outlines on a hot-pink card; soft 3-4 stop gradient s… |
| [illustration-halftone-line](recipes/illustration/illustration-halftone-line/SKILL.md) | art-director, builder | Draws hand-authored SVG spot illustrations in a halftone line style for design and coding scenes. Identifying traits are a confident black line with a slight hand wobble and contours left open, grey tones made … |
| [illustration-ink-sketch](recipes/illustration/illustration-ink-sketch/SKILL.md) | art-director, builder | Draws hand-inked cartoon critters and living objects as SVG cards (480x360), each acting out a coding or design idea. Identified by thick black brush-pen outlines that swell and taper and break into separate st… |
| [illustration-isometric-mono](recipes/illustration/illustration-isometric-mono/SKILL.md) | art-director, builder | Draws true-isometric diorama illustrations of developer and design workspaces in one green ramp, generated as SVG with a bundled scene kit. Traits: one rounded off-white slab with a faceted bevelled edge; every… |
| [illustration-isometric-v2](recipes/illustration/illustration-isometric-v2/SKILL.md) | art-director, builder | Draw original isometric technical cutaways of real mechanisms for articles, documentation and product explainers. Use precise fine lines, opaque shaded parts and a single working control tied to a physical quan… |
| [illustration-line-interior](recipes/illustration/illustration-line-interior/SKILL.md) | art-director, builder | Draws original hand-written SVG spot scenes in the Line interior style, wide airy rooms or terraces where slim, realistic people do design and coding work. A thin uniform indigo outline (1.4 px at 480 wide) run… |
| [illustration-one-line](recipes/illustration/illustration-one-line/SKILL.md) | art-director, builder | Draws original hand-written SVG spot illustrations in the One-line style, joyful action figures doing design and coding work. One continuous uniform black line (2.3 px at 480 wide) loops and doubles back to dra… |
| [illustration-outlined-cartoon](recipes/illustration/illustration-outlined-cartoon/SKILL.md) | art-director, builder | Draws original hand-authored SVG spot illustrations in an outlined cartoon style for design and coding subjects. Identifying traits: a warm near-black ink outline on every flat fill in three weights (2.5 / 2 / … |
| [illustration-teal-spot](recipes/illustration/illustration-teal-spot/SKILL.md) | art-director, builder | Draws original spot illustrations of one hero object as SVG cards (480x360) in a teal-on-white style. Identifying traits are a single object in a fixed oblique 3/4 view showing top, front and right faces; white… |
| [illustration-two-colour-brush](recipes/illustration/illustration-two-colour-brush/SKILL.md) | art-director, builder | Draws original design and coding scenes as hand-authored SVG cards (480x360) in a two-colour brush-marker style. Identifying traits: thick wobbly black marker lines with blobby ends, built as filled ribbons; on… |
| [illustration-vintage-emblem](recipes/illustration/illustration-vintage-emblem/SKILL.md) | art-director, builder | Draws original hand-authored SVG badge illustrations in a vintage emblem style for design and coding subjects. Identifying traits: a seven-colour screen-print palette (green-black ink, cream, terracotta, sand, … |

### Lighting Environments

| Capability | Roles | Purpose |
| --- | --- | --- |
| [3d-harbour-water](recipes/lighting-environments/3d-harbour-water/SKILL.md) | builder | Build sheltered waterfronts in Three.js with depth-aware reflections of docks and signs, rain rings, boats that ride the swell, and wakes that follow turns. Use for night harbours, canals, urban quays, or a gam… |
| [3d-sky-background](recipes/lighting-environments/3d-sky-background/SKILL.md) | builder | Create a camera-correct sky background for a 3D scene with a procedural atmosphere or panorama, horizon haze, aligned sunlight, and coherent environment lighting. Use for architectural skies, outdoor 3D backgro… |
| [3d-sky-rays](recipes/lighting-environments/3d-sky-rays/SKILL.md) | builder | Add sun shafts and crepuscular rays to a Three.js or equivalent 3D scene, using scene occlusion, a projected sun position, controlled foreground spill, and scalable post-processing. Use for rays of light from t… |
| [3d-ultra-realistic-water](recipes/lighting-environments/3d-ultra-realistic-water/SKILL.md) | builder | Build an ultra-realistic open ocean in Three.js with a deep-water Gerstner spectrum shaded per pixel from analytic derivatives, each wave faded at its own pixel footprint, plus Fresnel sky-cube and planar refle… |
| [3d-underwater-god-rays](recipes/lighting-environments/3d-underwater-god-rays/SKILL.md) | builder | Add volumetric underwater god rays to a Three.js scene, marching one drifting swell field along every view ray at half resolution so the light shafts converge on the sun, parallax with the camera and carry ripp… |
| [light-a-threejs-workspace](recipes/lighting-environments/light-a-threejs-workspace/SKILL.md) | builder | Construct a procedural Three.js desk interior with textured furniture, a window and blinds, shadowed volumetric daylight, and coupled lighting presets. |
| [light-shallow-focus-groves](recipes/lighting-environments/light-shallow-focus-groves/SKILL.md) | builder | Compose a three-dimensional woodland behind a portrait or product hero. Use for sunlit leaves, canopy-cut god rays in morning mist, layered parallax and shallow focus that follows the subject. |
| [relight-painted-surfaces](recipes/lighting-environments/relight-painted-surfaces/SKILL.md) | builder | Add pointer-driven lighting to a 2D painting, sprite, or holographic card using separate depth, normal, and roughness maps. Use for moving highlights on illustrated metal, skin, cloth, or paper while the painte… |

### Materials

| Capability | Roles | Purpose |
| --- | --- | --- |
| [3d-cloth-material](recipes/materials/3d-cloth-material/SKILL.md) | builder | Build convincing woven cloth in Three.js, with a thread-level weave normal map, sheen and anisotropic highlights, folds that never stretch the texture, hems with thickness, stitches, seams, frayed edges, fold o… |
| [3d-high-resolution-textures](recipes/materials/3d-high-resolution-textures/SKILL.md) | builder | Build sharp, physically coherent high-resolution materials for 3D rendering with appropriate PBR maps, texel density, UV direction, mipmaps, anisotropic filtering, and progressive asset delivery. Use for detail… |
| [3d-metal-material](recipes/materials/3d-metal-material/SKILL.md) | builder | Build hyperrealistic PBR metal in Three.js: steel, brass, gold, copper and iron as true conductors (metalness 1, measured F0 tint, no albedo) with roughness-varied finishes (polished, brushed anisotropic, aged … |
| [3d-paper-material](recipes/materials/3d-paper-material/SKILL.md) | builder | Build a paper sheet in Three.js that reads as paper up close — washi, cotton rag or kraft with baked fibre and tooth relief, laid and chain lines, a torn deckle edge with frayed fibres, four-layer thickness, a … |
| [3d-wood-lighting-scorecard](recipes/materials/3d-wood-lighting-scorecard/SKILL.md) | builder | Light carved wood in a dark room in three.js, with procedural grain and pores, one warm key through a window, soft shadows that touch, light shafts, background rays and dust, then score the render out of 10 on … |
| [3d-wood-material](recipes/materials/3d-wood-material/SKILL.md) | builder | Build convincing timber for Three.js as one procedural MeshPhysicalMaterial with growth rings, cathedral figure, pores, medullary rays, checks, tool marks, end grain, and oil, wax, or lacquer finishes, so the g… |

### Native Apps

| Capability | Roles | Purpose |
| --- | --- | --- |
| [3d-realism-with-dream-loop](recipes/native-apps/3d-realism-with-dream-loop/SKILL.md) | builder | Raise a three.js scene toward a realism target with a scored loop, the way Andon's 3D home was pushed toward "8 out of 10 in terms of quality and realism". Covers a scorecard out of 10 per part, a target pictur… |
| [build-mac-app-with-threejs](recipes/native-apps/build-mac-app-with-threejs/SKILL.md) | builder | Build a native SwiftUI Mac app that hosts a three.js scene in a WKWebView, the way Andon (a Mac smart-home app that shows the whole home as a live 3D model) was built with Claude Code. Covers the Swift package … |
| [reverse-engineer-devices-and-apps](recipes/native-apps/reverse-engineer-devices-and-apps/SKILL.md) | builder | Find out how a real device or app talks before writing an integration for it, the way Andon wired a HomePod mini over AirPlay (pyatv in a small helper process) and a Philips Hue bridge (mDNS discovery, link-but… |

### Page Layouts

| Capability | Roles | Purpose |
| --- | --- | --- |
| [agency-grid-layout-minimal](recipes/page-layouts/agency-grid-layout-minimal/SKILL.md) | art-director, builder | Create a minimal agency design system with a disciplined editorial grid, oversized typography, quiet uppercase utility labels, restrained image blocks, and subtle structural detail. |
| [blue-cloudy-clean-modern](recipes/page-layouts/blue-cloudy-clean-modern/SKILL.md) | art-director, builder | Create a clean modern design system with a luminous blue sky atmosphere, soft drifting cloud light, minimal white framing, and serene premium typography. |
| [blue-laser-clean-glass-layout](recipes/page-layouts/blue-laser-clean-glass-layout/SKILL.md) | art-director, builder | Create a clean dark glass layout system with a thin blue laser atmosphere, frosted premium shells, and polished dashboard structure. |
| [book-serif-index](recipes/page-layouts/book-serif-index/SKILL.md) | art-director, builder | Create an archival book-reader design system with serif-led pages, mono index navigation, aged paper surfaces, margin notes, and a premium catalog frame. |
| [bright-green-tech-system-webgl](recipes/page-layouts/bright-green-tech-system-webgl/SKILL.md) | art-director, builder | Create a bright-green technical design system with structured split layouts, hard-framed dark surfaces, mono utility labels, and a prominent WebGL visualization zone. |
| [clean-minimal-beige-light-mode](recipes/page-layouts/clean-minimal-beige-light-mode/SKILL.md) | art-director, builder | Create a clean minimal beige light-mode design system with warm neutral shells, quiet process grids, restrained accent color, and elegant low-contrast structure. |
| [compose-a-woodland-landing-page](recipes/page-layouts/compose-a-woodland-landing-page/SKILL.md) | art-director, builder | Compose a Sylva-style botanical landing page as a six-chapter field guide, alternating light editorial spreads, dark participation cards and live woodland views. |
| [dark-blue-contrasting-clean](recipes/page-layouts/dark-blue-contrasting-clean/SKILL.md) | art-director, builder | Create a dark-blue clean design system with strong contrast, cobalt gradient feature blocks, crisp framed structure, and restrained premium glow. |
| [dark-glass-clean-layout](recipes/page-layouts/dark-glass-clean-layout/SKILL.md) | art-director, builder | Create a dark glass layout system with frosted premium shells, clean multi-column workspace structure, floating data cards, and restrained atmospheric depth. |
| [design-neoclassical-pages](recipes/page-layouts/design-neoclassical-pages/SKILL.md) | art-director, builder | Translate painted and engraved references into responsive neoclassical landing pages with paper surfaces, editorial type and working HTML controls. |
| [documentary-brutalist-agency](recipes/page-layouts/documentary-brutalist-agency/SKILL.md) | art-director, builder | Create or redesign creative agency, production studio, architecture, culture, and portfolio websites with billboard typography, hard black-and-white chapters, exposed grids, documentary imagery, irregular colla… |
| [editorial-portfolio-chapters](recipes/page-layouts/editorial-portfolio-chapters/SKILL.md) | art-director, builder | Create or redesign creative-studio, agency, photographer, artist, and portfolio websites where project work leads the story. Use for dark editorial shells, full-bleed campaign media, color-coded case-study chap… |
| [editorial-service-booking](recipes/page-layouts/editorial-service-booking/SKILL.md) | art-director, builder | Create or redesign appointment-based service websites for salons, barbers, spas, wellness studios, clinics, and hospitality brands. Use for warm editorial layouts, serif-led identity, documentary portrait crops… |
| [editorial-tech](recipes/page-layouts/editorial-tech/SKILL.md) | art-director, builder | Blend editorial magazine composition with precision product-tech detailing using asymmetrical grids, cinematic media bands, mono utility labels, and restrained accent color. |
| [framed-grid-layout](recipes/page-layouts/framed-grid-layout/SKILL.md) | art-director, builder | Create minimal framed grid layouts with thin visible boundary lines, L-shaped corner brackets, subtle diagonal line texture, and strict section alignment. Use when asked for clean, neutral, precise, structured,… |
| [framed-tech-dark-border-gradient](recipes/page-layouts/framed-tech-dark-border-gradient/SKILL.md) | art-director, builder | Create a framed dark technical design system with border-gradient shells, asymmetrical grid panels, mono utility labeling, and restrained monochrome atmosphere. |
| [funky-purple-container-tech](recipes/page-layouts/funky-purple-container-tech/SKILL.md) | art-director, builder | Create a dark container-led technical design system with fuchsia-purple accents, layered rounded shells, crisp frame lines, and playful futuristic focal objects. |
| [high-contrast-skeuomorphic-clean](recipes/page-layouts/high-contrast-skeuomorphic-clean/SKILL.md) | art-director, builder | Create a high-contrast clean skeuomorphic design system with molded dark surfaces, crisp light separation, tactile inset depth, and restrained signal accents. |
| [image-first-grid-layout](recipes/page-layouts/image-first-grid-layout/SKILL.md) | art-director, builder | Create an image-led grid design system with full-bleed photography, structural guide lines, anchored content blocks, and restrained technical overlays. |
| [landing-page](recipes/page-layouts/landing-page/SKILL.md) | art-director, builder | Use when designing or rewriting a high-converting landing page (single-offer page) for SaaS/apps/services. Covers structure, layout patterns, conversion strategies, copywriting, SEO/AEO, and common pitfalls. |
| [light-mode-paper-technical](recipes/page-layouts/light-mode-paper-technical/SKILL.md) | art-director, builder | Create a light-mode technical design system with warm paper surfaces, dark outer framing, subtle diagonal texture, precise bracketed geometry, and restrained accent signals. |
| [mesh-gradient-dark-blue-clean](recipes/page-layouts/mesh-gradient-dark-blue-clean/SKILL.md) | art-director, builder | Create a futuristic, premium, clean dark-blue mesh-gradient design system across background rendering, hero shell, navigation, floating nodes, framed sections, CTAs, and motion. Use when the interface needs a n… |
| [neoclassical-ledger-ui](recipes/page-layouts/neoclassical-ledger-ui/SKILL.md) | art-director, builder | Design parchment editorial interfaces with neoclassical object paintings, ledger typography and printed rules. Use for art-directed portfolios, finance showcases, or studio case studies. |
| [nested-container-clean-agency](recipes/page-layouts/nested-container-clean-agency/SKILL.md) | art-director, builder | Create a clean agency design system built from nested containers, with an outer editorial shell, inset dark feature blocks, rounded premium cards, and restrained accent color. |
| [operational-enterprise-ai](recipes/page-layouts/operational-enterprise-ai/SKILL.md) | art-director, builder | Create or redesign enterprise AI, automation, security, and operations product pages that explain system boundaries, approvals, auditability, exceptions, and rollback. Use for dark cinematic heroes, hairline gr… |
| [orange-clean-paper-saas](recipes/page-layouts/orange-clean-paper-saas/SKILL.md) | art-director, builder | Create a clean paper-toned SaaS design system with warm neutrals, orange accent signals, rounded premium forms, and polished product illustration surfaces. |
| [painted-product-showcase](recipes/page-layouts/painted-product-showcase/SKILL.md) | art-director, builder | Build interactive HTML product demos over expansive painted landscapes, with translucent neutral panels, sample data, and stateful charts, invoices or budgets. |
| [pricing-page](recipes/page-layouts/pricing-page/SKILL.md) | art-director, builder | Use when designing or rewriting a high-converting SaaS pricing page (structure, plan design, copywriting, SEO/AEO, FAQs, layout patterns, experiments). Includes checklists, templates, and common pitfalls. |
| [product-proof-saas](recipes/page-layouts/product-proof-saas/SKILL.md) | art-director, builder | Create or redesign SaaS and AI product landing pages where a real workflow, interface, or deterministic demo is the central proof. Use for pale atmospheric shells, product UI in the hero, prompt-to-output stori… |
| [skeuomorphic-ui](recipes/page-layouts/skeuomorphic-ui/SKILL.md) | art-director, builder | Create skeuomorphic web UI surfaces with layered gradients, stacked inner and outer shadows, reflective gradient borders, micro texture, and embossed text or icon details. Use when asked for pressed, carved, ta… |
| [solar-duotone-bold](recipes/page-layouts/solar-duotone-bold/SKILL.md) | art-director, builder | Use Iconify Solar Duotone Bold icon style. |
| [split-layout-technical](recipes/page-layouts/split-layout-technical/SKILL.md) | art-director, builder | Create a technical split-screen design system with dual panels, fine frame lines, mono metadata, quiet editorial typography, and premium inset surfaces. |
| [sylva-field-guide-layout](recipes/page-layouts/sylva-field-guide-layout/SKILL.md) | art-director, builder | Lay out a botanical editorial UI with continuous vertical rules, sparse diagonal guides, large lightweight typography and aligned chapter labels and specimen captions. |
| [tech-green-dark-mode-modern](recipes/page-layouts/tech-green-dark-mode-modern/SKILL.md) | art-director, builder | Create a modern dark-mode technical design system with matte-black surfaces, emerald signal accents, mono system labeling, framed dashboard cards, and restrained glow. |
| [technical-wireframe-info-layout](recipes/page-layouts/technical-wireframe-info-layout/SKILL.md) | art-director, builder | Create a monochrome technical wireframe design system with exploded 3D structure, connector annotations, sparse information labels, and precise dark diagnostic framing. |

### Procedural Film

| Capability | Roles | Purpose |
| --- | --- | --- |
| [animate-chrome-wordmarks](recipes/procedural-film/animate-chrome-wordmarks/SKILL.md) | builder | Animate a retro liquid-chrome logo or game trailer end card with shaders. Use when a supplied transparent wordmark should grow from beads of metal, resolve into its exact lettering and hold for a readable finis… |
| [animate-human-and-robot-hands](recipes/procedural-film/animate-human-and-robot-hands/SKILL.md) | builder | Rig and repair believable first-person human, gloved and mechanical hand performances. Use for grip contact, thumb opposition, excess finger length and wrist-to-cuff continuity. |
| [block-first-person-camera-motion](recipes/procedural-film/block-first-person-camera-motion/SKILL.md) | builder | Animate a first-person Three.js camera for motivated head turns, tabletop push-ins and precise landings. Use when the virtual camera drifts, floats or loses the action. |
| [design-motion-for-shot-transitions](recipes/procedural-film/design-motion-for-shot-transitions/SKILL.md) | builder | Design motion graphics and shot transitions driven by a prop, reflection, silhouette or gesture. Use for match cuts, directional blur and chromatic aberration in an edited film. |
| [design-spatial-ar-readouts](recipes/procedural-film/design-spatial-ar-readouts/SKILL.md) | builder | Design augmented-reality typography, measurement brackets, reticles and status shapes for moving first-person footage. Use when a label needs to track a real object and remain legible. |
| [direct-procedural-short-films](recipes/procedural-film/direct-procedural-short-films/SKILL.md) | builder | Plan and edit a code-rendered 3D short around character intent, visual motifs, shot order and sound. Use when individually convincing shots need to tell one story. |
| [light-photorealistic-threejs-sets](recipes/procedural-film/light-photorealistic-threejs-sets/SKILL.md) | builder | Bring a Three.js film set toward photographic realism through scale, geometry, material wear, grounding and lighting. Use when props or background surfaces look synthetic in the final camera. |
| [project-surface-dot-grids](recipes/procedural-film/project-surface-dot-grids/SKILL.md) | builder | Create perspective-correct dotted scans on windows, walls and floors in Three.js or tracked footage. Use for an AR reveal that stays attached to the environment during camera motion. |
| [render-eyewear-and-lens-distortion](recipes/procedural-film/render-eyewear-and-lens-distortion/SKILL.md) | builder | Build and animate first-person spectacles, refractive glass and peripheral vision effects. Use when putting on glasses should visibly change the view through the lenses. |

## Workflows

47 items.

### Asset Production

| Capability | Roles | Purpose |
| --- | --- | --- |
| [aura-asset-images](workflows/asset-production/aura-asset-images/SKILL.md) | art-director, builder | Use when you need high-quality stock-style images from Aura Assets (aura.build/assets) similar to Unsplash for design mockups and marketing: backgrounds, abstract wallpapers, architecture, portraits, and headsh… |
| [codex-gpt-image-2-5-flare](workflows/asset-production/codex-gpt-image-2-5-flare/SKILL.md) | art-director, builder | Generate or edit artwork with built-in Codex image gen, especially transparent PNG ornaments, game sprites, emblems, and UI graphics. Use when the user requests GPT 2.5 Flare, /codex-gpt-image-2-5-flare, or thi… |
| [company-logos](workflows/asset-production/company-logos/SKILL.md) | art-director, builder | Use Iconify Simple Icons logos (64x64) instead of text logos. |
| [create-ai-avatar](workflows/asset-production/create-ai-avatar/SKILL.md) | art-director, builder | Make an AI avatar of yourself that looks and sounds like you. A HeyGen digital twin trained on a couple of minutes of your own footage says lines you never recorded, in your own ElevenLabs voice, lip-synced fro… |
| [elevenlabs-tts](workflows/asset-production/elevenlabs-tts/SKILL.md) | art-director, builder | Generate ElevenLabs text-to-speech audio from scripts or inline text using local voice profiles. Use when the user asks for ElevenLabs, text-to-speech, TTS, narration, voiceover, speech audio, or voice generati… |
| [generate-ledger-logo-register](workflows/asset-production/generate-ledger-logo-register/SKILL.md) | art-director, builder | Generate a family of original fictional wordmarks on a Seedream contact sheet, extract transparent assets, and present them as a partner or studio logo register. |
| [generate-reference-inspired-brand-worlds](workflows/asset-production/generate-reference-inspired-brand-worlds/SKILL.md) | art-director, builder | Generate multiple original brand campaign worlds from a supplied visual reference while controlling how close the new work feels without copying protected signature elements. Use when a user provides a brand id… |
| [unsplash-asset-images](workflows/asset-production/unsplash-asset-images/SKILL.md) | art-director, builder | Use when you need to pick high-quality Unsplash images for product/design assets (avatars, headshots, portraits, large website backgrounds, and abstract wallpapers) and output real Unsplash URLs plus practical … |

### Capture

| Capability | Roles | Purpose |
| --- | --- | --- |
| [browser-video-recording](workflows/capture/browser-video-recording/SKILL.md) | critic, auditor, builder | Create polished 60 fps 4:3 4K browser screen-recording style videos from Codex in-app browser captures, with browser-only crop, natural macOS cursor styling, deliberate click choreography, zoom-follow framing, … |
| [stitched-full-page-capture](workflows/capture/stitched-full-page-capture/SKILL.md) | critic, auditor, builder | Capture or repair reliable full-page screenshots for lazy-loaded, scroll-animated, Framer, WebGL/canvas, or reveal-heavy web pages. Use when full-page screenshots are blank, gray, white, sparse, show a tiny con… |
| [workflow-progress-screenshots](workflows/capture/workflow-progress-screenshots/SKILL.md) | critic, auditor, builder | Show the user real screenshots of the work as it progresses, without being asked. Capture the start, the key moment and the result of every visual change, send them as files with captions as soon as each is rea… |

### Curation

| Capability | Roles | Purpose |
| --- | --- | --- |
| [article-prompts-to-skills](workflows/curation/article-prompts-to-skills/SKILL.md) | curator | Convert an article, tutorial, or prompt pack into focused reusable AgentSkills, one independent capability per skill, with portable instructions, example prompts, working demos, preview screenshots, validation,… |
| [build-daily-inspiration-sites](workflows/curation/build-daily-inspiration-sites/SKILL.md) | curator | Turn a completed daily UI inspiration capture into exactly five original landing-page builds, one per separate Codex task, using Sites. Use when the user asks to turn the daily inspiration references, a five-it… |
| [daily-ui-inspiration-capture](workflows/curation/daily-ui-inspiration-capture/SKILL.md) | curator | Create a recurring daily UI inspiration capture. Use when the user asks to run, refresh, package, or validate dated UI inspiration bundles, especially for `articles/YYYY-MM-DD-ui-inspiration-capture/` outputs, … |
| [html-to-interaction-prompts](workflows/curation/html-to-interaction-prompts/SKILL.md) | curator | Convert a supplied HTML page or generated HTML reference into a screenshot-backed article containing multiple reusable interaction prompts. Use when the user provides an HTML file, exported page, generated-page… |
| [video-to-superprompt](workflows/curation/video-to-superprompt/SKILL.md) | curator | Turn a reference video into a super detailed recreation or inspiration prompt. Use when the user provides, mentions, uploads, links, or points to a video and asks to analyze the design, UI, animations, transiti… |
| [web-technique-to-skill](workflows/curation/web-technique-to-skill/SKILL.md) | curator | Turn a visual or interaction technique you already built into a reusable web-design skill, by isolating the one mechanism that makes it work while reproducing its approved reference exactly around that focus, a… |

### Design Tooling

| Capability | Roles | Purpose |
| --- | --- | --- |
| [html-demo](workflows/design-tooling/html-demo/SKILL.md) | builder | Show an app working on a web page by drawing it live in HTML instead of recording it. A Mac-style window plays the app step by step, and every frame is a pure function of one clock, View(t), drawn on a fixed 12… |
| [image-to-code](workflows/design-tooling/image-to-code/SKILL.md) | builder | Elite website image-to-code skill for Codex. For visually important web tasks, it must first generate the design image(s) itself, deeply analyze them, then implement the website to match them as closely as poss… |
| [project-scan-ui](workflows/design-tooling/project-scan-ui/SKILL.md) | builder | Animate a laser-like optical scan from a Three.js subject into a glass UI, with a shared reveal edge, directional motion blur, timed words and rules, and a usable held state. |

### Film Production

| Capability | Roles | Purpose |
| --- | --- | --- |
| [genjutsu-scene](workflows/film-production/genjutsu-scene/SKILL.md) | builder | Make a scene of Meng To himself inside any world, saying his line with his own face, voice and mouth, from his HeyGen Avatar 6 twin to Genjutsu. The world comes from the video's own footage (a game capture), a … |
| [landing-page-to-tutorial](workflows/film-production/landing-page-to-tutorial/SKILL.md) | builder | Run the whole chain for a long YouTube tutorial (15 to 25 minutes) that starts by designing and building landing pages with a coding model and ends with the released video, its free pack, a short and the posts.… |
| [long-video-to-short](workflows/film-production/long-video-to-short/SKILL.md) | builder | Turn a finished long video (a tutorial, a making-of, a first impression) into a 60-second 9:16 short for Instagram Reels, YouTube Shorts and TikTok, at 1080 × 1920, 60 fps and under 30 MB, with you on camera as… |
| [making-of-film](workflows/film-production/making-of-film/SKILL.md) | builder | Make Meng To's 4–5 minute "how I made X" YouTube film from a finished project or a brief, as the Greymourn Castle tutorial was made (Nov 2026) and as he ruled after it (19–23 Nov). A demo, not a presentation, w… |
| [project-to-tutorial-film](workflows/film-production/project-to-tutorial-film/SKILL.md) | builder | Turn a finished project (a landing page, game, app, 3D piece, plugin or any demo) and its history of prompts, commits, images, video, 3D files and code into a detailed 20 to 30 minute 4K60 YouTube tutorial, in … |
| [room-short-9x16](workflows/film-production/room-short-9x16/SKILL.md) | builder | Make a 60-second 9:16 short from a finished long video, set in the creator's own 3D room. About 60% is the product demo playing on their real devices, rendered in Blender on a rented GPU (RunPod, Cycles), and a… |
| [short-twin-camera](workflows/film-production/short-twin-camera/SKILL.md) | builder | Recut a finished vertical short with the creator’s trained HeyGen Avatar 6 twin below the demo. Use when replacing on-camera scenes, choosing a half, third or full camera layout, or preparing separate Instagram… |
| [sponsored-tutorial-film](workflows/film-production/sponsored-tutorial-film/SKILL.md) | builder | Make a long-form sponsored YouTube tutorial (20 to 30 minutes, 4K60) the way Meng To made one for a sponsor. The film is HTML drawn from one clock, his cloned voice's word times. It shows the real app, real cap… |
| [techniques-short](workflows/film-production/techniques-short/SKILL.md) | builder | Make a 9:16 "how I made this" short that shares the techniques behind something you built (a landing page, an app, a 3D scene, a film, a tutorial's project) for Instagram Reels, YouTube Shorts and TikTok, linki… |

### Media Production

| Capability | Roles | Purpose |
| --- | --- | --- |
| [digital-twin](workflows/media-production/digital-twin/SKILL.md) | builder | Build a digital twin of yourself, meaning photoreal stills of you in your own real room, talking video clips of you, and lines in your own cloned voice, that people who know you accept as you. It's a proven wor… |
| [html-explainer-video](workflows/media-production/html-explainer-video/SKILL.md) | builder | Turn a product, a feature or an idea into a finished one-minute explainer video in any look: a script (hook, benefit, quick tutorial, try it), a voice whose words are the clock, HTML scenes drawn from that one … |
| [html-reel](workflows/media-production/html-reel/SKILL.md) | builder | Turn a tweet, a video, a YouTube video or a landing page into a 9:16 reel (Instagram Reels, TikTok, Shorts) that says what the source says and looks like it, with every cut on a word. Read the source (its words… |
| [url-to-motion-design](workflows/media-production/url-to-motion-design/SKILL.md) | builder | Turn a launch film, product video or post at a URL (an X or Twitter post, YouTube, Vimeo, a direct video link) into Fil HTML motion scenes. Captures the film's best 5 to 10 distinct motion-graphics shots as scr… |

### Project Delivery

| Capability | Roles | Purpose |
| --- | --- | --- |
| [workflow-threads-manager](workflows/project-delivery/workflow-threads-manager/SKILL.md) | builder | Oversee the other Claude threads (sessions) working on the same project. Check what each is doing, confirm finished work is merged to main, has its changelog entry with screenshots, and is live, archive threads… |

### Publishing

| Capability | Roles | Purpose |
| --- | --- | --- |
| [publish-project-to-github](workflows/publishing/publish-project-to-github/SKILL.md) | builder | Package a finished local project into an intentional GitHub repository, create a strong README and visual preview, push it safely, configure a public GitHub Pages URL when the project is compatible, and verify … |
| [release-threeui-demo](workflows/publishing/release-threeui-demo/SKILL.md) | builder | Release an interactive web project on ThreeUI with a direct HTML preview, a verified 4K60 MP4, open-source technique skills, and one Fil post with platform variants for X, Threads and LinkedIn. |
| [short-release](workflows/publishing/short-release/SKILL.md) | builder | Release a finished 9:16 short on Instagram, YouTube Shorts and TikTok and close the release out. One Fil post node with a variant per platform, the Instagram comment-keyword Auto-DM set ahead, the Short's Relat… |
| [tiktok-post](workflows/publishing/tiktok-post/SKILL.md) | builder | Post or schedule a video on TikTok through TikTok Studio on the web, in the built-in browser pane, so it goes out public with its caption, the AI-generated label and the right settings. Use this for every TikTo… |
| [weekly-project-roundup](workflows/publishing/weekly-project-roundup/SKILL.md) | builder | Turn four projects from the past week into a single social post and a 2×2 demo video. Use the original launch posts to write URL-first descriptions and assemble existing recordings into a 4K60 grid, or capture … |
| [workflow-ship-change](workflows/publishing/workflow-ship-change/SKILL.md) | builder | Ship every change the way the user requires, with the guardrails. Take screenshots of the start, the key moment and the result; give the change its own changelog version with pictures; verify with tests; commit… |
| [write-like-meng-on-x](workflows/publishing/write-like-meng-on-x/SKILL.md) | builder | Write, rewrite, review, or continuously refine X/Twitter posts in Meng To's current voice using his deduplicated authored-post corpus, personal and product context, shared resources, and Content repo evidence. … |
| [x-bookmark-quote-posts](workflows/publishing/x-bookmark-quote-posts/SKILL.md) | builder | Check a user's latest X/Twitter bookmarks and turn recent saved posts into source-backed quote-post drafts calibrated against the user's latest 100 authored posts. Use when asked to review X bookmarks, create q… |

### Verification

| Capability | Roles | Purpose |
| --- | --- | --- |
| [audit-verify-explain-grade-5](workflows/verification/audit-verify-explain-grade-5/SKILL.md) | auditor, builder | Audit work, verify claims with concrete evidence, and explain the result in simple grade-5 language. Use when the user asks to review, audit, check, verify, explain a change, explain a fix, summarize test resul… |
| [iterate-until-verified](workflows/verification/iterate-until-verified/SKILL.md) | auditor, builder | Apply a prompt-agnostic execution and verification loop to any substantial task while preserving the original request. Use when the user asks to fan out work, use subagents or independent reviewers, loop until … |
| [performance-profiling](workflows/verification/performance-profiling/SKILL.md) | auditor, builder | Guide performance profiling for Apple platform apps with Instruments, Xcode diagnostics, and MetricKit. Use when investigating app hangs, stutters, high CPU, memory leaks, memory growth, OOM crashes, slow launc… |
| [test-playable-web-games](workflows/verification/test-playable-web-games/SKILL.md) | auditor, builder | Test a playable browser game end to end with deterministic fixtures and real browser evidence. Use for gameplay QA, regression testing, controls, accessibility, responsive/mobile testing, save flows, console ch… |
| [workflow-score-to-target](workflows/verification/workflow-score-to-target/SKILL.md) | auditor, builder | Score work out of 10 against a clear rubric, then improve it round by round until every item reaches the target score the user named (for example "get it to 8 out of 10", "bring everything under 6 up to 6+"). C… |
