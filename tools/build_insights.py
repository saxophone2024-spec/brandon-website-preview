# -*- coding: utf-8 -*-
"""Build the Insights archive: index + five articles, Korean and English.

    python3 tools/build_insights.py
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "pages"))

from build_pages import (E, PERSON_ID, ORG_ID, SITE, UI, footer,  # noqa: E402
                         nav, write, HOME, INSIGHTS, LANG_HTML, LANG_LOCALE)
from pages.data_insights import ARTICLES, EDITOR, TOPICS  # noqa: E402

DATE = "2026-12-14"

INDEX_COPY = {
    "ko": {
        "title": "인사이트 — 클래식 색소폰 아카이브 | 브랜든 최",
        "meta": "클래식 색소폰의 악기·레퍼토리·편곡·기획·섭외에 관한 전문 자료. 브랜든 최 아카이브 에디토리얼. 20개 주제 중 5편 게시, 나머지는 순차 공개.",
        "kicker": "ARCHIVE · EDITORIAL",
        "h1": "클래식 색소폰을 읽는 자료.",
        "deck": "악기와 레퍼토리, 편곡의 문제, 행사 기획과 섭외까지. 연주 기록과 공개된 자료에 근거해 정리한 글을 모읍니다.",
        "about": [
            "이 아카이브는 클래식 색소폰을 처음 접하는 기획자와 관객, 그리고 이 악기를 배우는 사람을 위해 쓰였습니다. 연주자의 경험이나 발언을 새로 만들지 않고, 공개된 연주 영상·음반·공연 기록과 악기에 관한 일반 지식만 문맥에 연결합니다.",
            "글은 단계적으로 공개됩니다. 아래 20개 주제 가운데 5편이 먼저 게시되었고, 나머지는 순서에 따라 추가됩니다. 필자 표기는 대표 검토 전까지 중립 명의를 사용합니다.",
        ],
        "published": "게시된 글",
        "planned": "예정 주제",
        "planned_note": "아래 15개 주제는 순차적으로 게시됩니다. 먼저 다루었으면 하는 주제가 있으면 문의로 알려 주세요.",
        "by": "글",
        "date": "2026년 12월 14일",
        "read": "분",
        "sources": "연결 자료",
        "sources_note": "이 글에서 참조한 공개 연주·음반·페이지.",
        "related": "이어 읽기",
        "cta": "섭외·강연 문의",
        "back": "아카이브 전체",
    },
    "en": {
        "title": "Insights — the classical saxophone archive | Brandon Jinwoo Choi",
        "meta": "Professional notes on the classical saxophone: the instrument, the repertoire, transcription, programming and booking. Brandon Choi Archive Editorial. Five of twenty topics published.",
        "kicker": "ARCHIVE · EDITORIAL",
        "h1": "Reading the classical saxophone.",
        "deck": "The instrument and its repertoire, the problems of transcription, programming an event, and what booking asks. Written from performance records and public sources.",
        "about": [
            "This archive is written for presenters and listeners meeting the classical saxophone for the first time, and for those learning the instrument. It does not invent the artist’s experience or quotations: it connects public performance video, recordings and concert records, together with general knowledge about the instrument.",
            "The archive is published in stages. Five of the twenty topics below are live; the rest follow. The byline stays neutral until the artist reviews it.",
        ],
        "published": "Published",
        "planned": "Planned topics",
        "planned_note": "The fifteen topics below will be published in turn. If there is one you would like first, write to us.",
        "by": "By",
        "date": "14 December 2026",
        "read": "min read",
        "sources": "Sources",
        "sources_note": "Public performances, recordings and pages referenced here.",
        "related": "Read next",
        "cta": "Booking &amp; talks",
        "back": "All insights",
    },
}

LANGS_I = ["ko", "en"]


def iurl(lang, slug=None):
    base = INSIGHTS[lang]
    return (SITE + base) if not slug else (SITE + base + slug + "/")


def idx_body(lang):
    c = INDEX_COPY[lang]
    arts = ARTICLES[lang]
    pub, planned = [], []
    for no, ko_t, en_t, slug in TOPICS:
        title = ko_t if lang == "ko" else en_t
        if slug:
            a = arts[slug]
            pub.append(
                '<a href="%s"><span class="ino">%02d</span><span><span class="ititle">%s</span>'
                '<span class="isum">%s</span></span><span class="imeta">%s · 2026.12.14</span></a>'
                % (iurl(lang, slug), no, E(title), E(a["deck"]), c["published"]))
        else:
            planned.append(
                '<div style="display:grid;grid-template-columns:64px minmax(0,1fr) auto;gap:clamp(12px,2vw,24px);'
                'align-items:baseline;padding:16px 0;border-bottom:1px solid var(--line)">'
                '<span class="ino" style="font-family:var(--display);font-size:12px;font-weight:800;color:var(--muted)">%02d</span>'
                '<span class="ititle" style="font-size:0.98rem;font-weight:600;color:var(--muted)">%s</span>'
                '<span class="planned-tag">%s</span></div>' % (no, E(title), c["planned"]))
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "CollectionPage", "@id": iurl(lang) + "#collection", "url": iurl(lang),
         "name": c["title"], "inLanguage": LANG_HTML[lang], "about": {"@id": PERSON_ID},
         "publisher": {"@id": ORG_ID},
         "hasPart": [{"@type": "Article", "headline": arts[s]["h1"], "url": iurl(lang, s)}
                     for s in arts]},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": UI[lang]["home"], "item": HOME[lang]},
            {"@type": "ListItem", "position": 2, "name": UI[lang]["nav_insights"], "item": iurl(lang)}]},
    ]}
    hre = "\n".join([
        '<link rel="alternate" hreflang="ko" href="%s">' % iurl("ko"),
        '<link rel="alternate" hreflang="en" href="%s">' % iurl("en"),
        '<link rel="canonical" href="%s">' % iurl(lang),
    ])
    return f"""<!DOCTYPE html>
