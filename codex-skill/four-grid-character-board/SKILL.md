---
name: four-grid-character-board
description: Create consistent character-board single images from face, outfit, hairstyle, animation, game, illustration, or text references, with a master-image workflow, dedicated face-close-up routing, and photorealistic live-action translation by default. Use for character boards, four-grid character boards, multi-view character references, cinematic character references, mother/master-image workflows, or GPT-agent character-board instructions.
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
4. Resolve the output style before prompt assembly. Unless the user explicitly requests a visual style or asks to preserve a reference image's style, translate every source medium into photorealistic live-action human imagery.
5. Generate one new `master_front_full_body.png`.
6. Use the master image as the consistency anchor for:
   - `image_01_front_portrait.png`
   - `image_02_three_quarter_portrait.png`
   - `image_03_back_full_outfit_raw.png`
7. For a front-face or side-face close-up, read `references/face-closeup.md` and use its route and prompt template. Do not reuse the master image's full-body framing language.
8. After the clean back full-body image is generated, run `scripts/add_height_scale.py` locally to create `image_03_back_full_outfit.png`. Image generation must not draw the scale or height text.
9. Prefer cropping `image_04_front_outfit_detail.png` from the master image. Generate it separately only if the user asks or if local cropping is unavailable.
10. If the task is in Codex and local image processing is available, normalize/crop/stitch as requested. If the task is for a GPT agent, provide single-image workflow instructions and do not require local stitching.

## Core Rules

- Never return a user-uploaded reference image as a generated result.
- Never rename, crop, upscale, or lightly retouch a user reference to impersonate a generated output.
- Generate one image at a time.
- Do not create a 2x2 grid unless the user is in a Codex/local workflow and explicitly expects final stitching.
- Image-generation prompts must not create character sheets, model sheets, turnaround sheets, labels, watermarks, borders, or text.
- In the Codex workflow only, add the back-view height scale with `scripts/add_height_scale.py` after image generation. Never ask imagegen to render it.
- The master image is a default single-generation anchor, not a repeated step. Regenerate it only when the user asks to modify, redo, replace, or adjust the master.
- After regenerating the master, base all later views on the new master only.
- Treat a reference image's medium as source material, not as an implicit style request. Anime, illustration, 3D, game, clay, doll, and other non-live-action references are translated into physically plausible real-human anatomy, skin, hair, eyes, fabric, and practical photography unless the user explicitly requests or preserves a non-real style.
- Resolve `[STYLE_CLAUSE]` before every imagegen call: use the complete live-action clause by default, or only the user's explicit style clause. Never send both, and never leave the placeholder unresolved.

## Face-Close-Up Routing

- Route generic face close-up, portrait, headshot, head-and-shoulders, and front-face language to the front-face close-up. Read `references/face-closeup.md` for the multilingual trigger list.
- Route side-face, three-quarter, 45-degree, and profile language to the side-face close-up; use a true 80-90-degree profile only when explicitly requested.
- When generic portrait language and an angle-specific term appear together, the angle-specific route wins.
- A directly named view overrides the default sequence. If a valid master exists, generate that close-up immediately and do not regenerate the master or another full-body image.
- Expression, gaze, lighting, crop, lens, or skin-detail changes remake only the selected close-up. Identity, facial structure, age, hairstyle, outfit, body-proportion, or overall-style changes require a new master.
- The master supplies identity and styling only. The close-up prompt must start with square head-and-shoulders framing and must not inherit 9:16, standing, head-to-shoes, or full-body composition.

## Visual Defaults

- Photorealistic live-action human cinematic quality is the hard default. A different medium is allowed only when the user's current request explicitly names it or explicitly asks to preserve/apply a reference style.
- Resolve the background route before assembling any imagegen prompt, then lock it for the whole set.
- Default route: a solid, unmistakable medium neutral-gray seamless studio background. Do not use white, off-white, pale gray, or a high-key background.
- White route: use white only when the user explicitly requests it, or when a large-area main garment or intentionally gray/ashen skin would merge with medium gray. Gray hair, silver accessories, small gray accents, black clothing, white clothing, and a white reference-image background do not trigger this route.
- Insert exactly one resolved background clause into the final prompt. Never include both gray and white alternatives or conditional background wording in the prompt sent to imagegen.
- Replace every `[BACKGROUND_CLAUSE]` placeholder before generation. An unresolved placeholder is an invalid prompt.
- Head close-ups: 1:1 square.
- Master/full-body/outfit-detail long views: vertical 9:16.
- Minimize empty background while preserving required body parts.
- Under the default live-action route, head close-ups include natural pores, fine lines, uneven light/shadow, subtle grain, dust/noise, and non-flat skin texture. An explicit non-real style uses its matching face-render clause instead.

## Validation Checklist

Before final response, check:

- Each generated image is a real generated image, not a placeholder path.
- One character only.
- Correct view and aspect ratio for each step.
- Consistent identity, hairstyle, outfit, accessories, shoes, and proportions.
- Unless an explicit style override is active, the output reads as a photographed real person with plausible anatomy and materials, not anime, illustration, CGI, a 3D render, a doll, or a mannequin.
- A head close-up is square, contains only crown-to-shoulders or slight upper chest, fills most of the frame with the face, and follows the requested frontal/three-quarter/profile angle without reverting to full body.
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
