#!/usr/bin/env python3
"""
AIproject — Multi-Platform Video Metrics & CTR Logic Analyzer
Merges JSON payloads from data/inbox/metamuse/ and data/inbox/pickle/,
normalizes metrics across all 7 platforms, exports CSV/JSON, and writes
a Markdown report with CTR optimization & growth recommendations.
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

    # Weighted Engagement Rate: comments(3x), saves(4x), shares(5x) weigh higher than likes(1x)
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


def load_inbox() -> tuple[list[dict[str, Any]], list[dict[str, Any]], list[str]]:
    all_snapshots: list[dict[str, Any]] = []
    all_trends: list[dict[str, Any]] = []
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

    return all_snapshots, all_trends, source_files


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
    source_files: list[str],
    today_str: str,
) -> str:
    lines: list[str] = []
    lines.append(f"# AIproject 통합 성과 & CTR 분석 리포트 ({today_str})")
    lines.append("")
    lines.append(f"- **생성 시각**: `{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}`")
    lines.append(f"- **반영된 Inbox 파일 수**: `{len(source_files)}`개")
    lines.append(f"- **분석 대상 고유 영상 수**: `{len(latest_rows)}`개")
    lines.append("")

    if not latest_rows:
        lines.append("## 현재 상태: Day 1 베이스라인 데이터 대기 중")
        lines.append("")
        lines.append("아직 `data/inbox/metamuse/` 또는 `data/inbox/pickle/`에 수집된 JSON 파일이 없습니다.")
        lines.append("1. `prompts/METAMUSE_KICKOFF.md`를 메타뮤즈에 실행해 3개 플랫폼 데이터를 수집하세요.")
        lines.append("2. `prompts/PICKLE_KICKOFF.md`를 피클에 실행해 4개 플랫폼 데이터를 수집하세요.")
        lines.append("3. JSON이 `data/inbox/`에 들어온 뒤 `./scripts/sync_github.sh`를 실행하면 이 리포트가 자동 갱신됩니다.")
        return "\n".join(lines) + "\n"

    # Platform Summary
    by_platform: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for r in latest_rows:
        by_platform[r["platform"]].append(r)

    lines.append("## 1. 7개 플랫폼 요약 대시보드")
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

    # Top 5 Performers
    top5 = sorted(latest_rows, key=lambda r: (safe_num(r.get("views")) or 0), reverse=True)[:5]
    lines.append("## 2. 상위 성과 영상 Top 5 (조회수 기준)")
    lines.append("")
    lines.append("| 순위 | 플랫폼 | 제목 / 첫 줄 훅 | 조회수 | CTR (%) | 가중 참여율 (%) | 팔로우 증감 |")
    lines.append("|---:|---|---|---:|---:|---:|---:|")
    for idx, r in enumerate(top5, 1):
        title = str(r.get("title_or_hook", "")).replace("|", "/")[:48]
        ctr_v = safe_num(r.get("ctr_percent"))
        lines.append(
            f"| {idx} | `{r['platform']}` | {title} | {int(safe_num(r.get('views')) or 0):,} | "
            f"{fmt(ctr_v, '%') if ctr_v is not None else '-'} | "
            f"{fmt(safe_num(r.get('engagement_rate_percent')), '%')} | "
            f"{int(safe_num(r.get('follows_gained')) or 0)} |"
        )
    lines.append("")

    # CTR Quick Wins
    low_ctr = [
        r for r in latest_rows
        if safe_num(r.get("ctr_percent")) is not None
        and (safe_num(r.get("ctr_percent")) or 0) < 4.5
        and (safe_num(r.get("impressions")) or 0) >= 100
    ]
    low_ctr.sort(key=lambda r: safe_num(r.get("ctr_percent")) or 999)

    lines.append("## 3. CTR 즉시 개선 대상 (Quick Wins: 노출 100+ & CTR < 4.5%)")
    lines.append("")
    if not low_ctr:
        lines.append("- 현재 기준 조건(노출 100+ & CTR 4.5% 미만)에 해당하는 영상이 없습니다.")
    else:
        for r in low_ctr[:5]:
            lines.append(
                f"- **[{r['platform']}]** `{r.get('title_or_hook')}` — "
                f"노출 `{int(safe_num(r.get('impressions')) or 0):,}`, CTR `{fmt(safe_num(r.get('ctr_percent')), '%')}` "
                f"→ **액션**: 썸네일 텍스트 3단어 이내 압축 + 호기심 갭/숫자 제목 B안 테스트 권장"
            )
    lines.append("")

    # Trend Radar Digest
    lines.append("## 4. 플랫폼별 최신 트렌드 & 훅 레이더")
    lines.append("")
    if not trends:
        lines.append("- 아직 수집된 트렌드 항목이 없습니다.")
    else:
        for t in trends[-15:]:
            lines.append(
                f"- **[{t.get('platform', 'unknown')}] {t.get('topic', '')}** "
                f"(by `{t.get('agent', '')}`)\n"
                f"  - 훅 패턴: {t.get('hook_pattern', '-')}\n"
                f"  - 성공 요인: {t.get('why_it_works', '-')}\n"
                f"  - TUpreneur 적용안: {t.get('recommended_angle', '-')}"
            )
    lines.append("")

    return "\n".join(lines) + "\n"


def main() -> None:
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)

    snapshots, trends, source_files = load_inbox()
    latest_rows = deduplicate_latest(snapshots)

    write_csv(PROCESSED_DIR / "snapshots.csv", snapshots)
    write_csv(PROCESSED_DIR / "all_videos.csv", latest_rows)
    (PROCESSED_DIR / "trends.json").write_text(
        json.dumps(trends, ensure_ascii=False, indent=2), encoding="utf-8"
    )

    today_str = datetime.now().strftime("%Y-%m-%d")
    report_md = build_report(latest_rows, trends, source_files, today_str)
    (REPORTS_DIR / f"{today_str}_report.md").write_text(report_md, encoding="utf-8")
    (REPORTS_DIR / "latest_report.md").write_text(report_md, encoding="utf-8")

    print(f"[OK] Processed {len(latest_rows)} unique videos ({len(snapshots)} snapshots), {len(trends)} trends.")
    print(f"[OK] Updated reports/latest_report.md and reports/{today_str}_report.md")


if __name__ == "__main__":
    main()
