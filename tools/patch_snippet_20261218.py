# -*- coding: utf-8 -*-
"""2026-12-18 — 검색 스니펫 품격 정리.

검색 결과(네이버·구글)에 대놓고 노출되는 title / meta description / og / twitter /
JSON-LD / 네비게이션(서브링크)에서 'VIP 디너', '기업 행사', '럭셔리 브랜드',
'VIP dinner', 'luxury brand', 'corporate event' 상업 문구를 걷어내고 클래식
본연의 표현으로 바꾼다. 페이지 본문(카드·아티스트 소개·FAQ)은 건드리지 않는다.

    python3 tools/patch_snippet_20261218.py
"""
import glob
import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))

# ---------------------------------------------------------------- nav labels
# slug -> (ko, en, ja, zh)  (en/ja/zh keep their own punctuation)
LABELS = {
    "vip-dinner": ("프라이빗 콘서트", "Private concerts", "プライベートコンサート", "私人音乐会"),
    "corporate-events": ("초청 음악회", "Client recitals", "招待コンサート", "邀请音乐会"),
    "luxury-brand-events": ("살롱 · 아트페어", "Salons &amp; art fairs", "サロン・アートフェア", "沙龙 · 艺术展"),
    "lecture-concert": ("강연 · 렉처 콘서트", "Talks &amp; lecture concerts", "講演・レクチャーコンサート", "讲座 · 讲解音乐会"),
    "music-meditation": ("음악 명상 · 웰니스", "Music &amp; meditation", "音楽瞑想・ウェルネス", "音乐冥想 · 康养"),
}
SVC_EN_JSON = {  # serviceType 값 (JSON-LD, 모든 언어 페이지에서 영문 사용)
    "vip-dinner": "Private concerts",
    "corporate-events": "Client recitals",
    "luxury-brand-events": "Salon and art fair performances",
    "lecture-concert": "Talks and lecture concerts",
    "music-meditation": "Music and meditation",
}

