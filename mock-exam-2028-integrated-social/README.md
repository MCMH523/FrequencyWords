# 2028학년도 대학수학능력시험 대비 모의고사 — 사회탐구 영역(통합사회)

2022 개정 교육과정 **통합사회1·통합사회2** 성취기준 범위에서, 2028학년도 수능 체제에 맞춰 만든 모의고사입니다.
한국교육과정평가원의 공식 문제지가 아닙니다.

| 항목 | 내용 |
| --- | --- |
| 문항 수 / 시간 | 25문항 / 40분 |
| 배점 | 1.5점 8문항 · 2점 9문항 · 2.5점 8문항 (50점 만점) |
| 구성 | 통합사회1 12문항 · 통합사회2 13문항, 두 단원 이상을 묶은 통합형 7문항 |
| 정답 분포 | ①~⑤ 각 5개 |

## 파일

- `2028_통합사회_모의고사_문제지.pdf`: 문제지(A4, 8쪽, 2단 편집)
- `2028_통합사회_모의고사_정답및해설.pdf`: 정답표, 출제 설계표(이원목적분류표), 문항별 해설
- `exam.html`, `answers.html`: 위 PDF의 원본 HTML
- `src/`: 생성 스크립트
  - `items.py`: 문항 데이터(발문, 자료, 선택지, 정답, 해설)
  - `figures.py`: 그래프·도식(SVG/HTML)
  - `map.js`: 세계 지도(SVG) 생성
  - `build.py`: HTML 생성과 정답 일관성 검사
  - `render.js`: PDF 출력

## 다시 만들기

```bash
cd src
python3 build.py ..          # 정답·배점 일관성 검사 후 exam.html, answers.html 생성
node render.js ..            # Playwright(Chromium)로 PDF 출력
```

`map.svg`를 다시 만들 때는 `world-atlas`, `topojson-client`, `d3-geo` npm 패키지가 필요합니다.

```bash
node map.js <node_modules 경로> > map.svg
```
