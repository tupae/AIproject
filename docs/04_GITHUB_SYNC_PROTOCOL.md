# 04. GitHub 동기화 프로토콜 (`https://github.com/tupae/AIproject.git`)

3개 에이전트 모두 **7개 플랫폼 전체**를 다루지만, GitHub 충돌(Merge Conflict)을 0%로 막기 위해 **에이전트별 전용 Inbox 폴더**에 제출하고 **본사(안티그래비티)가 통합·판정**합니다.

---

## 0. 에이전트별 GitHub 자동 동기화 체계 (완전 자동 모드 활성화 ✅)

세 에이전트 모두 GitHub(`https://github.com/tupae/AIproject.git`) 직접 읽기·쓰기가 연결되어 **사용자 수동 복붙 없이 완전 자동 동기화**로 동작합니다.

- **🏢 안티그래비티 (본사 / 로컬)**: 엘도 브라우저(ELDO Browser) 메인 프로필 + 로컬 `git` (`scripts/sync_github.sh`)로 스튜디오 비공개 지표 수집·병합·CTR 분석·스코어보드 판정·Push 총괄.
- **🎨 메타뮤즈 (크리에이티브 디렉터)**: GitHub 직접 연결로 `reports/action_queue.md`·`config/channels.json` 자동 열람 → 결과물을 `data/inbox/metamuse/YYYY-MM-DD_metamuse_sync.json`에 직접 커밋(또는 Issue 제출).
- **🤝 피클 (프론트엔드 / 고객 접점)**: GitHub 직접 연결로 `reports/action_queue.md`·`config/channels.json` 자동 열람 → 결과물을 `data/inbox/pickle/YYYY-MM-DD_pickle_sync.json`에 직접 커밋(또는 Issue 제출).

---

## 1. 폴더 소유권 (충돌 방지 원칙)

| 에이전트 | 포지션 | 쓰기 경로 (Write) | 읽기 경로 (Read) |
|---|---|---|---|
| **메타뮤즈** | 크리에이티브 디렉터 | `data/inbox/metamuse/YYYY-MM-DD_metamuse_*.json` | `config/channels.json`, `reports/*` |
| **피클** | 프론트엔드 / 고객 접점 | `data/inbox/pickle/YYYY-MM-DD_pickle_*.json` | `config/channels.json`, `reports/*` |
| **안티그래비티** | 본사 / 실행 엔진 & 통합 허브 | `data/processed/*`, `reports/*`, `docs/*`, `scripts/*` | 전체 저장소 |

---

## 2. 동기화 3가지 방법

1. **방법 A (권장 · 완전 자동)**: GitHub 웹에서 자기 전용 `data/inbox/<agent>/` 폴더에 `YYYY-MM-DD_<agent>_sync.json` 신규 파일 추가 커밋 (기존 파일 삭제·수정 금지)
2. **방법 B (안전 · Issue 기반)**: GitHub Issue 등록 (제목: `[SYNC][metamuse] YYYY-MM-DD` 또는 `[SYNC][pickle] YYYY-MM-DD`, 본문에 JSON 붙여넣기) → 안티그래비티가 병합 후 Close
3. **방법 C (Day 1 초기 복붙)**: 채팅창 JSON 출력 → 안티그래비티에 전달 → 안티그래비티가 `data/inbox/` 저장 및 GitHub Push

---

## 3. 매 작업 전 필독 URL (전 에이전트 공통)
- 오늘의 미션 보드: `https://github.com/tupae/AIproject/blob/main/reports/action_queue.md`
- 3-에이전트 A/B/C 경쟁 스코어보드: `https://github.com/tupae/AIproject/blob/main/reports/arena_scoreboard.md`
- 7개 플랫폼 통합 성과 리포트: `https://github.com/tupae/AIproject/blob/main/reports/latest_report.md`
- 7개 플랫폼 마스터 설정: `https://github.com/tupae/AIproject/blob/main/config/channels.json`

---

## 4. 안티그래비티 원클릭 동기화
```bash
cd /Users/taeung.pae/Documents/AI개발팀/AIproject
./scripts/sync_github.sh
```
