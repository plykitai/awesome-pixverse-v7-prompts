#!/usr/bin/env python3
"""Single-source deterministic generator for awesome-pixverse-v7-prompts.

Reads data/showcases.json (and optional $PV7_ROOT/onsite_gallery_clean_ids.json
+ $PV7_ROOT/github-animated-previews/flagship_60s_chapters.json) and generates:
- README.md (English, 3 top CTAs, 60s highlight reel + #t= chapters, 16-card 3-column animated WebP grid with 3-way link separation, compact text-only index for remaining cases)
- README.zh-CN.md (Chinese synchronized overview + 16-card grid + compact text-only index)
- prompts/<author>-<id>.md (1 standalone file per showcase)

Never creates SVG placeholders and never overwrites .webp files.

Supports:
- --merge <delta.json>   : idempotently merge newly verified cases into data/showcases.json
- --clean-ids <path>     : override path to onsite_gallery_clean_ids.json
- --chapters <path>      : override path to flagship_60s_chapters.json
- --github-org <org>     : override meta.github_org (default: plykitai)
- --check                : verify generated files match disk + WebP magic/ANIM checks
- --require-media        : with --check, require mosaic-banner.webp, montage-poster.webp, and all 16 preview WebPs on disk
"""
from __future__ import annotations

import argparse
import html
import json
import os
import re
import sys
import urllib.parse
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
DATA_PATH = REPO_ROOT / "data" / "showcases.json"
FLAGSHIP_MP4_URL = "https://cdn.plykit.ai/media/pixverse-v7/flagship-60s-16x9.mp4"

CATEGORY_LABELS_EN = {
    "ecommerce_ad": "E-Commerce & Commercial Ads",
    "timestamp_choreography": "0.1s Timestamp Choreography",
    "long_take_60s_cinema": "60s Long Takes & Cinema",
    "native_audio_and_dialogue": "Native Audio & Dialogue",
    "multimodal_r2v_and_styles": "Multimodal R2V & Styles",
    "cross_model_benchmarks": "Benchmarks & Technical Guides",
    "cinematic_camera": "Cinematic Camera & Physics",
    "character_acting": "Character Acting & Microexpressions",
    "native_audio": "Native Audio & Beat Sync",
    "anime_vfx_benchmark": "Anime, VFX & Benchmarks",
}

CATEGORY_LABELS_ZH = {
    "ecommerce_ad": "电商广告与商业带货",
    "timestamp_choreography": "0.1s 时间戳精准控镜",
    "long_take_60s_cinema": "60s 长镜头与电影叙事",
    "native_audio_and_dialogue": "原生声画与多语对白",
    "multimodal_r2v_and_styles": "多模态参考 R2V 与风格迁移",
    "cross_model_benchmarks": "跨模型横评与工程实测",
    "cinematic_camera": "电影级运镜与动作物理",
    "character_acting": "人物微表情与情绪演技",
    "native_audio": "原生声画与节拍同步",
    "anime_vfx_benchmark": "动漫特效与硬核横评",
}

LEGACY_ASSET_TOKENS = (
    "assets/thumbs/",
    ".svg",
)

CJK_RX = re.compile(r"[\u4e00-\u9fff]")
SUMMARY_BLACKLIST = (
    "风格与资产锁",
    "商品多SKU参考锁",
    "故事弧线声明",
    "锚定输入源",
    "2K 锚定首帧(",
    "公式摘要",
    "内部公式",
)
FORBIDDEN_LEAK_PATTERNS = (
    r"\bOption A\b",
    r"fal\.ai",
    r"fal-ai",
    r"pixverse/v7",
    r"kling/v4\.5-preview",
    r"\b0\.027\b",
    r"\b0\.049\b",
    r"\b0\.197\b",
    r"0\.005311",
    r"0\.003549",
    r"\b8\.865\b",
    r"/home/",
    r"openclaw",
    r"Staging Notice",
    r"MEDIA_REPLACEMENT_",
    r"\[Plykit credits only\]",
    r"LIVE_BENCHMARK_SLOT",
    r"@X_Creator",
)
REF_REQUIRED_MODES = {"image-to-video", "first-last-frame", "reference-to-video"}


def build_template_url(meta: dict, slug: str, medium: str, zh: bool = False) -> str:
    prefix = f"https://plykit.ai/zh/templates/{slug}" if zh else f"https://plykit.ai/templates/{slug}"
    params = [
        ("utm_source", "github"),
        ("utm_medium", medium),
        ("utm_campaign", meta["repo_name"]),
    ]
    return prefix + "?" + urllib.parse.urlencode(params)


def tier_badge_text(case: dict, zh: bool = False) -> str:
    t = str(case.get("prompt_tier") or "C").upper()
    st = str(case.get("prompt_source_type") or "")
    if t == "A":
        return "A · 原创原词" if zh else "A · Original"
    if t == "B":
        if st == "partial_author":
            return "B · 作者原词节选" if zh else "B · Partial Prompt"
        return "B · 作者原词" if zh else "B · Author Prompt"
    return "C · 灵感拆解" if zh else "C · Breakdown"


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


