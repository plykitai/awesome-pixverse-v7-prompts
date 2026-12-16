#!/usr/bin/env python3
"""Single-source deterministic generator for awesome-<model>-prompts staging repos.

Reads data/showcases.json and generates:
- README.md (English, 6 SOP v1.0 golden modules, 3-column <td width="33%"> grid <= 99 items)
- README.zh-CN.md (Chinese synchronized overview + Top 15 3-column grid)
- prompts/<author>-<id>.md (1 standalone file per showcase)
- assets/mosaic-banner.svg, assets/montage-poster.svg, assets/thumbs/<id>.svg

Supports:
- --merge <delta.json> : idempotently merge newly verified expansion cases into data/showcases.json
- --github-org <org>   : override meta.github_org (default: plykit-ai)
- --grid-limit <N>     : max items rendered in README.md 3-column grid (default: 60, max: 99)
- --check              : verify on-disk files match generated output byte-for-byte (exit 0/1)
"""
from __future__ import annotations

import argparse
import html
import json
import re
import sys
import urllib.parse
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
DATA_PATH = REPO_ROOT / "data" / "showcases.json"

CATEGORY_LABELS_EN = {
    "ecommerce_ad": "E-Commerce & Commercial Ads",
    "ecommerce_hex_recolor": "E-Commerce & HEX Recolor",
    "timestamp_choreography": "0.1s Timestamp Choreography",
    "long_take_60s_cinema": "60s Long Takes & Cinema",
    "native_audio_and_dialogue": "Native Audio & Dialogue",
    "native_audio": "Native Audio & Beat Sync",
    "multimodal_r2v_and_styles": "Multimodal R2V & Styles",
    "cross_model_benchmarks": "Benchmarks & Technical Guides",
    "cinematic_camera": "Cinematic Camera & Physics",
    "character_acting": "Character Acting & Microexpressions",
    "i2v_flf_draft": "I2V, First-Last Frame & Draft-to-1080p",
    "anime_vfx_benchmark": "Anime, VFX & Benchmarks",
    "character_consistency_multiref": "Character Consistency & Multi-Ref",
    "poster_typography_infographic": "Poster Typography & Infographics",
    "layer_decomposition_parallax": "RGBA Layer Decomposition & 2.5D",
    "editable_hybrid_svg": "Editable Hybrid SVG",
    "rgba_perception_upscale": "Alpha RGBA, Perception & Upscale",
}

CATEGORY_LABELS_ZH = {
    "ecommerce_ad": "电商广告与商业带货",
    "ecommerce_hex_recolor": "电商换景与 HEX 锁字改色",
    "timestamp_choreography": "0.1s 时间戳精准控镜",
    "long_take_60s_cinema": "60s 长镜头与电影叙事",
    "native_audio_and_dialogue": "原生声画与多语对白",
    "native_audio": "原生声画与节拍同步",
    "multimodal_r2v_and_styles": "多模态参考 R2V 与风格迁移",
    "cross_model_benchmarks": "跨模型横评与工程实测",
    "cinematic_camera": "电影级运镜与动作物理",
    "character_acting": "人物微表情与情绪演技",
    "i2v_flf_draft": "图生视频、首尾双帧与草稿升 1080p",
    "anime_vfx_benchmark": "动漫特效与硬核横评",
    "character_consistency_multiref": "角色一致性与多图参考换装",
    "poster_typography_infographic": "海报精准排版与信息图广告",
    "layer_decomposition_parallax": "RGBA 图层拆解与 2.5D 视差",
    "editable_hybrid_svg": "可编辑混合活字 SVG",
    "rgba_perception_upscale": "透明生成、深度法线与超分",
}


def slugify_author(handle: str) -> str:
    s = (handle or "").strip()
    m = re.search(r"@([A-Za-z0-9_.-]+)", s)
    if m:
        s = m.group(1)
    s = s.lstrip("@").lower()
    s = re.sub(r"[^a-z0-9]+", "-", s).strip("-")
    if not s:
        s = "creator"
    return s[:32].strip("-") or "creator"


def prompt_rel_path(case: dict) -> str:
    author_slug = slugify_author(str(case.get("creator_handle") or "creator"))
    cid = re.sub(r"[^a-z0-9-]+", "-", str(case.get("id") or "case").lower()).strip("-")
    return f"prompts/{author_slug}-{cid}.md"


def thumb_rel_path(case: dict) -> str:
    cid = re.sub(r"[^a-z0-9-]+", "-", str(case.get("id") or "case").lower()).strip("-")
    webp_rel = f"assets/thumbs/{cid}.webp"
    if (REPO_ROOT / webp_rel).is_file():
        return webp_rel
    return f"assets/thumbs/{cid}.svg"


def mosaic_rel_path() -> str:
    return "assets/mosaic-banner.webp" if (REPO_ROOT / "assets" / "mosaic-banner.webp").is_file() else "assets/mosaic-banner.svg"


