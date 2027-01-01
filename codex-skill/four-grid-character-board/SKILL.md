---
name: four-grid-character-board
description: Create consistent character-board single images from face, outfit, hairstyle, animation, game, illustration, or text references, with a master-image workflow, dedicated face-close-up routing, and photorealistic live-action translation by default. Use for character boards, four-grid character boards, multi-view character references, cinematic character references, mother/master-image workflows, or GPT-agent character-board instructions.
---

# Four Grid Character Board

## Default Workflow

1. Read `references/production-rules.md` before generating or editing assets. Classify the user's inputs by face identity, outfit, hair/accessories, style and explicit overrides. Resolve style and background before assembling prompts.
2. Generate one `master_front_full_body.png` for the character. Reuse it for all views. Regenerate only on a request to redo, replace or change the master or its defining traits, as specified below. After replacement, use only the new master.
3. Derive `image_01_front_portrait.png` and `image_02_three_quarter_portrait.png` using the close-up routes below and prompt templates in `references/face-closeup.md`.
4. Generate a clean `image_03_back_full_outfit_raw.png`. In Codex only, run `scripts/add_height_scale.py` locally afterward to create `image_03_back_full_outfit.png`. Never ask imagegen to draw a scale or height text.
5. Prefer cropping `image_04_front_outfit_detail.png` from the generated master. Generate it separately only on request or when local cropping is unavailable.

## Core Rules

- Generate one image at a time. Never present an uploaded reference as generated, including renamed, cropped, upscaled or retouched copies.
- Exclude character sheets, model sheets, turnarounds, labels, watermarks, borders and text from image prompts.
- In Codex, normalize or crop locally when requested and available. Stitch a 2x2 board only on explicit request. Otherwise deliver individual views for user assembly.
- For GPT agents, use the repository's `gpt-agent/instructions.md` and upload the four Chinese view references plus the validation file in `gpt-agent/`. Give single-image instructions without requiring local stitching.
- Treat the source medium as reference material. Translate anime, illustration, 3D, game, clay and doll references into plausible human anatomy, skin, hair, eyes, fabric and practical photography under the live-action default below.
- Resolve `[STYLE_CLAUSE]` before each imagegen call. Supply exactly one complete clause, either the live-action default or the user's explicit style. Never send both or an unresolved placeholder.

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