def case_id_slug(case_id: str) -> str:
    return re.sub(r"[^a-z0-9-]+", "-", str(case_id or "case").lower()).strip("-")


def prompt_rel_path(case: dict) -> str:
    author_slug = slugify_author(str(case.get("creator_handle") or "creator"))
    cid = case_id_slug(str(case.get("id") or "case"))
    return f"prompts/{author_slug}-{cid}.md"


def preview_rel_path(case: dict) -> str:
    cid = case_id_slug(str(case.get("id") or "case"))
    return f"assets/previews/{cid}-preview.webp"


def build_plykit_url(
    meta: dict,
    path_suffix: str,
    medium: str,
    case_id: str | None = None,
    include_ref: bool = False,
    zh: bool = False,
) -> str:
    route = meta["route"].strip("/")
    base_route = f"{route}/{path_suffix.strip('/')}" if path_suffix else route
    prefix = f"https://plykit.ai/zh/{base_route}" if zh else f"https://plykit.ai/{base_route}"
    params: list[tuple[str, str]] = []
    if include_ref:
        params.append(("ref", f"awesome_{meta['short_ref']}"))
    if case_id:
        params.append(("case", case_id))
    params.append(("utm_source", "github"))
    params.append(("utm_medium", medium))
    params.append(("utm_campaign", meta["repo_name"]))
    return prefix + "?" + urllib.parse.urlencode(params)


def build_guide_url(meta: dict, medium: str, zh: bool = False) -> str:
    prefix = (
        "https://plykit.ai/zh/posts/pixverse-v7-workflow-guide"
        if zh
        else "https://plykit.ai/posts/pixverse-v7-workflow-guide"
    )
    params = [
        ("utm_source", "github"),
        ("utm_medium", medium),
        ("utm_campaign", meta["repo_name"]),
    ]
    return prefix + "?" + urllib.parse.urlencode(params)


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


def load_featured_ids(data: dict, clean_ids_arg: str) -> list[str]:
    cases = data["cases"]
    valid_ids = {c["id"]: c for c in cases}

    candidate_paths: list[Path] = []
    if clean_ids_arg:
        candidate_paths.append(Path(clean_ids_arg))
    env_root = os.environ.get("PV7_ROOT", "").strip()
    if env_root:
        candidate_paths.append(Path(env_root) / "onsite_gallery_clean_ids.json")
    candidate_paths.append(REPO_ROOT / "data" / "onsite_gallery_clean_ids.json")

    loaded_ids: list[str] = []
    for cp in candidate_paths:
        if cp.is_file():
            raw = json.loads(cp.read_text(encoding="utf-8"))
            raw_ids = raw.get("clean_ids") or raw.get("featured_16_ids") or []
            for cid in raw_ids:
                if cid in valid_ids and cid not in loaded_ids:
                    loaded_ids.append(cid)
            if loaded_ids:
                break

    if not loaded_ids:
        for cid in data.get("meta", {}).get("featured_16_ids", []):
            if cid in valid_ids and cid not in loaded_ids:
                loaded_ids.append(cid)

    if len(loaded_ids) < 16:
        for c in cases:
            if c["id"] not in loaded_ids:
                loaded_ids.append(c["id"])
            if len(loaded_ids) >= 16:
                break

    return loaded_ids[:16]


def load_chapters(data: dict, chapters_arg: str) -> tuple[list[dict], bool]:
    candidate_paths: list[Path] = []
    if chapters_arg:
        candidate_paths.append(Path(chapters_arg))
    env_root = os.environ.get("PV7_ROOT", "").strip()
    if env_root:
        candidate_paths.append(Path(env_root) / "github-animated-previews" / "flagship_60s_chapters.json")
    candidate_paths.append(REPO_ROOT / "data" / "flagship_60s_chapters.json")

    for cp in candidate_paths:
        if cp.is_file():
            raw = json.loads(cp.read_text(encoding="utf-8"))
            ch = raw.get("chapters")
            if isinstance(ch, list) and ch:
                return ch, True

    return list(data.get("meta", {}).get("flagship_chapters", [])), bool(data.get("meta", {}).get("chapters_locked"))


