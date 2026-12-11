> Historical source overview. The current Atelier workflow, scope, and tools are defined in SKILL.md and its task contract.

# atelier-polish

Takes an interface that already works and improves it level by level: it fixes the details people feel (states, hit
areas, contrast, layout shift, type), makes the motion correct, and checks every animation frame by frame. If the
screen still looks AI-made, run atelier-unslop first.

## Original upstream installation

The command below installs the source version; this local edition is maintained under its Atelier name.

```bash
npx skills add LemonFace0309/charles-skills --skill charles-polish
```

Add `-g` to install it for every project, or copy this folder into `~/.claude/skills/` (Claude Code) or
`~/.agents/skills/` (Codex).

## Use

```text
/atelier-polish this login page
/atelier-polish the checkout flow, then verify the motion frame by frame
/atelier-polish review the settings screen without changing anything
```
