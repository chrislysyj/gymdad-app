#!/usr/bin/env python3
"""Build prd/index.html from docs/PRD.md.

Usage (from the repo root):  python3 scripts/build-prd.py

A small converter for the Markdown the PRD uses: headings, paragraphs,
bullet / numbered / task lists, pipe tables, **bold**, `code` and links.
No dependencies, so it runs on a stock Mac.
"""
import html
import re
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "docs" / "PRD.md"
OUT = ROOT / "prd" / "index.html"


def slug(text):
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def inline(text):
    t = html.escape(text, quote=False)
    t = re.sub(r"`([^`]+)`", r"<code>\1</code>", t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)

    def link(m):
        label, url = m.group(1), m.group(2)
        ext = url.startswith("http")
        attrs = ' target="_blank" rel="noopener"' if ext else ""
        return f'<a href="{html.escape(url)}"{attrs}>{label}</a>'

    return re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", link, t)


def convert(md):
    lines = md.splitlines()
    out, toc, title, byline = [], [], "", ""
    i = 0
    para = []

    def flush_para():
        if para:
            out.append(f"<p>{inline(' '.join(para))}</p>")
            para.clear()

    while i < len(lines):
        line = lines[i].rstrip()
        if not line.strip():
            flush_para(); i += 1; continue
        if line.startswith("# "):
            flush_para(); title = line[2:].strip(); i += 1
            # the next non-empty line is the byline (date · author)
            while i < len(lines) and not lines[i].strip():
                i += 1
            if i < len(lines) and not lines[i].startswith("#"):
                byline = lines[i].strip(); i += 1
            continue
        if line.startswith("## "):
            flush_para()
            h = line[3:].strip(); sid = slug(h); toc.append((sid, h))
            out.append(f'<h2 id="{sid}">{inline(h)}</h2>'); i += 1; continue
        if line.startswith("|"):
            flush_para()
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")]); i += 1
            head, body = rows[0], [r for r in rows[1:] if not all(set(c) <= set("-: ") for c in r)]
            th = "".join(f"<th>{inline(c)}</th>" for c in head)
            trs = "".join("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>" for r in body)
            out.append(f'<div class="tbl"><table><thead><tr>{th}</tr></thead><tbody>{trs}</tbody></table></div>')
            continue
        m_task = re.match(r"^- \[( |x)\] (.*)", line)
        if m_task or line.startswith("- "):
            flush_para()
            is_task = bool(m_task)
            items = []
            while i < len(lines) and lines[i].startswith("- "):
                mt = re.match(r"^- \[( |x)\] (.*)", lines[i])
                if mt:
                    done = mt.group(1) == "x"
                    mark = '<span class="tick" aria-label="Done">✓</span>' if done else '<span class="box" aria-label="Open"></span>'
                    items.append(f'<li class="{"done" if done else "open"}">{mark}<span>{inline(mt.group(2))}</span></li>')
                else:
                    items.append(f"<li>{inline(lines[i][2:])}</li>")
                i += 1
            cls = ' class="tasks"' if is_task else ""
            out.append(f"<ul{cls}>{''.join(items)}</ul>")
            continue
        if re.match(r"^\d+\. ", line):
            flush_para()
            items = []
            while i < len(lines) and re.match(r"^\d+\. ", lines[i]):
                item_text = re.sub(r"^\d+\. ", "", lines[i])
                items.append(f"<li>{inline(item_text)}</li>"); i += 1
            out.append(f"<ol>{''.join(items)}</ol>")
            continue
        para.append(line.strip()); i += 1
    flush_para()
    return title, byline, toc, "\n".join(out)