<html lang="{LANG_HTML[lang]}">
<head>
<meta charset="utf-8">
<meta name="naver-site-verification" content="d0d141b1f86071857c2cbe3f3890cc63159cadf2" />
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{c['title']}</title>
<meta name="description" content="{E(c['meta'])}">
<meta name="robots" content="index,follow,max-image-preview:large">
<meta property="og:type" content="website">
<meta property="og:title" content="{E(c['title'])}">
<meta property="og:description" content="{E(c['meta'])}">
<meta property="og:url" content="{iurl(lang)}">
<meta property="og:image" content="{SITE}/assets/img/hero-portrait.jpg">
<meta property="og:locale" content="{LANG_LOCALE[lang]}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#ffffff">
{hre}
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://cdn.jsdelivr.net" crossorigin>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css">
<link rel="stylesheet" href="/assets/css/style.css?v=20261214a">
<link rel="stylesheet" href="/assets/css/page.css?v=20261214a">
<script type="application/ld+json">
{json.dumps(ld, ensure_ascii=False, indent=2)}
</script>
<!-- Google tag (gtag.js) -->
<script async src="https://www.googletagmanager.com/gtag/js?id=G-E63YYV4H4Y"></script>
<script>
window.dataLayer = window.dataLayer || [];
function gtag(){{dataLayer.push(arguments);}}
gtag('js', new Date());
gtag('config', 'G-E63YYV4H4Y');
</script>
</head>
<body>
{nav(lang, None, current='insights')}
<main id="main">
<section class="phero" style="padding-bottom:clamp(20px,2.6vw,32px)">
  <div class="shell">
    <nav class="phero__crumb" aria-label="Breadcrumb">
      <a href="{HOME[lang]}">{UI[lang]['home']}</a><span aria-hidden="true">/</span>
      <span>{UI[lang]['nav_insights']}</span>
    </nav>
    <span class="label"><b>{c['kicker']}</b> — {EDITOR[lang]}</span>
    <h1 style="margin-top:16px;max-width:24ch">{c['h1']}</h1>
    <p class="phero__lead" style="max-width:52ch">{E(c['deck'])}</p>
  </div>
