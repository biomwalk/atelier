# Visual detail checks


Select checks relevant to the changed surface. Treat aesthetic values as starting points under the project’s design system. Auditor owns measured pass/fail claims; Critic owns perceived finish.

| Check | Rule | Why |
| --- | --- | --- |
| Fonts | `-webkit-font-smoothing: antialiased`; subset files | Crisper text, nothing unused shipped |
| Field and button | A resting button and a field never share one fill. The field stays the brightest; a waiting button sits one tone down | Distinguish input and action affordances within the system |
| Cast light | Window shadows and light patterns stop at an object's edge | Bars running unbroken from the table across paper read as seeing through the paper |
| Dynamic numbers | `tabular-nums` | Digits that change width make neighbors jiggle |
| Weight | Never change `font-weight` on hover or selection; use color | It reflows text |
| Layout shift | Fixed dimensions or `aspect-ratio` for skeletons, images, async content; reserve space for messages | Jumping content reads as broken |
| Typography | `…` `’` `“ ”`; `text-wrap: balance` on headings, `pretty` on body; 45–75ch measure; body leading 1.4–1.6, display ~1.1 | Punctuation and rag are where care shows |
| Tracking | Caps at any size +0.08em. Other text: none below 28px, −0.01em at 28–47px, −0.022em from 48px | Large type wants tighter, caps want air |
| Sizes | Use the project’s type scale and vertical rhythm | Fewer things |
| Alignment | At most 2–3 dominant vertical lines; icons on a center spine, text on a left edge | Stray lines are what "off" usually is |
| Optical | Icon side of a button −2 to −3 px padding; play triangles 2 px toward the point; fix asymmetric icons in the SVG | Equal numbers often look unequal, so eyes win |
| Radius | Inner = outer − padding; one radius family | Mismatched nesting is visible |
| Borders | Transparent rings: `box-shadow: 0 0 0 1px rgb(0 0 0/.08)` | They adapt to any surface |
| Style | One icon style, one material, one neutral temperature | The odd one out reads as a bug |
| Color fit | Success and error marks are hues from the page's palette, or adjusted toward it. Real-world meanings stay (a delayed flight may be amber) | A stock green check on an ink page reads as borrowed |
| Contrast | Body and labels ≥4.5:1, large text and icons ≥3:1, measured over the real background. Nothing people must read under 12 px at the viewing size | "Legible" isn't a judgment call |
| Press | Use Interaction Design’s press guidance for the control and input method | Tactile without exaggeration |
| Hover | Named properties, ~150ms; gate to `(hover: hover)`; no layout change | `transition: all` animates things you didn't choose |
| Focus | Keep it visible; use a system-consistent colour with sufficient contrast | Focus must remain clearly distinguishable |
| Hit area | ≥44×44 touch, ≥40×40 desktop, via a pseudo-element; never overlapping; make whole surfaces the target | Small targets miss (Fitts's law) |
| Stacking | `isolation: isolate` or a fixed z-index scale | `9999` means nobody knows |
| Decoration | `pointer-events: none`, `user-select: none` | It can't steal clicks |
| First paint | Resolve state before render: never default-then-correct | Prevents flashes |
| Forms | 16px inputs, real labels, `autocomplete`, Enter submits, errors keep what was typed | Don't punish; prevent |
| Overlap | When one element grows into another, fade the neighbor out and back | Collisions look like bugs |

Shadows, on light surfaces, are layered and tinted toward the light. On dark surfaces depth comes from lighter raised surfaces, softer text and calmer accents; pure black with neon is inversion, not design.

