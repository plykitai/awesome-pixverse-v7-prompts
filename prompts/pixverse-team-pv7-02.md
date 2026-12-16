# PV7-02 · Four-Flavor Beverage Can Whip-Wipe Commercial (Clean Plate & Label Fidelity)

> **四口味罐装汽水擦镜旋转商广（无字幕净版 + 包装文字零糊字）**
>
> [![Watch & Remake on Plykit](https://img.shields.io/badge/Watch_%26_Remake_on_Plykit-PixVerse%20V7-0EA5E9?style=for-the-badge)](https://plykit.ai/pixverse-v7/prompts?case=PV7-02&utm_source=github&utm_medium=prompt_file&utm_campaign=awesome-pixverse-v7-prompts)

| Field | Value |
| :--- | :--- |
| **Case ID** | `PV7-02` |
| **Prompt Truth Tier** | `Tier A · verbatim_original` — **Plykit Lab Original** (Inspired by PixVerse V7 Multi-SKU Beverage Commercial Format) |
| **Model Version** | `pixverse-v7` |
| **Category** | `E-Commerce & Commercial Ads` (`ecommerce_ad`) |
| **Verified Duration** | `10s` |
| **Platform & Creator** | Official_PixVerse · [PixVerse Team](https://media.pixverse.ai/asset/blog/v7-product-new.mp4) |
| **Original Post** | [Open Source Post ↗](https://media.pixverse.ai/asset/blog/v7-product-new.mp4) |
| **Linked Built-in Template** | [`tpl-pv7-4flavor-soda-ad`](https://plykit.ai/templates/tpl-pv7-4flavor-soda-ad?utm_source=github&utm_medium=prompt_file_template&utm_campaign=awesome-pixverse-v7-prompts) |
| **Plykit Live Feasibility** | `OPEN_NOW` — Plykit R2V 仅传 image_references 时不加收输入秒数，直接按输出秒数计费（最高 2K）；仍建议极小配料表字样留后期图层叠加。 |
| **Added Date / Batch** | `2026-12-16` (`v1_20261216`) |

---

## Plykit Lab Original — Verbatim Workflow Prompts

> **Plykit Lab Original** (Inspired by PixVerse V7 Multi-SKU Beverage Commercial Format). Every prompt below is the exact English prompt used to produce this showcase (zero summary formulas). Workspace opens in low-barrier `480p` draft mode by default; upgrade to `1080p` / `2K` anytime.

### Step 1 · Seedream 5 Flash (2K Text-to-Image) (`generate_can_lime`)

**Parameters**: `{"aspect_ratio": "9:16", "resolution": "2K"}`

```text
Ultra-crisp 9:16 commercial beverage studio photography of a single chilled 330ml matte emerald-lime aluminum sparkling water can covered in cold condensation droplets, minimalist original label reading 'SOLARIS SPARK' in clean modern sans-serif and 'ZESTY LIME' below with subtle geometric citrus lines, centered on a dark slate studio plinth with dramatic teal rim lighting. Zero real beverage brands, zero clutter.
```

### Step 2 · Seedream 5 Flash (2K Text-to-Image) (`generate_can_peach`)

**Parameters**: `{"aspect_ratio": "9:16", "resolution": "2K"}`

```text
Ultra-crisp 9:16 commercial beverage studio photography of a single chilled 330ml matte blush-peach aluminum sparkling water can covered in cold condensation droplets, minimalist original label reading 'SOLARIS SPARK' in clean modern sans-serif and 'WHITE PEACH' below with subtle geometric peach lines, centered on a dark slate studio plinth with warm golden-coral rim lighting. Zero real beverage brands, zero clutter.
```

### Step 3 · Seedream 5 Flash (2K Text-to-Image) (`generate_can_berry`)

**Parameters**: `{"aspect_ratio": "9:16", "resolution": "2K"}`

```text
Ultra-crisp 9:16 commercial beverage studio photography of a single chilled 330ml matte deep-berry violet aluminum sparkling water can covered in cold condensation droplets, minimalist original label reading 'SOLARIS SPARK' in clean modern sans-serif and 'WILD BERRY' below with subtle geometric berry lines, centered on a dark slate studio plinth with vibrant magenta-cyan rim lighting. Zero real beverage brands, zero clutter.
```

### Step 4 · Seedream 5 Flash (2K Text-to-Image) (`generate_can_yuzu`)

**Parameters**: `{"aspect_ratio": "9:16", "resolution": "2K"}`

```text
Ultra-crisp 9:16 commercial beverage studio photography of a single chilled 330ml matte golden-yuzu yellow aluminum sparkling water can covered in cold condensation droplets, minimalist original label reading 'SOLARIS SPARK' in clean modern sans-serif and 'GOLDEN YUZU' below with subtle geometric sun lines, centered on a dark slate studio plinth with crisp amber rim lighting. Zero real beverage brands, zero clutter.
```

### Step 5 · PixVerse V7 (Reference-to-Video) (`final_video_r2v`)

**Parameters**: `{"duration": 10, "aspect_ratio": "9:16", "resolution": "2k", "generate_audio_switch": true, "image_refs": ["@lime", "@peach", "@berry", "@yuzu"]}`

```text
Ultra-crisp 2K 9:16 commercial beverage wipe-cut showcase on a dark reflective slate studio plinth with volumetric cold mist, clean plate with zero subtitles or overlay graphics, keeping exact sharp typography on every can label. [0.0s-2.5s] Hero macro push-in and low-angle orbit around @lime gleaming with cold condensation droplets; sharp metallic can-pop click and crisp effervescent fizz. [2.5s-5.0s] A fresh lime slice whips right across the lens at 2.5s as an invisible wipe-cut directly into @peach rotating smoothly through rose-gold chilled vapor. [5.0s-7.5s] Sparkling water droplets sweep diagonally across frame at 5.0s revealing @berry spinning under dramatic violet-cyan rim lighting with crisp ice clinks. [7.5s-10.0s] A golden citrus mist burst wipes across lens at 7.5s into @yuzu glowing in warm amber rim light, pulling back smoothly to showcase all four chilled cans lined up cleanly on dark slate. High-impact commercial foley: crisp aluminum tab snap, fizzing bubbles, splash whooshes, and clean punchy percussion.
```

## Preloaded Reference Assets

| Role | Type | Label | Asset Link |
| :--- | :--- | :--- | :--- |
| `subject` | `image` | Zesty Lime Can (@lime) | [Open Asset ↗](https://cdn.plykit.ai/media/pixverse-v7/pv7-02/refs/pv7-02-can-lime.webp) |
| `subject` | `image` | White Peach Can (@peach) | [Open Asset ↗](https://cdn.plykit.ai/media/pixverse-v7/pv7-02/refs/pv7-02-can-peach.webp) |
| `subject` | `image` | Wild Berry Can (@berry) | [Open Asset ↗](https://cdn.plykit.ai/media/pixverse-v7/pv7-02/refs/pv7-02-can-berry.webp) |
| `subject` | `image` | Golden Yuzu Can (@yuzu) | [Open Asset ↗](https://cdn.plykit.ai/media/pixverse-v7/pv7-02/refs/pv7-02-can-yuzu.webp) |

## Input & Draft Guidance

- **EN**: Preloaded Plykit Lab reference assets included. Defaults to 480p draft credits; switch to 1080p or 2K once motion looks right.
- **ZH**: 已预装 Plykit Lab 实拍配套参考素材。默认进入 480p 低门槛草稿档，确认动作后再一键切换 1080p/2K。

## Watch HD Audio & One-Click Remake on Plykit

- **Playable Gallery Card (EN)**: [▶ Watch & Remake `PV7-02` on Plykit](https://plykit.ai/pixverse-v7/prompts?case=PV7-02&utm_source=github&utm_medium=prompt_file&utm_campaign=awesome-pixverse-v7-prompts)
- **Built-in Template (EN)**: [🧩 Open `tpl-pv7-4flavor-soda-ad` Template](https://plykit.ai/templates/tpl-pv7-4flavor-soda-ad?utm_source=github&utm_medium=prompt_file_template&utm_campaign=awesome-pixverse-v7-prompts)
- **Direct Workspace (EN)**: [⚡ Open `PixVerse V7` Workspace](https://plykit.ai/pixverse-v7?ref=awesome_pv7&case=PV7-02&utm_source=github&utm_medium=prompt_file_workbench&utm_campaign=awesome-pixverse-v7-prompts)
- **中文可播画廊卡片**: [▶ 在 Plykit 中文站观看与一键复刻 `PV7-02`](https://plykit.ai/zh/pixverse-v7/prompts?case=PV7-02&utm_source=github&utm_medium=prompt_file_zh&utm_campaign=awesome-pixverse-v7-prompts)

---

## Attribution & 24h Takedown Policy

- **Credit**: Original showcase belongs to **PixVerse Team** (Official_PixVerse: https://media.pixverse.ai/asset/blog/v7-product-new.mp4).
- **24-Hour Takedown**: If you are the creator and would like this entry modified or removed, please [open a Takedown Issue](https://github.com/plykitai/awesome-pixverse-v7-prompts/issues/new?template=takedown-request.md&title=Takedown+Request:+PV7-02) or email `support@plykit.ai` with Case ID `PV7-02`. We process all takedown requests within **24 hours**.