def montage_poster_rel_path() -> str:
    return "assets/montage-poster.webp" if (REPO_ROOT / "assets" / "montage-poster.webp").is_file() else "assets/montage-poster.svg"


def build_plykit_url(meta: dict, case_id: str | None, medium: str, zh: bool = False) -> str:
    route = meta["route"].lstrip("/")
    prefix = f"https://plykit.ai/zh/{route}" if zh else f"https://plykit.ai/{route}"
    params = []
    if case_id:
        params.append(("ref", f"awesome_{meta['short_ref']}"))
        params.append(("case", case_id))
    else:
        params.append(("ref", f"awesome_{meta['short_ref']}"))
    params.append(("utm_source", "github"))
    params.append(("utm_medium", medium))
    params.append(("utm_campaign", meta["repo_name"]))
    return prefix + "?" + urllib.parse.urlencode(params)


def sort_key_featured(case: dict, idx: int) -> tuple:
    is_tpl = 0 if case.get("template_candidate") else 1
    cat = str(case.get("category") or "").lower()
    is_ecom = 0 if "ecommerce" in cat else 1
    is_v1 = 0 if str(case.get("batch") or "").startswith("v1") else 1
    return (is_tpl, is_ecom, is_v1, idx)


def svg_escape(text: str) -> str:
    return html.escape(str(text or ""), quote=True)


def wrap_svg_lines(text: str, max_chars: int = 26, max_lines: int = 2) -> list[str]:
    words = str(text or "").split()
    lines: list[str] = []
    cur = ""
    for w in words:
        cand = f"{cur} {w}".strip()
        if len(cand) <= max_chars:
            cur = cand
        else:
            if cur:
                lines.append(cur)
                if len(lines) >= max_lines:
                    break
            cur = w[:max_chars]
    if cur and len(lines) < max_lines:
        lines.append(cur)
    if not lines:
        lines = ["Showcase"]
    if len(lines) == max_lines and len(" ".join(words)) > sum(len(x) for x in lines) + max_lines:
        lines[-1] = lines[-1][: max(3, max_chars - 3)].rstrip() + "..."
    return lines


def render_mosaic_svg(meta: dict, total: int, tpl_cnt: int) -> str:
    title = svg_escape(f"{meta['model_name']} — {total}+ Verified Showcases")
    sub = svg_escape(meta["tagline_en"])
    cta = svg_escape(f"Click to browse all {total} examples & one-click remake on Plykit ->")
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="320" viewBox="0 0 1200 320" role="img" aria-label="{title}">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#0B0F1A"/>
      <stop offset="55%" stop-color="#141B2D"/>
      <stop offset="100%" stop-color="#1E1B4B"/>
    </linearGradient>
    <linearGradient id="accent" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#38BDF8"/>
      <stop offset="100%" stop-color="#A855F7"/>
    </linearGradient>
  </defs>
  <rect width="1200" height="320" rx="18" fill="url(#bg)"/>
  <g opacity="0.16" stroke="#94A3B8" stroke-width="1">
    <rect x="28" y="24" width="180" height="82" rx="8" fill="#1E293B"/>
    <rect x="222" y="24" width="180" height="82" rx="8" fill="#1E293B"/>
    <rect x="416" y="24" width="180" height="82" rx="8" fill="#1E293B"/>
    <rect x="610" y="24" width="180" height="82" rx="8" fill="#1E293B"/>
    <rect x="804" y="24" width="180" height="82" rx="8" fill="#1E293B"/>
    <rect x="998" y="24" width="174" height="82" rx="8" fill="#1E293B"/>
    <rect x="28" y="214" width="180" height="82" rx="8" fill="#1E293B"/>
    <rect x="222" y="214" width="180" height="82" rx="8" fill="#1E293B"/>
    <rect x="416" y="214" width="180" height="82" rx="8" fill="#1E293B"/>
    <rect x="610" y="214" width="180" height="82" rx="8" fill="#1E293B"/>
    <rect x="804" y="214" width="180" height="82" rx="8" fill="#1E293B"/>
    <rect x="998" y="214" width="174" height="82" rx="8" fill="#1E293B"/>
  </g>
  <rect x="44" y="54" width="246" height="30" rx="15" fill="#1E293B" stroke="#38BDF8" stroke-width="1"/>
  <text x="167" y="74" text-anchor="middle" font-family="Inter,system-ui,sans-serif" font-size="13" font-weight="600" fill="#7DD3FC">MOSAIC PLACEHOLDER · {total} VERIFIED · {tpl_cnt} TEMPLATES</text>
  <text x="44" y="142" font-family="Inter,system-ui,sans-serif" font-size="40" font-weight="800" fill="#F8FAFC">{title}</text>
  <text x="44" y="184" font-family="Inter,system-ui,sans-serif" font-size="18" fill="#CBD5E1">{sub}</text>
  <rect x="44" y="220" width="520" height="48" rx="10" fill="url(#accent)"/>
  <text x="304" y="250" text-anchor="middle" font-family="Inter,system-ui,sans-serif" font-size="16" font-weight="700" fill="#0F172A">{cta}</text>
