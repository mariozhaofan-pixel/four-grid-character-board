# Four Grid Character Board

High-consistency character reference board workflow for image-generation agents.

## Copyright And Use Restrictions

Copyright (c) 2026 MARIOZHAOFAN. All rights reserved.

This repository is public for review and personal, non-commercial local use
only. It is not licensed for unrestricted open-source redistribution.

Without prior written permission, you may not republish, mirror, re-upload,
redistribute, sell, sublicense, package, or commercially use this repository or
derivative versions of it.

Commercial use, redistribution, republishing, sublicensing, marketplace uploads,
client work, paid workflow packaging, SaaS use, or derivative publication
requires explicit permission.

Contact for permission:

```text
WeChat: MARIOZHAOFAN
```

This repository contains two deployment variants:

- `codex-skill/`: Codex Skill deployment version.
- `gpt-agent/`: GPT agent Instructions / knowledge-file version.

The workflow is designed for single-character reference sets:

1. Generate one master front full-body image.
2. Generate a front portrait from the master.
3. Generate a three-quarter portrait from the master.
4. Generate a back full-outfit view from the master.
5. Let the user assemble the final 2x2 board.

The GPT agent version uses this fixed four-image sequence. The Codex deployment may additionally crop or generate a front outfit-detail view when explicitly requested.

## Key Defaults

- Realistic live-action cinematic quality.
- One generated image per step.
- User reference images are inputs only, never outputs.
- Unless the user explicitly requests or preserves another visual style, anime, illustration, game, 3D, doll, and other virtual references are translated into photorealistic live-action humans and physical materials.
- Head close-ups use `1:1`.
- Front-face and side-face language routes to dedicated close-up prompts that use the master only for identity and styling, never for full-body framing.
- Master and full-body views use vertical `9:16`; head close-ups use `1:1`.
- The Codex workflow resolves one background before generation and keeps it across the set.
- Default: unmistakable medium neutral gray. White is used only when explicitly requested or when a large-area gray main garment/gray skin would lose separation; gray hair, silver accessories, small gray accents, black/white clothing, and white reference backgrounds do not trigger white.
- Image generation produces no text, labels, watermarks, logos, borders, model sheets, or 2x2 grids.
- The Codex version adds back-view height information afterward with a local drawing script; the GPT version does not add height information.

## Codex Skill Deployment

Copy or symlink this folder into your Codex skills directory:

```text
codex-skill/four-grid-character-board
```

Example target locations:

```text
~/.codex/skills/four-grid-character-board
%USERPROFILE%\.codex\skills\four-grid-character-board
```

The skill entrypoint is:

```text
codex-skill/four-grid-character-board/SKILL.md
```

The full production rules live in:

```text
codex-skill/four-grid-character-board/references/production-rules.md
```

## GPT Agent Deployment

Use these files when configuring a GPT agent:

```text
gpt-agent/instructions.md
gpt-agent/正面全身.md
gpt-agent/正脸特写.md
gpt-agent/侧脸特写.md
gpt-agent/背面全身.md
gpt-agent/验收.md
```

Recommended setup:

1. Name the GPT `角色板单图制作助手` to avoid implying that it should compose a grid.
2. Paste `gpt-agent/instructions.md` into the GPT Instructions field.
3. Upload the five Chinese Markdown files as GPT knowledge references.
4. Enable Image Generation and image upload / vision capabilities.
5. Keep Code Interpreter & Data Analysis disabled for this GPT unless you separately need it. This workflow should return rendered images, not sandbox file paths.

The Instructions file owns behavior, semantic routing, and direct image-generation calls. The five knowledge files contain only visual reference material, avoiding filename-based tool routing and text fallback behavior.

## License

Restricted license. See `LICENSE`.
