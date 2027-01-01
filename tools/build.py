# -*- coding: utf-8 -*-
"""Build the AEVORIN static site (EN at root, KO under /ko/).
Run: python3 -I tools/build.py --no-fonts        pages only (this is what CI compares against)
     python3 -I tools/build.py                   pages, then re-subset the fonts from tools/fontsrc/ (see README)
Text lives in content.py and casefile.py, charts in charts.py, numbers in data/."""
import html, json, os, pathlib, re, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
from content import build as build_content, BADGES  # noqa: E402
from charts import chart, key_figure  # noqa: E402
from join import JOIN, join_page  # noqa: E402
from openstudies import OIDS, S as SUPPORT, REPOS as OPEN_REPOS, SUP, T as OPEN_T, open_list, open_page, support_page  # noqa: E402
from answers import ANSWERS  # noqa: E402

D = json.load(open(ROOT / "data/research.json", encoding="utf-8"))
LANGS = ("en", "ko")
SITE = "https://seojunlee-code.github.io"
# The research order everywhere (home list, index, previous/next): four themes of three.
THEMES = (("Using language models", "언어모델 쓰기", ("h1", "context-compaction", "kore")),
          ("Inside the model", "모델 안쪽", ("paper5", "llm-internal-computing", "world-model", "recurrent-depth")),
          ("Memory, creativity, responsibility", "기억, 창의성, 책임", ("ai-forgetting-review", "ai-creativity", "ai-responsibility")),
          ("Algorithms and languages", "알고리즘과 언어", ("algorithm-innovation", "ai-found-algorithms", "newlang", "benchmark-graders")),
          ("Machines and signals", "기계와 신호", ("rom-weight", "apts-x", "anc-fxapa")))
RIDS = tuple(i for t in THEMES for i in t[2])
PAGES = ["", "research/", "projects/", "evidence/", "about/", "support/", "join/"] + [f"research/{i}/" for i in RIDS] + [f"open/{i}/" for i in OIDS]
MOVED = {"contact/": "about/#contact"}  # old address -> new place; a small redirect page keeps old links working
STATUS_ORDER = ("refuted", "mixed", "partial", "exploratory", "progress", "prototype")
REPO = {"llm-internal-computing": "https://github.com/SeoJunLee-code/llm-internal-computing",
        "h1": "https://github.com/SeoJunLee-code/h1-majority-vote-backfire"}  # KORE repo link intentionally omitted
# Links are switched on only after the repository is verified public (see tools/public_repos.json).
PUBLIC = json.load(open(ROOT / "tools/public_repos.json"))
PILLS = {"en": ["AI-assisted implementation", "No independent review"], "ko": ["AI 보조 구현", "독립 검토 없음"]}
GITHUB = "https://github.com/SeoJunLee-code"
OG_IMAGE = ROOT / "assets/img/og.png"