# ------------------------------------------------------- exact text swaps
# (old, new) — HTML 파일과 데이터 파일에 모두 적용. &는 &amp; 형태도 함께 처리.
PAIRS = [
    # ---------- KR ----------
    ("VIP 디너 · 프라이빗 콘서트 섭외 | 브랜든 최", "프라이빗 콘서트 섭외 | 브랜든 최"),
    ("호텔·레스토랑·프라이빗 살롱·저택에서의 VIP 디너와 프라이빗 콘서트. 클래식 색소포니스트 브랜든 최의 20~60분 라이브, 피아노·핸드팬·솔로 편성. (주)모스피어 서지안 매니저 010-8068-7678.",
     "호텔·레스토랑·프라이빗 살롱·저택에서의 프라이빗 콘서트. 클래식 색소포니스트 브랜든 최의 20~60분 라이브, 피아노·핸드팬·솔로 편성. (주)모스피어 서지안 매니저 010-8068-7678."),
    ("기업 행사 · 고객 초청 음악회 섭외 | 브랜든 최", "고객 초청 음악회 섭외 | 브랜든 최"),
    ("럭셔리 브랜드 행사 · 론칭 공연 섭외 | 브랜든 최", "살롱 · 아트페어 연주 섭외 | 브랜든 최"),
    ("브랜드 론칭·쇼룸·VIP 리셉션·아트페어를 위한 라이브 색소폰. 클래식 색소포니스트 브랜든 최의 15~60분 공연, 솔로·피아노·핸드팬·앙상블 편성. (주)모스피어 서지안 매니저 010-8068-7678.",
     "아트페어·쇼룸·살롱 리셉션을 위한 라이브 색소폰. 클래식 색소포니스트 브랜든 최의 15~60분 공연, 솔로·피아노·핸드팬·앙상블 편성. (주)모스피어 서지안 매니저 010-8068-7678."),
    ("기업 강연 · 렉처 콘서트 섭외 | 브랜든 최", "강연 · 렉처 콘서트 섭외 | 브랜든 최"),
    ("브레인·리더십·웰니스·호흡을 주제로 한 기업 강연과 렉처 콘서트.", "브레인·리더십·웰니스·호흡을 주제로 한 강연과 렉처 콘서트."),
    ("\"audienceType\": \"호텔 · 레스토랑 VIP 디너\"", "\"audienceType\": \"호텔 · 레스토랑 프라이빗 콘서트\""),
    ("\"audienceType\": \"기업 강연 · 리더십 세션\"", "\"audienceType\": \"강연 · 리더십 세션\""),
    # KR home
    ("한국 클래식 색소포니스트 브랜든 최의 공식 홈페이지. 리사이틀과 협연, 기업 행사·브랜드 VIP 디너·프라이빗 콘서트·럭셔리 브랜드 행사 섭외. 프로필, 연주 영상, 음반, 공연 일정.",
     "한국 클래식 색소포니스트 브랜든 최(Brandon Jinwoo Choi)의 공식 홈페이지. 리사이틀과 오케스트라 협연, 강연 · 렉처 콘서트, 음악 명상. 프로필, 연주 영상, 음반, 공연 일정과 섭외 안내."),
    ("리사이틀과 협연, 기업 행사·브랜드 VIP 디너·프라이빗 콘서트·럭셔리 브랜드 행사 섭외. 프로필, 연주 영상, 음반, 공연 일정.",
     "리사이틀과 오케스트라 협연, 강연 · 렉처 콘서트, 음악 명상. 프로필, 연주 영상, 음반, 공연 일정과 섭외 안내."),
    ("한국 클래식 색소포니스트 브랜든 최의 공식 홈페이지. 프로필, 연주 영상, 음반, 공연 일정과 독주·협연, 기업 렉처 콘서트 및 브랜드 행사 섭외 안내.",
     "한국 클래식 색소포니스트 브랜든 최의 공식 홈페이지. 프로필, 연주 영상, 음반, 공연 일정과 리사이틀·협연·강연·음악 명상 섭외 안내."),
    ("클래식 색소폰 공연 섭외 — 리사이틀 · 기업·브랜드 행사 · VIP 디너", "클래식 색소폰 공연 섭외 — 리사이틀 · 협연 · 강연 · 음악 명상"),
    ("기업 행사와 브랜드 VIP 디너, 프라이빗 콘서트, 럭셔리 브랜드 행사를 위한 클래식 색소폰 연주. 리사이틀·협연·강연·마스터클래스까지 프로그램을 협의한다.",
     "리사이틀과 오케스트라 협연, 강연과 렉처 콘서트, 음악 명상을 위한 클래식 색소폰 연주. 마스터클래스까지 프로그램을 협의한다."),
    ("\"audienceType\": \"기업 · 브랜드 · 기관 행사\"", "\"audienceType\": \"공연장 · 기관 · 초청 무대\""),
    ("    \"Corporate event performance\",\n    \"VIP dinner and private concert\",\n    \"Luxury brand event\"",
     "    \"Recital performance\",\n    \"Private concert\",\n    \"Orchestral collaboration\""),
    # ---------- EN ----------
    ("VIP dinner & private concert booking | Brandon Jinwoo Choi", "Private concerts | Brandon Jinwoo Choi"),
    ("VIP dinners and private concerts in hotels, restaurants, private salons and residences. Classical saxophonist Brandon Jinwoo Choi, 20–60 minute sets with piano, handpan or solo. Management: Jian Seo, Mosphere Co., Ltd.",
     "Private concerts in hotels, restaurants, private salons and residences. Classical saxophonist Brandon Jinwoo Choi, 20–60 minute sets with piano, handpan or solo. Management: Jian Seo, Mosphere Co., Ltd."),
    ("Corporate events & client concerts | Brandon Jinwoo Choi", "Client recitals | Brandon Jinwoo Choi"),
    ("Corporate events &amp; client concerts | Brandon Jinwoo Choi", "Client recitals | Brandon Jinwoo Choi"),
    ("Luxury brand events & launch performances | Brandon Jinwoo Choi", "Salon & art fair performances | Brandon Jinwoo Choi"),
    ("Luxury brand events &amp; launch performances | Brandon Jinwoo Choi", "Salon &amp; art fair performances | Brandon Jinwoo Choi"),
    ("Live saxophone for brand launches, showrooms, VIP receptions and art fairs. Fifteen to sixty minute performances, solo, piano, handpan or ensemble. Classical saxophonist Brandon Jinwoo Choi. Management: Jian Seo, Mosphere Co., Ltd.",
     "Live saxophone for salons, showrooms, art fairs and private receptions. Fifteen to sixty minute performances, solo, piano, handpan or ensemble. Classical saxophonist Brandon Jinwoo Choi. Management: Jian Seo, Mosphere Co., Ltd."),
    ("Corporate talks & lecture concerts | Brandon Jinwoo Choi", "Talks & lecture concerts | Brandon Jinwoo Choi"),
    ("Corporate talks &amp; lecture concerts | Brandon Jinwoo Choi", "Talks &amp; lecture concerts | Brandon Jinwoo Choi"),
    ("Corporate talks and lecture concerts on breath, recovery, leadership and wellness",
     "Talks and lecture concerts on breath, recovery, leadership and wellness"),
    ("\"audienceType\": \"Hotel & restaurant VIP dinners\"", "\"audienceType\": \"Hotel & restaurant private concerts\""),
    ("\"audienceType\": \"Hotel &amp; restaurant VIP dinners\"", "\"audienceType\": \"Hotel &amp; restaurant private concerts\""),
    ("\"audienceType\": \"Corporate talks and leadership sessions\"", "\"audienceType\": \"Talks and leadership sessions\""),
    # EN home
    ("Brandon Jinwoo Choi, Korean classical saxophonist based in Seoul. Recitals and concerto appearances, corporate events, brand VIP dinners, private concerts and luxury brand events. Profile, live video, albums, concert dates. Represented by Mosphere Co., Ltd.",
     "Brandon Jinwoo Choi, Korean classical saxophonist based in Seoul. Recitals and concerto appearances, lecture concerts, music and meditation. Profile, live video, albums, concert dates. Represented by Mosphere Co., Ltd."),
    ("Recitals and concerto appearances, corporate events, brand VIP dinners, private concerts and luxury brand events. Profile, live video, albums, concert dates.",
     "Recitals and concerto appearances, lecture concerts and music meditation. Profile, live video, albums, concert dates."),
    ("Classical saxophone performance booking — recitals, corporate & brand events, VIP dinners",
     "Classical saxophone performance booking — recitals, concertos, lectures, music meditation"),
    ("Classical saxophone performance for corporate events, brand VIP dinners, private concerts and luxury brand events, alongside recitals, concertos, talks and masterclasses.",
     "Classical saxophone performance for recitals, concertos, lecture concerts, private concerts and music meditation, alongside talks and masterclasses."),
    ("\"audienceType\": \"Corporate, brand and institutional events\"", "\"audienceType\": \"Concert halls, institutions and invited stages\""),
    # ---------- JA ----------
    ("VIPディナー・プライベートコンサート出演依頼 | ブランドン・チェ", "プライベートコンサート出演依頼 | ブランドン・チェ"),
    ("ホテル・レストラン・プライベートサロン・邸宅でのVIPディナーとプライベートコンサート。クラシック・サクソフォニスト、ブランドン・チェによる20〜60分の演奏。ピアノ・ハンドパン・ソロ編成。(株)モスフィア ソ・ジアン マネージャー。",
     "ホテル・レストラン・プライベートサロン・邸宅でのプライベートコンサート。クラシック・サクソフォニスト、ブランドン・チェによる20〜60分の演奏。ピアノ・ハンドパン・ソロ編成。(株)モスフィア ソ・ジアン マネージャー。"),
    ("企業イベント・顧客招待コンサート出演依頼 | ブランドン・チェ", "顧客招待コンサート出演依頼 | ブランドン・チェ"),
    ("ラグジュアリーブランド・ローンチ公演出演依頼 | ブランドン・チェ", "サロン・アートフェア演奏依頼 | ブランドン・チェ"),
    ("ブランドのローンチ・ショールーム・VIPレセプション・アートフェアのためのライブ・サクソフォン。ブランドン・チェによる15〜60分の演奏。ソロ・ピアノ・ハンドパン・アンサンブル編成。(株)モスフィア ソ・ジアン マネージャー。",
     "サロン・ショールーム・アートフェア・レセプションのためのライブ・サクソフォン。ブランドン・チェによる15〜60分の演奏。ソロ・ピアノ・ハンドパン・アンサンブル編成。(株)モスフィア ソ・ジアン マネージャー。"),
    ("企業講演・レクチャーコンサート出演依頼 | ブランドン・チェ", "講演・レクチャーコンサート出演依頼 | ブランドン・チェ"),
    ("呼吸・回復・リーダーシップ・ウェルネスをテーマにした企業講演とレクチャーコンサート。",
     "呼吸・回復・リーダーシップ・ウェルネスをテーマにした講演とレクチャーコンサート。"),
    ("\"audienceType\": \"ホテル・レストランのVIPディナー\"", "\"audienceType\": \"ホテル・レストランのプライベートコンサート\""),
    ("\"audienceType\": \"企業講演・リーダーシップ\"", "\"audienceType\": \"講演・リーダーシップ\""),
    # ---------- ZH ----------
    ("VIP晚宴 · 私人音乐会演出邀约 | 布兰登·崔", "私人音乐会演出邀约 | 布兰登·崔"),
    ("酒店、餐厅、私人沙龙与宅邸中的VIP晚宴和私人音乐会。古典萨克斯演奏家布兰登·崔20–60分钟现场演奏，钢琴、手碟或独奏编制。(株)MOSPHERE 徐智安经理。",
     "酒店、餐厅、私人沙龙与宅邸中的私人音乐会。古典萨克斯演奏家布兰登·崔20–60分钟现场演奏，钢琴、手碟或独奏编制。(株)MOSPHERE 徐智安经理。"),
    ("企业活动 · 客户邀请音乐会演出邀约 | 布兰登·崔", "客户邀请音乐会演出邀约 | 布兰登·崔"),
    ("奢侈品牌活动 · 发布演出邀约 | 布兰登·崔", "沙龙 · 艺术展演出邀约 | 布兰登·崔"),
    ("为品牌发布、展厅、VIP酒会与艺术博览会提供现场萨克斯。古典萨克斯演奏家布兰登·崔15–60分钟演出，独奏、钢琴、手碟或合奏编制。(株)MOSPHERE 徐智安经理。",
     "为沙龙、展厅、艺术展与私人酒会提供现场萨克斯。古典萨克斯演奏家布兰登·崔15–60分钟演出，独奏、钢琴、手碟或合奏编制。(株)MOSPHERE 徐智安经理。"),
    ("企业讲座 · 讲解音乐会邀约 | 布兰登·崔", "讲座 · 讲解音乐会邀约 | 布兰登·崔"),
    ("以呼吸、恢复、领导力、康养为主题的企业讲座与讲解音乐会。", "以呼吸、恢复、领导力、康养为主题的讲座与讲解音乐会。"),
    ("\"audienceType\": \"酒店 · 餐厅VIP晚宴\"", "\"audienceType\": \"酒店 · 餐厅私人音乐会\""),
    ("\"audienceType\": \"企业讲座 · 领导力\"", "\"audienceType\": \"讲座 · 领导力\""),
]