def render_prompt_file(meta: dict, case: dict, org: str) -> str:
    cid = case["id"]
    cat_key = str(case.get("category") or "")
    cat_en = CATEGORY_LABELS_EN.get(cat_key, cat_key)
    creator = case.get("creator_handle") or "Creator"
    src_url = case["source_url"]
    tier = str(case.get("prompt_tier") or "C").upper()
    source_type = str(case.get("prompt_source_type") or "breakdown_only")
    linked_slug = str(case.get("linked_template_slug") or "")
    gallery_url = build_plykit_url(meta, "prompts", "prompt_file", case_id=cid, zh=False)
    gallery_zh = build_plykit_url(meta, "prompts", "prompt_file_zh", case_id=cid, zh=True)
    workbench_url = build_plykit_url(meta, "", "prompt_file_workbench", case_id=cid, include_ref=True, zh=False)
    tpl_url = build_template_url(meta, linked_slug, "prompt_file_template", zh=False) if linked_slug else gallery_url
    tpl_url_zh = build_template_url(meta, linked_slug, "prompt_file_template_zh", zh=True) if linked_slug else gallery_zh
    issue_url = (
        f"https://github.com/{org}/{meta['repo_name']}/issues/new"
        f"?template=takedown-request.md&title=Takedown+Request:+{urllib.parse.quote(cid)}"
    )
    feasibility = case.get("plykit_open_feasibility") or {}
    feas_status = feasibility.get("status", "OPEN_NOW")
    feas_note = sanitize_public_str(feasibility.get("note", ""))

    dur_row = f"| **Verified Duration** | `{case['duration_sec']}s` |\n" if case.get("duration_sec") else ""
    tier_label_map = {
        "A": f"`Tier A · verbatim_original` — **Plykit Lab Original** (Inspired by {case.get('inspired_by') or 'official format'})",
        "B": f"`Tier B · {source_type}` — {case.get('prompt_source_label') or 'Published Creator Prompt'}",
        "C": "`Tier C · breakdown_only` — Original Prompt Not Published",
    }
    tier_row = f"| **Prompt Truth Tier** | {tier_label_map.get(tier, tier_label_map['C'])} |\n"
    tpl_row = f"| **Linked Built-in Template** | [`{linked_slug}`]({tpl_url}) |\n" if linked_slug else ""

    if tier == "A":
        steps = case.get("workflow_steps") or []
        step_blocks = []
        for st in steps:
            s_params = json.dumps(st.get("params") or {}, ensure_ascii=False)
            step_blocks.append(
                f"### Step {st['step']} · {st['model_label']} (`{st['role']}`)\n\n"
                f"**Parameters**: `{s_params}`\n\n"
                f"```text\n{st['prompt_en']}\n```"
            )
        steps_md = "\n\n".join(step_blocks) if step_blocks else f"```text\n{case['prompt_en']}\n```"
        refs = case.get("reference_assets") or []
        if refs:
            ref_lines = [
                "## Preloaded Reference Assets",
                "",
                "| Role | Type | Label | Asset Link |",
                "| :--- | :--- | :--- | :--- |",
            ]
            for r in refs:
                link_u = r.get("video_url") or r.get("thumb_url") or ""
                ref_lines.append(f"| `{r['role']}` | `{r.get('type', 'image')}` | {r['label_en']} | [Open Asset ↗]({link_u}) |")
            refs_md = "\n".join(ref_lines) + "\n\n"
        else:
            refs_md = "## Reference Assets\n\n- Pure Text-to-Video workflow (no reference image required).\n\n"
        body_section = f"""## Plykit Lab Original — Verbatim Workflow Prompts

> **Plykit Lab Original** (Inspired by {case.get('inspired_by') or 'official showcase'}). Every prompt below is the exact English prompt used to produce this showcase (zero summary formulas). Workspace opens in low-barrier `480p` draft mode by default; upgrade to `1080p` / `2K` anytime.

{steps_md}

{refs_md}## Input & Draft Guidance

- **EN**: {case.get('input_guide_en', '')}
- **ZH**: {case.get('input_guide_zh', '')}
"""
    elif tier == "B":
        heading = (
            "## Published Author Prompt (Partial Excerpt)"
            if source_type == "partial_author"
            else "## Published Author Prompt (Verbatim)"
        )
        partial_box = ""
        if source_type == "partial_author":
            partial_box = (
                f"> **Partial Excerpt Notice**: {case.get('partial_notice_en') or 'Only the public opening excerpt was published by the creator.'}\n"
                f"> **节选说明**：{case.get('partial_notice_zh') or '作者仅公开前段节选，运行前请补全后段镜头。'}\n\n"
            )
        body_section = f"""{heading}

{partial_box}> Source: **{case.get('prompt_source_label') or creator}** ([Original Post ↗]({src_url}))

```text
{case['prompt_en']}
```

## Input Preparation Guide

- **EN**: {case.get('input_guide_en', '')}
- **ZH**: {case.get('input_guide_zh', '')}

## Parameters & Signal

- **Workflow Mode**: `{case.get('mode', 'text-to-video')}`
- **Creative Breakdown (ZH)**: {case.get('breakdown_zh', '')}
- **Community / Official Signal**: {case['engagement_or_signal']}
"""
    else:
        body_section = f"""## Creative Breakdown (Original Prompt Not Published)

> **Honesty Notice**: The creator did not publish a full verbatim prompt for this showcase. Rather than fabricating or dumping an internal summary into a prompt box, this entry provides a transparent shot breakdown and links to the closest verified Plykit Grade-A built-in template.

- **Why It Works (EN)**: {case.get('breakdown_en', '')}
- **创意拆解（ZH）**: {case.get('breakdown_zh', '')}
- **Workflow Mode**: `{case.get('mode', 'text-to-video')}`
- **Community / Official Signal**: {case['engagement_or_signal']}

## Recommended Verified Built-in Template

- **Closest Grade-A Template (EN)**: [⚡ Recreate with `{linked_slug}` on Plykit]({tpl_url})
- **同类 A 档内置模板（ZH）**: [⚡ 使用 `{linked_slug}` 一键复刻]({tpl_url_zh})
"""

    return f"""# {cid} · {case['title_en']}

> **{case['title_zh']}**
>
> [![Watch & Remake on Plykit](https://img.shields.io/badge/Watch_%26_Remake_on_Plykit-{urllib.parse.quote(meta['model_name'])}-0EA5E9?style=for-the-badge)]({gallery_url})

| Field | Value |
| :--- | :--- |
| **Case ID** | `{cid}` |
{tier_row}| **Model Version** | `{case['model_version_tag']}` |
| **Category** | `{cat_en}` (`{cat_key}`) |
{dur_row}| **Platform & Creator** | {case['platform']} · [{creator}]({src_url}) |
| **Original Post** | [Open Source Post ↗]({src_url}) |
{tpl_row}| **Plykit Live Feasibility** | `{feas_status}` — {feas_note} |
| **Added Date / Batch** | `{case.get('added_date', meta['updated_at'])}` (`{case.get('batch', 'v1_20261216')}`) |

---

{body_section}
## Watch HD Audio & One-Click Remake on Plykit

- **Playable Gallery Card (EN)**: [▶ Watch & Remake `{cid}` on Plykit]({gallery_url})
- **Built-in Template (EN)**: [🧩 Open `{linked_slug}` Template]({tpl_url})
- **Direct Workspace (EN)**: [⚡ Open `{meta['model_name']}` Workspace]({workbench_url})
- **中文可播画廊卡片**: [▶ 在 Plykit 中文站观看与一键复刻 `{cid}`]({gallery_zh})

---

## Attribution & 24h Takedown Policy

- **Credit**: Original showcase belongs to **{creator}** ({case['platform']}: {src_url}).
- **24-Hour Takedown**: If you are the creator and would like this entry modified or removed, please [open a Takedown Issue]({issue_url}) or email `support@plykit.ai` with Case ID `{cid}`. We process all takedown requests within **24 hours**.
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
            wfile = preview_rel_path(c)
            gallery_url = build_plykit_url(meta, "prompts", medium, case_id=cid, zh=zh)
            src_url = c["source_url"]
            creator = html.escape(str(c.get("creator_handle") or "creator"))
            title_raw = str(c["title_zh"] if zh else c["title_en"])
            title_attr = html.escape(title_raw)
            title_html = re.sub(r"`([^`]+)`", r"<code>\1</code>", title_attr)
            prompt_txt = "查看详情" if zh and c.get("prompt_tier") == "C" else ("查看原词" if zh else ("Breakdown" if c.get("prompt_tier") == "C" else "Prompt"))
            tbadge = html.escape(tier_badge_text(c, zh=zh))
            rows.append(
                f'    <td width="33%" align="center" valign="top">'
                f'<a href="{gallery_url}"><img src="{wfile}" alt="{html.escape(cid)} {title_attr}" width="100%"/></a>'
                f'<br/><sub><a href="{pfile}"><strong>{cid} · {title_html}</strong></a></sub>'
                f'<br/><sub><code>{tbadge}</code> · <a href="{src_url}">{creator}</a> · <a href="{pfile}">{prompt_txt}</a></sub>'
                f"</td>"
            )
        for _ in range(3 - len(chunk)):
            rows.append('    <td width="33%"></td>')
        rows.append("  </tr>")
    rows.append("</table>")
    return "\n".join(rows)


def render_chapter_links(chapters: list[dict], zh: bool = False) -> str:
    if not chapters:
        label = "0:00 完整混剪" if zh else "0:00 Full Highlight Reel"
        return f"[{label}]({FLAGSHIP_MP4_URL}#t=0)"
    parts = []
    for ch in chapters:
        t = html.escape(str(ch.get("time") or "0:00"))
        sec = int(ch.get("seconds") or 0)
        title = str(ch.get("title") or "Chapter")
        parts.append(f"[{t} — {title}]({FLAGSHIP_MP4_URL}#t={sec})")
    return " · ".join(parts)


def render_readme_en(
    meta: dict,
    cases: list[dict],
    featured_ids: list[str],
    chapters: list[dict],
    chapters_locked: bool,
    org: str,
) -> str:
    total = len(cases)
    tpl_cnt = sum(1 for c in cases if c.get("template_candidate"))
    by_id = {c["id"]: c for c in cases}
    featured_items = [by_id[cid] for cid in featured_ids if cid in by_id]
    featured_set = {c["id"] for c in featured_items}
    remaining_items = [c for c in cases if c["id"] not in featured_set]

    mosaic_url = build_plykit_url(meta, "", "readme_mosaic", include_ref=True, zh=False)
    cta_gallery_url = build_plykit_url(meta, "prompts", "readme_hero_gallery", zh=False)
    cta_guide_url = build_guide_url(meta, "readme_hero_guide", zh=False)
    cta_live_url = build_plykit_url(meta, "", "readme_hero_cta", zh=False)
    skill_path = f"skills/{meta['model_slug']}-skill/SKILL.md"
    issue_url = f"https://github.com/{org}/{meta['repo_name']}/issues/new?template=takedown-request.md"
    release_url = f"https://github.com/{org}/{meta['repo_name']}/releases/tag/v1.0.0"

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

    grid_html = render_grid_html(meta, featured_items, zh=False)
    chapter_links = render_chapter_links(chapters, zh=False)
    chapter_note = "" if chapters_locked else " *(provisional cadence; exact `#t=` timestamps sync upon montage lock)*"

    remaining_rows = [
        "",
        f"### Full Index (Remaining {len(remaining_items)} of {total} Verified Showcases)",
        "",
        "| ID | Showcase | Category | Creator | Prompt |",
        "| :--- | :--- | :--- | :--- | :--- |",
    ]
    for c in remaining_items:
        cid = c["id"]
        pfile = prompt_rel_path(c)
        cat_en = CATEGORY_LABELS_EN.get(str(c.get("category") or ""), str(c.get("category") or ""))
        title_safe = str(c["title_en"]).replace("|", "\\|")
        creator_safe = str(c["creator_handle"]).replace("|", "\\|")
        remaining_rows.append(
            f"| `{cid}` | {title_safe} | {cat_en} | [{creator_safe}]({c['source_url']}) | [Prompt]({pfile}) |"
        )
    remaining_section = "\n".join(remaining_rows) + "\n"

    return f"""<!-- Auto-generated from data/showcases.json by scripts/sync_readme.py. Do not edit manually. -->

