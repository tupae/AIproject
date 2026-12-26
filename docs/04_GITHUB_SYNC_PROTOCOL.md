# 04. GitHub 동기화 프로토콜 (`https://github.com/tupae/AIproject.git`)

3개 에이전트 모두 **7개 플랫폼 전체**를 다루지만, GitHub 충돌(Merge Conflict)을 0%로 막기 위해 **에이전트별 전용 Inbox 폴더**에 제출하고 **본사(안티그래비티)가 통합·판정**합니다.

---

## 0. 공통 GitHub 접근 규칙 (필수 — 3개 에이전트 전체 적용)

- **접근 브라우저**: **엘도 브라우저 (ELDO Browser)**
- **사용 프로필**: **메인 프로필 (Main Profile)**
- **적용 대상**: **안티그래비티 · 메타뮤즈 · 피클 3개 에이전트 모두 동일 적용**
  - **메타뮤즈 / 피클**: GitHub 파일 업로드, Issue 등록, `reports/` 및 `config/` 열람 시 반드시 **엘도 브라우저의 메인 프로필**로 `https://github.com/tupae/AIproject`에 접근합니다.
  - **안티그래비티**: GitHub 웹 UI 확인·Issue 처리·동기화 점검 시 **엘도 브라우저 메인 프로필**을 사용하며, 로컬 자동화 동기화(`scripts/sync_github.sh`)와 연동합니다.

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