# Copy that belongs to the page design rather than to a study.
UI = {
    "en": dict(lead="I run small experiments on AI, and build the tools they need. What failed is published next to what held.",
               key={"refuted": "refuted", "mixed": "mixed", "partial": "partly reproduced", "exploratory": "exploratory", "progress": "in progress", "prototype": "prototype"},
               strip="All seventeen studies", key_head="Colour is the verdict", key_note="Blue held up. Red did not. White is still open.",
               hint="Click the wall.", keep=("By content", "By recency"), keep_note="100 blocks = every turn that was needed. Sunken ones were forgotten.", base="cost of keeping everything = 1", votes="1 block = 1 problem the model sometimes solves. Black: the majority was wrong.",
               still=("Stop motion", "Start motion"), every="Show all", shown="studies shown",
               read="Read the study", all_r="All seventeen studies", built="Things I built", play="Play it here", keys="Arrow keys or WASD to move, Z or Space to act.", more_p="All projects",
               oss="Fixes sent to other people's projects", more_o="All contributions", caption="Four example scenes from the Kiln repository, running in the browser",
               contact="Contact", contact_body="GitHub is the place to reach me for now.", moved="This page has moved to About.", others="Other projects", private="Repository is private",
               r_title="Research", r_lead="Small experiments on AI, each with a question, a result and a way to check it. What failed is here too.",
               p_lead="Games, engines and tools. Kiln is public; the others are still private.", play_title="Kiln game, playable"),
    "ko": dict(lead="AI에 관한 작은 실험을 하고, 그 실험에 쓸 도구를 만듭니다. 틀린 결과도 맞은 결과와 똑같이 싣습니다.",
               key={"refuted": "반증", "mixed": "혼합", "partial": "부분 재현", "exploratory": "탐색", "progress": "진행 중", "prototype": "프로토타입"},
               strip="연구 17건", key_head="색이 곧 판정입니다", key_note="파랑은 버틴 결과, 빨강은 반증된 결과, 흰색은 아직 모르는 것입니다.",
               hint="벽을 눌러 보세요.", keep=("내용 기준", "최근성 기준"), keep_note="블록 100개 = 필요한 턴 전체. 꺼진 블록은 잊은 턴입니다.", base="전부 유지할 때의 비용 = 1", votes="블록 1개 = 모델이 때때로 맞히는 문제 1개. 검은 블록은 다수결이 틀린 문제입니다.",
               still=("모션 끄기", "모션 켜기"), every="전체 보기", shown="건 표시 중",
               read="연구 보기", all_r="연구 17건 전체 보기", built="직접 만든 것", play="여기서 플레이", keys="방향키나 WASD로 움직이고, Z나 스페이스로 동작합니다.", more_p="프로젝트 전체 보기",
               oss="다른 사람의 프로젝트에 보낸 수정", more_o="기여 전체 보기", caption="Kiln 저장소의 예제 장면 네 개이며, 브라우저에서 실행한 화면입니다",
               contact="연락", contact_body="지금은 GitHub로 연락을 받습니다.", moved="이 페이지는 소개로 옮겼습니다.", others="다른 프로젝트", private="비공개 저장소",
               r_title="연구", r_lead="AI에 관한 작은 실험입니다. 무엇을 물었고 무엇이 나왔는지, 직접 확인하는 방법까지 적었습니다. 틀린 결과도 그대로 둡니다.",
               p_lead="게임과 엔진, 도구입니다. Kiln은 공개했고 나머지는 아직 비공개입니다.", play_title="플레이할 수 있는 Kiln 게임"),
}
FEATURED = ("h1", "ai-forgetting-review", "context-compaction")  # the three studies the block wall acts out
KILN_SCENES = ("orchard3d", "boulders3d", "windmill", "garden")

MARK = ('<svg class="mark" viewBox="0 0 64 64" aria-hidden="true" focusable="false"><path d="M8 56 27 8H37L56 56H44L32 24 20 56Z"/><path class="mk-bar" d="M26 44H38V56H26Z"/></svg>')

def page_dir(lang, path): return ROOT / ("ko" if lang == "ko" else "") / path
def rel(frm: pathlib.Path, to: pathlib.Path, trailing=True):
    r = os.path.relpath(to, frm).replace(os.sep, "/")
    r = "./" if r == "." else r
    return r + ("/" if trailing and not r.endswith("/") else "")
def link(lang, path, tolang, topath):
    return rel(page_dir(lang, path), page_dir(tolang, topath))
def url(lang, path): return f"{SITE}/{'ko/' if lang == 'ko' else ''}{path}"
def plain(s):  # tags removed, entities decoded: safe input for html.escape in attributes
    return html.unescape(re.sub(r"<[^>]+>", "", s)).strip()
def attr(s): return html.escape(plain(s), quote=True)

def badge(lang, kind): return f'<span class="badge b-{kind}">{BADGES[lang][kind]}</span>'

def h2_text(t):  # heading text without the evidence tag, for the table of contents
    return re.sub(r"<[^>]+>", "", re.sub(r'<span class="ev[^"]*">.*?</span>', "", t)).strip()

def render_blocks(blocks, stacked=False):
    """Returns (html, [(id, text) for each h2])."""
    out, heads = [], []
    for b in blocks:
        t = b[0]
        if t == "h2":
            hid = f"s{len(heads) + 1}"; heads.append((hid, h2_text(b[1])))
            out.append(f'<h2 id="{hid}">{b[1]}</h2>')
        elif t == "p": out.append(f"<p>{b[1]}</p>")
        elif t == "ul": out.append("<ul>" + "".join(f"<li>{i}</li>" for i in b[1]) + "</ul>")
        elif t == "note": out.append(f'<div class="note n-{b[2]}">{b[1]}</div>')
        elif t == "table":
            head = "".join(f"<th>{x}</th>" for x in b[1]); rows = "".join("<tr>" + "".join(f'<td data-h="{attr(h)}">{c}</td>' if len(b[1]) == 4 and h == b[1][-1] and stacked else f"<td>{c}</td>" for h, c in zip(b[1], r)) + "</tr>" for r in b[2])
            out.append(f'<div class="tw-scroll"><table><thead><tr>{head}</tr></thead><tbody>{rows}</tbody></table></div>')
        elif t == "kv": out.append('<dl class="kv">' + "".join(f"<dt>{k}</dt><dd>{v}</dd>" for k, v in b[1]) + "</dl>")
    return "\n".join(out), heads

