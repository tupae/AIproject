# AIproject — 3-Agent Multi-Platform Video Growth & CTR Engine

유튜브, 인스타그램, 쓰레드, X, 틱톡, 네이버 클립, 링크드인 **7개 플랫폼**에 업로드된 모든 영상 데이터를 전수 수집·분석하고, 플랫폼별 트렌드와 성과 추세(조회수, 좋아요, 댓글, 팔로우, 저장/공유, **CTR**)를 기반으로 **고CTR·고성장 콘텐츠 로직**을 적용하는 3-에이전트 공동 프로젝트입니다.

---

## 1. 참여 에이전트 & 역할 분담 (R&R)

| 에이전트 | 핵심 역할 | 담당 플랫폼 | 산출물 경로 |
|---|---|---|---|
| **메타뮤즈 (Meta Muse)** | Meta 생태계 & 전문가 소셜 데이터 수집 · 댓글/트렌드 리스닝 | Instagram, Threads, LinkedIn | `data/inbox/metamuse/` |
| **피클 (Pickle)** | 숏폼·글로벌 스튜디오 지표(CTR/유지율) & 국내 클립 수집 · 벤치마킹 | YouTube, TikTok, X, Naver Clip | `data/inbox/pickle/` |
| **안티그래비티 (Antigravity)** | 총괄 오케스트레이터 · 데이터 통합 · CTR/성장 로직 분석 · GitHub 동기화 · 개선안 제작 | 전체 통합 (7개 플랫폼) | `data/processed/`, `reports/`, `scripts/` |

자세한 역할과 협업 흐름은 [`docs/01_AGENT_ROLES_AND_WORKFLOW.md`](docs/01_AGENT_ROLES_AND_WORKFLOW.md)를 참고하세요.

---

## 2. 저장소 구조

```text
AIproject/
├── README.md                          # 프로젝트 홈 & 빠른 시작
├── config/
│   └── channels.json                  # 7개 플랫폼 채널 URL/핸들 마스터 설정
├── docs/
│   ├── 01_AGENT_ROLES_AND_WORKFLOW.md # 3-에이전트 전문성 기반 업무 분담 & 파이프라인
│   ├── 02_PLATFORM_AUDIT_AND_GOALS.md # 7개 플랫폼 현황 진단 & 30일/90일 KPI 목표
│   ├── 03_DETAILED_ACTION_PLAN.md     # 내일(Day 1)부터 4주간 상세 실행 계획
│   └── 04_GITHUB_SYNC_PROTOCOL.md     # GitHub 기반 무충돌 동기화 규칙
├── prompts/
│   ├── METAMUSE_KICKOFF.md            # 메타뮤즈 복붙용 마스터 프롬프트
│   └── PICKLE_KICKOFF.md              # 피클 복붙용 마스터 프롬프트
├── data/
│   ├── schema/                        # 표준 JSON 스키마 (영상 성과 / 트렌드)
│   ├── inbox/
│   │   ├── metamuse/                  # 메타뮤즈 수집 JSON 제출 폴더
│   │   └── pickle/                    # 피클 수집 JSON 제출 폴더
│   └── processed/                     # 안티그래비티 통합 정규화 데이터 (CSV/JSON)
├── reports/                           # 일간/주간 CTR & 성장 분석 리포트, 실험 로그
└── scripts/
    ├── analyze_metrics.py             # 자동 병합 · 지표 계산 · CTR 로직 리포트 생성기
    └── sync_github.sh                 # 원클릭 GitHub pull → 분석 → commit → push
```

---

## 3. 빠른 시작 (Day 0 → Day 1)

1. **`config/channels.json` 입력**: 7개 플랫폼의 본인 채널 핸들/URL을 채워 넣습니다.
2. **초기 복붙 온보딩 (오늘/내일)**:
   - [`prompts/METAMUSE_KICKOFF.md`](prompts/METAMUSE_KICKOFF.md) 내용을 **메타뮤즈**에 그대로 복붙
   - [`prompts/PICKLE_KICKOFF.md`](prompts/PICKLE_KICKOFF.md) 내용을 **피클**에 그대로 복붙
3. **데이터 동기화 & 자동 분석 (안티그래비티)**:
   ```bash
   ./scripts/sync_github.sh
   ```
   - `data/inbox/metamuse/`와 `data/inbox/pickle/`의 JSON을 자동 병합하여 `data/processed/all_videos.csv`와 `reports/latest_report.md`를 생성하고 GitHub에 푸시합니다.
4. **지속 동기화**: 이후 메타뮤즈와 피클은 `https://github.com/tupae/AIproject`의 `reports/latest_report.md`와 `docs/03_DETAILED_ACTION_PLAN.md`를 읽고, 수집한 데이터를 `data/inbox/<agent>/`에 올려 안티그래비티와 매일 동기화합니다.
