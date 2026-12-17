#!/usr/bin/env python3
"""
Regenerates every README in this repository from data/projects.json.

Usage (from the repository root):
    python3 scripts/generate.py

Edit data/projects.json (descriptions, features, tech stack, etc.), run this
script, then commit. No third-party packages are needed.
"""
import json
import shutil
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent.parent
DATA = json.loads((ROOT / "data" / "projects.json").read_text(encoding="utf-8"))

CATEGORY_BADGE = {
    "shopify": "![Shopify](https://img.shields.io/badge/Shopify-7AB55C?style=flat-square&logo=shopify&logoColor=white)",
    "wordpress": "![WordPress](https://img.shields.io/badge/WordPress-21759B?style=flat-square&logo=wordpress&logoColor=white)",
    "custom": "![Custom Build](https://img.shields.io/badge/Custom%20Build-111827?style=flat-square&logo=code&logoColor=white)",
}
CATEGORY_SINGULAR = {"shopify": "Shopify store", "wordpress": "WordPress website", "custom": "Custom web platform"}
CATEGORY_ICON = {"shopify": "🛍️", "wordpress": "📰", "custom": "⚙️"}
DELIVERY = {
    "shopify": "Shopify theme setup and customisation, product catalogue, apps and checkout configuration",
    "wordpress": "WordPress theme development, plugins and CMS setup so the client can update content",
    "custom": "Custom front-end and back-end development, third-party integrations and deployment",
}


def badge(text, color="0f172a"):
    label = quote(text.replace("-", "--").replace("_", "__"), safe="")
    return f"![{text}](https://img.shields.io/badge/{label}-{color}?style=flat-square)"


def domain(url):
    return url.split("//", 1)[-1].strip("/").removeprefix("www.")


def project_readme(p):
    cat_name = DATA["categories"][p["category"]]
    lines = [
        f"# {p['name']}",
        "",
        f"{CATEGORY_BADGE[p['category']]} {badge(p['industry'], '334155')} {badge(p['country'], '64748b')}",
        "",
        f"> {p['summary']}",
        "",
        f"🔗 **Live website:** [{domain(p['url'])}]({p['url']})",
        "",
        f"![{p['name']} homepage](./screenshot.jpg)",
        "",
        f"<sub>Homepage of [{domain(p['url'])}]({p['url']})</sub>",
        "",
        "## Project overview",
        "",
        "| | |",
        "|---|---|",
        f"| **Client** | {p['name']} |",
        f"| **Industry** | {p['industry']} |",
        f"| **Market** | {p['country']} |",
        f"| **Project type** | {CATEGORY_SINGULAR[p['category']]} |",
        f"| **Website** | [{domain(p['url'])}]({p['url']}) |",
        f"| **Delivered by** | [{DATA['company']}]({DATA['github']}) |",
        "",
        "## Tech stack",
        "",
        " ".join(f"`{t}`" for t in p["tech_stack"]),
        "",
    ]
    if p["features"]:
        lines += ["## Key features", ""] + [f"- {f}" for f in p["features"]] + [""]
    lines += [
        "## What we delivered",
        "",
        "- UI/UX design and responsive layouts for desktop, tablet and mobile",
        f"- {DELIVERY[p['category']]}",
        "- On-page SEO basics: page titles, meta descriptions and clean URLs",
        "- Performance tuning, launch and post-launch support",
        "",
        "---",
        "",
        f"⬅️ [Back to all projects](../../README.md)",
        "",
    ]
    return "\n".join(lines)


def card(p):
    return (
        f'<a href="projects/{p["slug"]}/README.md"><img src="{p["thumbnail"]}" alt="{p["name"]}" width="100%"></a><br>'
        f'<b><a href="projects/{p["slug"]}/README.md">{p["name"]}</a></b><br>'
        f'<sub>{p["industry"]} · {p["country"]}</sub><br>'
        f'<sub><a href="{p["url"]}">{domain(p["url"])}</a></sub>'
    )


def grid(projects, cols=3):
    out = ["<table>"]
    for i in range(0, len(projects), cols):
        out.append("  <tr>")
        for p in projects[i:i + cols]:
            out.append(f'    <td width="33%" valign="top">{card(p)}</td>')
        out.append("  </tr>")
    out.append("</table>")
    return "\n".join(out)


