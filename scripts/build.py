# -*- coding: utf-8 -*-
"""Generate the static site from scripts/site_data.py.

    python3 scripts/build.py

Writes index.html, pub/index.html, publications/index.html (redirect), cv/index.html.
The repo has a .nojekyll file, so GitHub Pages serves these files as-is.
"""
import html
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import site_data as D  # noqa: E402
from _logos import LOGOS  # noqa: E402

esc = html.escape
import time
VER = str(int(time.time()))
ME = "Yifan Jiang"

ICONS = {
    "mail": '<path d="M2 5.5A2.5 2.5 0 0 1 4.5 3h15A2.5 2.5 0 0 1 22 5.5v13a2.5 2.5 0 0 1-2.5 2.5h-15A2.5 2.5 0 0 1 2 18.5v-13Zm2.3-.5 7.7 6.2L19.7 5H4.3ZM20 6.8l-7.4 6a1 1 0 0 1-1.2 0L4 6.8v11.7c0 .3.2.5.5.5h15c.3 0 .5-.2.5-.5V6.8Z"/>',
    "scholar": '<path d="M12 3 1 9l11 6 9-4.9V17h2V9L12 3Zm-6.8 9.9V16c0 2.2 3 4 6.8 4s6.8-1.8 6.8-4v-3.1L12 16.6l-6.8-3.7Z"/>',
    "github": '<path d="M12 1.5a10.5 10.5 0 0 0-3.3 20.5c.5.1.7-.2.7-.5v-1.8c-2.9.6-3.5-1.3-3.5-1.3-.5-1.2-1.2-1.6-1.2-1.6-1-.7.1-.6.1-.6 1 .1 1.6 1.1 1.6 1.1.9 1.6 2.5 1.1 3.1.9.1-.7.4-1.1.7-1.4-2.3-.3-4.8-1.2-4.8-5.2 0-1.1.4-2.1 1.1-2.8-.1-.3-.5-1.4.1-2.8 0 0 .9-.3 2.9 1.1a10 10 0 0 1 5.3 0c2-1.4 2.9-1.1 2.9-1.1.6 1.4.2 2.5.1 2.8.7.7 1.1 1.7 1.1 2.8 0 4-2.5 4.9-4.8 5.2.4.3.7 1 .7 2v2.9c0 .3.2.6.7.5A10.5 10.5 0 0 0 12 1.5Z"/>',
    "hf": '<path d="M12 2a10 10 0 1 0 0 20 10 10 0 0 0 0-20Zm-3.5 6.5a1.3 1.3 0 1 1 0 2.6 1.3 1.3 0 0 1 0-2.6Zm7 0a1.3 1.3 0 1 1 0 2.6 1.3 1.3 0 0 1 0-2.6ZM7 13.5h10a5 5 0 0 1-10 0Z"/>',
    "linkedin": '<path d="M4.5 3A1.5 1.5 0 0 0 3 4.5v15A1.5 1.5 0 0 0 4.5 21h15a1.5 1.5 0 0 0 1.5-1.5v-15A1.5 1.5 0 0 0 19.5 3h-15Zm2.6 3.4a1.6 1.6 0 1 1 0 3.2 1.6 1.6 0 0 1 0-3.2ZM5.7 10.5h2.8V18H5.7v-7.5Zm4.5 0h2.7v1c.4-.7 1.3-1.2 2.6-1.2 2.6 0 3.1 1.6 3.1 3.8V18h-2.8v-3.4c0-1 0-2.1-1.3-2.1s-1.5 1-1.5 2V18h-2.8v-7.5Z"/>',
    "x": '<path d="M17.8 3h3.1l-6.8 7.7L22 21h-6.2l-4.9-6.3L5.3 21H2.2l7.2-8.3L2 3h6.4l4.4 5.8L17.8 3Zm-1.1 16.2h1.7L7.4 4.7H5.6l11.1 14.5Z"/>',
    "orcid": '<path d="M12 2a10 10 0 1 0 0 20 10 10 0 0 0 0-20ZM8.3 7.2a.9.9 0 1 1 0 1.8.9.9 0 0 1 0-1.8ZM7.6 10h1.4v7H7.6v-7Zm3 0h3.2c3 0 4.4 2.1 4.4 3.5 0 1.9-1.5 3.5-4.4 3.5h-3.2v-7Zm1.4 1.3v4.4h1.7c2.2 0 2.9-1.3 2.9-2.2 0-1.2-.8-2.2-2.9-2.2H12Z"/>',
    "cv": '<path d="M6 2h8l6 6v12a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2Zm7 1.5V9h5.5L13 3.5ZM7 12v1.5h10V12H7Zm0 3.5V17h10v-1.5H7Z"/>',
}