def head_meta(lang, path, title, desc, og_type):
    other = "ko" if lang == "en" else "en"
    canon = url(lang, path)
    img = (f'<meta property="og:image" content="{SITE}/assets/img/og.png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">'
           if OG_IMAGE.exists() else "")
    return (f'<link rel="canonical" href="{canon}">\n'
            f'<link rel="alternate" hreflang="en" href="{url("en", path)}"><link rel="alternate" hreflang="ko" href="{url("ko", path)}"><link rel="alternate" hreflang="x-default" href="{url("en", path)}">\n'
            f'<meta property="og:site_name" content="AEVORIN"><meta property="og:title" content="{title}"><meta property="og:description" content="{desc}">'
            f'<meta property="og:url" content="{canon}"><meta property="og:type" content="{og_type}">'
            f'<meta property="og:locale" content="{"en_US" if lang == "en" else "ko_KR"}"><meta property="og:locale:alternate" content="{"en_US" if other == "en" else "ko_KR"}">{img}'
            f'<meta name="twitter:card" content="{"summary_large_image" if img else "summary"}">\n')


def panel(kind): return f"panel p-{kind}"
def pills(lang): return "".join(f"<span>{x}</span>" for x in PILLS[lang])
def figure_size(s): return f"n{min(6, max(1, len(s)))}"  # css picks a type size from the number of characters