</svg>
"""


def render_montage_poster_svg(meta: dict, total: int) -> str:
    title = svg_escape(f"{meta['model_name']} Official Showcase Film (3–5 min Deep Dive + 60s Highlight)")
    sub = svg_escape(f"Curated from {total} real creator outputs · Chapters, Native Audio & Plykit One-Click Remake")
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="300" viewBox="0 0 1200 300" role="img" aria-label="{title}">
  <defs>
    <linearGradient id="mbg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#090D16"/>
      <stop offset="100%" stop-color="#1E1B4B"/>
    </linearGradient>
  </defs>
  <rect width="1200" height="300" rx="16" fill="url(#mbg)" stroke="#334155" stroke-width="1.5"/>
  <circle cx="110" cy="150" r="46" fill="#38BDF8" opacity="0.18" stroke="#38BDF8" stroke-width="2"/>
  <polygon points="98,130 98,170 132,150" fill="#38BDF8"/>
  <text x="184" y="114" font-family="Inter,system-ui,sans-serif" font-size="14" font-weight="700" fill="#38BDF8">SHOWCASE MONTAGE POSTER (VERSION B · 3–5 MIN / VERSION A · 45–75S · STAGING PLACEHOLDER)</text>
  <text x="184" y="156" font-family="Inter,system-ui,sans-serif" font-size="28" font-weight="800" fill="#F8FAFC">{title}</text>
  <text x="184" y="194" font-family="Inter,system-ui,sans-serif" font-size="16" fill="#CBD5E1">{sub}</text>
  <text x="184" y="232" font-family="Inter,system-ui,sans-serif" font-size="14" fill="#94A3B8">Click poster to try these exact workflows live on Plykit · Replace with CDN WebP poster once montage ships</text>
</svg>
"""


def render_thumb_svg(meta: dict, case: dict) -> str:
    cid = svg_escape(case["id"])
    cat_key = str(case.get("category") or "")
    cat_label = svg_escape(CATEGORY_LABELS_EN.get(cat_key, cat_key.replace("_", " ").title()))
    lines = wrap_svg_lines(case.get("title_en") or case.get("title_zh") or cid, max_chars=28, max_lines=2)
    creator = svg_escape(case.get("creator_handle") or "@creator")
    badge = "TOP TEMPLATE · ONE-CLICK REMAKE" if case.get("template_candidate") else "VERIFIED SHOWCASE · REMAKE ON PLYKIT"
    badge_bg = "#0284C7" if case.get("template_candidate") else "#334155"
    line1 = svg_escape(lines[0])
    line2 = svg_escape(lines[1]) if len(lines) > 1 else ""
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="480" height="270" viewBox="0 0 480 270" role="img" aria-label="{cid} {line1}">
  <defs>
    <linearGradient id="tbg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#0F172A"/>
      <stop offset="100%" stop-color="#1E293B"/>
    </linearGradient>
  </defs>
  <rect width="480" height="270" rx="12" fill="url(#tbg)" stroke="#334155" stroke-width="1.5"/>
  <rect x="20" y="20" width="92" height="26" rx="6" fill="#1E1B4B" stroke="#818CF8" stroke-width="1"/>
  <text x="66" y="37" text-anchor="middle" font-family="Inter,system-ui,sans-serif" font-size="12" font-weight="700" fill="#C7D2FE">{cid}</text>
  <text x="460" y="37" text-anchor="end" font-family="Inter,system-ui,sans-serif" font-size="11" font-weight="600" fill="#94A3B8">{cat_label}</text>
  <text x="20" y="114" font-family="Inter,system-ui,sans-serif" font-size="22" font-weight="800" fill="#F8FAFC">{line1}</text>
  <text x="20" y="146" font-family="Inter,system-ui,sans-serif" font-size="22" font-weight="800" fill="#E2E8F0">{line2}</text>
  <text x="20" y="188" font-family="Inter,system-ui,sans-serif" font-size="13" fill="#94A3B8">Creator: {creator}</text>
  <rect x="20" y="214" width="320" height="34" rx="8" fill="{badge_bg}"/>
  <text x="34" y="236" font-family="Inter,system-ui,sans-serif" font-size="12" font-weight="700" fill="#F8FAFC">{svg_escape(badge)}</text>
