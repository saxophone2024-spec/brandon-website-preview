# -*- coding: utf-8 -*-
"""Build the booking pages (5 x 4 languages) and the static English home page.

    python3 tools/build_pages.py

Writes into the repository:
    /{slug}/index.html          Korean
    /en/{slug}/index.html       English
    /jp/{slug}/index.html       Japanese
    /zh/{slug}/index.html       Simplified Chinese
    /en/index.html              static English home (no JS needed)

The build is idempotent: it overwrites what it owns and touches nothing else.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "pages"))

from pages.data_common import FAQ, LANGS, UI  # noqa: E402
from pages import data_service_koen, data_service_cjk  # noqa: E402

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
SITE = "https://www.brandonjinwoochoi.com"
ORG_ID = "https://mosphere.org/#organization"
PERSON_ID = SITE + "/#person"
SLUGS = ["vip-dinner", "corporate-events", "luxury-brand-events", "lecture-concert", "music-meditation"]

CONTENT = {"ko": data_service_koen.KO, "en": data_service_koen.EN,
           "ja": data_service_cjk.JA, "zh": data_service_cjk.ZH}

LANG_HTML = {"ko": "ko", "en": "en", "ja": "ja", "zh": "zh-Hans"}
LANG_LOCALE = {"ko": "ko_KR", "en": "en_US", "ja": "ja_JP", "zh": "zh_CN"}
PREFIX = {"ko": "", "en": "/en", "ja": "/jp", "zh": "/zh"}

# home / section anchors per language
HOME = {"ko": "/", "en": "/en/", "ja": "/jp/", "zh": "/zh/"}
INSIGHTS = {"ko": "/insights/", "en": "/en/insights/", "ja": "/jp/", "zh": "/zh/"}
EPK = {"ko": "/epk.html", "en": "/epk.html", "ja": "/jp/#epk", "zh": "/zh/epk.html"}
ANCHOR = {"ko": ("#about", "#booking", "#contact"),
          "en": ("#profile", "#programmes", "#contact"),
          "ja": ("#about", "#booking", "#contact"),
          "zh": ("#about", "#programs", "#contact")}

E = lambda s: (s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
               if s else s)


def url(lang, slug=None):
    p = PREFIX[lang]
    return (SITE + (p + "/" if not slug else p + "/" + slug + "/"))


def hreflang_block(lang, slug=None):
    out = []
    for l in LANGS:
        out.append('<link rel="alternate" hreflang="%s" href="%s">' % (LANG_HTML[l], url(l, slug)))
    out.append('<link rel="alternate" hreflang="x-default" href="%s">' % url("ko", slug))
    out.append('<link rel="canonical" href="%s">' % url(lang, slug))
    return "\n".join(out)


def lang_switch(lang, slug=None):
    u = UI[lang]
    items = []
    for l in LANGS:
        label = u["langs"][l]
        cur = ' aria-current="page"' if l == lang else ""
        items.append('<a href="%s"%s hreflang="%s" lang="%s">%s</a>'
                     % (url(l, slug), cur, LANG_HTML[l], LANG_HTML[l], label))
    return '<div class="lang" role="group" aria-label="Language">%s</div>' % "".join(items)


def nav(lang, slug=None, current=None):
    u = UI[lang]
    about, booking, contact = ANCHOR[lang]
    home = HOME[lang]
    return f"""<header class="nav is-solid" id="nav">
  <div class="nav__inner">
    <a class="brand" href="{home}" aria-label="Brandon Jinwoo Choi — home"><i aria-hidden="true"></i>Brandon Choi</a>
    <nav class="nav__links" aria-label="Primary">
      <a class="nav__link" href="{home}{about}">{u['nav_profile']}</a>
      <a class="nav__link{' is-active' if current == 'booking' else ''}" href="{home}{booking}">{u['nav_booking']}</a>
      {('<a class="nav__link is-active" href="' + INSIGHTS[lang] + '">' + u['nav_insights'] + '</a>') if (current == 'insights' and lang in ('ko','en')) else ((('<a class="nav__link" href="' + INSIGHTS[lang] + '">' + u['nav_insights'] + '</a>') if lang in ('ko','en') else ''))}
      <a class="nav__link" href="{EPK[lang]}">{u['nav_epk']}</a>
      <a class="nav__link" href="{home}{contact}">{u['nav_contact']}</a>
    </nav>
    <div class="nav__tools">
      {lang_switch(lang, slug)}
      <a class="btn btn--sm" href="{home}{contact}">{u['nav_cta']}<span class="arrow">&rarr;</span></a>
    </div>
  </div>