TEMPLATE = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title} · Gym Dad</title>
<meta name="description" content="Product requirements for Gym Dad, the companion app for Jim's beginner gym audience.">
<meta name="theme-color" content="#07080B">
<link rel="icon" type="image/png" href="../assets/favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Space+Grotesk:wght@600;700&display=swap" rel="stylesheet">
<style>
:root{{color-scheme:dark;--bg:#07080B;--s1:#101219;--s2:#171A23;--line:#232735;--ink:#F3F5F9;--ink2:#C3C9D6;--muted:#8E96A8;--e:#1FC8FF;--on-e:#03111A;--y:#FFD400;--glow:0 0 22px rgba(31,200,255,.5)}}
*{{box-sizing:border-box}}
html{{scroll-behavior:smooth;scroll-padding-top:84px}}
body{{margin:0;background:var(--bg);color:var(--ink);font-family:Inter,system-ui,sans-serif;-webkit-font-smoothing:antialiased;line-height:1.65}}
a{{color:var(--e)}}a:hover{{color:#7BE0FF}}
.nav{{position:sticky;top:0;z-index:10;background:rgba(7,8,11,.78);backdrop-filter:blur(14px);-webkit-backdrop-filter:blur(14px);border-bottom:1px solid rgba(255,255,255,.06)}}
.nav .in{{max-width:1160px;margin:0 auto;padding:0 22px;height:64px;display:flex;align-items:center;justify-content:space-between;gap:14px}}
.brand{{display:flex;align-items:center;gap:10px;text-decoration:none;color:var(--ink);font:700 19px 'Space Grotesk',sans-serif}}
.brand img{{height:28px;border-radius:8px}}
.brand span small{{font:600 13px Inter,sans-serif;color:var(--muted);margin-left:6px}}
.navlinks{{display:flex;gap:10px}}
.navlinks a{{text-decoration:none;font-weight:700;font-size:14px;padding:10px 16px;border-radius:999px;border:1px solid #3A4050;color:var(--ink)}}
.navlinks a.pri{{background:var(--e);border-color:var(--e);color:var(--on-e);box-shadow:0 6px 24px rgba(31,200,255,.3)}}
header.hero{{position:relative;overflow:hidden;border-bottom:1px solid var(--line)}}
header.hero::before{{content:"";position:absolute;right:-200px;top:-260px;width:760px;height:760px;background:radial-gradient(closest-side,rgba(31,200,255,.22),transparent 70%)}}
header.hero .in{{position:relative;max-width:1160px;margin:0 auto;padding:64px 22px 48px;display:grid;grid-template-columns:1fr auto;gap:30px;align-items:center}}
.eyebrow{{font:700 12px Inter,sans-serif;letter-spacing:.14em;text-transform:uppercase;color:var(--e)}}
h1{{font:700 clamp(40px,6vw,72px)/1 'Space Grotesk',sans-serif;letter-spacing:-.04em;margin:14px 0 18px}}
h1 .glow{{color:var(--e);text-shadow:var(--glow)}}
.meta{{display:flex;flex-wrap:wrap;gap:10px}}
.meta span{{font-size:14px;font-weight:600;color:var(--ink2);background:var(--s1);border:1px solid var(--line);padding:7px 12px;border-radius:999px}}
.hero img.av{{width:132px;height:132px;border-radius:999px;border:3px solid var(--e);box-shadow:var(--glow)}}
.layout{{max-width:1160px;margin:0 auto;padding:44px 22px 80px;display:grid;grid-template-columns:240px 1fr;gap:56px}}
aside nav{{position:sticky;top:96px}}
aside .t{{font:700 12px Inter,sans-serif;letter-spacing:.12em;text-transform:uppercase;color:var(--muted);margin-bottom:12px}}
aside ol{{list-style:none;margin:0;padding:0;display:flex;flex-direction:column;gap:2px;border-left:2px solid var(--line)}}
aside a{{display:block;padding:7px 14px;margin-left:-2px;border-left:2px solid transparent;color:var(--ink2);text-decoration:none;font-size:14px;font-weight:600}}
aside a:hover,aside a.on{{color:var(--e);border-left-color:var(--e)}}
article{{min-width:0;max-width:780px}}
article h2{{font:700 clamp(26px,3vw,34px)/1.15 'Space Grotesk',sans-serif;letter-spacing:-.02em;color:var(--e);text-shadow:0 0 18px rgba(31,200,255,.35);margin:56px 0 14px}}
article h2:first-child{{margin-top:0}}
article p{{color:var(--ink2);font-size:17px;margin:0 0 16px}}
article strong{{color:var(--ink)}}
article ul,article ol{{color:var(--ink2);font-size:17px;padding-left:22px;margin:0 0 18px}}
article li{{margin:8px 0}}
article li::marker{{color:var(--e)}}
code{{font-size:.9em;background:var(--s2);border:1px solid var(--line);border-radius:6px;padding:1px 6px;color:var(--ink)}}
.tbl{{overflow-x:auto;margin:20px 0 26px;border:1px solid var(--line);border-radius:16px}}
table{{width:100%;border-collapse:collapse;font-size:15px}}
th{{text-align:left;background:var(--s2);color:var(--ink);font-weight:700;padding:13px 16px;border-bottom:1px solid var(--line);white-space:nowrap}}
td{{padding:13px 16px;border-bottom:1px solid var(--line);color:var(--ink2);vertical-align:top}}
tr:last-child td{{border-bottom:0}}
td:first-child{{color:var(--ink);font-weight:600}}
ul.tasks{{list-style:none;padding:0;display:flex;flex-direction:column;gap:10px}}
ul.tasks li{{display:flex;gap:14px;align-items:flex-start;margin:0;background:var(--s1);border:1px solid var(--line);border-radius:14px;padding:14px 16px}}
.box{{flex:none;width:22px;height:22px;margin-top:3px;border-radius:7px;border:2px solid var(--y)}}
.tick{{flex:none;width:22px;height:22px;margin-top:3px;border-radius:7px;background:var(--e);color:var(--on-e);font-weight:800;font-size:13px;display:flex;align-items:center;justify-content:center}}
ul.tasks li.done span:last-child{{text-decoration:line-through;opacity:.6}}
.callout{{display:flex;gap:14px;align-items:flex-start;background:rgba(31,200,255,.08);border:1px solid rgba(31,200,255,.3);border-radius:16px;padding:16px 18px;color:var(--ink2);font-size:15px;margin-bottom:34px}}
footer{{border-top:1px solid var(--line);padding:34px 22px 48px;text-align:center;color:var(--muted);font-size:14px}}
@media (max-width:900px){{
  .layout{{grid-template-columns:1fr;gap:10px}}
  aside nav{{position:static}}
  aside ol{{flex-direction:row;flex-wrap:wrap;border-left:0;gap:8px}}
  aside a{{border:1px solid var(--line);border-radius:999px;margin:0;padding:7px 12px}}
  header.hero .in{{grid-template-columns:1fr}}
  .hero img.av{{width:90px;height:90px;order:-1}}
}}
@media (max-width:560px){{.navlinks a:not(.pri){{display:none}}}}
</style>
</head>
<body>
<div class="nav"><div class="in">
  <a class="brand" href="../site/"><img src="../assets/gd-mark.png" alt=""><span>Gym Dad<small>PRD</small></span></a>
  <div class="navlinks"><a href="../site/">About</a><a class="pri" href="../">Try the app</a></div>
</div></div>

<header class="hero"><div class="in">
  <div>
    <div class="eyebrow">Product requirements</div>
    <h1>{title_html}</h1>
    <div class="meta"><span>{byline}</span><span>Living document</span><span>Version 1 in prototype</span></div>
  </div>
  <img class="av" src="../assets/jim-avatar.jpg" alt="Jim">
</div></header>

<div class="layout">
  <aside><nav aria-label="Contents"><div class="t">Contents</div><ol>{toc}</ol></nav></aside>
  <article>
    <div class="callout"><span aria-hidden="true">📌</span><span>This page is published from the working requirements doc and is updated as decisions are made. Try the clickable prototype <a href="../">here</a>, or read the pitch on the <a href="../site/">Gym Dad page</a>.</span></div>
{body}
  </article>
</div>

<footer>Gym Dad · product requirements · page built {built}</footer>

<script>
// Highlight the current section in the contents list
const links = [...document.querySelectorAll('aside a')];
const map = new Map(links.map(a => [a.getAttribute('href').slice(1), a]));
const io = new IntersectionObserver(es => es.forEach(e => {{
  if (e.isIntersecting) {{ links.forEach(l => l.classList.remove('on')); map.get(e.target.id)?.classList.add('on'); }}
}}), {{ rootMargin: '-30% 0px -60% 0px' }});
document.querySelectorAll('article h2[id]').forEach(h => io.observe(h));
</script>
</body>
</html>
"""


def main():
    title, byline, toc, body = convert(SRC.read_text(encoding="utf-8"))
    # "Gym Dad App: Requirements" -> highlight the part after the colon
    if ":" in title:
        a, b = title.split(":", 1)
        title_html = f'{html.escape(a)}:<br><span class="glow">{html.escape(b.strip())}</span>'
    else:
        title_html = html.escape(title)
    page = TEMPLATE.format(
        title=html.escape(title),
        title_html=title_html,
        byline=html.escape(byline.replace("@", "")),
        toc="".join(f'<li><a href="#{sid}">{html.escape(h)}</a></li>' for sid, h in toc),
        body=body,
        built=date.today().strftime("%-d %b %Y"),
    )
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(page, encoding="utf-8")
    print(f"Wrote {OUT.relative_to(ROOT)} ({len(toc)} sections)")


if __name__ == "__main__":
    main()