def shell(lang, path, C, title, body, home=False, active="", desc="", og_type="website", absolute=False):
    """absolute=True (404 page): every asset and link is root-absolute, no canonical/hreflang/og, noindex."""
    A, U = C["aria"], UI[lang]
    if absolute:
        assets = "/assets"
        lk = lambda tolang, topath: "/" + ("ko/" if tolang == "ko" else "") + topath
    else:
        assets = rel(page_dir(lang, path), ROOT / "assets", trailing=False)
        lk = lambda tolang, topath: link(lang, path, tolang, topath)
    items = [(p, l) for p, l in C["nav"] if p in ("research/", "projects/", "evidence/", "about/", "support/")]
    nav = "".join(f'<a href="{lk(lang, p)}"{" aria-current=\"page\"" if p == active else ""}>{l}</a>' for p, l in items)
    sw_path = "" if absolute else path
    sw = (f'<div class="lang" role="group" aria-label="{A["lang"]}">'
          + "".join(f'<a{" aria-current=\"true\"" if lang == l else ""} href="{lk(l, sw_path)}" hreflang="{l}" lang="{l}">{n}</a>' for l, n in (("en", "EN"), ("ko", "KR"))) + "</div>")
    full_title = html.escape(title if home else f"{title} · AEVORIN", quote=True)
    d = attr(desc or C["desc"])
    en_attr = ' lang="en"' if lang == "ko" else ""
    meta = '<meta name="robots" content="noindex">\n' if absolute else head_meta(lang, path, full_title, d, og_type)
    preload = "".join(f'<link rel="preload" as="font" type="font/woff2" crossorigin href="{assets}/fonts/{f}.woff2">' for f in ("wanted", "anybody"))
    B = C["brand"]
    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{full_title}</title><meta name="description" content="{d}"><meta name="theme-color" content="{"#2a3bff" if home else "#eceef2"}">
{meta}<link rel="icon" href="{assets}/img/favicon.svg" type="image/svg+xml">
{preload}<link rel="stylesheet" href="{assets}/css/site.css">
<script>document.documentElement.classList.add('js')</script></head>
<body class="{"home" if home else "inner"}">
<a class="skip" href="#main">{B["skip"]}</a>
<header class="nav"><a class="logo" href="{lk(lang, "")}" aria-label="AEVORIN">{MARK}<span>AEVORIN</span></a>
<nav class="menu" aria-label="{A["main"]}">{nav}</nav>{sw}</header>
{body}
<footer class="foot{" slim" if "data-stagehost" in body or active == "research/" and path == "research/" else ""}"{' data-wall="slogan"' if home else ""}><p class="slogan"{en_attr}>{B["slogan_a"]}<em>{B["slogan_b"]}</em></p>
<div class="foot-in"><p{en_attr}>{B["support"]}</p><div class="foot-links">{nav}<a href="{GITHUB}" rel="noopener">GitHub ↗</a></div></div>
</footer>
<script src="{assets}/js/site.js" defer></script>{f'<script src="{assets}/js/wall.js" defer></script>' if home else ""}{f'<script src="{assets}/js/motion.js" defer></script>' if "data-stagehost" in body else ""}
</body></html>"""

def key_list(lang, C):
    counts = {k: sum(1 for r in C["research"] if r["badge"] == k) for k in STATUS_ORDER}
    assert sum(counts.values()) == len(C["research"]), "a study uses a badge kind missing from STATUS_ORDER"
    chips = "".join(f'<li><i class="sw p-{k}"></i>{UI[lang]["key"][k]} <b>{n}</b></li>' for k, n in counts.items() if n)
    return f'<ul class="key">{chips}</ul>'

def ledger(lang, path, by_id):
    """The home page list: every study as figure, question, answer and verdict, grouped by theme."""
    out = []
    for name in THEMES:
        rows = []
        for rid in name[2]:
            r = by_id[rid]; fig, cap = key_figure(rid, D); q, a, why = ANSWERS[lang][rid]
            rows.append(f'<li><a class="row-s p-{r["badge"]} {figure_size(fig)}" data-id="{rid}" href="{link(lang, path, lang, f"research/{rid}/")}">'
                        f'<span class="rs-fig"><b>{fig}</b><span>{cap[0 if lang == "en" else 1]}</span></span>'
                        f'<span class="rs-q"><b>{q}</b><span>{r["title"]}</span></span><span class="rs-a"><b>{a}</b> {why}</span>'
                        f'<span class="rs-v">{BADGES[lang][r["badge"]]}</span></a></li>')
        out.append(f'<section class="led"><h3>{name[0 if lang == "en" else 1]}</h3><ul>{"".join(rows)}</ul></section>')
    return f'<div class="ledger">{"".join(out)}</div>'

def poster(lang, path, r):
    fig, cap = key_figure(r["id"], D); q, a, why = ANSWERS[lang][r["id"]]
    return (f'<a class="poster {panel(r["badge"])} {figure_size(fig)}" data-id="{r["id"]}" href="{link(lang, path, lang, f"research/{r["id"]}/")}">'
            f'<span class="ps-top"><span class="ps-verdict">{BADGES[lang][r["badge"]]}</span></span>'
            f'<span class="ps-chart draw" aria-hidden="true">{chart(r["id"], lang, D)}</span>'
            f'<span class="ps-fig" aria-hidden="true"><b>{fig}</b> <span>{cap[0 if lang == "en" else 1]}</span></span>'
            f'<h3>{r["title"]}</h3><p class="ps-q">{q}</p><p class="ps-a"><b>{a}</b> {why}</p></a>')

def wall(rid, lang):
    """What the block wall (assets/js/wall.js) builds behind a featured study: its data attributes and its labels.
    Every number comes from data/research.json; the still chart next to it shows the same study without WebGL."""
    U = UI[lang]
    if rid == "h1":  # one block per problem with a split vote; the raised ones are those the majority got wrong
        cs = D["h1_condB"]["conditions"]
        kind, groups, top = "votes", [[round(c["backfire"] * c["n_nondegenerate"]), c["n_nondegenerate"]] for c in cs], 0
        labels = [f'{ {"gsm8k": "GSM8K", "math500": "MATH-500"}[c["dataset"]]} {c["model"]} <b>{g[0]} / {g[1]}</b>' for c, g in zip(cs, groups)] + [U["votes"]]
    elif rid == "ai-forgetting-review":  # one tile per percent of the needed turns
        h = D["forgetting"]["d"]["h5"]
        kind, groups, top = "kept", [[h["perword"]], [h["lru"]]], 100
        labels = [f'{n} <b>{v[0]:.1f}%</b>' for n, v in zip(U["keep"], groups)] + [U["keep_note"]]
    elif rid == "context-compaction":
        G = {r[0]: r[2]["G5"] for r in D["context"]["rel_g0"]}
        pick = (("Sonnet T4", "Sonnet 98K"), ("Sonnet T5", "Sonnet 235K"), ("Opus T3", "Opus 206K"), ("Haiku T3", "Haiku 247K"))
        kind, groups, top = "cost", [[G[k][0]] for k, _ in pick], 1.6
        labels = [f'{n} <b>{G[k][0]:.2f}×</b>' for k, n in pick] + [U["base"]]
    return (f' data-wall="{kind}" data-max="{top}" data-groups="{json.dumps(groups, separators=(",", ":"))}"',
            f'<div class="lbs" aria-hidden="true">{"".join(f"<span class={chr(34)}lb{chr(34)}>{x}</span>" for x in labels)}</div>')

def featured(lang, path, C, by_id):
    U = UI[lang]; out = []
    for rid in FEATURED:
        q, a, _ = ANSWERS[lang][rid]; r = by_id[rid]; attrs, labels = wall(rid, lang)
        out.append(f'<section class="feat {panel(r["badge"])}" data-id="{rid}"{attrs}><div class="feat-in"><div class="feat-t"><h2>{q}</h2><p class="answer">{a}</p><p class="one">{r["one"]}</p>'
                   f'<a class="go" href="{link(lang, path, lang, f"research/{rid}/")}">{U["read"]}<span class="vh">: {r["title"]}</span> →</a></div>'
                   f'<div class="feat-c draw" role="img" aria-label="{attr(r["one"])}">{chart(rid, lang, D)}</div>{labels}</div></section>')
    return f'<div class="feats">{"".join(out)}</div>'

def kiln_stage(lang, path, C):
    """A still that turns into the live engine on click; the plain link next to it works without JavaScript."""
    k, U = C["projects"]["items"][0], UI[lang]
    img = lambda n: rel(page_dir(lang, path), ROOT / f"assets/img/kiln/{n}.webp", trailing=False)
    thumbs = "".join(f'<button type="button" data-scene="{n}" data-img="{img(n)}"{" aria-pressed=\"true\"" if i == 0 else " aria-pressed=\"false\""}><img src="{img(n)}" alt="{n}" width="480" height="270" loading="lazy"></button>' for i, n in enumerate(KILN_SCENES))
    return (f'<figure class="stage" data-demo="{k["demo"]}" data-title="{U["play_title"]}"><div class="screen"><img src="{img(KILN_SCENES[0])}" alt="{U["caption"]}" width="1440" height="810" loading="lazy">'
            f'<button type="button" class="play">{U["play"]}</button></div><div class="thumbs">{thumbs}</div><figcaption class="fine">{U["keys"]}</figcaption></figure>')

def kiln_section(lang, path, C, record=False):
    k, U = C["projects"]["items"][0], UI[lang]
    h, more = ("h2", "") if record else ("h2", f'<p class="k-more"><a href="{link(lang, path, lang, "projects/")}">{U["more_p"]} →</a></p>')
    rec = f'<div class="k-rec"><h3>{k["record_head"]}</h3><ul>{"".join(f"<li>{x}</li>" for x in k["record"])}</ul></div>' if record else ""
    wl = "" if record else ' data-wall="night"'
    return (f'<section class="kiln" id="kiln"{wl}><div class="k-t"><{h}>{k["title"]}</{h}><p class="k-sub">{k["sub"]}</p><p>{k["body"]}</p><p class="fine">{k["ai"]}</p>'
            f'<p class="links"><a class="go" href="{k["demo"]}" rel="noopener">{k["demo_label"]} ↗</a><a class="go" href="{k["repo"]}" rel="noopener">GitHub ↗</a></p>{more}</div>{kiln_stage(lang, path, C)}{rec}</section>')

def pr_state(C, x): return f'<span class="st st-{x["state"]}">{C["contrib"]["states"][x["state"]]}</span>'
def pr_rows(C, prs):
    return "".join(f'<li>{pr_state(C, x)}<a href="{x["url"]}" rel="noopener" lang="en"><b>{x["repo"].split("/")[1]}</b> <span class="prn">#{x["number"]}</span></a>'
                   f'<span class="ct" lang="en">{html.escape(x["title"], quote=False)}</span></li>' for x in prs)

def legend(lang, C):
    L = C["badge_legend"]
    assert set(L) == set(BADGES[lang]), "badge legend must define every badge kind"
    n = {k: sum(1 for r in C["research"] if r["badge"] == k) for k in STATUS_ORDER}
    items = "".join(f'<div class="p-{k}"><dt><button type="button" data-verdict="{k}" aria-pressed="false">{BADGES[lang][k]} <b>{n[k]}</b></button></dt><dd>{L[k]}</dd></div>' for k in STATUS_ORDER)
    U = UI[lang]
    return (f'<dl id="legend" class="legend" aria-label="{C["labels"]["legend"]}">{items}</dl>'
            f'<p class="showing" hidden><span role="status" data-unit="{U["shown"]}"></span> <button type="button" data-verdict="">{U["every"]}</button></p>')

def pager(lang, path, C, rid):
    R, L = C["research"], C["labels"]
    i = [r["id"] for r in R].index(rid)
    out = []
    for j, side, label in ((i - 1, "prev", L["prev"]), (i + 1, "next", L["next"])):
        if 0 <= j < len(R):
            r = R[j]
            out.append(f'<a class="pg {panel(r["badge"])}" rel="{side}" href="{link(lang, path, lang, f"research/{r["id"]}/")}"><span>{"← " + label if side == "prev" else label + " →"}</span><b>{r["title"]}</b><span class="pg-q">{ANSWERS[lang][r["id"]][0]}</span></a>')
    return f'<nav class="pager" aria-label="{C["aria"]["pager"]}">{"".join(out)}</nav>'

def casefile(C, r):
    """The seven questions every study page answers in order; question 1 is the study's own research question."""
    texts = [r["q"]] + C["case"][r["id"]]
    assert len(texts) == len(C["case_steps"]) == 7, r["id"]
    items = "".join(f'<li><h3>{t}</h3><p>{x}</p></li>' for (t, q), x in zip(C["case_steps"], texts))
    return f'<section class="case" aria-labelledby="case-h"><h2 id="case-h">{C["case_labels"]["head"]}</h2><ol>{items}</ol></section>'