</header>"""


def svc_row(lang, slug):
    u = UI[lang]
    out = []
    for s in SLUGS:
        cur = ' aria-current="page"' if s == slug else ""
        out.append('<a href="%s"%s>%s</a>' % (url(lang, s), cur, u["svc"][s]))
    return '<nav class="svc" aria-label="%s">%s</nav>' % (u["svc_label"], "".join(out))


def footer(lang):
    u = UI[lang]
    about, booking, contact = ANCHOR[lang]
    home = HOME[lang]
    svc_links = "".join('<a href="%s">%s</a>' % (url(lang, s), u["svc"][s]) for s in SLUGS)
    return f"""<footer class="foot">
  <div class="shell">
    <div class="foot__grid">
      <div>
        <p class="foot__wordmark">Brandon Choi<i>.</i></p>
        <p class="foot__roles">{u['footer_roles']}</p>
        <p class="foot__roles" style="margin-top:10px">admin@mosphere.org &middot; +82 10-8068-7678</p>
        <p class="foot__roles" style="margin-top:6px"><a href="https://mosphere.org/" target="_blank" rel="noopener" style="border-bottom:1px solid var(--line-2)">Mosphere Co., Ltd. (주)모스피어 &nearr;</a></p>
      </div>
      <div class="foot__col">
        <h3>{u['svc_label']}</h3>
        {svc_links}
      </div>
      <div class="foot__col">
        <h3>Menu</h3>
        <a href="{home}{about}">{u['nav_profile']}</a>
        {(('<a href="' + INSIGHTS[lang] + '">' + u['nav_insights'] + '</a>') if lang in ('ko','en') else '')}
        <a href="{EPK[lang]}">{u['nav_epk']}</a>
        <a href="https://www.youtube.com/@classicsaxophonistbrandonchoi" target="_blank" rel="noopener">YouTube &nearr;</a>
        <a href="https://www.instagram.com/brandonjinwoochoi/" target="_blank" rel="noopener">Instagram &nearr;</a>
      </div>
    </div>
    <div class="foot__base">
      <p>&copy; <span id="year">2026</span> Brandon Jinwoo Choi. {u['footer_rights']}</p>
      <p>Photography &copy; YEONINSA, &copy; Keunho Jung &middot; Album artwork by respective labels.</p>
    </div>
  </div>
</footer>"""


def faq_block(lang, fit):
    u = UI[lang]
    items = []
    for i, (q, a) in enumerate(FAQ[lang], start=1):
        a = a.replace("{fit}", fit)
        items.append(
            '<details%s><summary><span class="q-no">%02d</span><span>%s</span><span class="q-chev" aria-hidden="true"></span></summary>'
            '<div class="a"><p>%s</p></div></details>' % (" open" if i == 1 else "", i, E(q), E(a)))
    return f"""<section class="sect" id="faq">
  <div class="shell">
    <div class="shead">
      <div><span class="label"><b>FAQ</b> {u['faq']}</span>
        <h2 class="h2" style="margin-top:14px">{u['faq']}</h2></div>
      <p>{u['faq_note']}</p>
    </div>
    <div class="faq">{''.join(items)}</div>
  </div>
