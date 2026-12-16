# PV7-26 · ComfyUI Official Partner Node Spec: T2V / I2V / R2V Workflows & Seed Reality

> **ComfyUI 官方 PixVerse V7 三节点工程文档（`@Image1–30`/`@Video1–5`/`@Audio1–5` 与 `seed` 实测边界）**
>
> [![Watch & Remake on Plykit](https://img.shields.io/badge/Watch_%26_Remake_on_Plykit-PixVerse%20V7-0EA5E9?style=for-the-badge)](https://plykit.ai/pixverse-v7/prompts?case=PV7-26&utm_source=github&utm_medium=prompt_file&utm_campaign=awesome-pixverse-v7-prompts)

| Field | Value |
| :--- | :--- |
| **Case ID** | `PV7-26` |
| **Model Version** | `pixverse-v7` |
| **Category** | `Multimodal R2V & Styles` (`multimodal_r2v_and_styles`) |
| **Platform & Creator** | ComfyUI_Docs · [ComfyUI Official Docs](https://docs.comfy.org/tutorials/partner-nodes/pixverse/pixverse-v7) |
| **Original Post** | [Open Source Post ↗](https://docs.comfy.org/tutorials/partner-nodes/pixverse/pixverse-v7) |
| **Plykit Live Feasibility** | `OPEN_NOW` — Plykit 参数约束与 ComfyUI 官方文档完全对齐；同样提示用户 seed 仅作辅助变量、不可承诺跨分辨率 100% 像素锁死，audio_references 计费待首单抽核。 |
| **Added Date / Batch** | `2026-12-16` (`v1_20261216`) |

---

## Prompt Structure / Reproducible Blueprint

> Note: Structured workflow breakdown distilled from the public showcase for reproducible creation (not claimed as a verbatim copy unless quoted by the creator).

```text
标准多模态语法(@Image1 dances like @Video1 to the beat of @Audio1) + 音频单独输入时 Prompt 可选规则
```

## Parameters & References

```text
workflows=T2V/I2V/R2V JSON | images<=30, videos<=5, audios<=5 (3–30s)
```

## Why It Works & Signal

- **Creative Breakdown**: 工程界必读的权威真相源：明确给出 `@Image1 dances like @Video1 to the beat of @Audio1` 标准语法、单条视频/音频 `>=3s` 总计 `<=30s` 限制、参考视频追加计费规则，并诚实披露「即便固定 seed 结果仍具非确定性（non-deterministic regardless of seed）」。
- **Community / Official Signal**: ComfyUI 官方合作节点正本教程（附 3 套可下载工作流 JSON 与参数诚实边界说明）

## Watch HD Audio & One-Click Remake on Plykit

- **Playable Gallery Card (EN)**: [▶ Watch & Remake `PV7-26` on Plykit](https://plykit.ai/pixverse-v7/prompts?case=PV7-26&utm_source=github&utm_medium=prompt_file&utm_campaign=awesome-pixverse-v7-prompts)
- **Direct Workspace Prefill (EN)**: [⚡ Open `PixVerse V7` Workspace](https://plykit.ai/pixverse-v7?ref=awesome_pv7&case=PV7-26&utm_source=github&utm_medium=prompt_file_workbench&utm_campaign=awesome-pixverse-v7-prompts)
- **中文可播画廊卡片**: [▶ 在 Plykit 中文站观看与一键复刻 `PV7-26`](https://plykit.ai/zh/pixverse-v7/prompts?case=PV7-26&utm_source=github&utm_medium=prompt_file_zh&utm_campaign=awesome-pixverse-v7-prompts)

---

## Attribution & 24h Takedown Policy

- **Credit**: Original showcase belongs to **ComfyUI Official Docs** (ComfyUI_Docs: https://docs.comfy.org/tutorials/partner-nodes/pixverse/pixverse-v7).
- **24-Hour Takedown**: If you are the creator and would like this entry modified or removed, please [open a Takedown Issue](https://github.com/plykitai/awesome-pixverse-v7-prompts/issues/new?template=takedown-request.md&title=Takedown+Request:+PV7-26) or email `support@plykit.ai` with Case ID `PV7-26`. We process all takedown requests within **24 hours**.
