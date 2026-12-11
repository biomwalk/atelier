> Historical source overview. The current Atelier workflow, scope, and tools are defined in SKILL.md and its task contract.

# atelier-high-craft

Holds a new site, page, app screen or redesign to the bar of an Awwwards Site of the Day and an Apple Design Award. It
renders three or more directions side by side before picking one, designs from one system, generates its own assets,
checks every page and animation frame by frame at every screen size, and has a fresh critic score the result.

## Needs

Node 18+, ffmpeg and Google Chrome for its capture scripts, and Xcode for iOS apps. It expects Josh Puckett's
interface-craft skill next to it. Generated assets use whichever API keys you have (fal, OpenAI, Gemini, ElevenLabs,
Replicate).

## Original upstream installation

The command below installs the source version; this local edition is maintained under its Atelier name.

```bash
npx skills add LemonFace0309/charles-skills --skill charles-unreasonable-craft
```

Add `-g` to install it for every project, or copy this folder into `~/.claude/skills/` (Claude Code) or
`~/.agents/skills/` (Codex).

## Use

```text
/atelier-high-craft a landing page for my ceramics studio
/atelier-high-craft redesign the onboarding screens of my iOS app
```