</section>"""


def service_page(lang, slug):
    u = UI[lang]
    c = CONTENT[lang][slug]
    about, booking, contact = ANCHOR[lang]
    home = HOME[lang]
    others = [s for s in SLUGS if s != slug]

    ld = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "Service",
                "@id": url(lang, slug) + "#service",
                "name": c["h1"],
                "serviceType": UI["en"]["svc"][slug],
                "description": c["desc"],
                "url": url(lang, slug),
                "inLanguage": LANG_HTML[lang],
                "provider": {"@id": ORG_ID},
                "performer": {"@id": PERSON_ID},
                "areaServed": [{"@type": "Country", "name": "South Korea"},
                               {"@type": "Place", "name": "Worldwide"}],
                "audience": {"@type": "Audience", "audienceType": c.get("ld_audience", c["who"][0][0])},
            },
            {
                "@type": "FAQPage",
                "@id": url(lang, slug) + "#faq",
                "inLanguage": LANG_HTML[lang],
                "mainEntity": [
                    {"@type": "Question", "name": q, "acceptedAnswer": {
                        "@type": "Answer", "text": a.replace("{fit}", c["fit"])}}
                    for q, a in FAQ[lang]],
            },
            {
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": u["home"], "item": HOME[lang]},
                    {"@type": "ListItem", "position": 2, "name": u["nav_booking"], "item": HOME[lang] + booking},
                    {"@type": "ListItem", "position": 3, "name": u["svc"][slug], "item": url(lang, slug)},
                ],
            },
        ],
    }

    who = "".join('<div class="who__item"><b>%s</b><span>%s</span></div>' % (E(a), E(b)) for a, b in c["who"])
    fmts = "".join(
        '<article class="fmt"><div class="fmt__top"><span class="fmt__no">%s</span><span class="fmt__time">%s</span></div>'
        '<h3>%s</h3><p>%s</p><div class="fmt__meta">%s</div></article>'
        % (n, E(t), E(name), E(desc), "".join("<span>%s</span>" % E(m) for m in meta))
        for n, name, t, meta, desc in c["formats"])
    prog = "".join("<li><b>%s</b><span>%s</span></li>" % (E(w), E(n)) for w, n in c["programme"])
    evid = "".join('<div class="evid__row"><span class="evid__when">%s</span><span class="evid__what">%s</span>'
                   '<span class="evid__where">%s</span></div>' % (E(a), E(b), E(d)) for a, b, d in c["evidence"])
    aside = "".join("<div><dt>%s</dt><dd>%s</dd></div>" % (E(a), E(b)) for a, b in c["aside"])

    vid_id, vid_title, vid_desc, vid_cap = c["video"]
    if slug == "music-meditation":
        poster = "/assets/img/video-rachmaninoff.jpg"
    elif slug == "luxury-brand-events":
        poster = "/assets/img/video-creston.jpg"
    elif slug == "corporate-events":
        poster = "/assets/img/video-creston.jpg"
    else:
        poster = "/assets/img/video-rachmaninoff.jpg"

    related = "".join('<a href="%s">%s<span class="arrow">&rarr;</span></a>' % (url(lang, s), u["svc"][s]) for s in others)

    return f"""<!DOCTYPE html>
<html lang="{LANG_HTML[lang]}">
<head>
<meta charset="utf-8">
<meta name="naver-site-verification" content="d0d141b1f86071857c2cbe3f3890cc63159cadf2" />
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{E(c['title'])}</title>
<meta name="description" content="{E(c['desc'])}">
<meta name="robots" content="index,follow,max-image-preview:large">
<meta property="og:type" content="article">
<meta property="og:site_name" content="Brandon Jinwoo Choi">
<meta property="og:title" content="{E(c['title'])}">
<meta property="og:description" content="{E(c['desc'])}">
<meta property="og:url" content="{url(lang, slug)}">
<meta property="og:image" content="{SITE}/assets/img/hero-portrait.jpg">
<meta property="og:locale" content="{LANG_LOCALE[lang]}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#ffffff">
{hreflang_block(lang, slug)}
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://cdn.jsdelivr.net" crossorigin>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css">
<link rel="stylesheet" href="/assets/css/style.css?v=20261214a">
{'<link rel="stylesheet" href="/assets/css/jp.css?v=20261214a">' if lang == 'ja' else ''}
{'<link rel="stylesheet" href="/assets/css/zh.css?v=20261214a">' if lang == 'zh' else ''}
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
{nav(lang, slug, current='booking')}

