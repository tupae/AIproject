#!/usr/bin/env python3
"""
AIproject — All-Platform Video Metrics, VOC & A/B/C CTR Arena Analyzer
Merges JSON payloads from data/inbox/ (antigravity, metamuse, pickle),
normalizes metrics across all 7 platforms, aggregates VOC & A/B/C proposals,
exports CSV/JSON, and writes Markdown reports.
"""

from __future__ import annotations

import csv
import json
from collections import defaultdict
from datetime import datetime
from pathlib import Path
from statistics import mean
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
INBOX_DIR = ROOT / "data" / "inbox"
PROCESSED_DIR = ROOT / "data" / "processed"
REPORTS_DIR = ROOT / "reports"

PLATFORMS = [
    "youtube",
    "instagram",
    "threads",
    "x",
    "tiktok",
    "naver_clip",
    "linkedin",
]

CSV_FIELDS = [
    "platform",
    "content_type",
    "video_id",
    "url",
    "title_or_hook",
    "published_at",
    "collected_at",
    "agent",
    "duration_sec",
    "impressions",
    "views",
    "ctr_percent",
    "avg_watch_sec",
    "completion_rate_percent",
    "likes",
    "comments",
    "shares",
    "saves",
    "follows_gained",
    "engagement_rate_percent",
    "follows_per_1k_views",
    "notes",
]


def safe_num(val: Any) -> float | None:
    if val is None or val == "":
        return None
    try:
        return float(val)
    except (TypeError, ValueError):
        return None


def compute_derived(row: dict[str, Any]) -> dict[str, Any]:
    views = safe_num(row.get("views")) or 0.0
    likes = safe_num(row.get("likes")) or 0.0
    comments = safe_num(row.get("comments")) or 0.0
    shares = safe_num(row.get("shares")) or 0.0
    saves = safe_num(row.get("saves")) or 0.0
    follows = safe_num(row.get("follows_gained")) or 0.0

    if views > 0:
        weighted = likes + (comments * 3.0) + (saves * 4.0) + (shares * 5.0)
        er = round((weighted / views) * 100.0, 2)
        f_per_1k = round((follows / views) * 1000.0, 2)
    else:
        er = 0.0
        f_per_1k = 0.0

    row["engagement_rate_percent"] = er
    row["follows_per_1k_views"] = f_per_1k
    return row


def load_inbox() -> tuple[
    list[dict[str, Any]],
    list[dict[str, Any]],
    list[dict[str, Any]],
    list[dict[str, Any]],
    list[str],
]:
    all_snapshots: list[dict[str, Any]] = []
    all_trends: list[dict[str, Any]] = []
    all_voc: list[dict[str, Any]] = []
    all_proposals: list[dict[str, Any]] = []
    source_files: list[str] = []

    for json_path in sorted(INBOX_DIR.rglob("*.json")):
        try:
            payload = json.loads(json_path.read_text(encoding="utf-8"))
        except Exception as exc:
            print(f"[WARN] Failed to parse {json_path}: {exc}")
            continue

        source_files.append(str(json_path.relative_to(ROOT)))
        agent = payload.get("agent", json_path.parent.name)
        collected_at = payload.get("collected_at", datetime.now().isoformat())

        for item in payload.get("metrics", []):
            vid = str(item.get("video_id", "")).strip()
            if vid in ("login_required", "profile_summary", ""):
                continue
            record = {field: item.get(field) for field in CSV_FIELDS}
            record["agent"] = agent
            record["collected_at"] = collected_at
            record["platform"] = str(item.get("platform", "unknown")).lower().strip()
            record["views"] = safe_num(item.get("views")) or 0
            all_snapshots.append(compute_derived(record))

        for trend in payload.get("trends", []):
            t = dict(trend)
            t["agent"] = agent
            t["collected_at"] = collected_at
            all_trends.append(t)

        for voc in payload.get("voc_insights", []):
            v = dict(voc)
            v["agent"] = agent
            v["collected_at"] = collected_at
            all_voc.append(v)

        for prop in payload.get("arena_proposals", []):
            p = dict(prop)
            p["agent"] = agent
            p["collected_at"] = collected_at
            all_proposals.append(p)

    return all_snapshots, all_trends, all_voc, all_proposals, source_files


