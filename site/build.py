"""Build radar.kymopsis.com (static, multilingual) into site/public/.

Sources: site/src/<lang>/<page>.md (English is the reference; a page missing in a language falls back to English
with a note). Also copies the web app (../esp32-flasher-test/main/app.html -> public/app/), its language packs and
the logo, so the hosted app works over USB (Web Serial). No vendor or chip names belong in these sources.
Layout: / = English overview in the guide layout (redirects to the visitor's language: a manual pick saved in
localStorage first, then the browser language), /<lang>/<page>.html = guides, /app/ = web app, /level/ = 80 GHz
level sensor browser tool (site/level, standalone page with its own i18n/ packs).
Also writes robots.txt, sitemap.xml (hreflang alternates), llms.txt and JSON-LD (WebSite on the overview, TechArticle on
guides, SoftwareApplication on /app/ and /level/; the publisher @id is the store's Organization).

usage: python site/build.py
"""
import html
import json
import re
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC, OUT = HERE / "src", HERE / "public"
APP = next(p for p in (HERE.parent / "esp32-flasher-test" / "main", HERE.parent / "firmware" / "main") if p.exists())
LOGO = HERE.parent / "pc-gui" / "assets" / "kymopsis-logo-artistic-v4-light.svg"
LANGS = {"en": "English", "zh-CN": "简体中文", "zh-TW": "繁體中文", "ja": "日本語", "ko": "한국어", "de": "Deutsch",
         "fr": "Français", "es": "Español", "pt": "Português", "it": "Italiano", "ru": "Русский"}
ORDER = ["index", "level-sensor", "level-tool", "getting-started", "usb", "wifi", "hotspot", "home-assistant", "esphome",
         "raw-data", "json-api", "devkit-flashing", "downloads", "faq"]
SECTION = {"Level sensor": "sec.level", "Start": "sec.base"}   # product heading shown above the first group of each product
SITE = "https://radar.kymopsis.com"
STORE = "https://kymopsis.com"
PRODUCT = {"level": "/product/80-ghz-radar-level-sensor-development-kit/",
           "base": "/product/60ghz-ceiling-presence-radar-development-kit/"}


def store(path, medium, campaign):
    """Link back to the store; utm_source=radar-tool so store analytics can count tool-site visits."""
    return f"{STORE}{path}?utm_source=radar-tool&amp;utm_medium={medium}&amp;utm_campaign={campaign}"
UI = json.loads((HERE / "ui.json").read_text(encoding="utf-8"))   # site chrome strings (en, zh-CN)
for _p in SRC.glob("*/_ui.json"):                                  # per-language overrides from translators
    UI.setdefault(_p.parent.name, {}).update(json.loads(_p.read_text(encoding="utf-8")))


def inline(s):
    s = html.escape(s, quote=False)
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    s = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", s)

    def link(m):
        t, u = m.group(1), m.group(2)
        if not re.match(r"^[a-z]+:|^/|^#", u):
            u = "/app/" if u.startswith("app") else u + ".html"
        return f'<a href="{u}">{t}</a>'
    return re.sub(r"\[([^\]]+)\]\(([^)]+)\)", link, s)


def cards(lines):
    out = ['<div class="cards">']
    for l in lines:
        t, d, u = [x.strip() for x in l.lstrip("- ").split("|")]
        u = u if re.match(r"^[a-z]+:|^/", u) else u + ".html"
        out.append(f'<a class="card" href="{u}"><b>{inline(t.strip("*"))}</b><span>{inline(d)}</span></a>')
    return "\n".join(out + ["</div>"])


