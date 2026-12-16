# PV7-08 · 30s Five-Performer Industrial Station Dance MV (8-Phrase 0.1s Timing)

> **30 秒工业风废弃车站五人女团卡点 MV（8 段音乐节拍 + 0.1s 时间戳）**
>
> [![Watch & Remake on Plykit](https://img.shields.io/badge/Watch_%26_Remake_on_Plykit-PixVerse%20V7-0EA5E9?style=for-the-badge)](https://plykit.ai/pixverse-v7/prompts?case=PV7-08&utm_source=github&utm_medium=prompt_file&utm_campaign=awesome-pixverse-v7-prompts)

| Field | Value |
| :--- | :--- |
| **Case ID** | `PV7-08` |
| **Model Version** | `pixverse-v7` |
| **Category** | `0.1s Timestamp Choreography` (`timestamp_choreography`) |
| **Platform & Creator** | Official_PixVerse · [PixVerse Team](https://media.pixverse.ai/asset/media/timeline-dance.mp4) |
| **Original Post** | [Open Source Post ↗](https://media.pixverse.ai/asset/media/timeline-dance.mp4) |
| **Plykit Live Feasibility** | `OPEN_NOW` — Plykit R2V 支持最多 30 张图参考（仅图像参考不追加输入秒数费用），非常适合 3–5 位角色的多机位卡点群像 MV。 |
| **Added Date / Batch** | `2026-12-16` (`v1_20261216`) |

---

## Prompt Structure / Reproducible Blueprint

> Note: Structured workflow breakdown distilled from the public showcase for reproducible creation (not claimed as a verbatim copy unless quoted by the creator).

```text
画幅与人数锁(30s 16:9 五人女团) + 人物参考锁(保留五官/发色/服装) + 场景锚定(废弃车站钢柱楼梯) + 8 段精确时间码(0.0-3.75s..26.25-30s) + 纯器乐禁用人声规则
```

## Parameters & References

```text
mode=R2V(5 张人物参考图) | ratio=16:9 | duration=30s | audio=true(纯器乐)
```

## Why It Works & Signal

- **Creative Breakdown**: 用精确到百分之一秒的 `[0.0–3.75s]` / `[3.75–7.5s]` / `[7.5–11.25s]` 八段音乐乐句切分 30 秒，5 位舞者在废弃地铁站的俯拍、横移与 C 位交接中始终保持发型、面容、服装不串位，且严格锁定「纯器乐舞曲、不乱开口对嘴」。
- **Community / Official Signal**: PixVerse V7 官方 Prompt Guide Case 1 & 新智元实测「5 人同框不串脸 MV」标杆
- **Original Remake Plan (Plykit Template Candidate)**: 用 Seedream 5 Flash 生成 3 位 100% 原创虚拟赛博舞者三视图（@dancer1..@dancer3，确保零真实偶像肖像或商标穿搭）。 | Params: `model=pixverse-v7, mode=reference-to-video, aspect_ratio=16:9, duration=15s, image_references=[@dancer1, @dancer2, @dancer3], generate_audio_switch=true`


## Watch HD Audio & One-Click Remake on Plykit

- **Playable Gallery Card (EN)**: [▶ Watch & Remake `PV7-08` on Plykit](https://plykit.ai/pixverse-v7/prompts?case=PV7-08&utm_source=github&utm_medium=prompt_file&utm_campaign=awesome-pixverse-v7-prompts)
- **Direct Workspace Prefill (EN)**: [⚡ Open `PixVerse V7` Workspace](https://plykit.ai/pixverse-v7?ref=awesome_pv7&case=PV7-08&utm_source=github&utm_medium=prompt_file_workbench&utm_campaign=awesome-pixverse-v7-prompts)
- **中文可播画廊卡片**: [▶ 在 Plykit 中文站观看与一键复刻 `PV7-08`](https://plykit.ai/zh/pixverse-v7/prompts?case=PV7-08&utm_source=github&utm_medium=prompt_file_zh&utm_campaign=awesome-pixverse-v7-prompts)

---

## Attribution & 24h Takedown Policy

- **Credit**: Original showcase belongs to **PixVerse Team** (Official_PixVerse: https://media.pixverse.ai/asset/media/timeline-dance.mp4).
- **24-Hour Takedown**: If you are the creator and would like this entry modified or removed, please [open a Takedown Issue](https://github.com/plykitai/awesome-pixverse-v7-prompts/issues/new?template=takedown-request.md&title=Takedown+Request:+PV7-08) or email `support@plykit.ai` with Case ID `PV7-08`. We process all takedown requests within **24 hours**.