def main_readme():
    ps = DATA["projects"]
    by_cat = {k: [p for p in ps if p["category"] == k] for k in DATA["categories"]}
    countries = sorted({p["country"] for p in ps})
    industries = sorted({p["industry"] for p in ps})
    L = [
        '<div align="center">',
        "",
        f"# {DATA['company']} — Web Design & Development Portfolio",
        "",
        "**Shopify stores · WordPress websites · Custom web platforms**",
        "",
        f"![Projects](https://img.shields.io/badge/Projects-{len(ps)}-2563eb?style=for-the-badge) "
        f"![Shopify](https://img.shields.io/badge/Shopify-{len(by_cat['shopify'])}-7AB55C?style=for-the-badge&logo=shopify&logoColor=white) "
        f"![WordPress](https://img.shields.io/badge/WordPress-{len(by_cat['wordpress'])}-21759B?style=for-the-badge&logo=wordpress&logoColor=white) "
        f"![Custom](https://img.shields.io/badge/Custom-{len(by_cat['custom'])}-111827?style=for-the-badge)",
        "",
        "</div>",
        "",
        "## About",
        "",
        f"{DATA['company']} designs and builds websites and e-commerce stores for brands across "
        f"{', '.join(countries[:-1])} and {countries[-1]}. This repository showcases a selection of "
        f"live client projects, with a homepage screenshot, a short description, key features and "
        f"the tech stack for each one.",
        "",
        "## Contents",
        "",
    ]
    for k, name in DATA["categories"].items():
        L.append(f"- [{CATEGORY_ICON[k]} {name}](#{k}) ({len(by_cat[k])})")
    L += ["- [📋 All projects at a glance](#all-projects)",
          "- [🧰 Technologies](#technologies)", "- [📁 Repository structure](#structure)", ""]

    for k, name in DATA["categories"].items():
        L += [f'<a id="{k}"></a>', "", f"## {CATEGORY_ICON[k]} {name}", "", grid(by_cat[k]), ""]

    L += ['<a id="all-projects"></a>', "", "## 📋 All projects at a glance", "",
          "| # | Project | Industry | Market | Platform | Live site |",
          "|---|---|---|---|---|---|"]
    for i, p in enumerate(ps, 1):
        L.append(f"| {i} | [{p['name']}](projects/{p['slug']}/README.md) | {p['industry']} | "
                 f"{p['country']} | {CATEGORY_SINGULAR[p['category']]} | "
                 f"[{domain(p['url'])}]({p['url']}) |")
    L += [
        "",
        '<a id="technologies"></a>',
        "",
        "## 🧰 Technologies",
        "",
        "| Area | Tools |",
        "|---|---|",
        "| **E-commerce** | Shopify, Liquid, Online Store 2.0 themes, Shopify Apps, WooCommerce |",
        "| **CMS** | WordPress, custom themes and plugins |",
        "| **Front end** | HTML5, CSS3, JavaScript, React, Next.js |",
        "| **Back end** | Node.js, PHP, Laravel, MySQL, REST APIs |",
        "| **Integrations** | Payment gateways, WhatsApp, Google reCAPTCHA, analytics, shipping and order tracking |",
        "",
        f"**Industries served:** {', '.join(industries)}.",
        "",
        '<a id="structure"></a>',
        "",
        "## 📁 Repository structure",
        "",
        "```",
        ".",
        "├── README.md               # this page",
        "├── index.html              # gallery page (works with GitHub Pages)",
        "├── data/projects.json      # single source of truth for every project",
        "├── projects/<slug>/       # README.md + screenshot.jpg for each project",
        "├── assets/screenshots/     # full homepage screenshots",
        "├── assets/thumbnails/      # small images used in the grids",
        "└── scripts/generate.py     # rebuilds all READMEs from projects.json",
        "```",
        "",
        "To add or edit a project, update `data/projects.json`, add its screenshot to "
        "`assets/screenshots/` and `assets/thumbnails/`, then run `python3 scripts/generate.py`.",
        "",
        "---",
        "",
        f"<div align=\"center\"><sub>© {DATA['company']} · <a href=\"{DATA['github']}\">GitHub</a> · "
        "Screenshots show each client's live homepage; all trademarks belong to their respective owners.</sub></div>",
        "",
    ]
    return "\n".join(L)