def icon(name):
    return '<svg viewBox="0 0 24 24" aria-hidden="true">%s</svg>' % ICONS[name]


def bold_me(authors):
    s = esc(authors)
    return s.replace(ME, "<b>%s</b>" % ME)


def vshort(p):
    if p["kind"] == "preprint":
        return "%s'%02d" % (p.get("server", "arXiv"), p["year"] % 100)
    if p["venue"].startswith("SemEval"):
        return "SemEval@NAACL'%02d" % (p["year"] % 100) if False else "NAACL'%02d" % (p["year"] % 100)
    v = p["venue"].replace(" D&B", "").replace(" (Oral)", "")
    m = re.match(r"(.*?)\s*(?:@\s*)?(?:NAACL\s*)?(20(\d\d))(.*)", v)
    if not m:
        return v
    name = m.group(1).replace("Computational Visual Media", "CVM").replace("SemEval", "SemEval@NAACL").strip()
    return "%s'%s%s" % (name, m.group(3), m.group(4).replace(" Findings", ""))


def badges(tag, prefix):
    ps = sorted([p for p in D.PAPERS if tag in p["tags"] and not p.get("survey")], key=lambda p: (p["kind"] == "preprint", -p["year"]))
    out = []
    for p in ps:
        right = '<span class="r%s">%s</span>' % (" pre" if p["kind"] == "preprint" else "", esc(vshort(p)))
        out.append('<a class="bdg%s" href="%spub/#%s" title="%s"><span class="l">%s</span>%s</a>' % (
            " solo" if not right else "", prefix, p["key"], esc(p["title"]), esc(p["short"]), right))
    return "".join(out)


NEWS_ICON = [("#1", "🏆"), ("Area Chair", "⭐"), ("talk", "🎤"), ("featured", "📰"), ("Organized", "🧩"),
             ("Released", "🚀"), ("internship", "💼"), ("accepted", "🎉")]


def news_icon(h):
    for k, e in NEWS_ICON:
        if k in h:
            return e
    return "📌"


def head(title, desc, prefix):
    return """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{t}</title>
<meta name="description" content="{d}">
<meta name="author" content="Yifan Jiang">
<meta property="og:title" content="{t}">
<meta property="og:description" content="{d}">
<meta property="og:type" content="website">
<meta property="og:url" content="https://yifanjiang-921.github.io/">
<meta property="og:image" content="https://yifanjiang-921.github.io/images/self-photo.png">
<link rel="icon" href="{p}images/favicon.ico">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{p}assets/site/style.css?v={v}">
<script type="application/ld+json">{{"@context":"https://schema.org","@type":"Person","name":"Yifan Jiang","alternateName":"江亦凡","jobTitle":"Ph.D. Student","affiliation":{{"@type":"Organization","name":"University of Southern California, Information Sciences Institute"}},"url":"https://yifanjiang-921.github.io/","sameAs":["https://scholar.google.com/citations?user=npRM7lYAAAAJ","https://github.com/1171-jpg","https://huggingface.co/YifanJ","https://www.linkedin.com/in/yifanj921/","https://orcid.org/0000-0003-2851-9210"]}}</script>
</head>
<body>
""".format(t=esc(title), d=esc(desc), p=prefix, v=VER)


def nav(active, prefix):
    items = [("Home", prefix or "./", "home"), ("Research", prefix + "#research", "research"), ("News", prefix + "#news", "news"),
             ("Publications", prefix + "pub/", "pub"), ("Experience", prefix + "#experience", "xp"),
             ("Service", prefix + "#service", "service"), ("CV", prefix + "cv/", "cv")]
    li = "".join('<a href="%s"%s>%s</a>' % (h, ' class="on"' if k == active else "", n) for n, h, k in items)
    return '<nav class="nav"><div class="in"><a class="brand" href="%s">Yifan Jiang</a><div class="links">%s</div></div></nav>\n' % (prefix or "./", li)


