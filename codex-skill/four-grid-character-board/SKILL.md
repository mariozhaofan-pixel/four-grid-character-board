---
name: four-grid-character-board
description: Create consistent four-panel character reference board workflows from face, outfit, hairstyle, animation, or text references. Use when the user asks for character boards, four-grid character boards, multi-view character reference images, cinematic character references, mother-image/master-image workflows, or GPT-agent character board instructions.
---

# Four Grid Character Board

## Overview

Use this skill to produce a high-consistency character reference set for a single character. The workflow uses a master front full-body image first, then derives individual single-image views for a final user-assembled 2x2 board.

For the full production specification, read `references/production-rules.md` before generating or editing any character-board assets.

## Output Variants

- **Codex deployment version**: Use this skill folder directly in Codex. Follow `SKILL.md` plus `references/production-rules.md`.
- **GPT agent version**: Use `gpt-agent/instructions.md` for behavior and semantic routing; upload the four Chinese view references plus the validation reference in `gpt-agent/` as knowledge files.

## Default Workflow

1. Read the user's current references and text requirements.
2. Classify inputs:
   - face identity reference
   - outfit/reference clothing
   - hairstyle/reference accessories
   - style reference
   - user override requirements
3. Read `references/production-rules.md`.
4. Generate one new `master_front_full_body.png`.
5. Use the master image as the consistency anchor for:
   - `image_01_front_portrait.png`
   - `image_02_three_quarter_portrait.png`
   - `image_03_back_full_outfit_raw.png`
6. After the clean back full-body image is generated, run `scripts/add_height_scale.py` locally to create `image_03_back_full_outfit.png`. Image generation must not draw the scale or height text.
7. Prefer cropping `image_04_front_outfit_detail.png` from the master image. Generate it separately only if the user asks or if local cropping is unavailable.
8. If the task is in Codex and local image processing is available, normalize/crop/stitch as requested. If the task is for a GPT agent, provide single-image workflow instructions and do not require local stitching.

## Core Rules

- Never return a user-uploaded reference image as a generated result.
- Never rename, crop, upscale, or lightly retouch a user reference to impersonate a generated output.
- Generate one image at a time.
- Do not create a 2x2 grid unless the user is in a Codex/local workflow and explicitly expects final stitching.
- Image-generation prompts must not create character sheets, model sheets, turnaround sheets, labels, watermarks, borders, or text.
- In the Codex workflow only, add the back-view height scale with `scripts/add_height_scale.py` after image generation. Never ask imagegen to render it.
- The master image is a default single-generation anchor, not a repeated step. Regenerate it only when the user asks to modify, redo, replace, or adjust the master.
- After regenerating the master, base all later views on the new master only.

## Visual Defaults

- Realistic live-action cinematic quality.
- Resolve the background route before assembling any imagegen prompt, then lock it for the whole set.
- Default route: a solid, unmistakable medium neutral-gray seamless studio background. Do not use white, off-white, pale gray, or a high-key background.
- White route: use white only when the user explicitly requests it, or when a large-area main garment or intentionally gray/ashen skin would merge with medium gray. Gray hair, silver accessories, small gray accents, black clothing, white clothing, and a white reference-image background do not trigger this route.
- Insert exactly one resolved background clause into the final prompt. Never include both gray and white alternatives or conditional background wording in the prompt sent to imagegen.
- Replace every `[BACKGROUND_CLAUSE]` placeholder before generation. An unresolved placeholder is an invalid prompt.
- Head close-ups: 1:1 square.
- Master/full-body/outfit-detail long views: vertical 9:16.
- Minimize empty background while preserving required body parts.
- Head close-ups include natural pores, fine lines, uneven light/shadow, subtle grain, dust/noise, and non-flat skin texture unless the user requests clean commercial lighting.

## Validation Checklist

Before final response, check:

- Each generated image is a real generated image, not a placeholder path.
- One character only.
- Correct view and aspect ratio for each step.
- Consistent identity, hairstyle, outfit, accessories, shoes, and proportions.
- The resolved background route is used consistently across the set. A default-route result that appears white, off-white, or pale gray must be regenerated with the medium-gray clause strengthened.
- Every imagegen result has no text, logo, watermark, labels, borders, or multi-view sheet layout.
- The final Codex back full-body file includes a minimal locally drawn height scale; the raw imagegen file and all other views do not.
- If final stitching is performed, order is `1-2-4-3`: front portrait, three-quarter portrait, outfit detail, back full outfit.

## Final Response

Keep the final response concise. Include:

- generated image preview or saved paths
- output directory or artifact location, when applicable
- recommended stitch order
- simple character description prompt in the format defined in `references/production-rules.md`
