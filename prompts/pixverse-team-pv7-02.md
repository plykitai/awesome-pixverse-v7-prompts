# PV7-02 · Four-Flavor Beverage Can Whip-Wipe Commercial (Clean Plate & Label Fidelity)

> **四口味罐装汽水擦镜旋转商广（无字幕净版 + 包装文字零糊字）**
>
> [![Watch & Remake on Plykit](https://img.shields.io/badge/Watch_%26_Remake_on_Plykit-PixVerse%20V7-0EA5E9?style=for-the-badge)](https://plykit.ai/pixverse-v7/prompts?case=PV7-02&utm_source=github&utm_medium=prompt_file&utm_campaign=awesome-pixverse-v7-prompts)

| Field | Value |
| :--- | :--- |
| **Case ID** | `PV7-02` |
| **Model Version** | `pixverse-v7` |
| **Category** | `E-Commerce & Commercial Ads` (`ecommerce_ad`) |
| **Platform & Creator** | Official_PixVerse · [PixVerse Team](https://media.pixverse.ai/asset/blog/v7-product-new.mp4) |
| **Original Post** | [Open Source Post ↗](https://media.pixverse.ai/asset/blog/v7-product-new.mp4) |
| **Plykit Live Feasibility** | `OPEN_NOW` — Plykit R2V 仅传 image_references 时不加收输入秒数，直接按输出秒数计费（最高 2K）；仍建议极小配料表字样留后期图层叠加。 |
| **Added Date / Batch** | `2026-12-16` (`v1_20261216`) |

---

## Prompt Structure / Reproducible Blueprint

> Note: Structured workflow breakdown distilled from the public showcase for reproducible creation (not claimed as a verbatim copy unless quoted by the creator).

```text
商品多SKU参考锁(@can1..@can4) + 转场语法(水果前景擦镜 + 旋转匹配剪辑) + 物理质感约束(金属冷凝水珠/冷饮无误出热气) + 净版输出指令(no subtitles, no overlay text)
```

## Parameters & References

```text
mode=R2V(纯图参考) / I2V | refs=多SKU参考图 | ratio=9:16 或 16:9 | resolution=1080p/2k | audio=true
```

## Why It Works & Signal

- **Creative Breakdown**: 解决 AI 商广最致命的「多 SKU 串色与罐身小字糊成乱码」：通过水果擦镜与旋转匹配剪辑连续切换四款口味，罐身主标、330ml 小字、拉环磨砂质感与冷凝水珠高度一致，且支持输出无字幕、无花字、无配乐净版底片方便后期叠促销价。
- **Community / Official Signal**: PixVerse V7 官方发布博客「Faithful Product Rendering」首推案例 + 新智元/卡尔同款实测（FIZZ CLUB / 330ml 小字清晰）
- **Original Remake Plan (Plykit Template Candidate)**: 用 Seedream 5 Flash 设计 100% 原创虚构气泡水品牌「SOLARIS SPARK」青柠绿与白桃粉两款 330ml 铝罐正面图（@lime_can, @peach_can），规避现实饮料版权。 | Params: `model=pixverse-v7, mode=reference-to-video, aspect_ratio=9:16, duration=10s, image_references=[@lime_can, @peach_can], generate_audio_switch=true`


## Watch HD Audio & One-Click Remake on Plykit

- **Playable Gallery Card (EN)**: [▶ Watch & Remake `PV7-02` on Plykit](https://plykit.ai/pixverse-v7/prompts?case=PV7-02&utm_source=github&utm_medium=prompt_file&utm_campaign=awesome-pixverse-v7-prompts)
- **Direct Workspace Prefill (EN)**: [⚡ Open `PixVerse V7` Workspace](https://plykit.ai/pixverse-v7?ref=awesome_pv7&case=PV7-02&utm_source=github&utm_medium=prompt_file_workbench&utm_campaign=awesome-pixverse-v7-prompts)
- **中文可播画廊卡片**: [▶ 在 Plykit 中文站观看与一键复刻 `PV7-02`](https://plykit.ai/zh/pixverse-v7/prompts?case=PV7-02&utm_source=github&utm_medium=prompt_file_zh&utm_campaign=awesome-pixverse-v7-prompts)

---

## Attribution & 24h Takedown Policy

- **Credit**: Original showcase belongs to **PixVerse Team** (Official_PixVerse: https://media.pixverse.ai/asset/blog/v7-product-new.mp4).
- **24-Hour Takedown**: If you are the creator and would like this entry modified or removed, please [open a Takedown Issue](https://github.com/plykitai/awesome-pixverse-v7-prompts/issues/new?template=takedown-request.md&title=Takedown+Request:+PV7-02) or email `support@plykit.ai` with Case ID `PV7-02`. We process all takedown requests within **24 hours**.