def inner_head(title, lead=""):
    return f'<header class="phead"><h1>{title}</h1>{f"<p>{lead}</p>" if lead else ""}</header>'

def build_site():
    for lang in LANGS:
        C = build_content(lang, D); en = lang == "en"; L = C["labels"]; U = UI[lang]
        by_id = {r["id"]: r for r in C["research"]}
        assert set(by_id) == set(RIDS) == set(C["case"]), "every study needs a theme and a case file"
        C["research"] = [by_id[i] for i in RIDS]
        en_attr = ' lang="en"' if lang == "ko" else ""
        for path in PAGES:
            pd = page_dir(lang, path); pd.mkdir(parents=True, exist_ok=True)
            desc = C["descs"].get(path, "")
            if path == "":
                CB = C["contrib"]
                shown = [x for x in CB["prs"] if x["state"] != "closed"]
                oss = (f'<section class="oss"><div class="oss-t"><h2>{U["oss"]}</h2><p>{CB["counts"]}</p><a class="go" href="{link(lang, path, lang, "projects/")}#contrib">{U["more_o"]} →</a></div>'
                       f'<ul class="prs">{pr_rows(C, shown)}</ul></section>')
                body = (f'<canvas id="wall" aria-hidden="true"></canvas><main id="main" tabindex="-1"><section class="hero" data-wall="hero"><h1 class="brand"><span>AEVORIN</span></h1>'
                        f'<div class="intro"><p class="lead">{U["lead"]}</p><div class="intro-r"><p class="ident"{en_attr}>{C["brand"]["identity"]}</p><p class="hint">{U["hint"]} <button type="button" class="still" data-on="{U["still"][0]}" data-off="{U["still"][1]}">{U["still"][0]}</button></p></div></div></section>'
                        f'{featured(lang, path, C, by_id)}'
                        f'<section class="twelve"><div class="tw-head"><h2>{U["strip"]}</h2><div><p class="fine">{U["key_note"]}</p>'
                        f'<a class="keylink" href="{link(lang, path, lang, "research/")}#legend">{key_list(lang, C)}</a></div></div>{ledger(lang, path, by_id)}'
                        f'<p class="all"><a href="{link(lang, path, lang, "research/")}">{U["all_r"]} →</a></p></section>{kiln_section(lang, path, C)}{oss}</main>')
                html_ = shell(lang, path, C, C["title"]["home"], body, home=True, desc=desc)
            elif path == "research/":
                groups = "".join(f'<section class="theme" id="{t[2][0]}-theme"><h2>{t[0 if en else 1]}</h2><div class="posters">{"".join(poster(lang, path, by_id[i]) for i in t[2])}</div></section>' for t in THEMES)
                OT = OPEN_T[lang]
                body = (f'<main id="main" tabindex="-1">{inner_head(U["r_title"], U["r_lead"])}{open_list(lang, lambda p: link(lang, path, lang, p), rel(page_dir(lang, path), ROOT / "assets", trailing=False))}'
                        f'<section class="older"><h2>{OT["older"]}</h2><p class="o-lead">{OT["older_lead"]}</p></section>{legend(lang, C)}{groups}</main>')
                html_ = shell(lang, path, C, C["title"]["research"], body, active="research/", desc=desc)
            elif path.startswith("open/"):
                body, r = open_page(path.split("/")[1], lang, lambda p: link(lang, path, lang, p), attr, PUBLIC, pills(lang), C["aria"]["pager"], rel(page_dir(lang, path), ROOT / "assets", trailing=False))
                html_ = shell(lang, path, C, r["title"], body, active="research/", desc=f'{r["answer"]} {r["big"]}: {r["cap"]}.', og_type="article")
            elif path == "support/":
                body = support_page(lang, lambda p: link(lang, path, lang, p), GITHUB, C["projects"]["items"][0], attr, rel(page_dir(lang, path), ROOT / "assets", trailing=False))
                html_ = shell(lang, path, C, SUP[lang]["title"], body, active="support/", desc=SUP[lang]["lead"])
            elif path == "join/":
                body = join_page(lang, lambda p: link(lang, path, lang, p), attr, PUBLIC, rel(page_dir(lang, path), ROOT / "assets", trailing=False), C["projects"]["items"][0]["demo"], SUPPORT["contact"]["url"])
                html_ = shell(lang, path, C, JOIN[lang]["title"], body, active="support/", desc=JOIN[lang]["lead"])
            elif path.startswith("research/"):
                rid = path.split("/")[1]; r = by_id[rid]; q, a, _ = ANSWERS[lang][rid]; theme = next(t for t in THEMES if rid in t[2]); DL = C["detail_labels"]; repo = REPO.get(rid)
                rp = (f'<a href="{repo}" rel="noopener">{DL["repo"]} ↗</a>' if repo and PUBLIC.get(repo) else
                      f'<span>{DL["repo"]}: {"not public yet" if en else "공개 예정"}</span>' if repo else "")
                prose, heads = render_blocks(C["pages"][rid])
                toc = (f'<nav class="toc" aria-label="{L["contents"]}"><p>{L["contents"]}</p><ol>'
                       + "".join(f'<li><a href="#{hid}">{t}</a></li>' for hid, t in heads) + "</ol></nav>") if len(heads) >= 6 else ""
                body = (f'<main id="main" tabindex="-1"><header class="study {panel(r["badge"])}"><div class="st-t"><p class="crumb"><a class="back" href="{link(lang, path, lang, "research/")}">← {DL["back"]}</a><a class="back" href="{link(lang, path, lang, "research/")}#{theme[2][0]}-theme">{theme[0 if en else 1]}</a></p>'
                        f'<h1>{r["title"]}</h1><p class="sub">{r["sub"]}</p><p class="ask">{q}</p><p class="result"><b>{a}</b> {r["one"]}</p><p class="tags"><span>{BADGES[lang][r["badge"]]}</span>{pills(lang)}{rp}</p></div>'
                        f'<div class="st-c draw" role="img" aria-label="{attr(r["one"])}">{chart(rid, lang, D)}</div></header>'
                        f'{casefile(C, r)}<div class="read{"" if toc else " solo"}">{toc}<article class="prose">{prose}</article></div>{pager(lang, path, C, rid)}</main>')
                html_ = shell(lang, path, C, f'{r["title"]} — {r["sub"]}', body, active="research/", desc=r["one"], og_type="article")
            elif path == "projects/":
                CB = C["contrib"]
                def proj(i):
                    gh = f'<a class="go" href="{i["repo"]}" rel="noopener">GitHub ↗</a>' if PUBLIC.get(i.get("repo")) else f'<span class="fine">{U["private"]}</span>'
                    return f'<article class="proj"><h3>{i["title"]}</h3><p class="sub">{i["sub"]}</p><p>{i["body"]}</p><p class="fine">{i["ai"]}</p>{gh}</article>'
                body = (f'<main id="main" tabindex="-1">{inner_head(C["projects"]["title"], U["p_lead"])}{kiln_section(lang, path, C, record=True)}'
                        f'<section class="projs"><h2>{U["others"]}</h2><div>{"".join(proj(i) for i in C["projects"]["items"][1:])}</div></section>'
                        f'<section class="oss" id="contrib"><div class="oss-t"><h2>{CB["title"]}</h2><p>{CB["counts"]}</p><p class="fine">{CB["note"]}</p></div><ul class="prs">{pr_rows(C, CB["prs"])}</ul></section></main>')
                html_ = shell(lang, path, C, C["title"]["projects"], body, active="projects/", desc=desc)
            elif path == "evidence/":
                prose, _ = render_blocks(C["evidence"], stacked=True)
                body = f'<main id="main" tabindex="-1">{inner_head(C["title"]["evidence"], C["evidence_lead"])}<article class="prose wide">{prose}</article></main>'
                html_ = shell(lang, path, C, C["title"]["evidence"], body, active="evidence/", desc=desc)
            elif path == "about/":
                prose, _ = render_blocks(C["about"])
                body = (f'<main id="main" tabindex="-1">{inner_head(C["title"]["about"], U["lead"])}<article class="prose about">{prose}</article>'
                        f'<section class="contact" id="contact"><h2>{U["contact"]}</h2><p>{U["contact_body"]}</p><a href="{GITHUB}" rel="noopener">{C["contact"]["link_label"]} ↗</a></section></main>')
                html_ = shell(lang, path, C, C["title"]["about"], body, active="about/", desc=desc)
            (pd / "index.html").write_text(html_, encoding="utf-8")
        for old, new in MOVED.items():
            pd = page_dir(lang, old); pd.mkdir(parents=True, exist_ok=True)
            to = f"../{new}"
            (pd / "index.html").write_text(f'<!doctype html>\n<html lang="{lang}"><head><meta charset="utf-8"><title>AEVORIN</title><meta name="robots" content="noindex">'
                                           f'<meta http-equiv="refresh" content="0; url={to}"><link rel="canonical" href="{url(lang, new.split("#")[0])}"></head>'
                                           f'<body><p><a href="{to}">{U["moved"]}</a></p></body></html>', encoding="utf-8")
        if en:  # one 404 page for the whole site (GitHub Pages serves /404.html), English with a Korean line
            body = (f'<main id="main" tabindex="-1" class="nf"><h1>404</h1><p>{L["nf_body"]}</p><p lang="ko">{L["nf_ko"]}</p>'
                    f'<p class="links"><a class="go" href="/">{L["nf_home"]}</a><a class="go" href="/research/">{L["research"]}</a>'
                    f'<a class="go" href="/ko/" hreflang="ko" lang="ko">{L["nf_ko_link"]}</a></p></main>')
            (ROOT / "404.html").write_text(shell(lang, "", C, C["title"]["notfound"], body, desc="Page not found on AEVORIN.", absolute=True), encoding="utf-8")
    (ROOT / ".nojekyll").write_text("", encoding="utf-8")

