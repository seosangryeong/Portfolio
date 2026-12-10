#!/usr/bin/env python3
"""Build the portfolio site.

    python3 build.py
    python3 -m http.server -d _site 8080

The home page is home.md (profile, education, career ...). Each experience is one page,
projects/<slug>/index.md, with its pictures in projects/<slug>/assets/. The site puts it at
<slug>/index.html. The left column lists every experience, grouped as in GROUPS below.

Each experience page starts with a header:

    ---
    title: Teraffe 고소 밸브 조작 모바일 로봇
    nav: Teraffe 고소작업로봇          (left list label)
    org: 한국원자력연구원 · 인턴연구원     (shown above the title with the period)
    team: 팀 구성                      (Information box)
    role: 담당 업무                    (Information box)
    review: 한 문단 회고               (Review box under the information)
    thumb: teraffe-integrated-sim.jpg  (picture on the home page card, from assets/)
    summary: 한두 문장 소개             (home page card text)
    tags: ROS 2, Isaac Sim, CAN         (chips in the information box and on the card)
    toc: true                           (this-page table of contents from ## headings)
    ---

Markdown boxes:

    !!! summary "한 줄 요약"          coloured box
    !!! issue "제목"                 problem / cause / fix card (side by side)
    !!! lesson "배운 점"             outlined box
    ??? 제목                         fold-out block, closed by default

In home.md, {{experiences}} becomes the grid of experience cards.
"""
from html import escape
from pathlib import Path
import hashlib
import re
import shutil

import markdown

ROOT = Path(__file__).resolve().parent
OUT = ROOT / '_site'
SITE_TITLE = '서상령 포트폴리오'
SITE_PATH = '/Portfolio/'  # 404.html links from the site root
LINKS = [
    ('GitHub', 'https://github.com/seosangryeong'),
    ('E-mail', 'mailto:seosang990911@gmail.com'),
]
FONT = ('https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/'
        'pretendardvariable-dynamic-subset.min.css')
CSS_VERSION = hashlib.md5((ROOT / 'styles.css').read_bytes()).hexdigest()[:8]
EXTENSIONS = ['tables', 'attr_list', 'admonition', 'fenced_code', 'sane_lists', 'toc', 'md_in_html']

# Left list and home page cards, in this order. period is shown on the card and the page.
GROUPS = [
    ('한국원자력연구원 로봇응용연구실', [
        {'slug': 'teraffe', 'period': '2026.04 – 진행 중'},
        {'slug': 'fr3', 'period': '2026.09 – 진행 중'},
        {'slug': 'kanake', 'period': '2024.03 – 2025.12'},
        {'slug': 'piperobot', 'period': '2024.12 – 2025.12'},
        {'slug': 'kaeri-other', 'period': '2023.06 – 2026.02'},
    ]),
    ('대학원 (UST 인공지능학과)', [
        {'slug': 'grad', 'period': '2024.03 – 2025.12'},
    ]),
    ('대학교 · 대회', [
        {'slug': 'rbiz', 'period': '2023.03 – 2023.10'},
        {'slug': 'capstone', 'period': '2022.09 – 2023.11'},
    ]),
]


# ---------- Markdown ----------

def render(text):
    from markdown.extensions.toc import slugify_unicode
    return markdown.markdown(text, extensions=EXTENSIONS,
                             extension_configs={'toc': {'slugify': slugify_unicode}})


def read_page(path):
    text = path.read_text(encoding='utf-8')
    meta = {}
    if text.startswith('---'):
        head, text = text[3:].split('\n---', 1)
        for line in head.strip().splitlines():
            key, _, value = line.partition(':')
            meta[key.strip()] = value.strip()
    return meta, text


def fold_outs(text):
    """'??? title' + indented block -> <details> (inner Markdown rendered)."""
    lines = text.split('\n')
    out, i = [], 0
    while i < len(lines):
        match = re.match(r'^\?\?\?\s+(.*)$', lines[i])
        if not match:
            out.append(lines[i])
            i += 1
            continue
        title, block = match.group(1), []
        i += 1
        while i < len(lines) and (lines[i].startswith('    ') or not lines[i].strip()):
            block.append(lines[i][4:])
            i += 1
        inner = render('\n'.join(block)).replace('\n\n', '\n')
        out += ['', f'<details class="explain"><summary>{escape(title)}</summary>'
                    f'<div class="body">{inner}</div></details>', '']
    return '\n'.join(out)