EN_HOME_OLD_DESC = ("Brandon Jinwoo Choi is a Korean classical saxophonist — the first Korean classical saxophonist to give a "
                    "recital at Lincoln Center, soloist with the KBS Symphony, author of The Person Who Continues Quietly. "
                    "Booking for corporate events, VIP dinners, luxury brand events, lecture concerts and music meditation.")
EN_HOME_NEW_DESC = ("Brandon Jinwoo Choi is a Korean classical saxophonist — the first Korean classical saxophonist to give a "
                    "recital at Lincoln Center, soloist with the KBS Symphony, author of The Person Who Continues Quietly. "
                    "Recitals, concertos, lecture concerts, private concerts and music meditation.")

import re
ANCHOR = re.compile(r'(<a\s[^>]*href="[^"]*/(vip-dinner|corporate-events|luxury-brand-events|lecture-concert|music-meditation)/"[^>]*>)([^<]*)')


def lang_of(href):
    if "/en/" in href:
        return 1
    if "/jp/" in href:
        return 2
    if "/zh/" in href:
        return 3
    return 0


def patch_text(path, pairs, counts):
    s = open(path, encoding="utf-8").read()
    orig = s
    for old, new in pairs:
        if old in s:
            n = s.count(old)
            s = s.replace(old, new)
            counts[path] = counts.get(path, 0) + n
    if s != orig:
        open(path, "w", encoding="utf-8").write(s)
        return True
    return False