def sidebar(prefix):
    P = D.PROFILE
    links = "".join('<li><a href="%s"%s>%s%s</a></li>' % (
        (prefix + u) if not u.startswith(("http", "mailto")) else u,
        ' rel="noopener"' if u.startswith("http") else "", icon(ic), esc(n)) for n, u, ic in P["links"])
    s = D.SCHOLAR_FALLBACK
    return """<aside class="side">
  <img class="photo" src="{p}{photo}" alt="Photo of Yifan Jiang">
  <div>
    <h1>{name}<small>{zh}</small></h1>
    <p class="role">{title}<br><a href="{au}">{affil}</a><br>{loc}</p>
  </div>
  <div class="stats" data-scholar="{p}data/scholar.json">
    <a class="sh" href="https://scholar.google.com/citations?user=npRM7lYAAAAJ" rel="noopener">{gs}Google Scholar</a>
    <div class="row">
      <div class="cell"><div class="n" data-k="c">{c:,}</div><div class="l">Citations</div></div>
      <div class="cell"><div class="n" data-k="h">{h}</div><div class="l">h-index</div></div>
      <div class="cell"><div class="n" data-k="i">{i}</div><div class="l">i10-index</div></div>
    </div>
    <div class="src">Updated <span data-k="u">{u}</span></div>
  </div>
  <ul class="lk">{links}</ul>
</aside>
""".format(p=prefix, photo=P["photo"], name=esc(P["name"]), zh=esc(P["name_zh"]), title=esc(P["title"]),
           au=P["affil_url"], affil=esc(P["affil"]), loc=esc(P["location"]), c=s["citations"], h=s["h_index"],
           i=s["i10_index"], u=s["updated"], links=links, gs=icon("scholar"))


def paper_card(p, prefix):
    if p.get("img"):
        th = '<img src="%s%s" alt="" loading="lazy">' % (prefix, p["img"])
    else:
        short = re.split(r"[:(]", p["title"])[0].strip()
        if len(short) > 26:
            short = " ".join(short.split()[:3])
        th = '<div class="ph">%s</div>' % esc(short)
    vb = '<span class="vb%s">%s</span>' % (" pre" if p["kind"] == "preprint" else "", esc(p["venue"].split(" (")[0]))
    tags = "".join('<span class="tag %s">%s</span>' % (t, D.TAG_NAMES[t]) for t in p["tags"])
    if p.get("first"):
        tags = '<span class="tag first">First author</span>' + tags
    links = "".join('<a href="%s" rel="noopener">%s</a>' % (esc(u), esc(n)) for n, u in p["links"])
    if p.get("github"):
        links += '<a href="https://github.com/%s" rel="noopener" style="background:none;padding:0"><img class="st" alt="GitHub stars" loading="lazy" src="https://img.shields.io/github/stars/%s?style=social"></a>' % (p["github"], p["github"])
    f = " ".join(["all"] + p["tags"] + (["first"] if p.get("first") else []) + (["preprint"] if p["kind"] == "preprint" else ["published"]))
    note = '<p class="note">★ %s</p>' % esc(p["note"]) if p.get("note") else ""
    main_link = p["links"][0][1] if p["links"] else "#"
    return """<article class="paper" id="{k}" data-f="{f}">
  <div class="thumb">{th}</div>
  <div>
    <p class="t"><a href="{ml}" rel="noopener">{t}</a></p>
    <p class="au">{au}</p>
    <p class="ve"><i>{v}</i><span class="tags">{tags}</span></p>
    {note}
    <div class="pl">{links}</div>
  </div>
</article>
""".format(k=p["key"], f=f, th=th, vb=vb, ml=esc(main_link), t=esc(p["title"]), au=bold_me(p["authors"]),
           v=esc(p["venue"]), tags=tags, note=note, links=links)


def footer(prefix):
    return """<footer><div class="in">
  <span>© 2026 Yifan Jiang · Last updated Dec 2026</span>
  <a href="https://mapmyvisitors.com/web/1bz4u" title="Visit tracker"><img src="https://mapmyvisitors.com/map.png?cl=ffffff&w=a&t=tt&d=gkn-U_brwSZBCjrX-hrFO9fDBz6rj7GVGzDyYwbp8GY&ct=ffffff" alt="Visitor map" loading="lazy"></a>
</div></footer>
<script src="{p}assets/site/site.js?v={v}"></script>
</body></html>
""".format(p=prefix, v=VER)