def polish(html):
    html = html.replace('<table>', '<div class="table-wrap"><table>').replace('</table>', '</table></div>')
    # external links open in a new tab
    html = re.sub(r'<a href="(https?://[^"]+)"', r'<a href="\1" target="_blank" rel="noopener"', html)
    html = re.sub(r'(<div class="admonition issue">.*?</div>)',
                  lambda m: re.sub(r'(<p><strong>[^<]*</strong>)\s+', r'\1', m.group(1)), html, flags=re.S)
    card = r'<div class="admonition issue">.*?</div>'
    return re.sub(rf'(?:{card}\s*)+',
                  lambda m: f'<div class="issues">{m.group(0)}</div>\n', html, flags=re.S)


def page_toc(body):
    items = ''
    for anchor, inner in re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', body, flags=re.S):
        label = re.sub(r'<[^>]+>', '', inner).strip()
        items += f'<li><a href="#{anchor}">{label}</a></li>'
    return f'<ol>{items}</ol>' if items else ''


def chips(tags):
    items = ''.join(f'<li>{escape(t.strip())}</li>' for t in tags.split(',') if t.strip())
    return f'<ul class="chips">{items}</ul>' if items else ''


# ---------- page frame ----------

TOC_SCRIPT = """<script>
(() => {
  const links = [...document.querySelectorAll('.page-toc a')];
  const heads = links.map(a => document.getElementById(decodeURIComponent(a.hash.slice(1)))).filter(Boolean);
  if (!heads.length) return;
  const mark = () => {
    let cur = heads[0];
    for (const h of heads) if (h.getBoundingClientRect().top < 120) cur = h;
    links.forEach(a => a.classList.toggle('current', decodeURIComponent(a.hash.slice(1)) === cur.id));
  };
  document.addEventListener('scroll', mark, {passive: true});
  mark();
})();
</script>"""


def side_list(current, up, entries):
    """Left column: home + experiences by group. `up` is '' on the home page, '../' elsewhere."""
    home = ' class="current" aria-current="page"' if current is None else ''
    html = f'<ol><li><a href="{up}index.html"{home}>소개</a></li></ol>'
    for group, items in GROUPS:
        lis = ''
        for item in items:
            meta = entries[item['slug']]
            cur = ' class="current" aria-current="page"' if item['slug'] == current else ''
            lis += (f'<li><a href="{up}{item["slug"]}/index.html"{cur}>{escape(meta["nav"])}'
                    f'<span class="when">{escape(item["period"])}</span></a></li>')
        html += f'<p class="side-group">{escape(group)}</p><ol>{lis}</ol>'
    return html


def page(*, title, description, body, side, up, head='', toc=''):
    full = SITE_TITLE if title == SITE_TITLE else f'{title} | {SITE_TITLE}'
    new_tab = ' target="_blank" rel="noopener"'
    links = ''.join(f'<a class="header-link" href="{u}"{"" if u.startswith("mailto") else new_tab}>{escape(n)}</a>'
                    for n, u in LINKS)
    layout = 'layout'
    toc_side = toc_inline = toc_script = ''
    if toc:
        layout += ' has-toc'
        toc_side = (f'<nav class="page-toc" aria-label="이 페이지 목차"><div class="sticky">'
                    f'<p class="toc-title">이 페이지</p>{toc}</div></nav>')
        toc_inline = f'<details class="toc-inline"><summary>이 페이지 목차</summary>{toc}</details>'
        toc_script = TOC_SCRIPT
    return f'''<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="description" content="{escape(description)}">
<title>{escape(full)}</title>
<link rel="icon" href="{up}assets/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="{FONT}">
<link rel="stylesheet" href="{up}styles.css?v={CSS_VERSION}">
</head>
<body>
<header class="site-header"><div class="inner">
<a class="brand" href="{up}index.html">서상령 <span>Portfolio</span></a>
<nav class="header-links" aria-label="외부 링크">{links}</nav>
</div></header>
<div class="{layout}">
<nav class="sidebar" aria-label="경험 목록"><div class="sticky">
<details class="side" open><summary>경험 목록</summary>{side}</details>
</div></nav>
<main class="content">
{head}
{toc_inline}
{body}
</main>
{toc_side}
</div>
<footer class="site-footer">© 서상령 Seo Sangryeong · 로봇 엔지니어 포트폴리오</footer>
<script>if (window.matchMedia('(max-width: 900px)').matches) document.querySelector('.side').open = false;</script>
{toc_script}
</body>
</html>
'''