def md(text):
    """Small Markdown subset: headings, paragraphs, lists, tables, code, quotes, [[cards]], [[diagram]]."""
    lines, out, i = text.split("\n"), [], 0
    while i < len(lines):
        l = lines[i]
        if not l.strip():
            i += 1
        elif l.startswith("```"):
            j = i + 1
            while not lines[j].startswith("```"):
                j += 1
            out.append("<pre><code>" + html.escape("\n".join(lines[i + 1:j])) + "</code></pre>")
            i = j + 1
        elif l.strip() == "[[cards]]":
            j = lines.index("[[/cards]]", i)
            out.append(cards([x for x in lines[i + 1:j] if x.strip()]))
            i = j + 1
        elif l.strip() in ("[[diagram]]", "[[wiring]]"):
            out.append((HERE / ("diagram.svg" if "diagram" in l else "wiring.svg")).read_text(encoding="utf-8"))
            i += 1
        elif m := re.match(r"^!\[([^\]]*)\]\((img/[\w.-]+)\)$", l.strip()):
            try:
                from PIL import Image
                w, h = Image.open(HERE / m.group(2)).size
                wh = f' width="{w}" height="{h}"'
            except ImportError:
                wh = ""
            cap = inline(m.group(1))
            out.append(f'<figure><img src="../{m.group(2)}" alt="{html.escape(m.group(1))}"{wh} loading="lazy" decoding="async">'
                       f'<figcaption>{cap}</figcaption></figure>')
            i += 1
        elif m := re.match(r"^(#{1,3}) (.*)", l):
            n = len(m.group(1))
            slug = re.sub(r"[^\w]+", "-", m.group(2).lower()).strip("-")
            out.append(f'<h{n} id="{slug}">{inline(m.group(2))}</h{n}>')
            i += 1
        elif l.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                rows.append([c.strip() for c in lines[i].strip("|").split("|")])
                i += 1
            h, body = rows[0], [r for r in rows[2:]]
            out.append('<div class="tw"><table><thead><tr>' + "".join(f"<th>{inline(c)}</th>" for c in h) + "</tr></thead><tbody>" +
                       "".join("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>" for r in body) + "</tbody></table></div>")
        elif l.startswith("> "):
            out.append(f'<p class="note">{inline(l[2:])}</p>')
            i += 1
        elif re.match(r"^(- |\d+\. )", l):
            tag = "ol" if l[0].isdigit() else "ul"
            items = []
            while i < len(lines) and (re.match(r"^(- |\d+\. )", lines[i]) or (lines[i].startswith("   ") and items)):
                if re.match(r"^(- |\d+\. )", lines[i]):
                    items.append(re.sub(r"^(- |\d+\. )", "", lines[i]))
                else:
                    items[-1] += " " + lines[i].strip()
                i += 1
            out.append(f"<{tag}>" + "".join(f"<li>{inline(x)}</li>" for x in items) + f"</{tag}>")
        else:
            para = []
            while i < len(lines) and lines[i].strip() and not re.match(r"^(#|\||- |\d+\. |```|> |\[\[)", lines[i]):
                para.append(lines[i].strip())
                i += 1
            out.append(f"<p>{inline(' '.join(para))}</p>")
    return "\n".join(out)


def front(text):
    meta = {}
    if text.startswith("---"):
        head, text = text[3:].split("\n---", 1)
        for l in head.strip().splitlines():
            k, v = l.split(":", 1)
            meta[k.strip()] = v.strip()
    return meta, text.lstrip("\n")


def load(lang, page):
    p = SRC / lang / f"{page}.md"
    fb = not p.exists()
    meta, body = front((SRC / "en" / f"{page}.md" if fb else p).read_text(encoding="utf-8"))
    return meta, body, fb


