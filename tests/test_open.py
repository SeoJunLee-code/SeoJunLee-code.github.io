# -*- coding: utf-8 -*-
"""The six published studies and the sponsor page: numbers, forbidden claims, the five-part frame, money, colour.
Source sentences are compared with the source repositories when these sit next to this one (or under OPEN_SOURCES); otherwise that test is skipped."""
import colorsys, html, json, os, pathlib, re, unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
O = json.load(open(ROOT / "data/open.json", encoding="utf-8"))
S = json.load(open(ROOT / "data/support.json", encoding="utf-8"))
SRC = pathlib.Path(os.environ.get("OPEN_SOURCES", ROOT.parent))
PAGES = {(l, i): ROOT / ("ko" if l == "ko" else "") / "open" / i / "index.html" for l in ("en", "ko") for i in O["studies"]}
JOIN = {l: ROOT / ("ko" if l == "ko" else "") / "join/index.html" for l in ("en", "ko")}
SUPPORT = {l: ROOT / ("ko" if l == "ko" else "") / "support/index.html" for l in ("en", "ko")}
ARXIV = r"arXiv (\d{4}\.\d{5})"
# Digits that are names, not results.
NAMES = r"Qwen2\.5|MATH-500|GSM8K|OLMo-2|2022|2024|Box2D|2D|95%|numpy==[\d.]+|python3|exp[24]-\w+|a4_sim|b4_placement|k8s|c_depth|8비트|8-bit|SRAM"

def main_text(p):
    m = re.search(r"<main.*?</main>", p.read_text(encoding="utf-8"), re.S).group(0)
    m = re.sub(r'<nav class="onext.*?</nav>|<section class="cta.*?</section>', " ", m, flags=re.S)
    m = re.sub(r'<div class="acc (?!off).*?</dl>', " ", m, flags=re.S)  # the holder of a bank account is the owner's choice to show
    return html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", m)))
def tokens(s): return set(re.findall(r"\d+(?:,\d{3})*(?:\.\d+)?", s))
def norm(s): return re.sub(r"\s+", " ", s.replace("**", ""))


