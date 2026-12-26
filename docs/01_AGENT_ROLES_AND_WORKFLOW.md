# 01. 3-에이전트 전문성 기반 업무 분담 & 협업 워크플로우

## 1. 왜 3개 에이전트를 나누는가?

각 에이전트는 실행 환경과 강점이 뚜렷하게 다릅니다. 역할을 겹치지 않게 나누고 **GitHub (`tupae/AIproject`)**을 단일 진실 공급원(Single Source of Truth)으로 삼아야 병목과 데이터 충돌이 사라집니다.

| 구분 | 메타뮤즈 (Meta Muse) | 피클 (Pickle) | 안티그래비티 (Antigravity) |
|---|---|---|---|
| **실행 환경** | Meta Secure VM (클라우드 브라우저 + 커넥터) | 클라우드 브라우저 자동화 + 암호화 Vault | 로컬 개발 환경 (Python, Git, 파일시스템, 멀티모달) |
| **핵심 강점** | Meta 생태계(인스타/쓰레드) 네이티브 친화성, 백그라운드 모니터링, 댓글/트렌드 추적 | 스튜디오 대시보드(YouTube/TikTok/X/Naver) 정밀 탐색, 반복 캡처·크롤링, 경쟁 채널 벤치마킹 | 대량 데이터 정규화, 통계·상관관계 분석, CTR 최적화 로직 모델링, GitHub 관리, 썸네일/스크립트/대시보드 제작 |
| **담당 플랫폼** | **Instagram, Threads, LinkedIn** (3개) | **YouTube, TikTok, X, Naver Clip** (4개) | **7개 플랫폼 전체 통합 분석 & 전략 수립** |
| **주요 산출물** | `YYYY-MM-DD_metamuse_metrics.json`<br>`YYYY-MM-DD_metamuse_trends.json` | `YYYY-MM-DD_pickle_metrics.json`<br>`YYYY-MM-DD_pickle_trends.json` | `data/processed/all_videos.csv`<br>`reports/YYYY-MM-DD_report.md`<br>`reports/action_queue.md` |

---

## 2. 에이전트별 상세 책임 (R&R)

### A. 메타뮤즈 (Meta Muse) — Social & Meta Ecosystem Scout
1. **자사 영상 성과 수집 (Instagram Reels, Threads, LinkedIn)**
   - 각 영상의 조회수, 도달(Reach), 좋아요, 댓글, 저장(Saves), 공유(Shares), 프로필 방문, 팔로우 전환 수 수집
   - 영상별 제목/캡션 첫 줄, 해시태그, 업로드 시각, 영상 길이(초) 기록
2. **트렌드 & 시청자 반응 리스닝**
   - 인스타 릴스/쓰레드/링크드인에서 타겟 니치(AI, 1인 기업, 자동화, 생산성) 급상승 포맷·오디오·첫 줄 훅 수집
   - 내 게시물 댓글에서 반복 질문·호응 포인트를 추출해 다음 콘텐츠 주제로 제안
3. **GitHub 제출**
   - 수집 데이터를 `data/schema/video_metrics.schema.json` 규격으로 작성해 `data/inbox/metamuse/`에 업로드(또는 GitHub Issue 등록)

### B. 피클 (Pickle) — Studio Analytics & Viral Benchmark Hunter
1. **자사 영상 스튜디오 정밀 수집 (YouTube, TikTok, X, Naver Clip)**
   - **YouTube Studio**: 노출수(Impressions), **노출 클릭률(CTR %)**, 평균 시청 지속 시간(AVD), 평균 시청률(%), 초반 30초 유지율, 조회수, 좋아요, 댓글, 구독자 증감
   - **TikTok Studio**: 조회수, **완주율(Watched Full Video %)**, 평균 시청 시간, 좋아요, 댓글, 공유, 저장, 팔로우 전환
   - **X Analytics**: 노출수, 영상 조회수, 참여율(ER), 좋아요, 리포스트, 북마크, 프로필 클릭
   - **Naver Clip**: 조회수, 좋아요, 댓글, 공유, 채널 유입/팔로우 전환, 인기 태그
2. **고CTR·바이럴 벤치마킹**
   - 유튜브/틱톡/X/네이버 클립에서 조회수 대비 구독자 비율이 비정상적으로 높은(Outlier) 영상 3~5건/일 수집
   - 해당 영상의 **썸네일 구성, 제목 구조, 첫 3초 훅(Hook)**을 텍스트로 해부해 기록
3. **GitHub 제출**
   - 수집 데이터를 표준 JSON 규격으로 작성해 `data/inbox/pickle/`에 업로드(또는 GitHub Issue 등록)

### C. 안티그래비티 (Antigravity) — Central Brain, CTR Logic Engine & Sync Hub
1. **데이터 파이프라인 & 품질 검증**
   - `data/inbox/metamuse/`와 `data/inbox/pickle/`의 JSON을 자동 파싱·중복 제거·정규화 (`scripts/analyze_metrics.py`)
   - 플랫폼별 시계열 스냅샷 누적 → 영상 업로드 후 `24h / 72h / 7d / 30d` 성장 곡선(Velocity) 추적
2. **CTR & 바이럴 로직 모델링**
   - 플랫폼별 핵심 전환 공식 계산:
     - **CTR 효율**: 유튜브 실측 CTR + 숏폼 대리 지표(초반 이탈 역수, 도달 대비 조회/참여)
     - **참여 밀도 (Engagement Rate)**: `(좋아요 + 댓글×3 + 공유×5 + 저장×4) / 조회수`
     - **팔로우 전환율 (Follow Conversion)**: `신규 팔로우 / 조회수 × 1000` (조회 1,000회당 팔로워 수)
   - 상위 20% 성과 영상 vs 하위 20% 영상의 **제목·썸네일·첫 3초 훅·길이·업로드 시간대** 차이 자동 추출
3. **실험 설계 & 제작 지원**
   - 매주 **CTR 개선 가설 3개** 도출 (예: 썸네일 텍스트 3단어 이하 + 숫자 대비, 첫 2초 결과 화면 선공개 등)
   - 다음 영상의 플랫폼별 맞춤 제목/썸네일 카피/훅 스크립트 생성
   - `reports/latest_report.md` 및 `reports/action_queue.md`를 GitHub에 푸시하여 메타뮤즈·피클의 다음 날 미션 자동 업데이트

---

## 3. 일일 협업 파이프라인 (Daily Loop)

```mermaid
flowchart LR
    M["메타뮤즈<br/>(IG · Threads · LinkedIn)"] -->|JSON 업로드| GH["GitHub Repo<br/>tupae/AIproject<br/>(data/inbox/)"]
    P["피클<br/>(YT · TikTok · X · Clip)"] -->|JSON 업로드| GH
    GH -->|git pull| AG["안티그래비티<br/>(analyze_metrics.py)"]
    AG -->|CTR/트렌드 분석 &<br/>내일 미션 생성| REP["reports/latest_report.md<br/>reports/action_queue.md"]
    REP -->|git push| GH
    GH -->|Raw URL / 웹 읽기| M
    GH -->|Raw URL / 웹 읽기| P
```