def page_html(lang, page, langs_built, root=False):
    """root=True renders the English overview for the site root (/): same page, <base href="/en/">, plus a
    redirect to the visitor's language (manual pick saved in localStorage first, then the browser/device language)."""
    u = {**UI["en"], **UI.get(lang, {})}
    meta, body, fb = load(lang, page)
    groups = {}
    for pg in ORDER[1:]:
        m, _, _ = load(lang, pg)
        groups.setdefault(m.get("group", ""), []).append((pg, m.get("nav", pg)))
    nav = ""
    for g, items in groups.items():
        if g in SECTION:
            nav += f'<div class="ps">{html.escape(u[SECTION[g]])}</div>'
        head = "" if g == "Level sensor" else f'<div class="nh">{html.escape(u.get("group." + g, g))}</div>'   # one-group section
        nav += (f'<div class="ng">{head}' +
                "".join(f'<a href="{p}.html"{" class=on" if p == page else ""}>{html.escape(n)}</a>' for p, n in items) + "</div>")
    opts = "".join(f'<option value="{c}"{" selected" if c == lang else ""}>{LANGS[c]}</option>' for c in langs_built)
    note = f'<p class="note">{html.escape(u["fallback"])}</p>' if fb and lang != "en" else ""
    href = lambda c: f"{SITE}/" if page == "index" and c == "en" else f"{SITE}/{c}/{page}.html"
    alts = "".join(f'<link rel="alternate" hreflang="{c}" href="{href(c)}">' for c in langs_built)
    alts += f'<link rel="alternate" hreflang="x-default" href="{href("en")}">' if page == "index" else ""
    base = '<base href="/en/">' if root else ""
    redirect = ROOT_REDIRECT % json.dumps(langs_built) if root else ""
    desc = html.escape(meta.get("description", u["desc"]))
    kind = "level" if meta.get("group") == "Level sensor" else ("base" if page != "index" else "")
    buy = (f'<div class="buy"><div><b>{html.escape(u["buy." + kind])}</b><span>{html.escape(u["buy.text"])}</span></div>'
           f'<a class="btn pri" href="{store(PRODUCT[kind], "cta", page)}">{html.escape(u["buy.cta"])} ↗</a></div>') if kind else ""
    title = meta.get("title", "Radar Base")
    pub = {"@type": "Organization", "@id": f"{STORE}/#organization", "name": "Kymopsis", "url": STORE}
    web = {"@type": "WebSite", "@id": f"{SITE}/#website", "url": f"{SITE}/", "name": "Kymopsis radar guides and browser tools",
           "publisher": pub}
    if page == "index":
        ld = {"@context": "https://schema.org", **web, "description": meta.get("description", u["desc"]), "inLanguage": lang}
    else:
        ld = {"@context": "https://schema.org", "@type": "TechArticle", "headline": title, "description": meta.get("description", u["desc"]),
              "url": href(lang), "mainEntityOfPage": href(lang), "inLanguage": lang, "author": pub, "publisher": pub,
              "isPartOf": {"@id": f"{SITE}/#website"}}
    jsonld = '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False).replace("</", "<\\/") + "</script>"
    tnav = (f'<nav class="tnav"><a class="on" href="index.html">{html.escape(u["nav.guides"])}</a>'
            f'<a href="/app/">{html.escape(u["nav.app"])}</a><a href="/level/">{html.escape(u["nav.level"])}</a></nav>')
    return f"""<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
{base}{redirect}<title>{html.escape(meta.get('title', 'Radar Base'))} · Kymopsis</title>
<meta name="description" content="{desc}"><link rel="canonical" href="{href(lang)}">
<link rel="icon" href="../favicon.png"><link rel="stylesheet" href="../site.css">
{alts}
{jsonld}
</head><body>
<header class="top"><div class="in"><div class="brand"><a class="brand-home" href="{store("/", "logo", page)}" title="Kymopsis.com"><img src="../logo.svg" alt="Kymopsis"></a><a class="brand-sub" href="index.html"><span>{html.escape(u['brand'])}</span></a></div>
{tnav}<div class="sp"></div><a class="btn shop" href="{store("/", "header", page)}">{html.escape(u["shop"])} ↗</a>
<select class="lang" aria-label="Language" onchange="try{{localStorage.setItem('kym.lang',this.value)}}catch(e){{}}location.href='../'+this.value+'/{page}.html'">{opts}</select></div></header>
<div class="wrap"><button class="tocbtn" type="button" onclick="document.body.classList.toggle('tocopen')">{html.escape(u['contents'])}</button>
<nav class="side"><a href="index.html"{' class=on' if page == 'index' else ''}>{html.escape(u['overview'])}</a>{nav}</nav>
<main>{note}{md(body)}{buy}</main></div>
<footer><span>© Kymopsis</span><span>{html.escape(u['no_cloud'])}</span><a href="{store("/", "footer", page)}">{html.escape(u['shop'])}: kymopsis.com</a><a href="{store("/tools/", "footer", page)}#radar-tools">{html.escape(u['f.calc'])}</a><a href="{store("/blog/", "footer", page)}">{html.escape(u['f.blog'])}</a><a href="{store("/contact/", "footer", page)}">{html.escape(u['f.contact'])}</a><a href="{store("/b2b/", "footer", page)}">B2B</a></footer>
</body></html>"""