</svg>
"""


def sanitize_public_str(text: str) -> str:
    s = str(text or "")
    s = re.sub(r"\s*/\s*~?\$\s*\d+(?:\.\d+)?(?:\s*USD)?", "", s, flags=re.I)
    s = re.sub(r"[（(]\s*(?:内部[^）)]*)?~?\$\s*\d+(?:\.\d+)?[^）)]*[）)]", "", s, flags=re.I)
    s = re.sub(r"~?\$\s*\d+(?:\.\d+)?(?:\s*USD)?", "[Plykit credits only]", s, flags=re.I)
    return s.strip()


def sanitize_repro_plan(plan) -> str | dict | None:
    if plan is None:
        return None
    if isinstance(plan, dict):
        cleaned = {}
        for k, v in plan.items():
            if "usd" in str(k).lower() or "internal" in str(k).lower():
                continue
            cleaned[k] = sanitize_public_str(v) if isinstance(v, str) else v
        return cleaned
    return sanitize_public_str(str(plan))


def format_repro_plan_md(plan) -> str:
    if not plan:
        return ""
    if isinstance(plan, dict):
        parts = []
        if plan.get("original_asset_strategy"):
            parts.append(str(plan["original_asset_strategy"]))
        if plan.get("plykit_params"):
            parts.append(f"Params: `{plan['plykit_params']}`")
        if plan.get("credits_total"):
            parts.append(f"Estimated Plykit credits: `{plan['credits_total']} cr`")
        if plan.get("compliance_and_qa"):
            parts.append(f"QA notes: {plan['compliance_and_qa']}")
        text = " | ".join(parts) if parts else json.dumps(plan, ensure_ascii=False)
        return f"\n- **Original Remake Plan (Plykit Template Candidate)**: {text}\n"
    return f"\n- **Original Remake Plan (Plykit Template Candidate)**: {plan}\n"


def render_prompt_file(meta: dict, case: dict, org: str) -> str:
    cid = case["id"]
    cat_key = str(case.get("category") or "")
    cat_en = CATEGORY_LABELS_EN.get(cat_key, cat_key)
    creator = case.get("creator_handle") or "Creator"
    src_url = case["source_url"]
    plykit_url = build_plykit_url(meta, cid, "prompt_file", zh=False)
    plykit_zh = build_plykit_url(meta, cid, "prompt_file_zh", zh=True)
    issue_url = f"https://github.com/{org}/{meta['repo_name']}/issues/new?template=takedown-request.md&title=Takedown+Request:+{urllib.parse.quote(cid)}"
    tpl_note = format_repro_plan_md(case.get("plykit_original_repro_plan"))
    return f"""# {cid} · {case['title_en']}

