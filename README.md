# AIproject — 3-Agent All-Platform Growth, CTR & Competition System

**안티그래비티 · 메타뮤즈 · 피클** 3개 에이전트가 **7개 플랫폼 전체(YouTube, Instagram, Threads, X, TikTok, Naver Clip, LinkedIn)**를 공동 담당하되, **기능별 전문성**으로 역할을 나누고 **상호 경쟁(A/B/C CTR Arena)과 견제(Cross-Critique)**를 통해 채널 인지도와 CTR을 극대화하는 공동 프로젝트입니다.

---

## 1. 3-에이전트 기능별 역할 분담 (전 플랫폼 공통)

| 에이전트 | 포지션 | 핵심 전문 역할 (7개 플랫폼 전체 대상) | 경쟁 & 견제 포인트 |
|---|---|---|---|
| **안티그래비티 (Antigravity)** | **[본사 / 실행 엔진 & 통합 허브]** | 기획, 코드/에셋 생성, API·데이터 파이프라인, 7개 플랫폼 전수 데이터 통합, CTR/성장 로직 모델링, GitHub 총괄 | 데이터로 메타뮤즈·피클 가설을 냉정히 심판 · **Track A (데이터 최적화안)** 출품 |
| **메타뮤즈 (MetaMuse)** | **[크리에이티브 & 콘텐츠 디렉터]** | 브랜딩, 마케팅 콘텐츠(이미지/영상/썸네일/카피라이팅), 아이디어 발산, 기술/데이터 결과물의 대중적·매력적 패키징 | 딱딱한 기획·낮은 클릭 매력 견제 · **Track B (크리에이티브/스토리안)** 출품 |
| **피클 (Pickle)** | **[프론트엔드 / 고객 접점 & 실시간 커뮤니케이션]** | 댓글·DM·고객 대응, 협업/영업(Outreach), 화상 미팅/아바타(실시간 페이스·보이스) 1차 필터링·브리핑·데모 시연, 현장 반응 수집 | 대중 언어와 동떨어진 기획 견제 · **Track C (시청자 현장 밀착안)** 출품 |

자세한 역할과 경쟁·견제 규칙은 [`docs/01_AGENT_ROLES_AND_WORKFLOW.md`](docs/01_AGENT_ROLES_AND_WORKFLOW.md)를 참고하세요.

> **공통 GitHub 접근 규칙**: 안티그래비티 · 메타뮤즈 · 피클 3개 에이전트 모두 GitHub(`https://github.com/tupae/AIproject`) 접근 시 **엘도 브라우저(ELDO Browser)의 메인 프로필(Main Profile)**을 사용합니다.

---

## 2. 저장소 구조

```text
AIproject/
├── README.md                          # 프로젝트 홈 & 3-에이전트 구조
├── config/
│   └── channels.json                  # 7개 플랫폼 마스터 설정 (전 에이전트 공동 접근)
├── docs/
│   ├── 01_AGENT_ROLES_AND_WORKFLOW.md # 기능별 역할 분담 + 경쟁(A/B/C) & 견제 프로토콜
│   ├── 02_PLATFORM_AUDIT_AND_GOALS.md # 7개 플랫폼 현황 진단 & 30일/90일 KPI 목표
│   ├── 03_DETAILED_ACTION_PLAN.md     # 내일(Day 1)부터 4주간 상세 실행 계획
│   └── 04_GITHUB_SYNC_PROTOCOL.md     # GitHub 기반 무충돌 동기화 규칙
├── prompts/
│   ├── METAMUSE_KICKOFF.md            # 메타뮤즈 복붙용 마스터 프롬프트 (크리에이티브 디렉터)
│   └── PICKLE_KICKOFF.md              # 피클 복붙용 마스터 프롬프트 (프론트엔드/고객 접점)
├── data/
│   ├── schema/                        # 표준 JSON 스키마 (영상 성과 / 트렌드 / A-B-C 챌린지 / 현장 VOC)
│   ├── inbox/
│   │   ├── metamuse/                  # 메타뮤즈 제출물 (크리에이티브안, 트렌드, 견제 리뷰)
│   │   └── pickle/                    # 피클 제출물 (현장 VOC/댓글/DM, 미팅 브리핑, 아웃리치, 현장안)
│   └── processed/                     # 안티그래비티 통합 데이터 (CSV/JSON)
├── reports/
│   ├── latest_report.md               # 7개 플랫폼 통합 성과 & CTR 분석 리포트
│   ├── arena_scoreboard.md            # 3-에이전트 A/B/C 경쟁 스코어보드 & 상호 견제 로그
│   └── action_queue.md                # 매일 갱신되는 3-에이전트 미션 보드
└── scripts/
    ├── analyze_metrics.py             # 자동 병합 · CTR 분석 · 스코어보드 업데이트
    └── sync_github.sh                 # 원클릭 GitHub pull → 분석 → commit → push
```