def software(name, path, desc):
    """SoftwareApplication JSON-LD for a browser tool page; the publisher @id is the store's Organization."""
    ld = {"@context": "https://schema.org", "@type": "SoftwareApplication", "name": name, "url": f"{SITE}{path}", "description": desc,
          "applicationCategory": "DeveloperApplication", "operatingSystem": "Chrome or Edge (Web Serial)",
          "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
          "publisher": {"@type": "Organization", "@id": f"{STORE}/#organization", "name": "Kymopsis", "url": STORE},
          "isPartOf": {"@id": f"{SITE}/#website"}}
    return '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False).replace("</", "<\\/") + "</script>"


APP_LD = software("Kymopsis Radar Base web app", "/app/",
                  "Web app for the Kymopsis 60 GHz Radar Base over USB (Web Serial): live presence, gesture and breathing data, "
                  "firmware install and settings. Runs in the browser, no cloud.")
LEVEL_LD = software("Kymopsis 80 GHz radar level sensor browser tool", "/level/",
                    "Read and configure the Kymopsis 80 GHz radar level sensor in Chrome or Edge over USB: UART for the radar board, "
                    "RS-485 Modbus RTU for the 60 m complete unit. No install.")


def discovery(built):
    """robots.txt, sitemap.xml (with hreflang alternates) and llms.txt for the site root."""
    href = lambda c, page: f"{SITE}/" if page == "index" and c == "en" else f"{SITE}/{c}/{page}.html"
    rows = []
    for page in ORDER:
        alts = "".join(f'<xhtml:link rel="alternate" hreflang="{c}" href="{href(c, page)}"/>' for c in built)
        rows += [f"<url><loc>{href(c, page)}</loc>{alts}</url>" for c in built]
    rows += [f"<url><loc>{SITE}/app/</loc></url>", f"<url><loc>{SITE}/level/</loc></url>"]
    (OUT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
                                     'xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + "\n".join(rows) + "\n</urlset>\n", encoding="utf-8")
    (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n", encoding="utf-8")
    m, _, _ = load("en", "index")
    out = ["# Kymopsis radar guides and browser tools", "", "> " + m.get("description", UI["en"]["desc"]) +
           " This site belongs to Kymopsis (" + STORE + "), which sells the kits.", "",
           "## Browser tools",
           f"- [Radar Base web app]({SITE}/app/): live presence, gesture and breathing data from the 60 GHz Radar Base over USB, firmware install and settings.",
           f"- [80 GHz radar level sensor tool]({SITE}/level/): read and configure the level sensor over USB (UART or RS-485 Modbus RTU).", "",
           "## Guides (English)"]
    for page in ORDER[1:]:
        pm, _, _ = load("en", page)
        out.append(f"- [{pm.get('title', page)}]({href('en', page)})" + (f": {pm['description']}" if pm.get("description") else ""))
    out += ["", "## Languages", "Every guide is also published in: " + ", ".join(f"{LANGS[c]} ({SITE}/{c}/index.html)" for c in built if c != "en") + ".", "",
            "## Products and related pages",
            f"- [80 GHz radar level sensor development kit]({STORE}{PRODUCT['level']})",
            f"- [60 GHz ceiling presence radar development kit]({STORE}{PRODUCT['base']})",
            f"- [Free RF and radar calculators]({STORE}/tools/)",
            f"- [Kymopsis llms.txt]({STORE}/llms.txt)",
            "- The kits are development kits for engineering and laboratory use, not certified consumer devices and not medical devices.", ""]
    (OUT / "llms.txt").write_text("\n".join(out), encoding="utf-8")


ROOT_REDIRECT = """<script>(function(){var L=%s,s=null;try{s=localStorage.getItem('kym.lang')}catch(e){}
function pick(){if(s&&L.indexOf(s)>=0)return s;var ls=navigator.languages||[navigator.language];
for(var i=0;i<ls.length;i++){var l=ls[i]||'';if(/^zh/i.test(l))return /^zh-(TW|HK|MO|Hant)/i.test(l)?'zh-TW':'zh-CN';
if(L.indexOf(l)>=0)return l;if(L.indexOf(l.split('-')[0])>=0)return l.split('-')[0]}return 'en'}
var t=pick();if(t!=='en'&&L.indexOf(t)>=0)location.replace('/'+t+'/index.html'+location.search+location.hash)})()</script>
"""


def main():
    if OUT.exists():   # delete old files but keep folders (Windows may hold an open folder)
        for f in sorted(OUT.rglob("*"), reverse=True):
            if f.is_file():
                f.unlink()
            else:
                try:
                    f.rmdir()
                except OSError:
                    pass
    OUT.mkdir(exist_ok=True)
    built = [c for c in LANGS if (SRC / c).exists()]
    for lang in built:
        (OUT / lang).mkdir(exist_ok=True)
        for page in ORDER:
            (OUT / lang / f"{page}.html").write_text(page_html(lang, page, built), encoding="utf-8")
    # site root: the English overview in the guide layout, redirecting to the visitor's language
    (OUT / "index.html").write_text(page_html("en", "index", built, root=True), encoding="utf-8")
    # the web app lives at /app/ (hosted mode: USB, install firmware, open on my network)
    app = (APP / "app.html").read_text(encoding="utf-8")
    head = ('<link rel="icon" href="/favicon.png"><meta name="description" content="Kymopsis 60 GHz Radar Base: '
            'web app over USB, open firmware, Home Assistant, ESPHome and JSON guides. No cloud.">'
            '<link rel="canonical" href="https://radar.kymopsis.com/app/">' + APP_LD)
    app = app.replace("</title>", "</title>" + head, 1) if "</title>" in app else app.replace("<head>", "<head>" + head, 1)
    # hosted copy only: the logo goes to the store, the subtitle to the guides (the firmware app.html is unchanged)
    app = app.replace('<a class="brand" id="brand" href="/" onclick="if(!HOSTED){go(\'home\');return false}"><img src="/logo.svg" alt="Kymopsis"><span id="brandt">Radar Base</span></a>',
                      '<div class="brand"><a class="brand-home" href="' + store("/", "logo", "app") + '" title="Kymopsis.com"><img src="/logo.svg" alt="Kymopsis"></a>'
                      '<a class="brand-sub" id="brand" href="/" onclick="if(!HOSTED){go(\'home\');return false}"><span id="brandt">Radar Base</span></a></div>', 1)
    app = app.replace("</head>", "<style>.brand a{display:flex;align-items:center;color:inherit;text-decoration:none}.brand a:hover{text-decoration:none}</style></head>", 1)
    (OUT / "app").mkdir(exist_ok=True)
    (OUT / "app" / "index.html").write_text(app, encoding="utf-8")
    shutil.copy(HERE / "site.css", OUT / "site.css")
    shutil.copy(LOGO, OUT / "logo.svg")
    shutil.copy(HERE.parent / "pc-gui" / "assets" / "kymopsis-mark-favicon-192.png", OUT / "favicon.png")
    shutil.copytree(HERE / "img", OUT / "img", dirs_exist_ok=True)       # guide photos and 3D renders
    shutil.copytree(HERE / "level", OUT / "level", dirs_exist_ok=True)   # 80 GHz level sensor browser tool (standalone page)
    lvl = OUT / "level" / "index.html"
    lvl.write_text(lvl.read_text(encoding="utf-8").replace("</head>", LEVEL_LD + "</head>", 1), encoding="utf-8")
    shutil.copytree(APP / "i18n", OUT / "i18n", dirs_exist_ok=True)
    discovery(built)
    (OUT / "CNAME").write_text("radar.kymopsis.com\n", encoding="utf-8")
    (OUT / ".nojekyll").write_text("", encoding="utf-8")
    n = sum(1 for _ in OUT.rglob("*.html"))
    print(f"built {n} pages for {built} into {OUT}")


if __name__ == "__main__":
    main()