<p align="center">
  <a href="{mosaic_url}">
    <img src="assets/mosaic-banner.webp" alt="{meta['model_name']} Showcase Mosaic" width="100%"/>
  </a>
</p>

<h1 align="center">Awesome {meta['model_name']} Prompts ({total} Verified Showcases)</h1>

<p align="center">
  <strong>{meta['tagline_en']}</strong>
</p>

<p align="center">
  <a href="{cta_gallery_url}"><strong>▶ Browse {len(featured_items)} Playable Gallery</strong></a> ·
  <a href="{cta_guide_url}"><strong>📖 Read Benchmark &amp; Guide</strong></a> ·
  <a href="{cta_live_url}"><strong>⚡ Try PixVerse V7 Live (120 Free Credits)</strong></a>
</p>

<p align="center">
  Click a thumbnail to watch full HD audio &amp; 1-click remake on Plykit · Click Prompt to copy right here on GitHub · Click @author for the original post.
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

### Watch the 60s Highlight Reel

<p align="center">
  <a href="{FLAGSHIP_MP4_URL}">
    <img src="assets/montage-poster.webp" alt="{meta['model_name']} 60s Highlight Reel Poster" width="100%"/>
  </a>
</p>

<p align="center">
  <a href="{FLAGSHIP_MP4_URL}"><strong>▶ Play 60s Reel</strong></a> ·
  <a href="{release_url}"><strong>📦 Release v1.0.0</strong></a> <em>(downloadable 1080p 16:9 &amp; 9:16 MP4 bundle)</em>