> **{case['title_zh']}**
>
> [![Remake on Plykit](https://img.shields.io/badge/Try_%26_Remake_on_Plykit-{urllib.parse.quote(meta['model_name'])}-0EA5E9?style=for-the-badge)]({plykit_url})

| Field | Value |
| :--- | :--- |
| **Case ID** | `{cid}` |
| **Model Version** | `{case['model_version_tag']}` |
| **Category** | `{cat_en}` (`{cat_key}`) |
| **Platform & Creator** | {case['platform']} · [{creator}]({src_url}) |
| **Original Post** | [Open Source Post ↗]({src_url}) |
| **Plykit Live Feasibility** | `{case['plykit_open_feasibility']}` |
| **Added Date / Batch** | `{case.get('added_date', meta['updated_at'])}` (`{case.get('batch', 'v1_20261216')}`) |

---

## Prompt Structure / Reproducible Blueprint

> Note: Structured workflow breakdown distilled from the public showcase for reproducible creation (not claimed as a verbatim copy unless quoted by the creator).

```text
{case['prompt_structure']}
```

## Parameters & References

```text
{case['params_and_refs']}
```

## Why It Works & Signal

- **Creative Breakdown**: {case['why_it_pops']}
- **Community / Official Signal**: {case['engagement_or_signal']}{tpl_note}

## One-Click Remake on Plykit

- **English Workspace**: [▶ Open {meta['model_name']} with `{cid}` prefill on Plykit]({plykit_url})
- **中文工作台**: [▶ 在 Plykit 中文站一键复刻 `{cid}`]({plykit_zh})

---

## Attribution & 24h Takedown Policy

- **Credit**: Original showcase belongs to **{creator}** ({case['platform']}: {src_url}).
- **24-Hour Takedown**: If you are the creator and would like this entry modified or removed, please [open a Takedown Issue]({issue_url}) or email `support@plykit.ai` with Case ID `{cid}`. We remove entries within 24 hours.
"""


def render_grid_html(meta: dict, items: list[dict], zh: bool = False) -> str:
    rows: list[str] = ["<table>"]
    medium = "readme_grid_zh" if zh else "readme_grid"
    for i in range(0, len(items), 3):
        chunk = items[i : i + 3]
        rows.append("  <tr>")
        for c in chunk:
            cid = c["id"]
            pfile = prompt_rel_path(c)
            tfile = thumb_rel_path(c)
            plykit_url = build_plykit_url(meta, cid, medium, zh=zh)
            src_url = c["source_url"]
            creator = html.escape(str(c.get("creator_handle") or "creator"))
            title = html.escape(str(c["title_zh"] if zh else c["title_en"]))
            remake_txt = "一键复刻 ↗" if zh else "Remake ↗"
            prompt_txt = "查看 Prompt" if zh else "Prompt"
            rows.append(
                f'    <td width="33%" align="center" valign="top">'
                f'<a href="{plykit_url}"><img src="{tfile}" alt="{html.escape(cid)} {title}" width="100%"/></a>'
                f'<br/><sub><a href="{plykit_url}"><strong>{cid} · {title}</strong></a></sub>'
                f'<br/><sub><a href="{src_url}">{creator}</a> · <a href="{pfile}">{prompt_txt}</a> · <a href="{plykit_url}">{remake_txt}</a></sub>'
                f"</td>"
            )
        for _ in range(3 - len(chunk)):
            rows.append('    <td width="33%"></td>')
        rows.append("  </tr>")
    rows.append("</table>")
    return "\n".join(rows)


def render_readme_en(meta: dict, cases: list[dict], org: str, grid_limit: int) -> str:
    total = len(cases)
    tpl_cnt = sum(1 for c in cases if c.get("template_candidate"))
    ordered = [c for _, c in sorted(enumerate(cases), key=lambda pair: sort_key_featured(pair[1], pair[0]))]
    grid_cap = min(total, min(max(grid_limit, 1), 99))
    grid_items = ordered[:grid_cap]
    overflow_items = ordered[grid_cap:]

    mosaic_url = build_plykit_url(meta, None, "readme_mosaic", zh=False)
    hero_cta_url = build_plykit_url(meta, None, "readme_hero_cta", zh=False)
    montage_url = build_plykit_url(meta, None, "readme_montage_poster", zh=False)
    skill_path = f"skills/{meta['model_slug']}-skill/SKILL.md"
    issue_url = f"https://github.com/{org}/{meta['repo_name']}/issues/new?template=takedown-request.md"

    changelog_lines = "\n".join(f"- **{item['date']}**: {item['note_en']}" for item in meta.get("changelog", []))
    cap_lines = "\n".join(f"- {line}" for line in meta.get("core_capabilities_en", []))
    bound_lines = "\n".join(f"- {line}" for line in meta.get("honest_boundaries_en", []))

    cat_counts: dict[str, int] = {}
    for c in cases:
        k = str(c.get("category") or "other")
        cat_counts[k] = cat_counts.get(k, 0) + 1
    cat_summary = " · ".join(
        f"**{CATEGORY_LABELS_EN.get(k, k)}** ({cnt})" for k, cnt in sorted(cat_counts.items(), key=lambda x: -x[1])
    )

    overflow_section = ""
    if overflow_items:
        tbl_rows = [
            "",
            f"### Full Archive Index (Remaining {len(overflow_items)} Verified Showcases)",
            "",
            "| ID | Showcase | Category | Creator | Prompt | Remake |",
            "| :--- | :--- | :--- | :--- | :--- | :--- |",
        ]
        for c in overflow_items:
            cid = c["id"]
            pfile = prompt_rel_path(c)
            plykit_url = build_plykit_url(meta, cid, "readme_archive_table", zh=False)
            cat_en = CATEGORY_LABELS_EN.get(str(c.get("category") or ""), str(c.get("category") or ""))
            tbl_rows.append(
                f"| `{cid}` | {c['title_en']} | {cat_en} | [{c['creator_handle']}]({c['source_url']}) | [Prompt]({pfile}) | [Remake on Plykit ↗]({plykit_url}) |"
            )
        overflow_section = "\n".join(tbl_rows) + "\n"

    grid_html = render_grid_html(meta, grid_items, zh=False)
    mosaic_src = mosaic_rel_path()
    poster_src = montage_poster_rel_path()

    return f"""<!-- Auto-generated from data/showcases.json by scripts/sync_readme.py. Do not edit manually. -->

<p align="center">
  <a href="{mosaic_url}">
    <img src="{mosaic_src}" alt="{meta['model_name']} Showcase Mosaic" width="100%"/>
  </a>
</p>

<h1 align="center">Awesome {meta['model_name']} Prompts ({total} Verified Showcases)</h1>

<p align="center">
  <strong>{meta['tagline_en']}</strong>
</p>

<p align="center">
  <a href="{hero_cta_url}">
    <strong>▶ Browse all {total} examples &amp; one-click remake on Plykit</strong>
  </a>
</p>

<p align="center">
  <a href="README.md"><strong>English</strong></a> ·
  <a href="README.zh-CN.md">简体中文</a> ·
  日本語 <em>(planned)</em> ·
  한국어 <em>(planned)</em> ·
  Español <em>(planned)</em>
</p>

---

### Latest update

{changelog_lines}

---

### Watch the Showcase Film (60s 16:9 Flagship Highlight · 37.5s 9:16 Vertical Cut)

<p align="center">
  <a href="{montage_url}">
    <img src="{poster_src}" alt="{meta['model_name']} Showcase Montage Poster" width="100%"/>
  </a>
</p>

---

## Featured Showcases (Top {len(grid_items)} of {total} · 3-Column Gallery)

> **Navigation**: Click any thumbnail to open that workflow directly on **Plykit** · Click `@creator` below any card to visit the original post · Click `Prompt` to view the full standalone blueprint in `prompts/`.
>
> **Coverage**: {cat_summary}

{grid_html}
{overflow_section}
---

## Capability Reality Check (Plykit Live Truth)

**Live & Verified Capabilities**
{cap_lines}

**Honest Boundaries**
{bound_lines}

---

## 3-Step Quickstart

1. **Pick a Verified Workflow**: Click any thumbnail above to open the live `{meta['model_name']}` workspace on [Plykit]({hero_cta_url}) with matching parameters, or inspect the standalone blueprint in `prompts/`.
2. **Use the Machine-Readable Index or Agent Skill**:
   - Full JSON dataset for researchers, bloggers & AI agents: [data/showcases.json](data/showcases.json) (`{total}` verified entries, `{tpl_cnt}` top commercial template candidates).
   - Drop-in Agent Skill for Claude Code / Codex / Antigravity: [{skill_path}]({skill_path}).
3. **Sync Updates Automatically**:
   ```bash
   python3 scripts/sync_readme.py --merge path/to/delta.json
   python3 scripts/sync_readme.py --check
   ```

---

## Attribution & 24h Takedown Policy

- **Creator Credit First**: Every entry in this repository credits the original creator and links directly to the original public post. Plykit is an independent multi-model AI workspace and is not affiliated with or endorsed by the model vendor.
- **24-Hour Takedown Guarantee**: Are you a featured creator who wants an entry updated, credited differently, or removed? [Open a Takedown Issue]({issue_url}) (template: [.github/ISSUE_TEMPLATE/takedown-request.md](.github/ISSUE_TEMPLATE/takedown-request.md)) or email `support@plykit.ai` with the Case ID. We process all takedown requests within **24 hours**.
- **License**: Repository scripts, JSON schema, and structured notes are released under [LICENSE](LICENSE) (MIT); all showcased creator outputs remain the intellectual property of their respective authors.
"""


def render_readme_zh(meta: dict, cases: list[dict], org: str) -> str:
    total = len(cases)
    tpl_cnt = sum(1 for c in cases if c.get("template_candidate"))
    ordered = [c for _, c in sorted(enumerate(cases), key=lambda pair: sort_key_featured(pair[1], pair[0]))]
    top_zh = ordered[: min(total, 15)]

    mosaic_url = build_plykit_url(meta, None, "readme_mosaic_zh", zh=True)
    hero_cta_url = build_plykit_url(meta, None, "readme_hero_cta_zh", zh=True)
    skill_path = f"skills/{meta['model_slug']}-skill/SKILL.md"
    issue_url = f"https://github.com/{org}/{meta['repo_name']}/issues/new?template=takedown-request.md"
    changelog_lines = "\n".join(f"- **{item['date']}**：{item['note_zh']}" for item in meta.get("changelog", []))
    grid_html = render_grid_html(meta, top_zh, zh=True)
    mosaic_src = mosaic_rel_path()

    return f"""<!-- 由 scripts/sync_readme.py 从 data/showcases.json 自动生成，请勿手改 -->

<p align="center">
  <a href="{mosaic_url}">
    <img src="{mosaic_src}" alt="{meta['model_name']} 实证作品全景墙" width="100%"/>
  </a>
</p>

<h1 align="center">Awesome {meta['model_name']} Prompts（共收录 {total} 例实证案例）</h1>

<p align="center">
  <strong>{meta['tagline_zh']}</strong>
</p>

<p align="center">
  <a href="{hero_cta_url}">
    <strong>▶ 在 Plykit 浏览全部 {total} 例实证作品并一键复刻同款</strong>
  </a>
</p>

<p align="center">
  <a href="README.md">English</a> ·
  <a href="README.zh-CN.md"><strong>简体中文</strong></a> ·
  日本語 <em>(计划中)</em> ·
  한국어 <em>(计划中)</em> ·
  Español <em>(计划中)</em>
</p>

---

### 最新更新（Latest update）

{changelog_lines}

---

## 精选 Top {len(top_zh)} 案例（3 列卡片墙 · 全量 {total} 例见英文首页与 `data/showcases.json`）

> 点击缩略图直达 **Plykit 中文工作台**（自动带 UTM 复刻同款）；点击下方 `@作者` 直达原帖；点击 `查看 Prompt` 阅读仓内独立拆解文件。

{grid_html}

---

## 3 步快速上手

1. **一键复刻**：点击上方任意作品卡片，即可跳转 [Plykit 中文工作台]({hero_cta_url}) 直接套用参数开跑。
2. **开发者与 AI Agent 集成**：
   - 全量机器可读索引：[data/showcases.json](data/showcases.json)（共 `{total}` 例实证案例，含 `{tpl_cnt}` 款高转化商业模板候选）。
   - 一键安装标准化 Agent Skill：[{skill_path}]({skill_path})。
3. **自动滚动同步**：
   ```bash
   python3 scripts/sync_readme.py --merge path/to/delta.json
   python3 scripts/sync_readme.py --check
   ```

---

## 规范署名与 24 小时下架承诺

- 本仓库所有收录案例均保留原作者署名并直链原帖；Plykit 为独立多模型工作台，与模型厂商无隶属关系。
- 如您是原作者并希望修改署名或撤下收录，请 [提交下架 Issue]({issue_url})（模板见 [.github/ISSUE_TEMPLATE/takedown-request.md](.github/ISSUE_TEMPLATE/takedown-request.md)）或发邮件至 `support@plykit.ai`（注明案例编号），我们承诺 **24 小时内处理完毕**。
"""


def merge_delta(data: dict, delta_path: Path) -> int:
    raw = json.loads(delta_path.read_text(encoding="utf-8"))
    incoming = raw.get("cases") if isinstance(raw, dict) else raw
    if not isinstance(incoming, list):
        raise ValueError(f"Unsupported delta format in {delta_path}")

    existing_urls = {str(c.get("source_url") or "").strip().rstrip("/") for c in data["cases"]}
    existing_ids = {str(c.get("id") or "").strip() for c in data["cases"]}
    added = 0
    batch_name = (raw.get("batch") if isinstance(raw, dict) else None) or "r1_snowball_20261216"
    added_date = (raw.get("curated_at") if isinstance(raw, dict) else None) or data["meta"].get("updated_at", "2026-12-16")

    for c in incoming:
        u = str(c.get("source_url") or "").strip().rstrip("/")
        cid = str(c.get("id") or "").strip()
        if not u or u in existing_urls or cid in existing_ids:
            continue
        item = dict(c)
        item["batch"] = batch_name
        item["added_date"] = added_date
        data["cases"].append(item)
        existing_urls.add(u)
        existing_ids.add(cid)
        added += 1

    if added > 0:
        data["meta"]["updated_at"] = added_date
        data["meta"]["total_count"] = len(data["cases"])
        data["meta"]["template_candidate_count"] = sum(1 for c in data["cases"] if c.get("template_candidate"))
        cl = data["meta"].setdefault("changelog", [])
        note_en = f"Snowball Round 1 expansion: added +{added} live-verified showcases (total {len(data['cases'])})."
        note_zh = f"第一轮滚雪球扩充：新增 +{added} 例全实证案例（累计 {len(data['cases'])} 例）。"
        if not any(x.get("note_en") == note_en for x in cl):
            cl.insert(0, {"date": added_date, "note_en": note_en, "note_zh": note_zh})
    return added


def compute_outputs(data: dict, org: str, grid_limit: int) -> dict[Path, str]:
    meta = data["meta"]
    cases = data["cases"]
    total = len(cases)
    tpl_cnt = sum(1 for c in cases if c.get("template_candidate"))

    outputs: dict[Path, str] = {}
    if not (REPO_ROOT / "assets" / "mosaic-banner.webp").is_file():
        outputs[REPO_ROOT / "assets" / "mosaic-banner.svg"] = render_mosaic_svg(meta, total, tpl_cnt)
    if not (REPO_ROOT / "assets" / "montage-poster.webp").is_file():
        outputs[REPO_ROOT / "assets" / "montage-poster.svg"] = render_montage_poster_svg(meta, total)
    outputs[REPO_ROOT / "README.md"] = render_readme_en(meta, cases, org, grid_limit)
    outputs[REPO_ROOT / "README.zh-CN.md"] = render_readme_zh(meta, cases, org)
    for c in cases:
        outputs[REPO_ROOT / prompt_rel_path(c)] = render_prompt_file(meta, c, org)
        trel = thumb_rel_path(c)
        if trel.endswith(".svg"):
            outputs[REPO_ROOT / trel] = render_thumb_svg(meta, c)
    return outputs


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--merge", default="", help="Path to delta JSON to merge into data/showcases.json")
    ap.add_argument("--github-org", default="", help="Override meta.github_org")
    ap.add_argument("--grid-limit", type=int, default=60, help="Max 3-column grid items in README.md (<=99)")
    ap.add_argument("--check", action="store_true", help="Verify generated files match disk without writing")
    args = ap.parse_args()

    data = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    meta = data["meta"]

    if args.github_org:
        meta["github_org"] = args.github_org
    org = meta.get("github_org", "plykit-ai")

    added = 0
    if args.merge:
        if args.check:
            print("ERROR: cannot combine --merge and --check", file=sys.stderr)
            return 2
        added = merge_delta(data, Path(args.merge))

    # Normalize per-case derived links & strip internal-only USD fields inside data/showcases.json
    for c in data["cases"]:
        if "plykit_original_repro_plan" in c:
            c["plykit_original_repro_plan"] = sanitize_repro_plan(c["plykit_original_repro_plan"])
        c["prompt_file"] = prompt_rel_path(c)
        c["thumbnail_placeholder"] = thumb_rel_path(c)
        c["plykit_url_utm"] = build_plykit_url(meta, c["id"], "showcases_json", zh=False)

    meta["total_count"] = len(data["cases"])
    meta["template_candidate_count"] = sum(1 for c in data["cases"] if c.get("template_candidate"))
    data["total_count"] = meta["total_count"]
    data["template_candidate_count"] = meta["template_candidate_count"]

    outputs = compute_outputs(data, org, args.grid_limit)

    if args.check:
        mismatches: list[str] = []
        for path, expected in outputs.items():
            if not path.is_file():
                mismatches.append(f"MISSING: {path.relative_to(REPO_ROOT)}")
            elif path.read_text(encoding="utf-8") != expected:
                mismatches.append(f"DIFF: {path.relative_to(REPO_ROOT)}")
        # Check no orphan prompts/thumbs
        expected_prompts = {p.name for p in outputs if p.parent == REPO_ROOT / "prompts"}
        actual_prompts = {p.name for p in (REPO_ROOT / "prompts").glob("*.md")} if (REPO_ROOT / "prompts").is_dir() else set()
        for orphan in sorted(actual_prompts - expected_prompts):
            mismatches.append(f"ORPHAN_PROMPT: prompts/{orphan}")
        expected_thumbs = {p.name for p in outputs if p.parent == REPO_ROOT / "assets" / "thumbs"}
        actual_thumbs = {p.name for p in (REPO_ROOT / "assets" / "thumbs").glob("*.svg")} if (REPO_ROOT / "assets" / "thumbs").is_dir() else set()
        for orphan in sorted(actual_thumbs - expected_thumbs):
            mismatches.append(f"ORPHAN_THUMB: assets/thumbs/{orphan}")
        # Verify real WebP magic bytes for every referenced .webp asset
        webp_refs = [mosaic_rel_path(), montage_poster_rel_path()] + [thumb_rel_path(c) for c in data["cases"]]
        for rel in webp_refs:
            if rel.endswith(".webp"):
                wp = REPO_ROOT / rel
                hdr = wp.read_bytes()[:12] if wp.is_file() else b""
                if not (len(hdr) >= 12 and hdr[:4] == b"RIFF" and hdr[8:12] == b"WEBP"):
                    mismatches.append(f"INVALID_WEBP: {rel}")
        if mismatches:
            print("SYNC_CHECK_FAIL:")
            for m in mismatches[:20]:
                print(" ", m)
            return 1
        print(f"SYNC_CHECK_OK: repo={meta['repo_name']} cases={meta['total_count']} prompts={len(expected_prompts)} org={org}")
        return 0

    # Write updated data/showcases.json
    DATA_PATH.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    # Clean stale prompt/thumb files before writing fresh deterministic set
    prompts_dir = REPO_ROOT / "prompts"
    thumbs_dir = REPO_ROOT / "assets" / "thumbs"
    prompts_dir.mkdir(parents=True, exist_ok=True)
    thumbs_dir.mkdir(parents=True, exist_ok=True)
    expected_prompts = {p.name for p in outputs if p.parent == prompts_dir}
    for old in prompts_dir.glob("*.md"):
        if old.name not in expected_prompts:
            old.unlink()
    expected_thumbs = {p.name for p in outputs if p.parent == thumbs_dir}
    for old in thumbs_dir.glob("*.svg"):
        if old.name not in expected_thumbs:
            old.unlink()
    for bname in ("mosaic-banner", "montage-poster"):
        if (REPO_ROOT / "assets" / f"{bname}.webp").is_file() and (REPO_ROOT / "assets" / f"{bname}.svg").is_file():
            (REPO_ROOT / "assets" / f"{bname}.svg").unlink()

    for path, content in outputs.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")

    print(
        f"SYNC_OK: repo={meta['repo_name']} cases={meta['total_count']} added={added} "
        f"prompts={len(expected_prompts)} grid={min(meta['total_count'], min(args.grid_limit, 99))} org={org}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