</section>
<section class="sect sect--tight">
  <div class="shell">
    <div class="prose prose--wide" style="max-width:78ch">
      {''.join('<p>%s</p>' % E(p) for p in c['about'])}
    </div>
  </div>
</section>
<section class="sect" id="published">
  <div class="shell">
    <div class="shead">
      <div><span class="label"><b>01</b> {c['published']}</span>
        <h2 class="h2" style="margin-top:14px">{c['published']}</h2></div>
      <p>{EDITOR[lang]} · {EDITOR_SUB_SMALL(lang)}</p>
    </div>
    <div class="ilist">{''.join(pub)}</div>
  </div>
</section>
<section class="sect sect--gray" id="planned">
  <div class="shell">
    <div class="shead">
      <div><span class="label"><b>02</b> {c['planned']}</span>
        <h2 class="h2" style="margin-top:14px">{c['planned']}</h2></div>
      <p>{E(c['planned_note'])}</p>
    </div>
    <div style="border-top:1px solid var(--line-2)">{''.join(planned)}</div>
  </div>
</section>
<section class="sect">
  <div class="shell">
    <div class="book">
      <div class="book__card">
        <h2>{c['cta']}</h2>
        <p>admin@mosphere.org · +82 10-8068-7678</p>
        <a class="btn" href="{HOME[lang]}#contact">{UI[lang]['nav_cta']}<span class="arrow">&rarr;</span></a>
      </div>
      <div>
        <dl class="book__dl">
          <div><dt>{UI[lang]['management']}</dt><dd>(주)모스피어 Mosphere Co., Ltd.</dd></div>
          <div><dt>{UI[lang]['manager']}</dt><dd>{UI[lang]['manager_name']}</dd></div>
          <div><dt>{UI[lang]['email']}</dt><dd><a href="mailto:admin@mosphere.org">admin@mosphere.org</a></dd></div>
          <div><dt>{UI[lang]['phone']}</dt><dd><a href="tel:+821080687678">+82 10-8068-7678</a></dd></div>
        </dl>
      </div>
    </div>
  </div>
</section>
</main>
{footer(lang)}
<script src="/assets/js/main.js?v=20261128a"></script>
</body>
</html>
"""


def EDITOR_SUB_SMALL(lang):
    return "20 topics · 5 published" if lang == "en" else "주제 20 · 게시 5"


def article_page(lang, slug):
    c = ARTICLES[lang][slug]
    meta = INDEX_COPY[lang]
    u = UI[lang]
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "Article", "@id": iurl(lang, slug) + "#article",
         "headline": c["h1"], "description": c["meta"],
         "url": iurl(lang, slug), "inLanguage": LANG_HTML[lang],
         "datePublished": DATE, "dateModified": DATE,
         "author": {"@type": "Organization", "name": "Brandon Choi Archive Editorial"},
         "publisher": {"@id": ORG_ID},
         "about": {"@id": PERSON_ID},
         "isPartOf": {"@type": "CollectionPage", "url": iurl(lang)},
         "image": SITE + "/assets/img/hero-portrait.jpg"},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": u["home"], "item": HOME[lang]},
            {"@type": "ListItem", "position": 2, "name": u["nav_insights"], "item": iurl(lang)},
            {"@type": "ListItem", "position": 3, "name": c["h1"], "item": iurl(lang, slug)}]},
    ]}
    hre = "\n".join([
        '<link rel="alternate" hreflang="ko" href="%s">' % iurl("ko", slug),
        '<link rel="alternate" hreflang="en" href="%s">' % iurl("en", slug),
        '<link rel="canonical" href="%s">' % iurl(lang, slug),
    ])
    sources = "".join('<li><a href="%s"%s>%s</a></li>' % (
        href, ' target="_blank" rel="noopener"' if href.startswith("http") else "", label)
        for label, href in c["sources"])
    rel = "".join('<li style="padding:6px 0"><a href="%s">%s</a></li>' % (
        iurl(lang, s), E(ARTICLES[lang][s]["h1"])) for s in c.get("related", []) if s in ARTICLES[lang])
    words = len(c["body"].split())
    mins = max(4, round(words / 260))
    return f"""<!DOCTYPE html>
