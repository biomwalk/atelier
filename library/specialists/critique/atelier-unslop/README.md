> Historical source overview. The current Atelier workflow, scope, and tools are defined in SKILL.md and its task contract.

# atelier-unslop

Turns a screen that looks AI-made into one with its own point of view. It finds the tells (glows, emoji icons, pill
badges, generic headlines), deletes what doesn't earn its place, fixes spacing, colour, icons, copy and type in order,
and then gives the screen one moment only that product could have.

## Examples

Fixes from my "20 Ways to Unslop AI Designs" reel, on pages that AI models built:

![Show the actual product: a glossy sphere becomes a cited answer](examples/show-the-product.jpg)

![Keep icons consistent: emoji become one set of line icons](examples/consistent-icons.jpg)

![Add specificity to your headline: "Curiosity, meet clarity." becomes "Cited answers from papers."](examples/specific-headline.jpg)

## Original upstream installation

The command below installs the source version; this local edition is maintained under its Atelier name.

```bash
npx skills add LemonFace0309/charles-skills --skill charles-unslop
```

Add `-g` to install it for every project, or copy this folder into `~/.claude/skills/` (Claude Code) or
`~/.agents/skills/` (Codex).

## Use

```text
/atelier-unslop this login page
/atelier-unslop review the dashboard an agent just built
```

## Credits

Adapted from [unslop](https://github.com/heydamir/unslop) by Damir Sokolovsky, CC BY 4.0.
