# -*- coding: utf-8 -*-
"""Regenerate robots.txt and sitemap.xml for brandonjinwoochoi.com.

    python3 tools/build_sitemap.py
"""
import os

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
SITE = "https://www.brandonjinwoochoi.com"
LASTMOD = "2026-12-14"

SERVICES = ["vip-dinner", "corporate-events", "luxury-brand-events", "lecture-concert", "music-meditation"]
# GEO pages kept in the index and sitemap, but de-emphasised below the artist pages
# so brand-search sitelinks lead with recitals, concertos, albums, lectures, meditation.
LOW_PRIORITY = {"vip-dinner", "corporate-events", "luxury-brand-events"}
ARTICLES = ["what-is-classical-saxophone", "saxophone-concerto-repertoire", "rachmaninoff-on-saxophone",
            "programming-for-events", "booking-a-classical-saxophonist"]

# (path, priority, changefreq, translation group)
PAGES = [
    ("/", "1.0", "weekly", "home"),
    ("/en/", "0.95", "weekly", "home"),
    ("/jp/", "0.85", "weekly", "home"),
    ("/zh/", "0.85", "weekly", "home"),
    ("/epk.html", "0.7", "monthly", None),
    ("/zh/epk.html", "0.6", "monthly", None),
    ("/insights/", "0.8", "weekly", "ark"),
    ("/en/insights/", "0.75", "weekly", "ark"),
]
for s in SERVICES:
    if s in LOW_PRIORITY:
        PAGES += [("/%s/" % s, "0.3", "monthly", s),
                  ("/en/%s/" % s, "0.3", "monthly", s),
                  ("/jp/%s/" % s, "0.3", "monthly", s),
                  ("/zh/%s/" % s, "0.3", "monthly", s)]
    else:
        PAGES += [("/%s/" % s, "0.9", "monthly", s),
                  ("/en/%s/" % s, "0.8", "monthly", s),
                  ("/jp/%s/" % s, "0.65", "monthly", s),
                  ("/zh/%s/" % s, "0.65", "monthly", s)]
for a in ARTICLES:
    PAGES += [("/insights/%s/" % a, "0.7", "monthly", a),
              ("/en/insights/%s/" % a, "0.65", "monthly", a)]


def alts(group):
    if not group:
        return ""
    hreflang = {"ko": "/", "en": "/en/", "ja": "/jp/", "zh": "/zh/"}
    out = []
    if group == "home":
        paths = hreflang
    elif group == "ark":
        paths = {"ko": "/insights/", "en": "/en/insights/"}
    else:
        paths = {"ko": "/%s/" % group, "en": "/en/%s/" % group,
                 "ja": "/jp/%s/" % group, "zh": "/zh/%s/" % group}
    code = {"ko": "ko", "en": "en", "ja": "ja", "zh": "zh-Hans"}
    for k, p in paths.items():
        out.append('    <xhtml:link rel="alternate" hreflang="%s" href="%s%s"/>' % (code[k], SITE, p))
    out.append('    <xhtml:link rel="alternate" hreflang="x-default" href="%s%s"/>' % (SITE, paths["ko"]))
    return "\n".join(out) + "\n"


def main():
    rows = []
    for path, pri, freq, group in PAGES:
        block = ['  <url>', '    <loc>%s%s</loc>' % (SITE, path), '    <lastmod>%s</lastmod>' % LASTMOD,
                 '    <changefreq>%s</changefreq>' % freq, '    <priority>%s</priority>' % pri]
        a = alts(group)
        if a:
            block.append(a.rstrip("\n"))
        block.append('  </url>')
        rows.append("\n".join(block))
    xml = ('<?xml version="1.0" encoding="UTF-8"?>\n'
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
           'xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + "\n".join(rows) + "\n</urlset>\n")
    with open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write(xml)

    robots = """# brandonjinwoochoi.com — search and AI answer engines
User-agent: *
Allow: /

User-agent: Googlebot
Allow: /

User-agent: Bingbot
Allow: /

User-agent: Yeti
Allow: /

User-agent: OAI-SearchBot
Allow: /

User-agent: ChatGPT-User
Allow: /

User-agent: GPTBot
Allow: /

User-agent: PerplexityBot
Allow: /

User-agent: ClaudeBot
Allow: /

User-agent: Claude-SearchBot
Allow: /

Sitemap: https://www.brandonjinwoochoi.com/sitemap.xml
"""
    with open(os.path.join(ROOT, "robots.txt"), "w", encoding="utf-8") as f:
        f.write(robots)
    print("sitemap.xml: %d urls\nrobots.txt written" % len(PAGES))


if __name__ == "__main__":
    main()