INDEX_HTML = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>__COMPANY__ — Portfolio</title>
<meta name="description" content="Shopify, WordPress and custom web projects by __COMPANY__.">
<style>
  :root{--bg:#f8fafc;--card:#fff;--ink:#0f172a;--muted:#64748b;--line:#e2e8f0;--accent:#2563eb}
  *{box-sizing:border-box}
  body{margin:0;font-family:system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;background:var(--bg);color:var(--ink)}
  header{padding:56px 24px 24px;text-align:center}
  h1{margin:0 0 8px;font-size:clamp(28px,4vw,42px);letter-spacing:-.02em}
  header p{margin:0;color:var(--muted)}
  .filters{display:flex;gap:8px;justify-content:center;flex-wrap:wrap;margin:24px 0 8px}
  .filters button{border:1px solid var(--line);background:var(--card);padding:8px 16px;border-radius:999px;cursor:pointer;font:inherit;color:var(--ink)}
  .filters button.on{background:var(--ink);color:#fff;border-color:var(--ink)}
  main{max-width:1200px;margin:0 auto;padding:16px 24px 64px;display:grid;gap:24px;grid-template-columns:repeat(auto-fill,minmax(320px,1fr))}
  .card{background:var(--card);border:1px solid var(--line);border-radius:14px;overflow:hidden;display:flex;flex-direction:column}
  .card img{width:100%;aspect-ratio:16/10;object-fit:cover;object-position:top;display:block;border-bottom:1px solid var(--line)}
  .body{padding:16px 18px 18px;display:flex;flex-direction:column;gap:8px;flex:1}
  .meta{font-size:12px;color:var(--muted);text-transform:uppercase;letter-spacing:.06em}
  h2{margin:0;font-size:18px}
  .sum{margin:0;font-size:14px;line-height:1.5;color:#334155}
  .tags{display:flex;flex-wrap:wrap;gap:6px;margin-top:auto;padding-top:6px}
  .tags span{font-size:12px;background:#f1f5f9;border-radius:6px;padding:3px 8px;color:#334155}
  .links{display:flex;gap:14px;font-size:14px}
  .links a{color:var(--accent);text-decoration:none;font-weight:600}
  footer{text-align:center;color:var(--muted);font-size:13px;padding:0 24px 40px}
</style>
</head>
<body>
<header>
  <h1>__COMPANY__</h1>
  <p>Web design &amp; development portfolio · __COUNT__ live projects</p>
  <div class="filters" id="filters"></div>
</header>
<main id="grid"></main>
<footer>Screenshots show each client's live homepage. All trademarks belong to their respective owners.</footer>
<script>
const DATA = __DATA__;
const grid = document.getElementById('grid'), filters = document.getElementById('filters');
const host = u => u.replace(/^https?:\\/\\//,'').replace(/^www\\./,'').replace(/\\/$/,'');
const esc = s => s.replace(/[&<>"]/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
function render(cat){
  grid.innerHTML = DATA.projects.filter(p => cat==='all' || p.category===cat).map(p => `
    <article class="card">
      <a href="${p.url}" target="_blank" rel="noopener"><img src="${p.thumbnail}" alt="${esc(p.name)} homepage" loading="lazy"></a>
      <div class="body">
        <div class="meta">${esc(DATA.categories[p.category])} · ${esc(p.industry)} · ${esc(p.country)}</div>
        <h2>${esc(p.name)}</h2>
        <p class="sum">${esc(p.summary)}</p>
        <div class="tags">${p.tech_stack.map(t=>`<span>${esc(t)}</span>`).join('')}</div>
        <div class="links"><a href="${p.url}" target="_blank" rel="noopener">${host(p.url)} ↗</a>
        <a href="projects/${p.slug}/README.md">Details</a></div>
      </div>
    </article>`).join('');
  [...filters.children].forEach(b => b.classList.toggle('on', b.dataset.cat===cat));
}
[['all','All'], ...Object.entries(DATA.categories)].forEach(([k,v]) => {
  const b = document.createElement('button'); b.textContent = v; b.dataset.cat = k;
  b.onclick = () => render(k); filters.appendChild(b);
});
render('all');
</script>
</body>
</html>
"""


def index_html():
    return (INDEX_HTML.replace("__COMPANY__", DATA["company"])
            .replace("__COUNT__", str(len(DATA["projects"])))
            .replace("__DATA__", json.dumps(DATA, ensure_ascii=False)))


def main():
    (ROOT / "index.html").write_text(index_html(), encoding="utf-8")
    for p in DATA["projects"]:
        d = ROOT / "projects" / p["slug"]
        d.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(ROOT / p["screenshot"], d / "screenshot.jpg")
        (d / "README.md").write_text(project_readme(p), encoding="utf-8")
    (ROOT / "README.md").write_text(main_readme(), encoding="utf-8")
    print(f"Generated README.md and {len(DATA['projects'])} project pages.")


if __name__ == "__main__":
    main()