def build_home():
    pre = ""
    out = [head("Yifan Jiang · USC ISI", "Yifan Jiang is a Ph.D. student at USC ISI working on reasoning in large language and multimodal models: evaluation, inference and training.", pre),
           nav("home", pre), '<div class="wrap">', sidebar(pre), '<main class="main">']
    # About + pillars
    pill = "".join("""<div class="pillar" style="--c:var(--{k})"><h3>{n}</h3><p>{d}</p><div class="bdgs">{b}</div></div>""".format(
        k=k, n=n, d=esc(d), b=badges(k, pre)) for k, n, d in D.PILLARS)
    out.append('<section id="about"><h2>About Me</h2>%s<div class="pillars" id="research">%s</div></section>' % (D.ABOUT, pill))
    NEWS_POS = len(out)
    # News
    n_show = 8
    items = "".join('<li class="%s%s"><span class="d">%s</span><span class="e">%s</span><span>%s%s</span></li>' % (
        "hide " if i >= n_show else "", "new" if d >= "2026-08" else "", d, news_icon(h), h,
        ' <span class="newb">NEW</span>' if d >= "2026-08" else "") for i, (d, h) in enumerate(D.NEWS))
    more = "Show all %d" % len(D.NEWS)
    out.append('<section id="news"><h2>News</h2><ul class="news">%s</ul><button class="btn" data-news-toggle data-more="%s">%s</button></section>' % (items, more, more))
    # Selected pubs
    feat = [p for p in D.PAPERS if p.get("featured")]
    out.append('<section id="publications"><h2>Selected Publications <a class="more" href="pub/">Full list ({n}) →</a></h2>'
               '<p style="font-size:13.5px;color:var(--muted)">* equal contribution</p>%s</section>' % (
                   "".join(paper_card(p, pre) for p in feat).replace('<article class="paper"', '<article class="paper"'), ) if False else
               '<section id="publications"><h2>Selected Publications <a class="more" href="pub/">Full list (%d) →</a></h2><p style="font-size:13.5px;color:var(--muted)">* equal contribution</p>%s</section>' % (
                   len(D.PAPERS), "".join(paper_card(p, pre) for p in feat)))
    # Experience
    xp = []
    for org, role, dt, loc, logo, note in D.EXPERIENCE:
        lg = '<img src="%s" alt="">' % logo if logo else "<span>ISI</span>"
        xp.append('<div class="it"><div class="lg">%s</div><div><div class="w">%s</div><div class="s">%s%s</div></div><div class="dt">%s · %s</div></div>' % (
            lg, esc(org), esc(role), (" · " + note) if note else "", esc(dt), esc(loc)))
    XP_HTML = '<section id="experience" class="col"><h2>Experience</h2><div class="xp">%s</div></section>' % "".join(xp)
    EDU_LOGO = {"University of Southern California": "usc.edu", "Southern University of Science and Technology": "sustech",
                "University of California, Berkeley": "berkeley.edu"}
    ed = "".join('<div class="it"><div class="lg"><img src="assets/logos/%s.png" alt=""></div><div><div class="w">%s</div><div class="s">%s%s</div></div><div class="dt">%s</div></div>' % (
        EDU_LOGO[s_], esc(s_), esc(deg), (" · " + a) if a else "", esc(dt)) for s_, deg, dt, a in D.EDUCATION)
    ED_HTML = '<section id="education" class="col"><h2>Education</h2><div class="xp">%s</div></section>' % ed
    out.insert(NEWS_POS, '<div class="two">%s%s</div>' % (XP_HTML, ED_HTML))
    # Talks & media
    def card(kind, src, title, d, u, also=()):
        lg = LOGOS.get(src)
        if src.startswith("BBC"):
            img = '<span class="bbc"><i>B</i><i>B</i><i>C</i></span>'
        else:
            img = '<img src="assets/logos/%s.png" alt="">' % lg if lg else "<span>%s</span>" % esc(src[:2])
        al = ""
        if also:
            al = '<div class="also"><span>%s</span>%s</div>' % ("Also on" if kind != "Media" or "BBC" not in src else "Reprinted in",
                "".join('<a href="%s" rel="noopener">%s</a>' % (esc(x), esc(n)) for n, x in also))
        return ('<div class="mc"><div class="lg">%s</div><div class="tx"><div class="hd"><span class="k k-%s">%s</span>'
                '<span class="src">%s</span><span class="d">%s</span></div><a class="ti" href="%s" rel="noopener">%s</a>%s</div></div>') % (
            img, kind.lower(), kind, esc(src), d, esc(u), esc(title), al)
    cards = [card("Talk", a, b, d, u) for a, b, d, u in D.TALKS]
    for a, b, d, u, also in D.MEDIA:
        kind = "Podcast" if "podcast" in a.lower() else ("Award" if "#1" in b else "Media")
        cards.append(card(kind, a.replace(" (podcast)", ""), b, d, u, also))
    out.append('<section id="talks"><h2>Talks &amp; Media</h2><div class="mcs">%s</div></section>' % "".join(cards))
    # Service + honors
    ROLE = {"Organizer": ("🧩", "var(--gold)"), "Area Chair": ("⭐", "var(--hot)"),
            "Conference Reviewer": ("📝", "var(--accent2)"), "Workshop Reviewer": ("🔍", "var(--train)")}
    sv = []
    for k, v in D.SERVICE:
        ic, col = ROLE.get(k, ("•", "var(--accent2)"))
        chips = "".join('<span class="vc">%s</span>' % x.strip() for x in v.split(" · "))
        sv.append('<div class="svc" style="--c:%s"><div class="sh2"><span class="ic">%s</span>%s</div><div class="vcs">%s</div></div>' % (col, ic, esc(k), chips))
    out.append('<section id="service"><h2>Academic Service</h2><div class="svcs">%s</div></section>' % "".join(sv))
    hn = "".join('<div class="hon"><span class="tr">🏆</span><span class="t">%s</span><span class="y">%s</span></div>' % (esc(t), y) for y, t in D.HONORS)
    out.append('<section id="honors"><h2>Honors</h2><div class="hons">%s</div></section>' % hn)
    out.append("</main></div>")
    out.append(footer(pre))
    return "\n".join(out)


