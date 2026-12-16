# PV7-01 · Pale Pink Sherpa Slippers Product Replacement in Existing Footage

> **淡粉羊羔绒拖鞋原片级商品局部替换（R2V 视频+单图替换）**
>
> [![Watch & Remake on Plykit](https://img.shields.io/badge/Watch_%26_Remake_on_Plykit-PixVerse%20V7-0EA5E9?style=for-the-badge)](https://plykit.ai/pixverse-v7/prompts?case=PV7-01&utm_source=github&utm_medium=prompt_file&utm_campaign=awesome-pixverse-v7-prompts)

| Field | Value |
| :--- | :--- |
| **Case ID** | `PV7-01` |
| **Model Version** | `pixverse-v7` |
| **Category** | `E-Commerce & Commercial Ads` (`ecommerce_ad`) |
| **Platform & Creator** | Official_PixVerse · [PixVerse Team](https://media.pixverse.ai/asset/media/replace-product-result.mp4) |
| **Original Post** | [Open Source Post ↗](https://media.pixverse.ai/asset/media/replace-product-result.mp4) |
| **Plykit Live Feasibility** | `OPEN_NOW` — Plykit /pixverse-v7 现已开放 R2V（支持 <=5 条参考视频与 <=30 张参考图）；含 video_references 时按 (输入视频总秒数 + 输出秒数) × 分辨率单价计费，单条参考视频需 >=3s 且合计 <=30s。 |
| **Added Date / Batch** | `2026-12-16` (`v1_20261216`) |

---

## Prompt Structure / Reproducible Blueprint

> Note: Structured workflow breakdown distilled from the public showcase for reproducible creation (not claimed as a verbatim copy unless quoted by the creator).

```text
锚定输入源(@video1 保留人物/服装/机位/光影/原生语音) + 精确替换对象(@image1 淡粉羊羔绒材质/露趾鞋型/鞋底色泽与椭圆内标) + 视角连续约束(手持/脚穿/仰拍不变形) + 排除项(无新增字幕与花字)
```

## Parameters & References

```text
mode=R2V(reference-to-video) | refs=@video1 + @image1 | ratio=auto/9:16 | audio=true(保留原声)
```

## Why It Works & Signal

- **Creative Breakdown**: 直击跨境电商与信息流投流最大痛点「已有爆款实拍片直接换 SKU」：用 `@video1` 保留原片模特动作、房间光影、运镜节奏与口播语音，仅把脚上及手持的拖鞋 1:1 替换为 `@image1` 淡粉卷毛露趾拖鞋，从正面穿戴、低角度仰拍到近景手持纹理均稳态一致。
- **Community / Official Signal**: PixVerse V7 官方 Prompt Guide Case 8 & 评测正本核心示例（Source vs Result 双片对比）
- **Original Remake Plan (Plykit Template Candidate)**: 用 Seedream 5 Flash 生成 100% 原创虚构品牌「CLOUDSTEP」奶油杏色针织居家拖鞋白底商品图（@image1），配合 Plykit 团队自拍 5s 室内走动试穿原片（@video1，无任何外部博主肖像或第三方品牌标识）。 | Params: `model=pixverse-v7, mode=reference-to-video, aspect_ratio=9:16, duration=5s, video_references=[5s原创片], image_references=[原创拖鞋图], generate_audio_switch=true`


## Watch HD Audio & One-Click Remake on Plykit

- **Playable Gallery Card (EN)**: [▶ Watch & Remake `PV7-01` on Plykit](https://plykit.ai/pixverse-v7/prompts?case=PV7-01&utm_source=github&utm_medium=prompt_file&utm_campaign=awesome-pixverse-v7-prompts)
- **Direct Workspace Prefill (EN)**: [⚡ Open `PixVerse V7` Workspace](https://plykit.ai/pixverse-v7?ref=awesome_pv7&case=PV7-01&utm_source=github&utm_medium=prompt_file_workbench&utm_campaign=awesome-pixverse-v7-prompts)
- **中文可播画廊卡片**: [▶ 在 Plykit 中文站观看与一键复刻 `PV7-01`](https://plykit.ai/zh/pixverse-v7/prompts?case=PV7-01&utm_source=github&utm_medium=prompt_file_zh&utm_campaign=awesome-pixverse-v7-prompts)

---

## Attribution & 24h Takedown Policy

- **Credit**: Original showcase belongs to **PixVerse Team** (Official_PixVerse: https://media.pixverse.ai/asset/media/replace-product-result.mp4).
- **24-Hour Takedown**: If you are the creator and would like this entry modified or removed, please [open a Takedown Issue](https://github.com/plykitai/awesome-pixverse-v7-prompts/issues/new?template=takedown-request.md&title=Takedown+Request:+PV7-01) or email `support@plykit.ai` with Case ID `PV7-01`. We process all takedown requests within **24 hours**.