def write_seo():
    urls = []
    for lang in LANGS:
        for path in PAGES:
            alts = "".join(f'<xhtml:link rel="alternate" hreflang="{h}" href="{url(l, path)}"/>' for h, l in (("en", "en"), ("ko", "ko"), ("x-default", "en")))
            urls.append(f"<url><loc>{url(lang, path)}</loc>{alts}</url>")
    (ROOT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
                                      + "\n".join(urls) + "\n</urlset>\n", encoding="utf-8")
    (ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n", encoding="utf-8")

def write_assets():
    (ROOT / "assets/img/favicon.svg").write_text(
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" fill="#2a3bff"/>'
        '<path d="M10 54 27 10H37L54 54H43L32 24 21 54Z" fill="#fff"/><path d="M26 43H38V54H26Z" fill="#ff4a2e"/></svg>', encoding="utf-8")

def subset_fonts():
    """tools/fontsrc/WantedSansVariable.ttf and Anybody.ttf (both OFL, see README) -> assets/fonts/*.woff2."""
    src = pathlib.Path(os.environ.get("FONT_SRC", ROOT / "tools/fontsrc"))
    chars = set(map(chr, range(0x20, 0x7F))) | set("‘’“”–—·…→←↗×≥≤±§ε≈−")
    for f in ROOT.rglob("*.html"): chars |= set(f.read_text(encoding="utf-8"))
    jobs = (("WantedSansVariable.ttf", "wanted", "".join(sorted(chars))),
            ("Anybody.ttf", "anybody", "AEVORIN0123456789.,+-−–%/?: "))
    for name, out, txt in jobs:
        if not (src / name).exists(): sys.exit(f"missing {src / name}; run with --no-fonts, or see README")
        lst = src / f"{out}.txt"; lst.write_text(txt, encoding="utf-8")
        subprocess.run([sys.executable, "-m", "fontTools.subset", str(src / name), f"--text-file={lst}", "--flavor=woff2",
                        f"--output-file={ROOT / 'assets/fonts' / (out + '.woff2')}", "--layout-features=kern,liga,calt,ccmp,mark,tnum,case,vert,vrt2", "--no-hinting"], check=True)

if __name__ == "__main__":
    write_assets(); build_site(); write_seo()
    if "--no-fonts" not in sys.argv: subset_fonts()
    print("built", len(PAGES) * len(LANGS), "pages")
