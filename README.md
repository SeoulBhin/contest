# DEV 공모전

개발자가 나갈 만한 공모전, 해커톤, 프로그래밍 대회를 한곳에 모아 매일 갱신하는 웹입니다.

**[바로 보기](https://seoulbhin.github.io/contest/)**

## 기능

- 공모전 사이트 5곳(링커리어, 컨테스트코리아, 씽굿, 위비티, 데이콘)의 공고를 매일 한 번 수집
- 영상·글짓기처럼 개발과 관련 없는 공모전은 제외
- 마감이 가까운 순서로 정렬, 남은 날짜 표시
- 분야·출처별 필터, 제목·주최·태그 검색
- 마감된 공모전은 90일 동안 보관
- 새 공고 디스코드 알림(선택)

## 구조

| 폴더 | 내용 |
|---|---|
| `crawler/` | 수집기(Python). 사이트마다 `scrapers/` 에 파일 하나 |
| `data/` | 수집한 공모전(JSON) |
| `src/` | 화면(Next.js, TypeScript, Tailwind CSS) |
| `.github/workflows/` | 매일 수집하고 GitHub Pages 로 배포 |

## 실행

```bash
npm install
npm run dev
```

데이터를 직접 모으려면 Chrome 과 Python 3.11 이상이 필요합니다.

```bash
pip install -r crawler/requirements.txt
python -m crawler.main
python -m unittest crawler.tests.test_relevance
```

디스코드 알림은 저장소 Secrets 에 `DISCORD_WEBHOOK_URL` 을 넣으면 켜집니다.

## 한계

- 개발 공모전인지는 제목의 낱말로 가려냅니다. 빠지거나 잘못 들어온 공고가 있을 수 있습니다.
- 접수 전에 원본 공고에서 마감일과 조건을 꼭 확인하세요.