class OpenStudies(unittest.TestCase):
    def test_every_number_has_a_source(self):
        for (l, i), p in PAGES.items():
            allowed = tokens(" ".join(v["show"] for v in O["studies"][i]["numbers"].values()))
            if i == "h1": allowed |= {"1"}                     # one block is 1%
            if i == "ai-found-algorithms": allowed |= {"200"}  # machines per square in the drawing
            got = tokens(re.sub(NAMES, " ", re.sub(ARXIV, " ", main_text(p))))
            self.assertEqual(got - allowed, set(), (l, i))

    def test_shown_number_matches_its_source_form(self):
        for i, st in list(O["studies"].items()) + [("kiln", O["kiln"])]:
            for k, v in st["numbers"].items():
                with self.subTest(i, key=k):
                    self.assertIn(v["src"].split()[0].strip("+"), v["quote"].replace("+", ""))
                    show, src = ([float(x.replace(",", "")) for x in re.findall(r"\d+(?:,\d{3})*(?:\.\d+)?", s)] for s in (v["show"], v["src"]))
                    same = show[:1] == src[-1:] or show[:1] == src[:1] or abs(show[0] - src[0] * 100) < .051
                    self.assertTrue(same, (v["show"], v["src"]))

    def test_quotes_exist_in_the_sources(self):
        seen = 0
        for i, st in list(O["studies"].items()) + [("kiln", O["kiln"])]:
            base = next((d for d in (SRC / st["repo"], SRC / st["repo"].lower(), SRC / "seojunlee-code" / st["repo"]) if d.is_dir()), None)
            if not base: continue
            text = norm(" ".join(f.read_text(encoding="utf-8") for f in base.glob("README*.md")))
            for v in list(st["numbers"].values()) + st.get("rows", []):
                if v.get("file") == "LIST": continue
                seen += 1
                self.assertIn(norm(v["quote"]), text, (i, v["quote"]))
            for l in ("en", "ko"):
                if i != "kiln" and i != "h1" and i != "concept-engine":
                    for a in re.findall(ARXIV, main_text(PAGES[l, i])):
                        self.assertTrue(any(a in f.read_text(encoding="utf-8", errors="ignore") for f in base.rglob("*.md")), (i, a))
        if not seen: self.skipTest("source repositories not here")

    def test_same_five_parts(self):
        heads = {"en": ["Asked", "Did", "Found", "Earlier work", "Reproduce"], "ko": ["물은 것", "한 일", "나온 것", "겹치는 앞선 연구", "재현 방법"]}
        for (l, i), p in PAGES.items():
            t = p.read_text(encoding="utf-8")
            five = re.search(r'<div class="five">.*?<section class="cta', t, re.S).group(0)
            self.assertEqual(re.findall(r"<h2>(.*?)</h2>", five), heads[l], p)
            self.assertIn(f'&quot;id&quot;: &quot;{i}&quot;', t); self.assertEqual(len(re.findall(r'<ol class="beats"', t)), 1); self.assertIn("<pre><code>", t); self.assertIn("support/", t)

    def test_forbidden_claims(self):
        bad = r"세계 최초|미해결|0\.66|3\.4\s?%|8\.9|world'?s first|first in the world|first ever|unsolved|open problem|이서준|서준"
        for p in [*PAGES.values(), *SUPPORT.values(), *JOIN.values(), ROOT / "research/index.html", ROOT / "ko/research/index.html"]:
            text = re.sub(r"(flawed code|결함 있는 코드)\s+−3\.4%", r"\1", main_text(p))  # the first measurement, shown only as the wrong one
            self.assertIsNone(re.search(bad, text, re.I), p)

    def test_study_a_wording(self):
        self.assertIn("2배 목표는 미달, 성과는 있음, 이어 감", main_text(PAGES["ko", "rom-weights"]))

    def test_support_money(self):
        R, K = S["research"], S["kiln"]
        self.assertEqual(R["tiers_won"][0] * R["goal_people"], R["goal_won"])
        t = main_text(SUPPORT["ko"])
        for x in ("월 30만 원", "월 1만 원", "월 3만 원", "상한은 없습니다", "한국 계좌", "1월 16일", "AI가 첫 사용자인 게임 엔진"): self.assertIn(x, t)
        for p in SUPPORT.values():
            h, t = p.read_text(encoding="utf-8"), main_text(p)
            scenes = {d["id"]: d for d in (json.loads(html.unescape(x)) for x in re.findall(r'data-scene="([^"]*)"', h))}
            self.assertEqual((scenes["support"]["v"]["people"], scenes["kiln"]["v"]["people"]), (R["people"], K["people"]))
            shown = set(re.findall(r"\d{2,6}-\d{2,6}-\d{2,7}(?!\d)", t.replace(S["as_of"], "")))
            shown |= set(re.findall(r'class="acc-n">([^<]*)<', h))
            full = [a for a in S["accounts"].values() if all(a.values())]
            self.assertEqual(h.count('class="acc off'), 2 - len(full)); self.assertEqual(h.count('class="acc-n"'), len(full))
            self.assertLessEqual(shown, {a["number"] for a in full}, "an account number that is not in data/support.json")

    def test_join_page(self):
        """The two numbers have a source, nobody is asked for a login, and closed repositories are not linked."""
        public = json.load(open(ROOT / "tools/public_repos.json", encoding="utf-8")); ask = {"ko": "API 키는 보내지 마세요", "en": "Never send a password or an API key"}
        for l, p in JOIN.items():
            h, t = p.read_text(encoding="utf-8"), main_text(p)
            self.assertIn(ask[l], t); self.assertRegex(t, "40[~–]150")
            for u, is_open in public.items():
                if not is_open: self.assertNotIn(f'href="{u}', h)
            self.assertIn('join/"', SUPPORT[l].read_text(encoding="utf-8")); self.assertTrue((ROOT / f"assets/img/open/join-{l}.webp").exists())

    def test_scenes(self):
        """No result and no copy in the script; every number in a scene's data has a source; every still exists."""
        js = (ROOT / "assets/js/motion.js").read_text(encoding="utf-8")
        self.assertIsNone(re.search(r"[가-힣]", js)); self.assertIsNone(re.search(r"\.t\('[^']*\d", js))
        for (l, i), p in PAGES.items():
            d = json.loads(html.unescape(re.search(r'data-scene="([^"]*)"', p.read_text(encoding="utf-8")).group(1)))
            n = O["studies"][i]["numbers"]
            self.assertEqual(d["s"], {k: v["show"] for k, v in n.items()})
            for k, v in d["v"].items():
                if k in n and "v" in n[k]: self.assertEqual(v, n[k]["v"])
            allowed = tokens(" ".join(v["show"] for v in n.values()))
            self.assertLessEqual(tokens(re.sub(NAMES, " ", " ".join(str(x) for x in d["labels"].values()))), allowed)
            for f in (f"{i}-{l}.webp", f"{i}.webp"): self.assertTrue((ROOT / "assets/img/open" / f).exists(), f)
        self.assertEqual(sum(x == "X" for r in re.search(r"var Q = \[(.*?)\]", js).group(1) for x in r), S["research"]["goal_people"])

    def test_no_purple(self):
        css = (ROOT / "assets/css/site.css").read_text(encoding="utf-8")
        new = css[css.index("/* the six published studies"):css.index("/* long text */")]
        svg = (ROOT / "assets/js/motion.js").read_text(encoding="utf-8")
        for h in set(re.findall(r"#[0-9a-f]{6}", new + svg)):
            r, g, b = (int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)); hue, _, s = colorsys.rgb_to_hls(r, g, b)
            self.assertFalse(s > .3 and 245 / 360 < hue < 330 / 360, h)


if __name__ == "__main__": unittest.main()