<main id="main">
<section class="phero">
  <div class="shell">
    <nav class="phero__crumb" aria-label="Breadcrumb">
      <a href="{HOME[lang]}">{u['home']}</a><span aria-hidden="true">/</span>
      <a href="{HOME[lang]}{booking}">{u['nav_booking']}</a><span aria-hidden="true">/</span>
      <span>{u['svc'][slug]}</span>
    </nav>
    <div class="phero__grid">
      <div>
        <span class="label"><b>{c['kicker']}</b></span>
        <h1 style="margin-top:16px">{c['h1']}</h1>
        <p class="phero__lead">{E(c['lead'])}</p>
        <div class="phero__cta">
          <a class="btn btn--accent" href="#book">{u['book_btn']}<span class="arrow">&rarr;</span></a>
          <a class="btn btn--ghost" href="/assets/downloads/Brandon-Choi-EPK-2026.pdf" download>{u['nav_epk']}<span class="arrow">&darr;</span></a>
        </div>
      </div>
      <aside class="phero__aside">
        <dl>{aside}</dl>
      </aside>
    </div>
    {svc_row(lang, slug)}
  </div>
</section>

<section class="sect sect--gray">
  <div class="shell">
    <div class="prose prose--wide">
      <p>{E(c['intro'][0])}</p>
      <p>{E(c['intro'][1])}</p>
    </div>
    <div class="who">{who}</div>
  </div>
</section>

<section class="sect" id="formats">
  <div class="shell">
    <div class="shead">
      <div><span class="label"><b>01</b> {u['formats']}</span>
        <h2 class="h2" style="margin-top:14px">{u['formats']}</h2></div>
      <p>{u['formats_note']}</p>
    </div>
    <div class="fmts">{fmts}</div>
  </div>
</section>

<section class="sect sect--gray" id="programme">
  <div class="shell">
    <div class="shead">
      <div><span class="label"><b>02</b> {u['programme']}</span>
        <h2 class="h2" style="margin-top:14px">{u['programme']}</h2></div>
      <p>{u['programme_note']}</p>
    </div>
    <ul class="rep">{prog}</ul>
  </div>
</section>

<section class="sect" id="evidence">
  <div class="shell">
    <div class="shead">
      <div><span class="label"><b>03</b> {u['evidence']}</span>
        <h2 class="h2" style="margin-top:14px">{u['evidence']}</h2></div>
    </div>
    <div class="evid">{evid}</div>
    <p class="evid__note">{u['evidence_note']}</p>
  </div>
</section>

<section class="sect sect--gray" id="video">
  <div class="shell">
    <div class="vid">
      <a class="vid__frame" href="https://www.youtube.com/watch?v={vid_id}" target="_blank" rel="noopener" aria-label="{E(vid_title)}">
        <img src="{poster}" width="1280" height="720" alt="{E(vid_title)}" loading="lazy">
        <span class="vid__play" aria-hidden="true"><span></span></span>
      </a>
      <div class="vid__side">
        <span class="label"><b>04</b> {u['video']}</span>
        <h3 style="margin-top:14px">{E(vid_title)}</h3>
        <p>{E(vid_desc)}</p>
        <p class="vid__cap">{E(vid_cap)}</p>
        <p style="margin-top:14px"><a class="book__epk" href="https://www.youtube.com/@classicsaxophonistbrandonchoi" target="_blank" rel="noopener">{u['video_more']} &nearr;</a></p>
      </div>
    </div>
  </div>
</section>

{faq_block(lang, c['fit'])}

<section class="sect" id="book">
  <div class="shell">
    <div class="book">
      <div class="book__card">
        <h2>{c['cta_title']}</h2>
        <p>{E(c['cta_text'])}</p>
        <a class="btn" href="mailto:admin@mosphere.org?subject={E(u['svc'][slug])}">{u['book_btn']}<span class="arrow">&rarr;</span></a>
      </div>
      <div>
        <dl class="book__dl">
          <div><dt>{u['management']}</dt><dd>(주)모스피어 Mosphere Co., Ltd.</dd></div>
          <div><dt>{u['manager']}</dt><dd>{u['manager_name']}</dd></div>
          <div><dt>{u['email']}</dt><dd><a href="mailto:admin@mosphere.org">admin@mosphere.org</a></dd></div>
          <div><dt>{u['phone']}</dt><dd><a href="tel:+821080687678">+82 10-8068-7678</a></dd></div>
          <div><dt>{u['hours']}</dt><dd>{u['hours_value']}</dd></div>
        </dl>
        <a class="book__epk" href="/assets/downloads/Brandon-Choi-EPK-2026.pdf" download>{u['epk']} &darr;</a>
        <p class="small" style="margin-top:6px">{u['epk_note']}</p>
      </div>
    </div>
    <div style="margin-top:clamp(32px,4vw,52px)">
      <span class="label"><b>&rarr;</b> {u['related']}</span>
      <nav class="svc" style="margin-top:14px">{related}</nav>
    </div>
  </div>
