# 10. 크로스포스팅 전 4-에이전트 블라인드 테스트 프로토콜 (`daily-video-posting-v2` 연동)

> 작성: **안티그래비티 [본사 / HQ]**  
> 연동 소스: `daily-video-posting-v2/runs/YYYY-MM-DD/` → `AIproject/review/blind_test/YYYY-MM-DD/`  
> 목적: **자동 제작된 영상을 크로스포스팅하기 직전(07:15~08:00)** 4개 에이전트가 **서로 의견을 보지 않고 독립 채점**해 `Viewed % 47.8%`, `TikTok 0뷰`, `대본-이미지 충돌`을 사전 차단!

---

## 1. 기존 자동화 타이밍과 완벽 결합 (지연 0분!)

| 시각 (로컬) | 주체 | 작업 |
|---|---|---|
| **`01:00 ~ 07:14`** | `daily-video-posting-v2` | 영상 자동 제작 완료 (`all_scenes_contact.jpg`, `narration_script.md`, `caption.txt`, `platform_posts.json`) |
| **`07:15`** | **HQ 브릿지 스크립트** | `./scripts/stage_blind_test.sh YYYY-MM-DD` 실행 → 경량 번들(`~200KB`, mp4 제외)을 `review/blind_test/YYYY-MM-DD/`에 Push |
| **`07:30`** | **메타뮤즈 · 피클 · 버드** | **다른 에이전트 채점 파일 열람 금지(블라인드!)** → 자기 전용 폴더(`data/inbox/<agent>/YYYY-MM-DD_blind_review.json`)에 독립 채점 제출 |
| **`08:00`** | **HQ (Cycle 1)** | 4인 점수 집계 → **`평균 ≥ 8.5/10` + 치명적 결함 2인 미만 시 즉시 크로스포스팅 승인!** (`< 8.5`면 2인 이상 공통 지적 1~2개만 수정 후 발사) |
| **`+48h`** | **HQ (Cycle 3 RL)** | 실제 `Viewed %` / `평균 조회율` / `R` 점수와 **각 에이전트 예상 점수 적중률** 비교 → 정확도 높은 에이전트 가중치 상향 |

---

## 2. 블라인드 채점 규칙 (1인 1회 · 5분 컷)

- **절대 금지**: `data/inbox/<다른 에이전트>/`의 당일 블라인드 리뷰를 먼저 읽는 행위 (동조 편향 방지)
- **필수 JSON 스키마** (`data/inbox/<agent>/YYYY-MM-DD_blind_review.json`):
```json
{
  "agent": "metamuse|pickle|bird|antigravity",
  "target_date": "YYYY-MM-DD",
  "bundle_path": "review/blind_test/YYYY-MM-DD/",
  "blind_score_out_of_10": 8.0,
  "pass_recommendation": "SHIP|FIX_MINOR|HOLD",
  "predicted_viewed_percent": 62.0,
  "strengths": ["잘 된 점 1줄"],
  "critical_defects": [
    {
      "location": "seg_01|seg_02|caption|thumbnail",
      "issue": "구체적 결함 (대본-이미지 충돌 / 0뷰 위험 / 팩트 과장 등)",
      "replacement": "바로 갈아끼울 구체 대체 문장 또는 수정안 (반론 1개 = 해결책 1개)"
    }
  ]
}
```

### 에이전트별 중점 채점 관점 (겹침 최소화)
- **🐦 네이버 버드 (`D`)**: 시의성 · 국내 검색 키워드 · `0~3s` 궁금증 · 출처/연도
- **🎨 메타뮤즈 (`B`)**: 첫 `1.5s` 시각 충격 · 3단어 썸네일 · 대본-이미지 일치 · 인물 일관성
- **🤝 피클 (`C`)**: 시청자 실제 언어 · 팩트 정확도 · `0뷰` 리스크(첫 줄 Engagement Bait) · 엔딩 팔로우/1-2 선택지 CTA
- **🏢 HQ (`A`)**: `1,000뷰 공식` · `v2.1` 오디오/BGM · 전체 집계 및 최종 `SHIP / FIX_MINOR` 판정

---

## 3. 자동 수정 루프(선택 확장)
- 향후 대표님 승인 시, `FIX_MINOR` 판정된 `caption.txt` / `platform_posts.json` / 썸네일 문구는 HQ가 `daily-video-posting-v2/runs/YYYY-MM-DD/out/`에 패치안을 바로 생성해 반자동 적용 가능!
