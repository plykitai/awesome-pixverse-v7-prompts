---
name: pixverse-v7
description: Production guide, parameter contract, 0.1s timestamp choreography, multimodal R2V (@ref_name) patterns, honest capability boundaries, and copy-ready templates for generating 3–60s native-audio videos up to 2K with PixVerse V7 on Plykit.
---

# PixVerse V7 — Production Video Generation Skill

Use this skill whenever designing, reviewing, or automating video generation workflows for **PixVerse V7** (`pixverse-v7`) via **Plykit** ([Try PixVerse V7 Live](https://plykit.ai/pixverse-v7?utm_source=github&utm_medium=agent_skill&utm_campaign=awesome-pixverse-v7-prompts)).

## 1. Core Capabilities & Supported Modes

PixVerse V7 unifies long-sequence visual generation, `0.1`-second timeline cues, multimodal asset locking, and synchronized native audio in a single generation pass:

| Mode | Required Inputs | Key Parameters & Limits | Best Use Cases |
| :--- | :--- | :--- | :--- |
| **Text-to-Video (`T2V`)** | `prompt` (`<= 20,000` chars) | `duration`: `3–60s` (integer seconds, default `5s`); `resolution`: `480p`, `720p` (default), `1080p`, `2k`; `aspect_ratio`: `16:9`, `4:3`, `3:2`, `21:9`, `1:1`, `9:16`, `3:4`, `2:3`; `generate_audio_switch`: `true/false` | Continuous `30–60s` stories, `0.1s` timed commercials, stylized clay/anime/3D cinematics |
| **Image-to-Video (`I2V`)** | `image_url` (single start frame) | Optional `prompt` (`<= 20,000` chars); `duration`: `3–60s`; `resolution`: `480p–2k`; `generate_audio_switch`: `true/false` | Animating a product hero shot, architectural still, or brand key visual from frame 1 |
| **Reference-to-Video (`R2V`)** | `prompt` using `@ref_name` bindings | `image_references` (`<= 30`), `video_references` (`<= 5`, each `>= 3s`, total `<= 30s`), `audio_references` (`<= 5`, each `>= 3s`, total `<= 30s`); `aspect_ratio` adds `auto` (default) + 8 fixed ratios | Product replacement in existing footage (`@video1 + @image1`), multi-character cast locking, brand SKU consistency |

- **0.1-Second Timestamp Direction**: Embed bracketed timestamps (`[0.0s]`, `[2.4s]`, `[4.9s]`, `[18.5s]`) inside prompts up to `20,000` characters to schedule camera cuts, character actions, prop reveals, dialogue, and sound effects on one timeline.
- **Synchronized Native Audio**: Toggle `generate_audio_switch` to generate dialogue, multilingual speech, foley SFX, ambience, and instrumental music in the same pass—with **no base audio surcharge** (audio on/off shares the same per-second rate).

## 2. Live Credit Rates & Budgeting (Plykit Option A)

Live pre-submission credit quotes are calculated automatically in the Plykit studio dock. Current live Option A rates:

| Resolution | Rate (`cr/s`) | `5s` Example | `15s` Example | `30s` Example | `60s` Example |
| :--- | ---: | ---: | ---: | ---: | ---: |
| **`480p`** *(Draft / Test)* | `20 cr/s` | **`100 cr`** *(fits 120 free starter credits)* | `300 cr` | `600 cr` | `1,200 cr` |
| **`720p`** *(Default)* | `40 cr/s` | `200 cr` | `600 cr` | `1,200 cr` | `2,400 cr` |
| **`1080p`** *(HD Production)* | `80 cr/s` | `400 cr` | `1,200 cr` | `2,400 cr` | `4,800 cr` |
| **`2k`** *(Flagship Master)* | `150 cr/s` | `750 cr` | `2,250 cr` | `4,500 cr` | `9,000 cr` |

- **R2V Video Reference Billing Rule**:
  - When `image_references` only are supplied, billing equals `output_seconds × rate_per_second`.
  - When `video_references` are supplied, input reference video durations are probed server-side and billed as **`(total_input_video_seconds + output_seconds) × rate_per_second`**. Example: a `5s` reference clip + `5s` `1080p` output = `10 × 80 = 800 cr`.
- **Mandatory Two-Stage Workflow (`480p` Draft → `1080p / 2K` Final)**:
  1. Never prototype `30–60s` blocking at `2K` (`9,000 cr` per attempt).
  2. Always run a **`480p` `5–10s` draft (`100–200 cr`)** first to verify camera route, character identity, and timestamp pacing.
  3. Scale winning prompts to `1080p` or `2K` for final delivery.

## 3. Honest Capability Boundaries & Guardrails

Follow these strict production boundaries when advising users or authoring prompts:

1. **Single-Frame `I2V` Only (No End Frame / No Ratio Override)**:
   - PixVerse V7 `I2V` accepts **one start frame only** (`image_url`). It **does not support `end_image_url` (first-last-frame interpolation)** and **does not accept `aspect_ratio`** (output automatically inherits the uploaded image's aspect ratio).
   - Need multi-keyframe anchoring or seamless start-to-end transitions? Route to **`R2V` using `@ref_name` images**, or choose a dual-frame `FLF` engine such as `Seedance 2.5` or `Kling 4.0`.
2. **R2V Asset Caps & Audio Reference Verification**:
   - Hard limits: `<= 30` images, `<= 5` videos (`>= 3s` each, `<= 30s` total), `<= 5` audio clips (`>= 3s` each, `<= 30s` total).
   - Always check the live upfront credit quote in the Plykit workspace when mixing `audio_references`, as reference-audio billing granularity may vary by length.
3. **Seed Non-Determinism**:
   - Even when a `seed` value is passed, outputs remain **non-deterministic across reruns and resolution upgrades**. Do not promise pixel-exact lock between a `480p` test and a `2K` render.
4. **Long-Take Drift & Small Typography**:
   - `30–60s` continuous generations (especially `60s` Beta) can exhibit subtle background prop drift or hand merging in crowded multi-character scenes. Keep casts focused (`1–3` primary subjects) and anchor spatial geography (left-to-right route, persistent props).
   - Tiny nutrition labels or dense UI text can warp under fast motion; request `clean plate, no subtitles, no overlay text` and composite final logos/CTAs in post-production.
5. **Mandatory Content Safety & Private Defaults**:
   - Content safety checks are permanently enforced server-side (`SAFETY_LOCKED`) and cannot be disabled. Failed runs automatically refund `100%` of held credits.

## 4. Prompt Engineering Blueprint

Structure every PixVerse V7 prompt as a director's shot sheet rather than a bag of adjectives:

1. **Format & Concept Anchor**: Duration, aspect ratio, style/medium, and one-sentence core objective.
2. **Reference Priority & Identity Lock**: Explicitly bind what each `@ref_name` controls (face, outfit, product label, camera motion, or soundtrack) and list immutable visual details.
3. **Timed Action & Camera Choreography (`[0.0s]`–`[N.Ns]`)**: Sum timestamps cleanly to your target `duration`. For a true one-take, describe a physically traversable camera path (`no hidden cuts, no wall pass-throughs`).
4. **Audio Layer**: Specify exact spoken lines in quotes, foley transients (`crisp can snap`, `ceramic cup clink`), ambient bed, or `instrumental only, no vocals`.
5. **Exclusions**: End with `no subtitles, no watermarks, no extra text`.

## 5. Copy-Ready Production Prompt Templates

### Template 1 · `0.1s` Timestamp E-Commerce Beverage Commercial (Clean Plate)
```text
Create a 10-second, 9:16 photoreal studio commercial featuring @lime_can and @peach_can.
Strictly preserve each aluminum can's matte texture, 330ml typography, metallic pull-tab, and fresh condensation droplets. Clean studio slate backdrop with crisp rim lighting.
[0.0s] Tight macro on the chilled lime can; water droplets glisten under bright softbox light.
[2.4s] Sharp metallic pop as the tab opens; fine mist sprays upward while a fresh lime slice wipes across the lens.
[2.6s] Wipe reveals the peach can spinning smoothly into hero center; preserve exact label geometry and color.
[6.5s] Pull back cleanly to show both cans side by side with uncluttered upper negative space for post-production pricing overlays.
Audio: crisp pull-tab snap at 2.4s, fizzy carbonation hiss, modern upbeat percussive bass. No subtitles, no overlay text, no watermarks.
```

### Template 2 · `R2V` Existing Footage Product Replacement (`@video1` + `@image1`)
```text
Use @video1 as the master source video. Preserve the exact person, face, clothing, room lighting, handheld camera pacing, framing, and original spoken audio as closely as possible.
Replace every pair of footwear shown or worn in @video1 with the exact knit house slipper from @image1: warm oat-cream ribbed knit upper, open-toe silhouette, tan suede sole edge, and matte cork footbed.
Maintain accurate shape, knit texture, shadows, and hand/foot contact across floor-level, walking, and close-up handheld shots.
No new captions, no added music, no watermarks.
```

### Template 3 · `30s` Continuous Multi-Beat Story Arc (`T2V` or Scene-Ref `R2V`)
```text
Create a 30-second, 16:9 handcrafted cinematic miniature adventure in four connected beats.
Protagonists: an original small hedgehog traveler wearing an olive-green felt hood and leather satchel, and a smaller russet squirrel wearing a cream knit scarf. Keep faces, outfits, and relative size consistent throughout.
Geography: a mossy forest stream crossed by a weathered birch log moving consistently from screen-right to screen-left, shifting from cool lavender morning shade into warm golden sunlight.
[0.0s-7.5s] Eye-level medium wide shot: both travelers step down a mossy bank and spot sunlight across the stream; gentle dolly backward.
[7.5s-15.0s] Low lateral track: the squirrel tests loose wet bark near the center of the log and hesitates as bark shifts slightly.
[15.0s-22.5s] Side medium shot: the hedgehog taps the solid upper ridge, holds out one paw, and guides the squirrel across steadily.
[22.5s-30.0s] Wide rear three-quarter crane-up: both step onto sunlit mossy ground together; hold clean final frame for two seconds.
Audio: soft forest wind, distant birdsong, light footsteps on moss and bark, subtle cloth rustles. No dialogue, no subtitles, no music.
```

### Template 4 · Multilingual Native-Audio Product Presenter (`I2V` / `T2V`)
```text
A warm, natural presenter stands behind a sunlit wooden home counter holding the featured knit scarf.
She drapes the scarf gently over one shoulder, then brings the soft woven texture closer to the lens while maintaining natural eye contact.
Facing the camera, she speaks clearly in natural French: "Cette écharpe est douce et légère. Regardez la maille, parfaite pour vos matins d'automne."
Keep her facial identity, hand gestures, and knit pattern consistent throughout. Sync lip movement accurately to the spoken phrasing.
Audio: natural room tone with subtle fabric rustle only. No background music, no burned-in subtitles, no extra text.
```

## 6. Run These Templates Live on Plykit

Launch PixVerse V7 (`T2V`, single-frame `I2V`, and multimodal `R2V`) with transparent live credit quotes, private defaults, `100%` automatic fail refunds, and `120` free starter credits for personal testing:

- **Open PixVerse V7 Studio**: [https://plykit.ai/pixverse-v7](https://plykit.ai/pixverse-v7?utm_source=github&utm_medium=agent_skill&utm_campaign=awesome-pixverse-v7-prompts)