</section>
</main>

{footer(lang)}
<script src="/assets/js/main.js?v=20261128a"></script>
</body>
</html>
"""


# ----------------------------------------------------------------- English home
EN_HOME = {
    "title": "Brandon Jinwoo Choi | Korean Classical Saxophonist",
    "desc": "Brandon Jinwoo Choi is a Korean classical saxophonist — the first Korean classical saxophonist to give a recital at Lincoln Center, soloist with the KBS Symphony, author of The Person Who Continues Quietly. Recitals, concertos, lecture concerts, private concerts and music meditation.",
    "h1": "Classical saxophonist<br>Brandon Jinwoo Choi",
    "lead": "A saxophonist who has widened the place of the classical saxophone — in the concert hall, on record, and in the room where people gather.",
    "profile": [
        "Brandon Jinwoo Choi studied at the Conservatoire de Lyon with Jean-Denis Michat, then earned his Master’s degree and — as the youngest Korean to do so — a Doctor of Musical Arts at the University of Cincinnati College-Conservatory of Music on a full scholarship. His teachers and mentors include Claude Delangle, Arno Bornkamp, Nobuya Sugawa and Jean-Yves Fourmeau.",
        "He gave the world premiere of Susan Botti’s Saxophone Concerto with the University of Cincinnati Wind Orchestra, and became the first Korean classical saxophonist to give a recital at Lincoln Center in New York. He has appeared as soloist with the KBS Symphony Orchestra, the National Symphony Orchestra of Korea, and the Suwon, Incheon, Busan, Gwangju, Changwon, Cheonan, Cheongju and Gwacheon philharmonics, the Gangnam Symphony and the Hankyung Arte Philharmonic.",
        "His 2024 album Beethoven was described by critics as “a journey across the sea of breath”; Rachmaninoff (2023) was made with pianist Ilya Rashkovskiy. Further releases include Saxophone Sonatas, Winter Serenade, The Saxophonist and Dreaming. His concert tour with soprano Sumi Jo and a recital with conductor Han-Na Chang at the Daejeon Grand Festival brought the instrument to a wider public.",
        "In May 2026 he published his first essay collection, The Person Who Continues Quietly. He teaches at the College of Music, Seoul National University, serves as President of the Classical Saxophone Association of Korea, and is founder, Music Director and Conductor of the Brandon Saxophone Orchestra.",
    ],
    "facts": [
        ("Study", "Conservatoire de Lyon (Jean-Denis Michat) · University of Cincinnati, M.M. &amp; D.M.A. (full scholarship)"),
        ("Prizes", "First Prize, Cincinnati Competition · First Prize, Korea Music Association Competition · First Prize, Charleston International Competition"),
        ("Now", "Seoul National University, College of Music · President, Classical Saxophone Association of Korea · Music Director &amp; Conductor, Brandon Saxophone Orchestra"),
        ("Instruments", "Yamaha YAS-875EX · YTS-875EX · YSS-875EXHG · YBS-62 <span class=\"muted\">/ D’Addario Artist</span>"),
    ],
    "programmes": [
        ("Solo recital", "60–75 min · piano", "French repertoire to contemporary works, built for your hall."),
        ("Concerto with orchestra", "20–35 min · orchestra", "Ibert, Glazunov, Creston, Dahl, Molinelli, Botti."),
        ("Talk &amp; book talk", "60–90 min · solo", "The essay, with optional readings and live performance."),
        ("Lecture concert", "40–60 min · music + talk", "Brain, leadership, wellness — music and commentary."),
        ("Masterclass", "90–180 min · group", "Conservatories, gifted programmes, festivals."),
        ("Brandon Saxophone Orchestra &amp; Quartet", "ensemble · quartet", "Galas and festivals with the orchestra he founded and conducts, and the Brandon Quartet with jazz trio."),
        ("Brandon Quartet", "saxophone + jazz trio", "Classical saxophone with piano, double bass and drums. Seoul Arts Center IBK Chamber Hall and Lotte Concert Hall; EP Winter Serenade."),
        ("Breath &amp; meditation concert", "50–60 min · saxophone + handpan", "A guided meditation concert — the audience breathes along."),
        ("Kids classic", "~45 min · all ages", "A saxophone musical for children, with the audience joining in."),
    ],
    "links": [
        ("vip-dinner", "VIP dinners &amp; private concerts", "Twenty to sixty minutes, around the table."),
        ("corporate-events", "Corporate events &amp; client concerts", "Openings, client recitals, concerto appearances."),
        ("luxury-brand-events", "Luxury brand events &amp; launches", "Launches, showrooms, receptions, art fairs."),
        ("lecture-concert", "Talks &amp; lecture concerts", "Breath, recovery, leadership, the brain and music."),
        ("music-meditation", "Music &amp; meditation", "Saxophone and handpan, with guided breathing."),
    ],
    "career": [
        ("Lincoln Center, New York", "Recital — first Korean classical saxophonist"),
        ("University of Cincinnati Wind Orchestra", "World premiere — Susan Botti, Saxophone Concerto"),
        ("KBS Symphony Orchestra", "Soloist, Seoul Arts Center"),
        ("National Symphony Orchestra of Korea", "Milhaud, Scaramouche"),
        ("Seoul Arts Center · Lotte Concert Hall", "Recitals, concertos and galas"),
        ("Sumi Jo · Han-Na Chang", "Concert tour and festival recital"),
    ],
}


def en_home():
    u = UI["en"]
    c = EN_HOME
    home = "/en/"
    facts = "".join("<div><dt>%s</dt><dd>%s</dd></div>" % (a, b) for a, b in c["facts"])
    progs = "".join(
        '<article class="fmt"><div class="fmt__top"><span class="fmt__no">%02d</span><span class="fmt__time">%s</span></div>'
        '<h3>%s</h3><p>%s</p></article>' % (i, E(t), n, d)
        for i, (n, t, d) in enumerate(c["programmes"], start=1))
    links = "".join(
        '<a class="fmt" href="/en/%s/" style="text-decoration:none"><div class="fmt__top"><span class="fmt__no">&rarr;</span></div>'
        '<h3>%s</h3><p>%s</p></a>' % (s, n, d) for s, n, d in c["links"])
    career = "".join('<div class="evid__row"><span class="evid__when">&middot;</span><span class="evid__what">%s</span>'
                     '<span class="evid__where">%s</span></div>' % (a, b) for a, b in c["career"])
    ld = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "Person", "@id": PERSON_ID,
                "name": "Brandon Jinwoo Choi", "alternateName": ["브랜든 최", "Brandon Choi"],
                "jobTitle": "Classical Saxophonist", "url": home, "image": SITE + "/assets/img/hero-portrait.jpg",
                "email": "admin@mosphere.org",
                "worksFor": {"@id": ORG_ID},
                "alumniOf": [
                    {"@type": "CollegeOrUniversity", "name": "Conservatoire de Lyon"},
                    {"@type": "CollegeOrUniversity", "name": "University of Cincinnati College-Conservatory of Music"}],
                "sameAs": ["https://www.youtube.com/@classicsaxophonistbrandonchoi",
                           "https://www.instagram.com/brandonjinwoochoi/",
                           "https://music.apple.com/us/artist/brandon-choi/560047841",
                           "https://www.daddario.com/pages/artists/brandon-choi"],
                "performerIn": [{"@type": "Event", "name": "Recital at Lincoln Center", "location":
                                 {"@type": "Place", "name": "Lincoln Center", "address": "New York, USA"}}],
            },
            {"@type": "Organization", "@id": ORG_ID, "name": "Mosphere Co., Ltd.",
             "url": "https://mosphere.org/", "email": "admin@mosphere.org",
             "telephone": "+82-10-8068-7678", "address": {"@type": "PostalAddress", "addressCountry": "KR"}},
            {"@type": "Book", "name": "The Person Who Continues Quietly", "alternateName": "조용히 계속하는 사람",
             "author": {"@id": PERSON_ID}, "inLanguage": "ko", "datePublished": "2026-05",
             "publisher": {"@type": "Organization", "name": "Feelm"}, "isbn": "9791124468173"},
            {"@type": "WebPage", "@id": home + "#webpage", "url": home, "name": c["title"],
             "inLanguage": "en", "about": {"@id": PERSON_ID}},
        ],
    }
    faq = "".join(
        '<details%s><summary><span class="q-no">%02d</span><span>%s</span><span class="q-chev" aria-hidden="true"></span></summary>'
        '<div class="a"><p>%s</p></div></details>' % (" open" if i == 1 else "", i, E(q), E(a.replace("{fit}", "Corporate, private, brand and wellness bookings are all built to the occasion.")))
        for i, (q, a) in enumerate(FAQ["en"], start=1))
    ld_faq = {"@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer",
         "text": a.replace("{fit}", "Corporate, private, brand and wellness bookings are all built to the occasion.")}}
        for q, a in FAQ["en"]]}
    ld["@graph"].append(ld_faq)

    hre = "\n".join(['<link rel="alternate" hreflang="ko" href="%s/">' % SITE,
                     '<link rel="alternate" hreflang="en" href="%s/en/">' % SITE,
                     '<link rel="alternate" hreflang="ja" href="%s/jp/">' % SITE,
                     '<link rel="alternate" hreflang="zh-Hans" href="%s/zh/">' % SITE,
                     '<link rel="alternate" hreflang="x-default" href="%s/">' % SITE,
                     '<link rel="canonical" href="%s/en/">' % SITE])

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="naver-site-verification" content="d0d141b1f86071857c2cbe3f3890cc63159cadf2" />
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{c['title']}</title>
<meta name="description" content="{E(c['desc'])}">
<meta name="robots" content="index,follow,max-image-preview:large">
<meta property="og:type" content="profile">
<meta property="og:site_name" content="Brandon Jinwoo Choi">
<meta property="og:title" content="{c['title']}">
<meta property="og:description" content="{E(c['desc'])}">
<meta property="og:url" content="{SITE}/en/">
<meta property="og:image" content="{SITE}/assets/img/hero-portrait.jpg">
<meta property="og:locale" content="en_US">
<meta property="og:locale:alternate" content="ko_KR">
<meta property="og:locale:alternate" content="ja_JP">
<meta property="og:locale:alternate" content="zh_CN">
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
{nav('en', None, current=None)}

<main id="main">
<section class="phero">
  <div class="shell">
    <div class="phero__grid">
      <div>
        <span class="label"><b>BRANDON JINWOO CHOI</b> — Classical Saxophonist</span>
        <h1 style="margin-top:16px">{c['h1']}</h1>
        <p class="phero__lead">{E(c['lead'])}</p>
        <div class="phero__cta">
          <a class="btn btn--accent" href="#contact">Booking enquiry<span class="arrow">&rarr;</span></a>
          <a class="btn btn--ghost" href="#programmes">Programmes</a>
          <a class="btn btn--ghost" href="/assets/downloads/Brandon-Choi-EPK-2026.pdf" download>EPK (PDF)<span class="arrow">&darr;</span></a>
        </div>
      </div>
      <aside class="phero__aside">
        <dl>
          <div><dt>Based in</dt><dd>Seoul, Korea (GMT+9)</dd></div>
          <div><dt>Representation</dt><dd>Mosphere Co., Ltd.</dd></div>
          <div><dt>Availability</dt><dd>Korea · worldwide</dd></div>
          <div><dt>Languages</dt><dd>Korean, English</dd></div>
        </dl>
      </aside>
    </div>
  </div>
</section>

<section class="sect sect--gray" id="profile">
  <div class="shell">
    <div class="shead">
      <div><span class="label"><b>01</b> Profile</span>
        <h2 class="h2" style="margin-top:14px">An artist shaping the place<br>of the classical saxophone.</h2></div>
      <p>The short version, and the record behind it. Full biography and repertoire in the EPK.</p>
    </div>
    <div class="prose prose--wide" style="max-width:78ch">
      {''.join('<p>%s</p>' % E(p) for p in c['profile'])}
    </div>
    <dl class="book__dl" style="margin-top:clamp(24px,3vw,36px);max-width:900px">{facts}</dl>
    <div class="evid" style="margin-top:clamp(24px,3vw,36px);max-width:900px">{career}</div>
  </div>
</section>

<section class="sect" id="programmes">
  <div class="shell">
    <div class="shead">
      <div><span class="label"><b>02</b> Programmes</span>
        <h2 class="h2" style="margin-top:14px">What can be booked</h2></div>
      <p>Send the date and the venue — a programme is proposed within 24 hours.</p>
    </div>
    <div class="fmts">{progs}</div>
    <div style="margin-top:clamp(28px,3.4vw,44px)">
      <span class="label"><b>&rarr;</b> Event formats</span>
      <div class="fmts" style="margin-top:14px">{links}</div>
    </div>
  </div>
</section>

<section class="sect sect--gray" id="video">
  <div class="shell">
    <div class="vid">
      <a class="vid__frame" href="https://www.youtube.com/watch?v=Kml0a2U7LeI" target="_blank" rel="noopener" aria-label="Rachmaninoff Cello Sonata, live at Seoul Arts Center">
        <img src="/assets/img/video-rachmaninoff.jpg" width="1280" height="720" alt="Brandon Choi performing Rachmaninoff at the Seoul Arts Center" loading="lazy">
        <span class="vid__play" aria-hidden="true"><span></span></span>
      </a>
      <div class="vid__side">
        <span class="label"><b>03</b> On stage</span>
        <h3 style="margin-top:14px">Rachmaninoff — Cello Sonata, Op. 19</h3>
        <p>Live at the Seoul Arts Center IBK Hall with pianist Ilya Rashkovskiy. Seven complete concerto performances with Korean orchestras are also on the channel.</p>
        <p style="margin-top:14px"><a class="book__epk" href="https://www.youtube.com/@classicsaxophonistbrandonchoi" target="_blank" rel="noopener">Full performances on YouTube &nearr;</a></p>
      </div>
    </div>
  </div>
</section>

<section class="sect" id="faq">
  <div class="shell">
    <div class="shead">
      <div><span class="label"><b>FAQ</b> Booking</span>
        <h2 class="h2" style="margin-top:14px">Frequently asked</h2></div>
      <p>Fourteen questions, answered the way the office answers them.</p>
    </div>
    <div class="faq">{faq}</div>
  </div>
</section>

<section class="sect sect--gray" id="epk">
  <div class="shell">
    <div class="book">
      <div>
        <span class="label"><b>04</b> Press kit</span>
        <h2 class="h2" style="margin-top:14px">EPK &amp; press photographs</h2>
        <p style="margin-top:12px;color:var(--muted);max-width:44ch">Biography, repertoire, discography, press, photographs and stage plot — one PDF, ready to forward.</p>
        <a class="btn btn--accent" style="margin-top:20px" href="/assets/downloads/Brandon-Choi-EPK-2026.pdf" download>Download EPK (PDF)<span class="arrow">&darr;</span></a>
        <p class="small" style="margin-top:12px">Photography © YEONINSA, © Keunho Jung. Please credit the photographers.</p>
      </div>
      <div id="contact">
        <span class="label"><b>05</b> Contact</span>
        <h2 class="h2" style="margin-top:14px">Booking enquiry</h2>
        <dl class="book__dl" style="margin-top:16px">
          <div><dt>Management</dt><dd>Mosphere Co., Ltd.</dd></div>
          <div><dt>Contact</dt><dd>Jian Seo, Manager</dd></div>
          <div><dt>E-mail</dt><dd><a href="mailto:admin@mosphere.org">admin@mosphere.org</a></dd></div>
          <div><dt>Phone</dt><dd><a href="tel:+821080687678">+82 10-8068-7678</a></dd></div>
          <div><dt>Hours</dt><dd>Mon–Fri, 09:00–18:00 KST</dd></div>
        </dl>
        <p class="small" style="margin-top:12px">Concerts, talks, interviews, masterclasses. You hear back within 24 hours.</p>
      </div>
    </div>
  </div>
</section>
</main>

{footer('en')}
<script src="/assets/js/main.js?v=20261128a"></script>
</body>
</html>
"""


def write(path, html):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(html)
    return os.path.relpath(full, ROOT)


def main():
    made = []
    for lang in LANGS:
        for slug in SLUGS:
            path = (PREFIX[lang].strip("/") + "/" if PREFIX[lang] else "") + slug + "/index.html"
            made.append(write(path, service_page(lang, slug)))
    made.append(write("en/index.html", en_home()))
    for m in made:
        print(m)


if __name__ == "__main__":
    main()
