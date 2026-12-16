# PV7-01 · 5s Sherpa Slippers Product Replacement in Video (Plykit Lab Original)

> **5 秒原片级淡粉羊羔绒拖鞋局部替换（Plykit Lab 原创）**
>
> [![Watch & Remake on Plykit](https://img.shields.io/badge/Watch_%26_Remake_on_Plykit-PixVerse%20V7-0EA5E9?style=for-the-badge)](https://plykit.ai/pixverse-v7/prompts?case=PV7-01&utm_source=github&utm_medium=prompt_file&utm_campaign=awesome-pixverse-v7-prompts)

| Field | Value |
| :--- | :--- |
| **Case ID** | `PV7-01` |
| **Prompt Truth Tier** | `Tier A · verbatim_original` — **Plykit Lab Original** (Inspired by PixVerse V7 Official Prompt Guide Case 8 (In-Video Product Swap)) |
| **Model Version** | `pixverse-v7` |
| **Category** | `E-Commerce & Commercial Ads` (`ecommerce_ad`) |
| **Verified Duration** | `5s` |
| **Platform & Creator** | Official_PixVerse · [PixVerse Team](https://media.pixverse.ai/asset/media/replace-product-result.mp4) |
| **Original Post** | [Open Source Post ↗](https://media.pixverse.ai/asset/media/replace-product-result.mp4) |
| **Linked Built-in Template** | [`tpl-pv7-r2v-footwear-swap`](https://plykit.ai/templates/tpl-pv7-r2v-footwear-swap?utm_source=github&utm_medium=prompt_file_template&utm_campaign=awesome-pixverse-v7-prompts) |
| **Plykit Live Feasibility** | `OPEN_NOW` — Plykit /pixverse-v7 现已开放 R2V（支持 <=5 条参考视频与 <=30 张参考图）；含 video_references 时按 (输入视频总秒数 + 输出秒数) × 分辨率单价计费，单条参考视频需 >=3s 且合计 <=30s。 |
| **Added Date / Batch** | `2026-12-16` (`v1_20261216`) |

---

## Plykit Lab Original — Verbatim Workflow Prompts

> **Plykit Lab Original** (Inspired by PixVerse V7 Official Prompt Guide Case 8 (In-Video Product Swap)). Every prompt below is the exact English prompt used to produce this showcase (zero summary formulas). Workspace opens in low-barrier `480p` draft mode by default; upgrade to `1080p` / `2K` anytime.

### Step 1 · Seedream 5 Flash (2K Text-to-Image) (`generate_product_ref`)

**Parameters**: `{"aspect_ratio": "1:1", "resolution": "2K"}`

```text
Clean luxury e-commerce studio product photography of a single pair of original cream-apricot chunky knit fluffy house slippers with thick sculpted off-white cloud soles, neatly angled three-quarter view on a pure seamless warm white studio floor with soft diffused daylight and crisp tactile knit fiber texture. Zero brand logos, zero text, zero watermarks.
```

### Step 2 · Seedream 5 Flash (2K Text-to-Image) (`generate_base_still`)

**Parameters**: `{"aspect_ratio": "9:16", "resolution": "2K"}`

```text
Candid 9:16 vertical low-angle indoor lifestyle photo showing only the lower legs and feet of a person wearing relaxed cream linen lounge pants, plain light-gray cotton socks, and plain slate-blue slide sandals stepping casually across a sunlit warm oak hardwood living room floor beside a woven beige rug. Natural window morning light, realistic smartphone camera depth of field, NO face visible, zero logos, zero text.
```

### Step 3 · PixVerse V7 (Image-to-Video) (`generate_base_video`)

**Parameters**: `{"duration": 5, "resolution": "720p", "generate_audio_switch": true}`

```text
Smooth natural handheld smartphone video tracking the feet as the person takes three relaxed indoor steps forward across the warm oak hardwood floor, pauses briefly to tilt one foot slightly to show the footwear comfortably in sunlit morning light, then takes one more gentle step onto the woven beige rug. Soft natural indoor footsteps on hardwood floor, quiet sunlit room ambience, zero music, zero text.
```

### Step 4 · PixVerse V7 (Reference-to-Video) (`final_video_r2v`)

**Parameters**: `{"duration": 5, "aspect_ratio": "9:16", "resolution": "1080p", "generate_audio_switch": true, "video_refs": ["@walk"], "image_refs": ["@slipper"]}`

```text
Keep the exact indoor hardwood living room, warm morning window lighting, camera motion, leg movement, cream linen pants, gray socks, and natural footstep sounds from @walk completely unchanged, but seamlessly replace the plain slate-blue sandals on both feet with the fluffy cream-apricot knit house slippers from @slipper. Preserve realistic knit fabric compression, sole contact shadows on the oak floor, and natural walking physics. Zero text, zero logos.
```

## Preloaded Reference Assets

| Role | Type | Label | Asset Link |
| :--- | :--- | :--- | :--- |
| `reference` | `video` | Original Walking Base Video (@walk · 5s) | [Open Asset ↗](https://cdn.plykit.ai/media/pixverse-v7/pv7-01/refs/pv7-01-base-video.mp4) |
| `subject` | `image` | Replacement Slippers (@slipper) | [Open Asset ↗](https://cdn.plykit.ai/media/pixverse-v7/pv7-01/refs/pv7-01-slipper.webp) |
| `start_frame` | `image` | Base Walking Still (Step 1) | [Open Asset ↗](https://cdn.plykit.ai/media/pixverse-v7/pv7-01/refs/pv7-01-base-still.webp) |

## Input & Draft Guidance

- **EN**: Preloaded Plykit Lab reference assets included. Defaults to 480p draft credits; switch to 1080p or 2K once motion looks right.
- **ZH**: 已预装 Plykit Lab 实拍配套参考素材。默认进入 480p 低门槛草稿档，确认动作后再一键切换 1080p/2K。

## Watch HD Audio & One-Click Remake on Plykit

- **Playable Gallery Card (EN)**: [▶ Watch & Remake `PV7-01` on Plykit](https://plykit.ai/pixverse-v7/prompts?case=PV7-01&utm_source=github&utm_medium=prompt_file&utm_campaign=awesome-pixverse-v7-prompts)
- **Built-in Template (EN)**: [🧩 Open `tpl-pv7-r2v-footwear-swap` Template](https://plykit.ai/templates/tpl-pv7-r2v-footwear-swap?utm_source=github&utm_medium=prompt_file_template&utm_campaign=awesome-pixverse-v7-prompts)
- **Direct Workspace (EN)**: [⚡ Open `PixVerse V7` Workspace](https://plykit.ai/pixverse-v7?ref=awesome_pv7&case=PV7-01&utm_source=github&utm_medium=prompt_file_workbench&utm_campaign=awesome-pixverse-v7-prompts)
- **中文可播画廊卡片**: [▶ 在 Plykit 中文站观看与一键复刻 `PV7-01`](https://plykit.ai/zh/pixverse-v7/prompts?case=PV7-01&utm_source=github&utm_medium=prompt_file_zh&utm_campaign=awesome-pixverse-v7-prompts)

---

## Attribution & 24h Takedown Policy

- **Credit**: Original showcase belongs to **PixVerse Team** (Official_PixVerse: https://media.pixverse.ai/asset/media/replace-product-result.mp4).
- **24-Hour Takedown**: If you are the creator and would like this entry modified or removed, please [open a Takedown Issue](https://github.com/plykitai/awesome-pixverse-v7-prompts/issues/new?template=takedown-request.md&title=Takedown+Request:+PV7-01) or email `support@plykit.ai` with Case ID `PV7-01`. We process all takedown requests within **24 hours**.
