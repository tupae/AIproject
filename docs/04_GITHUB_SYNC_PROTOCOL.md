# 04. GitHub 동기화 프로토콜 (`https://github.com/tupae/AIproject.git`)

메타뮤즈와 피클은 클라우드 브라우저/VM 환경에서 동작하고, 안티그래비티는 로컬 Git 환경에서 동작합니다. **충돌(Merge Conflict) 0%**를 위해 아래 규칙을 따릅니다.

---

## 1. 폴더 소유권 (충돌 방지 원칙)

각 에이전트는 **자기 전용 폴더에만 쓰기(Write)**를 수행합니다.

| 에이전트 | 쓰기 권한 경로 (Write) | 읽기 경로 (Read) |
|---|---|---|
| **메타뮤즈** | `data/inbox/metamuse/YYYY-MM-DD_metamuse_*.json` | `config/channels.json`, `reports/latest_report.md`, `reports/action_queue.md` |
| **피클** | `data/inbox/pickle/YYYY-MM-DD_pickle_*.json` | `config/channels.json`, `reports/latest_report.md`, `reports/action_queue.md` |
| **안티그래비티** | `data/processed/*`, `reports/*`, `docs/*`, `scripts/*` | 전체 저장소 |

---

## 2. 파일 명명 규칙 (Naming Convention)

- 성과 데이터: `YYYY-MM-DD_<agent>_metrics.json`
  - 예: `2026-12-27_metamuse_metrics.json`, `2026-12-27_pickle_metrics.json`
- 트렌드 데이터: `YYYY-MM-DD_<agent>_trends.json`
  - 예: `2026-12-27_metamuse_trends.json`, `2026-12-27_pickle_trends.json`
- 같은 날 2회 이상 제출할 경우 `_v2` 접미사 사용 (예: `2026-12-27_pickle_metrics_v2.json`)

---

## 3. 메타뮤즈 & 피클의 GitHub 동기화 3가지 방법 (환경에 따라 선택)

### 방법 A (권장 · 완전 자동): GitHub 웹 브라우저 직접 업로드/커밋
메타뮤즈/피클 클라우드 브라우저에 사용자 GitHub 계정이 로그인되어 있다면:
1. `https://github.com/tupae/AIproject/tree/main/data/inbox/metamuse` (또는 `pickle`) 접속
2. **Add file → Create new file** 클릭
3. 파일명 입력 (`2026-12-27_metamuse_metrics.json`) 후 JSON 붙여넣기
4. 커밋 메시지 `[metamuse] 2026-12-27 metrics sync` 입력 후 **Commit changes** (중요: 파일 삭제·수정 없이 신규 파일 추가만 수행)

### 방법 B (안전 · 승인 기반): GitHub Issue로 제출
브라우저에서 직접 파일 커밋 권한을 주고 싶지 않다면:
1. `https://github.com/tupae/AIproject/issues/new` 접속
2. 제목: `[SYNC][metamuse] 2026-12-27 metrics` (또는 `[SYNC][pickle] ...`)
3. 본문에 JSON 코드 블록 붙여넣고 Issue 등록
4. 안티그래비티가 Issue 내용을 `data/inbox/<agent>/`에 저장하고 분석 후 Issue를 닫음

### 방법 C (초기 Day 1 복붙): 채팅창 JSON 출력 → 안티그래비티에 전달
GitHub 로그인 전인 Day 1에는 메타뮤즈/피클이 출력한 JSON을 그대로 복사해 안티그래비티에 주면, 안티그래비티가 `data/inbox/<agent>/`에 저장하고 GitHub에 푸시합니다.

---

## 4. 메타뮤즈 & 피클이 최신 지시사항을 읽는 URL

매 작업 시작 전 아래 Raw URL(또는 웹 페이지)을 읽어 최신 미션과 분석 결과를 동기화합니다:
- 최신 분석 리포트: `https://github.com/tupae/AIproject/blob/main/reports/latest_report.md`
- 내일/오늘의 미션 큐: `https://github.com/tupae/AIproject/blob/main/reports/action_queue.md`
- 채널 목록 설정: `https://github.com/tupae/AIproject/blob/main/config/channels.json`

---

## 5. 안티그래비티 동기화 명령어

```bash
cd /Users/taeung.pae/Documents/AI개발팀/AIproject
./scripts/sync_github.sh
```
1. `git pull --rebase origin main`으로 메타뮤즈·피클이 올린 최신 `data/inbox/` 수신
2. `python3 scripts/analyze_metrics.py` 실행하여 통합 CSV, 일간 리포트, 액션 큐 갱신
3. `git add` → `git commit` → `git push origin main` 자동 완료
