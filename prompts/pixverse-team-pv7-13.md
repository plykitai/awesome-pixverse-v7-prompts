# PV7-13 · 60s 8-Shot Woodland Story: Mole & Dormouse Crossing Fallen Trunk

> **官方 60 秒林间冒险八镜叙事指南（鼹鼠与睡鼠跨倒木光影渐变）**
>
> [![Watch & Remake on Plykit](https://img.shields.io/badge/Watch_%26_Remake_on_Plykit-PixVerse%20V7-0EA5E9?style=for-the-badge)](https://plykit.ai/pixverse-v7/prompts?case=PV7-13&utm_source=github&utm_medium=prompt_file&utm_campaign=awesome-pixverse-v7-prompts)

| Field | Value |
| :--- | :--- |
| **Case ID** | `PV7-13` |
| **Model Version** | `pixverse-v7` |
| **Category** | `60s Long Takes & Cinema` (`long_take_60s_cinema`) |
| **Platform & Creator** | Official_PixVerse · [PixVerse Team](https://pixverse.ai/en/blog/how-to-make-a-60-second-ai-video-with-pixverse-v7) |
| **Original Post** | [Open Source Post ↗](https://pixverse.ai/en/blog/how-to-make-a-60-second-ai-video-with-pixverse-v7) |
| **Plykit Live Feasibility** | `OPEN_NOW` — Plykit 支持 3–60s 整秒输出；强烈建议先跑 480p 10s 验角色比例与方向逻辑，再跑 30s 1080p 稳态版或 60s（注：2K×60s 耗分 9,000 cr 需谨慎）。 |
| **Added Date / Batch** | `2026-12-16` (`v1_20261216`) |

---

## Prompt Structure / Reproducible Blueprint

> Note: Structured workflow breakdown distilled from the public showcase for reproducible creation (not claimed as a verbatim copy unless quoted by the creator).

```text
故事弧线声明(60s 16:9 八镜) + 参考分工(森林图仅控材质光照/角色纯文生保持相对体型) + 空间移动方向锁(Screen-Right to Screen-Left) + 8 段动作运镜表(0-7s..52-60s) + 连续自然音效(无旁白/无配乐)
```

## Parameters & References

```text
mode=T2V / R2V(场景材质参考) | ratio=16:9 | duration=60s (720p/1080p) | audio=true
```

## Why It Works & Signal

- **Creative Breakdown**: 确立 60s 长叙事的黄金工程法则：先定义「起点→障碍→合作解决→结局」因果链，把场景参考图和角色描述职责分离，规定「右→左」统一行进方向与「冷紫林荫→暖金日光」光影过渡，让 8 个镜头（0–7s..52–60s）在同一地理空间连贯展开。
- **Community / Official Signal**: PixVerse 官方 60s 长视频唯一工程教程正本（附完整 8 段 0–60s 可复制 Prompt 与地理锚点写法）
- **Original Remake Plan (Plykit Template Candidate)**: 纯原创 T2V（或用 Seedream 5 Flash 生成 1 张无版权森林苔藓参考图），设计全新原创角色「橄榄绿兜帽刺猬旅人 + 奶油围巾小松鼠」跨溪流断木，避免复用官方鼹鼠睡鼠造型。 | Params: `model=pixverse-v7, mode=text-to-video, aspect_ratio=16:9, duration=30s (浓缩 4 段起承转合保证零漂移，同时附 60s 扩展结构), generate_audio_switch=true`


## Watch HD Audio & One-Click Remake on Plykit

- **Playable Gallery Card (EN)**: [▶ Watch & Remake `PV7-13` on Plykit](https://plykit.ai/pixverse-v7/prompts?case=PV7-13&utm_source=github&utm_medium=prompt_file&utm_campaign=awesome-pixverse-v7-prompts)
- **Direct Workspace Prefill (EN)**: [⚡ Open `PixVerse V7` Workspace](https://plykit.ai/pixverse-v7?ref=awesome_pv7&case=PV7-13&utm_source=github&utm_medium=prompt_file_workbench&utm_campaign=awesome-pixverse-v7-prompts)
- **中文可播画廊卡片**: [▶ 在 Plykit 中文站观看与一键复刻 `PV7-13`](https://plykit.ai/zh/pixverse-v7/prompts?case=PV7-13&utm_source=github&utm_medium=prompt_file_zh&utm_campaign=awesome-pixverse-v7-prompts)

---

## Attribution & 24h Takedown Policy

- **Credit**: Original showcase belongs to **PixVerse Team** (Official_PixVerse: https://pixverse.ai/en/blog/how-to-make-a-60-second-ai-video-with-pixverse-v7).
- **24-Hour Takedown**: If you are the creator and would like this entry modified or removed, please [open a Takedown Issue](https://github.com/plykitai/awesome-pixverse-v7-prompts/issues/new?template=takedown-request.md&title=Takedown+Request:+PV7-13) or email `support@plykit.ai` with Case ID `PV7-13`. We process all takedown requests within **24 hours**.