def build_pubs():
    pre = "../"
    out = [head("Publications · Yifan Jiang", "Full publication list of Yifan Jiang (USC ISI).", pre), nav("pub", pre),
           '<div class="wrap">', sidebar(pre), '<main class="main"><section><h2>Publications</h2>']
    cnt = lambda f: sum(1 for p in D.PAPERS if f == "all" or f in p["tags"] or (f == "first" and p.get("first")) or (f == "preprint" and p["kind"] == "preprint"))
    chips = [("all", "All"), ("first", "Lead author"), ("eval", "Evaluation"), ("infer", "Inference"), ("train", "Training"), ("preprint", "Preprints")]
    out.append('<div class="filters">%s<input class="search" type="search" placeholder="Search title, author, venue…" aria-label="Search publications"></div>' % "".join(
        '<button class="chip%s" data-f="%s">%s</button>' % (" on" if k == "all" else "", k, n) for k, n in chips))
    out.append('<p style="font-size:13.5px;color:var(--muted);margin-top:-6px">* equal contribution · tags show which research angle each paper serves.</p>')
    pubs = [p for p in D.PAPERS if p["kind"] != "preprint"]
    pres = [p for p in D.PAPERS if p["kind"] == "preprint"]
    for y in sorted({p["year"] for p in pubs}, reverse=True):
        out.append('<div class="yr">%d</div>' % y)
        out += [paper_card(p, pre) for p in pubs if p["year"] == y]
    out.append('<div class="yr">Preprints</div>')
    out += [paper_card(p, pre) for p in pres]
    out.append("</section></main></div>")
    out.append(footer(pre))
    return "\n".join(out)


def build_cv():
    pre = "../"
    out = [head("CV · Yifan Jiang", "Curriculum vitae of Yifan Jiang.", pre), nav("cv", pre), '<div class="wrap">', sidebar(pre),
           '<main class="main"><section><h2>Curriculum Vitae</h2>',
           '<p><a class="btn" style="text-decoration:none" href="../assets/Resume_Yifan.pdf">Download PDF</a></p>',
           '<iframe class="cvframe" src="../assets/Resume_Yifan.pdf" title="CV of Yifan Jiang"></iframe>',
           "</section></main></div>", footer(pre)]
    return "\n".join(out)


def redirect(to):
    return '<!doctype html><meta charset="utf-8"><title>Redirecting…</title><meta http-equiv="refresh" content="0; url=%s"><link rel="canonical" href="%s"><a href="%s">Redirecting…</a>' % (to, to, to)


def write(rel, s):
    path = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(s)
    print("wrote", rel)


if __name__ == "__main__":
    write("index.html", build_home())
    write("pub/index.html", build_pubs())
    write("cv/index.html", build_cv())
    write("publications/index.html", redirect("../pub/"))
    write("about/index.html", redirect("../"))
    write("resume/index.html", redirect("../cv/"))
