# 04. 토큰 절감형 동기화 & 블라인드 테스트 프로토콜 (`ELDO Desktop + AKAR` 메인)

> 최종 업데이트: **2026-12-29 13:47 (대표님 지시 — GitHub 대용량 JSON 동기화 토큰 과다 → `ELDO Desktop + AKAR` 단일 채널로 전환 ✅)**

---

## 1. 새로운 핵심 운영 원칙 (토큰 90%+ 절감!)

- **기존 문제**: 4개 에이전트가 하루 3회씩 1,500~2,400줄 JSON을 GitHub에 올리고 읽으면서 **토큰 사용량 폭증 + GitHub Allow 반복 발생**.
- **신규 방식 (메인)**: **`ELDO Desktop (cab.mjs desktop)` + `AKAR (127.0.0.1:8795)`** 단일 채널!
  - **GitHub Allow 0회**, 상시 로그인, **~550 토큰/회**
  - **GitHub(`tupae/AIproject`)**은 이제 **핵심 요약·정책·최종 스냅샷 보관용(Archive)**으로만 사용 (대용량 일일 JSON 업로드 중단!)

---

## 2. 에이전트별 실행 규격 (AKAR `블라인드 테스트 ELDO Desktop 운영 규격` 기준)

### 🎨 MetaMuse (`com.meta.endo` · `/Applications/Muse.app`)
- 입력: `textbox "Message"` (`fill @eN`) → `button "Send"` (`click @eN --confirm`)
- 우측 Approvals 패널이 열려 있으면 `button "Close panel"` 먼저 클릭
- 응답 회수: **단일 ```` ```json ```` 코드블록 강제** → **`button "Copy code"`** 클릭 후 클립보드 JSON의 `"text"` 필드 언랩 (약 8~14초, 절단 0%)

### 🤝 Pickle (`com.pickle.desktop` · `/Applications/Pickle.app`)
- 앱 깨우기: `open -b com.pickle.desktop` + `cab desktop open com.pickle.desktop` (2초 대기)
- **반드시 `button "Chat"` (1:1 채팅 탭)** 클릭 *(My Pickle 클릭 금지 — 채팅 이탈)*
- 입력: `textbox "Ask 피클"` (`fill @eN`) → 전송 버튼 또는 `press return --app Pickle`
- 타임아웃/한도 보호: `timeout 90s`, **한도 초과(`quota_skipped`) 시 재시도 0회 즉시 `PASS_FALLBACK`**

### 🐦 NAVER Bird (웹/모바일)
- 데스크톱 앱이 없으므로 **필요한 시즌 키워드/트렌드 브리핑만 경량 5~10줄 JSON**으로 전달 (대용량 파일 업로드 금지)

### 🏢 안티그래비티 (HQ · 메인 오케스트레이터)
- 스크립트: `/Users/taeung.pae/Documents/TUpreneur/비주얼바이브코딩/daily-video-posting-v2/scripts/blind_gate.py` (`recall / run / record / feedback`)
- **비한도 실패 복구 규칙**: 미연결·타임아웃 발생 시 AKAR에서 해결책 조회 → **딱 1회 재시도** → 실패 시 `PASS_FALLBACK` + 새 원인을 AKAR `trajectory`에 기록
- **블라인드 게이트**: 영상 완성(Step 5) 직후 1회 채점 → **`8.5/10` 미만 또는 `kill=true`**일 때만 1회 부분 보완(`out/film_v1_before_blind.mp4` 백업) → **AKAR `record`** → 크로스포스팅 진행