</p>

- **Chapters**: {chapter_links}{chapter_note}

---

## Featured Playable Gallery ({len(featured_items)} Clean Animated Showcases · 3-Column Grid)

> **Coverage ({total} total showcases)**: {cat_summary}

{grid_html}
{remaining_section}
---

## Capability Reality Check (Plykit Live Truth)

**Live & Verified Capabilities**
{cap_lines}

**Honest Boundaries**
{bound_lines}

---

## 3-Step Quickstart

1. **Browse or Copy Instantly**: Click any animated preview above to watch full HD native audio & 1-click remake on [Plykit]({cta_gallery_url}), or click any **Prompt** link to inspect the standalone blueprint right here in `prompts/`.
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


def render_readme_zh(
    meta: dict,
    cases: list[dict],
    featured_ids: list[str],
    chapters: list[dict],
    chapters_locked: bool,
    org: str,
) -> str:
    total = len(cases)
    tpl_cnt = sum(1 for c in cases if c.get("template_candidate"))
    by_id = {c["id"]: c for c in cases}
    featured_items = [by_id[cid] for cid in featured_ids if cid in by_id]
    featured_set = {c["id"] for c in featured_items}
    remaining_items = [c for c in cases if c["id"] not in featured_set]

    mosaic_url = build_plykit_url(meta, "", "readme_mosaic_zh", include_ref=True, zh=True)
    cta_gallery_url = build_plykit_url(meta, "prompts", "readme_hero_gallery_zh", zh=True)
    cta_guide_url = build_guide_url(meta, "readme_hero_guide_zh", zh=True)
    cta_live_url = build_plykit_url(meta, "", "readme_hero_cta_zh", zh=True)
    skill_path = f"skills/{meta['model_slug']}-skill/SKILL.md"
    issue_url = f"https://github.com/{org}/{meta['repo_name']}/issues/new?template=takedown-request.md"
    release_url = f"https://github.com/{org}/{meta['repo_name']}/releases/tag/v1.0.0"
    changelog_lines = "\n".join(f"- **{item['date']}**：{item['note_zh']}" for item in meta.get("changelog", []))
    grid_html = render_grid_html(meta, featured_items, zh=True)
    chapter_links = render_chapter_links(chapters, zh=True)
    chapter_note = "" if chapters_locked else " *（暂定节拍；混剪定稿后自动同步精确 `#t=` 时间戳）*"

    remaining_rows = [
        "",
        f"### 全量实证索引表（其余 {len(remaining_items)} / {total} 例）",
        "",
        "| 编号 | 案例标题 | 分类 | 原作者 | Prompt |",
        "| :--- | :--- | :--- | :--- | :--- |",
    ]
    for c in remaining_items:
        cid = c["id"]
        pfile = prompt_rel_path(c)
        cat_zh = CATEGORY_LABELS_ZH.get(str(c.get("category") or ""), str(c.get("category") or ""))
        title_safe = str(c["title_zh"]).replace("|", "\\|")
        creator_safe = str(c["creator_handle"]).replace("|", "\\|")
        remaining_rows.append(
            f"| `{cid}` | {title_safe} | {cat_zh} | [{creator_safe}]({c['source_url']}) | [查看 Prompt]({pfile}) |"
        )
    remaining_section = "\n".join(remaining_rows) + "\n"

    return f"""<!-- 由 scripts/sync_readme.py 从 data/showcases.json 自动生成，请勿手改 -->

<p align="center">
  <a href="{mosaic_url}">
    <img src="assets/mosaic-banner.webp" alt="{meta['model_name']} 实证作品全景墙" width="100%"/>
  </a>
</p>

<h1 align="center">Awesome {meta['model_name']} Prompts（共收录 {total} 例实证案例）</h1>

<p align="center">
  <strong>{meta['tagline_zh']}</strong>
</p>

<p align="center">
  <a href="{cta_gallery_url}"><strong>▶ 浏览 {len(featured_items)} 个可播实证画廊</strong></a> ·
  <a href="{cta_guide_url}"><strong>📖 阅读实战评测长文</strong></a> ·
  <a href="{cta_live_url}"><strong>⚡ 立即试跑 PixVerse V7（含 120 免费体验积分）</strong></a>
</p>

<p align="center">
  点击动态缩略图直达 Plykit 观看完整高清有声版并一键复刻 · 点击 Prompt 留在 GitHub 原地复制提示词 · 点击 @作者 查看原始出处。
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

### 观看 60 秒精选混剪成片

<p align="center">
  <a href="{FLAGSHIP_MP4_URL}">
    <img src="assets/montage-poster.webp" alt="{meta['model_name']} 60 秒混剪海报" width="100%"/>
  </a>
</p>

<p align="center">
  <a href="{FLAGSHIP_MP4_URL}"><strong>▶ 播放 60 秒混剪成片</strong></a> ·
  <a href="{release_url}"><strong>📦 Release v1.0.0</strong></a> <em>（含可下载 1080p 16:9 与 9:16 MP4 成片包）</em>
</p>

- **章节直达**：{chapter_links}{chapter_note}

---

## 精选可播动态画廊（{len(featured_items)} 条纯净精选 · 3 列动态 WebP 网格）

{grid_html}
{remaining_section}
---

## 3 步快速上手

1. **看片或抄词分流**：点击上方任意动态缩略图直达 [Plykit 中文画廊]({cta_gallery_url}) 观看完整高清原生声画并一键复刻；点击标题或 `查看 Prompt` 即可在仓内 `prompts/` 复制完整配方。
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
        note_en = f"Snowball expansion: added +{added} live-verified showcases (total {len(data['cases'])})."
        note_zh = f"实证案例扩充：新增 +{added} 例全实证案例（累计 {len(data['cases'])} 例）。"
        if not any(x.get("note_en") == note_en for x in cl):
            cl.insert(0, {"date": added_date, "note_en": note_en, "note_zh": note_zh})
    return added


def validate_webp(path: Path, require_animated: bool = False) -> str | None:
    if not path.is_file():
        return f"MISSING_WEBP: {path.relative_to(REPO_ROOT)}"
    raw = path.read_bytes()
    if len(raw) < 12 or raw[:4] != b"RIFF" or raw[8:12] != b"WEBP":
        return f"INVALID_WEBP_MAGIC: {path.relative_to(REPO_ROOT)}"
    if require_animated and b"ANIM" not in raw and b"ANMF" not in raw:
        return f"NOT_ANIMATED_WEBP: {path.relative_to(REPO_ROOT)}"
    return None


def compute_outputs(
    data: dict,
    featured_ids: list[str],
    chapters: list[dict],
    chapters_locked: bool,
    org: str,
) -> dict[Path, str]:
    meta = data["meta"]
    cases = data["cases"]

    outputs: dict[Path, str] = {}
    outputs[REPO_ROOT / "README.md"] = render_readme_en(meta, cases, featured_ids, chapters, chapters_locked, org)
    outputs[REPO_ROOT / "README.zh-CN.md"] = render_readme_zh(meta, cases, featured_ids, chapters, chapters_locked, org)
    for c in cases:
        outputs[REPO_ROOT / prompt_rel_path(c)] = render_prompt_file(meta, c, org)
    return outputs


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--merge", default="", help="Path to delta JSON to merge into data/showcases.json")
    ap.add_argument("--clean-ids", default="", help="Optional path to onsite_gallery_clean_ids.json")
    ap.add_argument("--chapters", default="", help="Optional path to flagship_60s_chapters.json")
    ap.add_argument("--github-org", default="", help="Override meta.github_org")
    ap.add_argument("--check", action="store_true", help="Verify generated files match disk without writing")
    ap.add_argument(
        "--require-media",
        action="store_true",
        help="With --check, fail if mosaic-banner.webp, montage-poster.webp, or any of the 16 animated preview WebPs are missing",
    )
    args = ap.parse_args()

    data = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    meta = data["meta"]

    if args.github_org:
        meta["github_org"] = args.github_org
    org = meta.get("github_org", "plykitai")

    added = 0
    if args.merge:
        if args.check:
            print("ERROR: cannot combine --merge and --check", file=sys.stderr)
            return 2
        added = merge_delta(data, Path(args.merge))

    featured_ids = load_featured_ids(data, args.clean_ids)
    chapters, chapters_locked = load_chapters(data, args.chapters)
    meta["featured_16_ids"] = featured_ids
    if chapters:
        meta["flagship_chapters"] = chapters
    if chapters_locked:
        meta["chapters_locked"] = True

    featured_set = set(featured_ids)
    for c in data["cases"]:
        if "plykit_original_repro_plan" in c:
            c["plykit_original_repro_plan"] = sanitize_repro_plan(c["plykit_original_repro_plan"])
        if "plykit_open_feasibility" in c and isinstance(c["plykit_open_feasibility"], dict):
            c["plykit_open_feasibility"]["note"] = sanitize_public_str(c["plykit_open_feasibility"].get("note", ""))
        c["prompt_file"] = prompt_rel_path(c)
        c.pop("thumbnail_placeholder", None)
        if c["id"] in featured_set:
            c["preview_webp"] = preview_rel_path(c)
        else:
            c.pop("preview_webp", None)
        c["plykit_url_utm"] = build_plykit_url(meta, "prompts", "showcases_json", case_id=c["id"], zh=False)

    meta["total_count"] = len(data["cases"])
    meta["template_candidate_count"] = sum(1 for c in data["cases"] if c.get("template_candidate"))
    data["total_count"] = meta["total_count"]
    data["template_candidate_count"] = meta["template_candidate_count"]

    outputs = compute_outputs(data, featured_ids, chapters, chapters_locked, org)

    if args.check:
        mismatches: list[str] = []
        for path, expected in outputs.items():
            if not path.is_file():
                mismatches.append(f"MISSING: {path.relative_to(REPO_ROOT)}")
            elif path.read_text(encoding="utf-8") != expected:
                mismatches.append(f"DIFF: {path.relative_to(REPO_ROOT)}")
            else:
                for pat in LEGACY_ASSET_TOKENS:
                    if pat.lower() in expected.lower():
                        mismatches.append(f"LEGACY_TOKEN({pat}): {path.relative_to(REPO_ROOT)}")

        expected_prompts = {p.name for p in outputs if p.parent == REPO_ROOT / "prompts"}
        actual_prompts = (
            {p.name for p in (REPO_ROOT / "prompts").glob("*.md")} if (REPO_ROOT / "prompts").is_dir() else set()
        )
        for orphan in sorted(actual_prompts - expected_prompts):
            mismatches.append(f"ORPHAN_PROMPT: prompts/{orphan}")

        for legacy_svg in list((REPO_ROOT / "assets").rglob("*.svg")):
            mismatches.append(f"LEGACY_SVG_PRESENT: {legacy_svg.relative_to(REPO_ROOT)}")

        by_id = {c["id"]: c for c in data["cases"]}
        media_targets = [
            (REPO_ROOT / "assets" / "mosaic-banner.webp", False),
            (REPO_ROOT / "assets" / "montage-poster.webp", False),
        ] + [(REPO_ROOT / preview_rel_path(by_id[cid]), True) for cid in featured_ids if cid in by_id]

        present_media = 0
        for mpath, req_anim in media_targets:
            if mpath.is_file():
                present_media += 1
                err = validate_webp(mpath, require_animated=req_anim)
                if err:
                    mismatches.append(err)
            elif args.require_media:
                mismatches.append(f"MISSING_WEBP: {mpath.relative_to(REPO_ROOT)}")

        # Iron Rule #9 hard gates: A/B/C prompt truth, CJK/length/blacklist, refs/input_guide, leak scan
        valid_slugs = set(meta.get("valid_template_slugs") or [])
        for c in data["cases"]:
            cid = c["id"]
            tier = str(c.get("prompt_tier") or "C").upper()
            mode = str(c.get("mode") or "")
            lslug = str(c.get("linked_template_slug") or "")
            if valid_slugs and lslug not in valid_slugs:
                mismatches.append(f"IRON9_INVALID_LINKED_SLUG({cid}): {lslug}")
            if tier in ("A", "B"):
                pen = str(c.get("prompt_en") or "")
                if len(pen) < 120:
                    mismatches.append(f"IRON9_SHORT_PROMPT({cid}): len={len(pen)} < 120")
                if CJK_RX.search(pen):
                    mismatches.append(f"IRON9_CJK_IN_EN_PROMPT({cid})")
                for blk in SUMMARY_BLACKLIST:
                    if blk in pen:
                        mismatches.append(f"IRON9_SUMMARY_BLACKLIST({cid}): {blk}")
                for st in c.get("workflow_steps") or []:
                    sp = str(st.get("prompt_en") or "")
                    if len(sp) < 120 or CJK_RX.search(sp):
                        mismatches.append(f"IRON9_BAD_STEP_PROMPT({cid}/step{st.get('step')})")
                if mode in REF_REQUIRED_MODES and not (c.get("reference_assets") or c.get("input_guide_en")):
                    mismatches.append(f"IRON9_MISSING_REF_OR_GUIDE({cid}): mode={mode}")
                if tier == "A":
                    if not c.get("duration_sec"):
                        mismatches.append(f"IRON9_MISSING_DURATION({cid})")
                    arp = c.get("actual_render_params") or {}
                    if arp.get("duration") != c.get("duration_sec"):
                        mismatches.append(f"IRON9_DURATION_MISMATCH({cid})")
            elif tier == "C":
                if c.get("prompt_en"):
                    mismatches.append(f"IRON9_TIER_C_MUST_NOT_HAVE_PROMPT({cid})")
                p_out = outputs.get(REPO_ROOT / prompt_rel_path(c), "")
                if "Creative Breakdown (Original Prompt Not Published)" not in p_out:
                    mismatches.append(f"IRON9_TIER_C_MISSING_HONEST_HEADING({cid})")

        scan_blobs = [(path.relative_to(REPO_ROOT), expected) for path, expected in outputs.items()]
        scan_blobs.append((Path("data/showcases.json"), DATA_PATH.read_text(encoding="utf-8")))
        for rel, blob in scan_blobs:
            for pat in FORBIDDEN_LEAK_PATTERNS:
                if re.search(pat, blob, flags=re.I):
                    mismatches.append(f"IRON9_LEAK({pat}): {rel}")

        if mismatches:
            print("SYNC_CHECK_FAIL:")
            for m in mismatches[:25]:
                print(" ", m)
            return 1
        print(
            f"SYNC_CHECK_OK: repo={meta['repo_name']} cases={meta['total_count']} "
            f"featured={len(featured_ids)} prompts={len(expected_prompts)} "
            f"media_ready={present_media}/{len(media_targets)} org={org}"
        )
        return 0

    DATA_PATH.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    prompts_dir = REPO_ROOT / "prompts"
    prompts_dir.mkdir(parents=True, exist_ok=True)
    (REPO_ROOT / "assets" / "previews").mkdir(parents=True, exist_ok=True)

    expected_prompts = {p.name for p in outputs if p.parent == prompts_dir}
    for old in prompts_dir.glob("*.md"):
        if old.name not in expected_prompts:
            old.unlink()

    # Never overwrite .webp; remove any stale SVG files in assets/
    for old_svg in (REPO_ROOT / "assets").rglob("*.svg"):
        old_svg.unlink()

    for path, content in outputs.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")

    print(
        f"SYNC_OK: repo={meta['repo_name']} cases={meta['total_count']} added={added} "
        f"featured={len(featured_ids)} prompts={len(expected_prompts)} org={org}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