def deduplicate_latest(snapshots: list[dict[str, Any]]) -> list[dict[str, Any]]:
    latest: dict[tuple[str, str], dict[str, Any]] = {}
    for row in snapshots:
        key = (str(row.get("platform")), str(row.get("video_id")))
        prev = latest.get(key)
        if prev is None or str(row.get("collected_at", "")) >= str(prev.get("collected_at", "")):
            latest[key] = row
    return list(latest.values())


def write_csv(path: Path, rows: list[dict[str, Any]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=CSV_FIELDS)
        writer.writeheader()
        for r in rows:
            writer.writerow({k: r.get(k, "") for k in CSV_FIELDS})


def fmt(val: float | None, suffix: str = "") -> str:
    if val is None:
        return "-"
    return f"{val:.2f}{suffix}"


def build_report(
    latest_rows: list[dict[str, Any]],
    trends: list[dict[str, Any]],
    vocs: list[dict[str, Any]],
    proposals: list[dict[str, Any]],
    source_files: list[str],
    today_str: str,
) -> str:
    lines: list[str] = []
    lines.append(f"# AIproject 7개 플랫폼 통합 성과 · VOC · CTR 분석 리포트 ({today_str})")
    lines.append("")
    lines.append(f"- **생성 시각**: `{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}`")
    lines.append(f"- **반영된 Inbox 파일 수**: `{len(source_files)}`개")
    lines.append(f"- **분석 대상 고유 영상 수**: `{len(latest_rows)}`개 | **VOC**: `{len(vocs)}`건 | **A/B/C 출품안**: `{len(proposals)}`건")
    lines.append("")

    if not latest_rows and not vocs and not proposals:
        lines.append("## 현재 상태: Day 1 합동 감사 & Round 1 A/B/C 출품 대기 중")
        lines.append("")
        lines.append("1. **메타뮤즈** [크리에이티브 디렉터]: `prompts/METAMUSE_KICKOFF.md` 실행 → 7개 플랫폼 크리에이티브 감사 + Track B 출품")
        lines.append("2. **피클** [프론트엔드/고객 접점]: `prompts/PICKLE_KICKOFF.md` 실행 → 7개 플랫폼 VOC·지표 감사 + Track C 출품")
        lines.append("3. **안티그래비티** [본사/실행 엔진]: `./scripts/sync_github.sh` 실행 → 통합 분석 + Track A 출품 & 스코어보드 판정")
        return "\n".join(lines) + "\n"

    # Platform Summary
    by_platform: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for r in latest_rows:
        by_platform[r["platform"]].append(r)

    lines.append("## 1. 7개 플랫폼 통합 대시보드")
    lines.append("")
    lines.append("| 플랫폼 | 영상 수 | 총 조회수 | 평균 조회수 | 평균 CTR (%) | 평균 완주율 (%) | 가중 참여율 (%) | 1K 조회당 팔로우 |")
    lines.append("|---|---:|---:|---:|---:|---:|---:|---:|")

    for p in PLATFORMS:
        rows = by_platform.get(p, [])
        if not rows:
            lines.append(f"| `{p}` | 0 | 0 | - | - | - | - | - |")
            continue
        total_views = int(sum(safe_num(r.get("views")) or 0 for r in rows))
        avg_views = total_views / len(rows)
        ctrs = [safe_num(r.get("ctr_percent")) for r in rows if safe_num(r.get("ctr_percent")) is not None]
        comps = [safe_num(r.get("completion_rate_percent")) for r in rows if safe_num(r.get("completion_rate_percent")) is not None]
        ers = [safe_num(r.get("engagement_rate_percent")) or 0.0 for r in rows]
        f1k = [safe_num(r.get("follows_per_1k_views")) or 0.0 for r in rows]

        lines.append(
            f"| `{p}` | {len(rows)} | {total_views:,} | {avg_views:,.1f} | "
            f"{fmt(mean(ctrs), '%') if ctrs else '-'} | "
            f"{fmt(mean(comps), '%') if comps else '-'} | "
            f"{fmt(mean(ers), '%')} | {fmt(mean(f1k))} |"
        )
    lines.append("")

    # Low-CTR Quick Wins
    low_ctr = [
        r for r in latest_rows
        if safe_num(r.get("ctr_percent")) is not None
        and (safe_num(r.get("ctr_percent")) or 0) < 4.5
        and (safe_num(r.get("impressions")) or 0) >= 100
    ]
    low_ctr.sort(key=lambda r: safe_num(r.get("ctr_percent")) or 999)

    lines.append("## 2. CTR 즉시 리패키징 대상 (A/B/C 경쟁 후보)")
    lines.append("")
    if not low_ctr:
        lines.append("- 현재 기준 조건(노출 100+ & CTR 4.5% 미만)에 해당하는 영상이 없습니다.")
    else:
        for r in low_ctr[:5]:
            lines.append(
                f"- **[{r['platform']}]** `{r.get('title_or_hook')}` — "
                f"노출 `{int(safe_num(r.get('impressions')) or 0):,}`, CTR `{fmt(safe_num(r.get('ctr_percent')), '%')}`"
            )
    lines.append("")

    # VOC Digest (Pickle)
    lines.append("## 3. 현장 시청자 · 고객 VOC 하이라이트 (피클 수집)")
    lines.append("")
    if not vocs:
        lines.append("- 아직 수집된 VOC 항목이 없습니다.")
    else:
        for v in vocs[-15:]:
            lines.append(
                f"- **[{v.get('platform', 'unknown')} / {v.get('source_type', 'voc')}]** "
                f"\"{v.get('raw_audience_quote', '')}\" "
                f"(우선순위: `{v.get('lead_priority', '-')}` · 액션: {v.get('suggested_action', '-')})"
            )
    lines.append("")

    # Arena Proposals & Mutual Critique
    lines.append("## 4. A/B/C CTR 챌린지 출품안 & 상호 견제 코멘트")
    lines.append("")
    if not proposals:
        lines.append("- 아직 출품된 A/B/C 제안이 없습니다.")
    else:
        for pr in proposals[-15:]:
            lines.append(
                f"- **[{pr.get('round', 'R1')} · {pr.get('track', '')} · {pr.get('platform', '')}]** "
                f"대상: `{pr.get('target_video', '')}`\n"
                f"  - 제안 제목: {pr.get('proposed_title', '-')}\n"
                f"  - 썸네일/훅: {pr.get('thumbnail_concept', '-')} / {pr.get('first_3s_hook', '-')}\n"
                f"  - 상호 견제 의견: {pr.get('critique_on_others', '-')}"
            )
    lines.append("")

    # Trends
    lines.append("## 5. 7개 플랫폼 크리에이티브 · 훅 트렌드 (메타뮤즈 중심)")
    lines.append("")
    if not trends:
        lines.append("- 아직 수집된 트렌드 항목이 없습니다.")
    else:
        for t in trends[-15:]:
            lines.append(
                f"- **[{t.get('platform', 'unknown')}] {t.get('topic', '')}** "
                f"(by `{t.get('agent', '')}`): {t.get('hook_pattern', '-')} → {t.get('recommended_angle', '-')}"
            )
    lines.append("")

    return "\n".join(lines) + "\n"


def main() -> None:
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)

    snapshots, trends, vocs, proposals, source_files = load_inbox()
    latest_rows = deduplicate_latest(snapshots)

    write_csv(PROCESSED_DIR / "snapshots.csv", snapshots)
    write_csv(PROCESSED_DIR / "all_videos.csv", latest_rows)
    (PROCESSED_DIR / "trends.json").write_text(json.dumps(trends, ensure_ascii=False, indent=2), encoding="utf-8")
    (PROCESSED_DIR / "voc_insights.json").write_text(json.dumps(vocs, ensure_ascii=False, indent=2), encoding="utf-8")
    (PROCESSED_DIR / "arena_proposals.json").write_text(json.dumps(proposals, ensure_ascii=False, indent=2), encoding="utf-8")

    today_str = datetime.now().strftime("%Y-%m-%d")
    report_md = build_report(latest_rows, trends, vocs, proposals, source_files, today_str)
    (REPORTS_DIR / f"{today_str}_report.md").write_text(report_md, encoding="utf-8")
    (REPORTS_DIR / "latest_report.md").write_text(report_md, encoding="utf-8")

    print(
        f"[OK] Processed {len(latest_rows)} unique videos, {len(trends)} trends, "
        f"{len(vocs)} VOCs, {len(proposals)} A/B/C proposals."
    )


if __name__ == "__main__":
    main()
