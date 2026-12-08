# 브랜든 최 웹사이트 v4 — White / Pretendard / Cobalt

`brandonjinwoochoi.com` 전면 개편 v4. 사용자 피드백(히어로 축소·672만 뷰 제거·문구 축약·공식 프로필 반영) 반영. **순백색(#FFFFFF) + Pretendard 단일 산세리프 + 코발트(#1F3BFF) 포인트**의 아티스트·에이전시 스타일 정적 사이트.

```
index.html                 메인 (KR/EN, 프로필·섭외·일정·EPK·미디어·문의)
jp/index.html              일본어판 (/jp/) — 같은 디자인, 일본어 단일 언어
epk.html                   6쪽 EPK (A4 인쇄용, 같은 톤)
assets/css/style.css       디자인 시스템
assets/css/jp.css          일본어 조판 보정 (Noto Sans JP·행간·자간·내비 접힘)
assets/js/main.js          언어·내비·모바일 메뉴·리빌·EPK 탭·복사·문의 폼·일정 필터
assets/js/jp.js            일본어판 상호작용 (언어 전환 없이 같은 기능)
tools/schedule/            일정 생성기 (Google Doc → #schedule 섹션 재생성)
assets/img/                사진·음반 커버
assets/downloads/          EPK PDF · 프레스 사진 · 무대 도면
deploy.sh                  GitHub Pages push
render.py / test_cta.py    검증 스크립트
shots/                     렌더 검수 이미지
```

## 디자인 기준 (레퍼런스 조사 반영)

- **레퍼런스**: `pieplans.kr`(Pretendard 사용 확인 — 실제 소스에서 `pretendardvariable-dynamic-subset` 로드), `raychenviolin.com`(큰 앨범 히어로·짧은 문장·날짜 리스트), `seongjin-cho.com`(Nunito 단일 산세리프·화이트·13~60px 타입 스케일), `olafurarnalds.com`(단어 단위 초미니멀 내비).
- **컬러**: `#FFFFFF` 본문 / `#F7F7F8` 보조 패널 / `#111111` 텍스트 / `#1F3BFF` 단일 포인트.
- **타이포**: `Pretendard Variable` 단일 패밀리. H1 `clamp(3rem, 7.4vw, 6.9rem)`·800·자간 `-0.05em`, H2 `clamp(2.05rem, 4.2vw, 3.7rem)`, 본문 17px/1.62, 라벨 12px·700·대문자.
- **그리드**: 최대 1280px, 24~56px 거터, 22~40px 라운드 패널, 1px 헤어라인, 카드 `#F7F7F8` → hover 시 흰색 + 그림자.
- **카피**: 문학적 문장 없이 사실·숫자·행동 중심. “클래식 색소폰, 브랜든 최.” / 히어로 서브 한 줄 “호흡으로 클래식의 경계를 넓히는 색소포니스트.” / “Expanding the boundaries of classical music.” / “섭외 프로그램” / “섭외 문의”. (2026-11-27 사용자 요청으로 히어로 서브·마퀴·메타에서 링컨센터·조수미 언급 제거 — 프로필 본문 서술은 유지.)

## 구성

1. **Hero** — 좌: 800 웨이트 타이포 + 실적 한 줄 + `[공연·강연 섭외]` `[▶ 672만 뷰]`, 우: 흑백 포트레이트 카드, 하단 블랙 마퀴
2. **숫자** — 음반 7 · 오케스트라 14+ · 유튜브 51K · 쇼츠 6.7M
3. **01 Profile** — 인물 사진 + 2문단 + 학력/수상/현직/악기 표
4. **이미지 밴드** — 부산시립교향악단 무대 (풀블리드)
5. **02 Booking** — 프로그램 카드 6종, 3단계 진행(블랙 패널)
6. **03 Schedule** (`#schedule`) — 다가오는 공연(2026-11-28 이후 11건, `data-date` 기준으로 지난 날짜는 JS가 자동 제거) + 2022–2026 연도별 아코디언 전체 일정 321건. 원본: Google Doc `Schedule_Brandon Choi`(2026-11-28 07:27 사용자 요청으로 이관, 프라이빗 공연 포함·금액/연락처 등 내부 메모는 비노출)
7. **04 EPK** — Biography(숏·풀 복사), Repertoire, Discography, Press, Media & Stage + PDF
8. **05 Media** — 블랙 섹션, 라흐마니노프 〈첼로 소나타〉(예술의전당 IBK홀) 메인 + 크레스턴 협주곡(예술의전당 콘서트홀) 서브 카드
9. **06 Contact** — 매니지먼트 정보 + 문의 폼(메일 앱 연결)
10. **Footer** + 모바일 하단 고정 CTA

## 일정(`#schedule`) 갱신

원본은 Google Doc `Schedule_Brandon Choi`(`10MQzITnWeXVGXH62cKimFwUYZVM6fPPRQWiQkBNFxu0`). Doc을 고친 뒤 아래 두 줄로 `index.html`의 `<!-- SCHEDULE -->` ~ `<!-- EPK -->` 사이를 다시 만든다(구매·연락처 등 Doc의 내부 메모는 Doc에 넣지 않는다).

```bash
gog --readonly docs cat 10MQzITnWeXVGXH62cKimFwUYZVM6fPPRQWiQkBNFxu0 --account saxophone2024@gmail.com --all-tabs \
  | python3 -c "import sys,json;d=json.load(sys.stdin);open('tools/schedule/doc.txt','w').write(d['data']['tabs'][0]['text'])"
python3 tools/schedule/parse.py && python3 tools/schedule/build.py
```

- `parse.py` — Doc 텍스트 → `tools/schedule/records.json`(연/월/일·구간·국문/영문·장소). 표기가 깨진 항목은 `KO_OVERRIDE`/`EN_OVERRIDE`/`VENUE_OVERRIDE`에 추가.
- `build.py` — 다가오는 공연(오늘 이후)과 연도별 전체 일정을 만들어 `index.html`에 주입(반복 실행 안전).
- 다가오는 공연은 `data-date`를 읽어 지난 날짜를 JS가 자동으로 빼고 `NEXT` 표시를 옮긴다 — 별도 수정 없이도 시간이 지나면 최신 상태로 보인다.
- `doc.txt`·`records.json`은 `.gitignore`에 있어 공개 저장소에 올라가지 않는다.

## 일본어판 (/jp/)

- `jp/index.html` — 일본어 단일 언어 페이지. 메인과 같은 `assets/css/style.css`에 `assets/css/jp.css`(Noto Sans JP·행간·자간 보정, 1140px 이하에서 내비를 메뉴로 접음)를 더해 조판한다. 이미지·PDF는 `../assets/` 상대 경로를 쓴다.
- 언어 전환 — 메인 `index.html`의 `KR / EN / JP` 중 `JP`는 `/jp/`로 이동하고, 일본어 페이지의 `KR / EN`은 각각 `/`, `/?lang=en`으로 돌아온다. 세 페이지 모두 `<link rel="alternate" hreflang>`(ko·en·ja·x-default)을 갖는다.
- 일정 — 다가오는 공연만 일본어로 옮겼고, 2022–2026 전체 기록은 메인의 `#schedule`로 연결한다. 일정 원본이 바뀌면 `jp/index.html`의 `#sched-upcoming`도 함께 고친다.
- 이력 표기 — 리옹은 항상 `リヨン地方音楽院（コンセルヴァトワール・ド・リヨン）`, `ジャン＝ドニ・ミシャ師事`. `CNSMD`는 쓰지 않는다.

## 검수

- 1440 / 834 / 390 / 320px 렌더 — 가로 스크롤 0, 겹침 없음, Pretendard 적용 확인
- 언어 전환·유지, EPK 탭, 바이오 복사, 프로그램→폼 자동 선택, 모바일 메뉴, 플로팅 CTA(문의 섹션에서 숨김) 동작 확인
- EPK PDF 6쪽 A4, 같은 톤(화이트·Pretendard·코발트)
- EPK 4쪽(Live video)의 유튜브 실황 7건은 행 전체가 `https://youtu.be/…` 링크 — PDF에서도 링크 주석이 살아 있는지 `pymupdf`(`page.get_links()`)로 확인

## EPK PDF 재생성

```bash
python3 tools/make_epk_pdf.py   # epk.html → assets/downloads/Brandon-Choi-EPK-2026.pdf (6쪽 A4)
```

생성 후 `assets/downloads/Brandon-Choi-EPK-2026.pdf`를 `downloads/Brandon-Choi-EPK-2026.pdf`(해외 제안 메일 첨부본)에도 복사한다.

## 남은 확인

- **연락처**: 공식 번호 `+82 10-8068-7678`(서지안 매니저)로 통일 — 담당 표기는 `서지안 매니저 / Jian Seo, Manager`만 노출. 2026-12-09 대표 지시로 유니스 추 이사 표기를 KR·EN·JP·EPK에서 모두 제거(재도입 금지).
- GitHub Pages 설정(저장소 Settings → Pages → main / root)은 Pickle GitHub 앱 권한 밖이라 사용자 1회 설정 필요.
- 도메인(`www.brandonjinwoochoi.com`)은 Wix DNS → GitHub Pages 전환 작업 별도.

## 中文版 (/zh/)

- `zh/index.html` — 简体中文单语页面（首页 · 艺术家简介 · 演出与合作 A–F · 演出日程 · 音乐作品 · 音乐教育 · 新闻与媒体 · 图片与视频 · 艺术家资料下载 · 演出邀约与联系方式），与主站共用 `assets/css/style.css`，另加 `assets/css/zh.css`（简中排版、导航折叠、六节目三栏）。图片与 PDF 用 `../assets/` 相对路径。
- `zh/epk.html` — 中文 EPK（A4 · 7 页 · 可打印），`tools/make_epk_pdf_zh.py` 渲染为 `assets/downloads/Brandon-Choi-EPK-2026-ZH.pdf`（headless Chromium `pg.pdf`，与 `tools/make_epk_pdf.py` 同一方式）。
- `assets/fonts/NotoSansSC-subset.woff2` — 本站用字子集（约 830 字 / 232 KB，可变字重 100–900）；`NotoSansKR-subset.woff2` 只为中文页里引用的韩文书名/节目名。**不依赖 jsDelivr / Google Fonts**，中国大陆访问与 PDF 渲染一致。
- 语言切换 — `KR / EN / JP / 简体中文` 四语互通；三页都带 `hreflang`（ko·en·ja·zh-Hans·x-default）。
- 搜索 — 中文页与中文 EPK 的 `<title>`、`description`、`keywords`（韩国古典萨克斯管演奏家、萨克斯管协奏曲演出、交响乐团萨克斯管独奏家等 8 组）与 `Person` / `ProfessionalService` 结构化数据（`@graph` 两段 JSON-LD）。
- 中文页不加载 YouTube 播放器；影像为外链 + “中国大陆观看说明”（可来函索取 MP4 / 中文字幕版）。

```bash
python3 tools/make_epk_pdf_zh.py   # → assets/downloads/Brandon-Choi-EPK-2026-ZH.pdf
```