def patch_anchors(path, counts):
    s = open(path, encoding="utf-8").read()
    orig = s
    n = 0

    def repl(m):
        nonlocal n
        href = m.group(1)
        slug = m.group(2)
        i = lang_of(href)
        label = LABELS[slug][i]
        n += 1
        return m.group(1) + label

    s = ANCHOR.sub(repl, s)
    if s != orig:
        open(path, "w", encoding="utf-8").write(s)
    counts[path] = counts.get(path, 0) + n


def patch_service_type(path, counts):
    s = open(path, encoding="utf-8").read()
    orig = s
    n = 0
    for slug, en in SVC_EN_JSON.items():
        for old in ('"serviceType": "%s"' % {
            "vip-dinner": "VIP dinner · private",
            "corporate-events": "Corporate events",
            "luxury-brand-events": "Luxury brands",
            "lecture-concert": "Talks · lecture concerts",
            "music-meditation": "Music & meditation",
        }[slug],
                    '"serviceType": "%s"' % {
            "vip-dinner": "VIP dinner · private",
            "corporate-events": "Corporate events",
            "luxury-brand-events": "Luxury brands",
            "lecture-concert": "Talks · lecture concerts",
            "music-meditation": "Music & meditation",
        }[slug].replace("&", "&amp;")):
            if old in s:
                n += s.count(old)
                s = s.replace(old, '"serviceType": "%s"' % en)
    if s != orig:
        open(path, "w", encoding="utf-8").write(s)
    if n:
        counts[path] = counts.get(path, 0) + n


def main():
    html_files = [p for p in glob.glob(os.path.join(ROOT, "**", "*.html"), recursive=True)
                  if "/.git/" not in p]
    data_files = [os.path.join(ROOT, "tools", "pages", "data_common.py"),
                  os.path.join(ROOT, "tools", "pages", "data_service_koen.py"),
                  os.path.join(ROOT, "tools", "pages", "data_service_cjk.py"),
                  os.path.join(ROOT, "tools", "build_pages.py")]
    counts = {}
    for p in data_files + html_files:
        patch_text(p, PAIRS, counts)
    if EN_HOME_OLD_DESC in open(os.path.join(ROOT, "tools", "build_pages.py"), encoding="utf-8").read():
        h = os.path.join(ROOT, "tools", "build_pages.py")
        s = open(h, encoding="utf-8").read().replace(EN_HOME_OLD_DESC, EN_HOME_NEW_DESC)
        open(h, "w", encoding="utf-8").write(s)
        counts[h] = counts.get(h, 0) + 1
    for p in html_files:
        patch_anchors(p, counts)
        patch_service_type(p, counts)
    for p in sorted(counts):
        print("%4d  %s" % (counts[p], os.path.relpath(p, ROOT)))


if __name__ == "__main__":
    main()