<html lang="{LANG_HTML[lang]}">
<head>
<meta charset="utf-8">
<meta name="naver-site-verification" content="d0d141b1f86071857c2cbe3f3890cc63159cadf2" />
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{E(c['title'])}</title>
<meta name="description" content="{E(c['meta'])}">
<meta name="robots" content="index,follow,max-image-preview:large">
<meta property="og:type" content="article">
<meta property="og:title" content="{E(c['h1'])}">
<meta property="og:description" content="{E(c['meta'])}">
<meta property="og:url" content="{iurl(lang, slug)}">
<meta property="og:image" content="{SITE}/assets/img/hero-portrait.jpg">
<meta property="og:locale" content="{LANG_LOCALE[lang]}">
<meta property="article:published_time" content="{DATE}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#ffffff">
{hre}
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://cdn.jsdelivr.net" crossorigin>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css">
<link rel="stylesheet" href="/assets/css/style.css?v=20261214a">
<link rel="stylesheet" href="/assets/css/page.css?v=20261214a">
<script type="application/ld+json">
{json.dumps(ld, ensure_ascii=False, indent=2)}
</script>
<!-- Google tag (gtag.js) -->
<script async src="https://www.googletagmanager.com/gtag/js?id=G-E63YYV4H4Y"></script>
<script>
window.dataLayer = window.dataLayer || [];
function gtag(){{dataLayer.push(arguments);}}
gtag('js', new Date());
gtag('config', 'G-E63YYV4H4Y');
</script>
</head>
<body>
{nav(lang, None, current='insights')}
<main id="main">
<article class="art">
  <div class="shell">
    <nav class="phero__crumb" aria-label="Breadcrumb">
      <a href="{HOME[lang]}">{u['home']}</a><span aria-hidden="true">/</span>
      <a href="{iurl(lang)}">{u['nav_insights']}</a><span aria-hidden="true">/</span>
      <span>{E(c['kicker'])}</span>
    </nav>
    <header class="art__head">
      <div class="art__kicker"><span>{E(c['kicker'])}</span><span style="color:var(--line-2)">|</span><span style="color:var(--muted)">{EDITOR[lang]}</span></div>
      <h1>{E(c['h1'])}</h1>
      <p class="phero__lead" style="margin-top:16px;max-width:60ch">{E(c['deck'])}</p>
      <div class="art__meta"><span>{meta['by']} {EDITOR[lang]} ({EDITOR_SUB_SMALL(lang)})</span><span>{meta['date']}</span><span>{mins} {meta['read']}</span></div>
    </header>
    <div class="art__body">
      {c['body']}
      <div class="art__source">
        <b>{meta['sources']}</b>
        <ul style="margin-top:8px;padding-left:0;list-style:none;display:grid;gap:6px">{sources}</ul>
        <p style="margin-top:10px">{meta['sources_note']}</p>
      </div>
      <div class="art__foot">
        <p><b>{u['book_title']}</b> — {u['book_text']}</p>
        <a class="btn btn--accent" href="{HOME[lang]}#contact">{u['nav_cta']}<span class="arrow">&rarr;</span></a>
      </div>
      <nav class="artnav">
        <a href="{iurl(lang)}">&larr; {meta['back']}</a>
        <span></span>
      </nav>
      {('<div style="margin-top:18px"><span class="label"><b>&rarr;</b> ' + meta['related'] + '</span><ul style="margin-top:10px">' + rel + '</ul></div>') if rel else ''}
    </div>
  </div>
</article>
</main>
{footer(lang)}
<script src="/assets/js/main.js?v=20261128a"></script>
</body>
</html>
"""


def main():
    made = []
    for lang in LANGS_I:
        pref = INSIGHTS[lang].strip("/")
        made.append(write(pref + "/index.html", idx_body(lang)))
        for slug in ARTICLES[lang]:
            made.append(write(pref + "/" + slug + "/index.html", article_page(lang, slug)))
    for m in made:
        print(m)


if __name__ == "__main__":
    main()