# ---------- build ----------

def load():
    entries = {}
    for _, items in GROUPS:
        for item in items:
            path = ROOT / 'projects' / item['slug'] / 'index.md'
            if not path.is_file():
                raise SystemExit(f'missing {path}')
            meta, text = read_page(path)
            meta.setdefault('nav', meta['title'])
            meta['period'] = item['period']
            entries[item['slug']] = (meta, text)
    return entries


def info_card(meta):
    """Project information box at the top of an experience page (like the PDF summaries)."""
    rows = [('개발 기간', meta['period']), ('팀 구성', meta.get('team', '')), ('담당 업무', meta.get('role', ''))]
    dl = ''.join(f'<div><dt>{k}</dt><dd>{escape(v)}</dd></div>' for k, v in rows if v)
    tags = chips(meta.get('tags', ''))
    if tags:
        dl += f'<div><dt>사용 기술</dt><dd>{tags}</dd></div>'
    review = (f'<div class="review"><p class="review-label">Review</p><p>{escape(meta["review"])}</p></div>'
              if meta.get('review') else '')
    return f'<section class="info"><p class="info-label">Information</p><dl>{dl}</dl>{review}</section>'


def cards(entries):
    html = ''
    for group, items in GROUPS:
        html += f'<h3 class="card-group">{escape(group)}</h3><div class="cards">'
        for item in items:
            meta, _ = entries[item['slug']]
            slug = item['slug']
            thumb = (f'<img src="{slug}/assets/{meta["thumb"]}" alt="" loading="lazy">'
                     if meta.get('thumb') else f'<span class="no-thumb">{escape(meta["nav"])}</span>')
            html += (f'<a class="card" href="{slug}/index.html"><div class="thumb">{thumb}</div>'
                     f'<div class="card-body"><p class="card-when">{escape(meta["period"])}</p>'
                     f'<p class="card-title">{escape(meta["title"])}</p>'
                     f'<p class="card-text">{escape(meta.get("summary", ""))}</p>'
                     f'{chips(meta.get("tags", ""))}</div></a>')
        html += '</div>'
    return f'<div class="experiences">{html}</div>'


def main():
    entries = load()
    metas = {slug: meta for slug, (meta, _) in entries.items()}
    if OUT.exists():
        shutil.rmtree(OUT)
    (OUT / 'assets').mkdir(parents=True)
    shutil.copy(ROOT / 'styles.css', OUT / 'styles.css')
    for asset in (ROOT / 'assets').iterdir():
        shutil.copy(asset, OUT / 'assets' / asset.name)

    for slug, (meta, text) in entries.items():
        out = OUT / slug
        (out / 'assets').mkdir(parents=True)
        for asset in (ROOT / 'projects' / slug / 'assets').glob('*'):
            if asset.is_file():
                shutil.copy(asset, out / 'assets' / asset.name)
        body = polish(render(fold_outs(text)))
        when = ' · '.join(x for x in (meta['period'], meta.get('org', '')) if x)
        head = (f'<header class="note-head"><p class="meta">{escape(when)}</p>'
                f'<h1>{escape(meta["title"])}</h1></header>{info_card(meta)}')
        toc = page_toc(body) if meta.get('toc', '').lower() == 'true' else ''
        (out / 'index.html').write_text(page(
            title=meta['title'], description=meta.get('summary', meta['title']), body=body,
            side=side_list(slug, '../', metas), up='../', head=head, toc=toc), encoding='utf-8')

    home_meta, home_text = read_page(ROOT / 'home.md')
    home_text = home_text.replace('{{experiences}}', cards(entries))
    body = polish(render(home_text))
    (OUT / 'index.html').write_text(page(
        title=SITE_TITLE, description=home_meta.get('description', SITE_TITLE), body=body,
        side=side_list(None, '', metas), up='', toc=page_toc(body)), encoding='utf-8')

    (OUT / '404.html').write_text(page(
        title='페이지를 찾을 수 없습니다', description='없는 페이지',
        body=f'<h1>페이지를 찾을 수 없습니다</h1><p>주소가 바뀌었거나 없는 페이지입니다. '
             f'<a href="{SITE_PATH}index.html">처음 화면</a>으로 가세요.</p>',
        side=side_list(None, SITE_PATH, metas), up=SITE_PATH), encoding='utf-8')
    print(f'built home + {len(entries)} experiences -> {OUT.relative_to(ROOT)}/')


if __name__ == '__main__':
    main()
