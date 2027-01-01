# -*- coding: utf-8 -*-
"""One chart per study, drawn from data/research.json. The chart is the artwork: there is no decorative illustration.
Every chart is a 640 x 400 SVG that takes its colours from the panel it sits on (see .panel in assets/css/site.css):
  .m  main mark (--fg)   .h  the mark the study is about (--hi)   .s  soft mark   .r  reference line
KORE has no published figures, so its chart is the pipeline, not data."""

W, H = 640, 400
MINUS = "\u2212"


def num(v, d):
    return f"{v:,.{d}f}".replace("-", MINUS)


def text(x, y, s, cls="", anchor="start"):
    a = "" if anchor == "start" else f' text-anchor="{anchor}"'
    return f'<text x="{x:g}" y="{y:g}"{a}{f" class={chr(34)}{cls}{chr(34)}" if cls else ""}>{s}</text>'


def svg(parts):
    return f'<svg class="chart" viewBox="0 0 {W} {H}" focusable="false">{"".join(parts)}</svg>'


def intervals(rows, lo, hi, ref, ref_label, unit="", d=2, sign=False, ref_anchor=None):
    """rows: (label, value, low, high, highlight). A dot with its 95% interval per row, against one reference line."""
    x = lambda v: 10 + (v - lo) / (hi - lo) * (W - 20)
    top, step = 58, (H - 58) / len(rows)
    rx = x(ref)
    anchor = ref_anchor or ("end" if rx > W * .6 else "start" if rx < W * .4 else "middle")
    out = [text(rx if anchor == "middle" else rx + (8 if anchor == "start" else -8), 22, ref_label, "rl", anchor),
           f'<path class="r" d="M{rx:.1f} 0V{H}"/>']
    if anchor == "middle":
        out[1] = f'<path class="r" d="M{rx:.1f} 34V{H}"/>'
    for i, (label, v, a, b, hot) in enumerate(rows):
        y, k = top + i * step, "h" if hot else "m"
        cy = y + min(step - 14, 46)
        val = ("+" if sign and v > 0 else "") + num(v, d) + unit
        out += [f'<g class="row" style="--i:{i}">', text(10, y + 16, label), text(W - 10, y + 16, val, "v", "end")]
        if a is not None:
            out.append(f'<path class="ci {k}" pathLength="1" d="M{x(max(a, lo)):.1f} {cy:.1f}H{x(min(b, hi)):.1f}"/>')
        out += [f'<circle class="dot {k}" cx="{x(v):.1f}" cy="{cy:.1f}" r="11"/>', "</g>"]
    return svg(out)


def bars(rows, top_value, ref=None, ref_label="", unit="", d=2, part_label=""):
    """rows: (label, value, highlight, untrained-or-other part or None)."""
    x = lambda v: v / top_value * (W - 20)
    top = 48 if ref is not None else 0
    step = (H - top) / len(rows)
    out = []
    for i, (label, v, hot, part) in enumerate(rows):
        y, bh = top + i * step, step - 58
        out += [f'<g class="row" style="--i:{i}">', text(10, y + 24, label), text(W - 10, y + 24, num(v, d) + unit, "v", "end"),
                f'<rect class="bar {"h" if hot else "m"}" x="10" y="{y + 38:.1f}" width="{x(v):.1f}" height="{bh:.1f}"/>']
        if part is not None:
            out.append(f'<rect class="bar s" x="10" y="{y + 38:.1f}" width="{x(part):.1f}" height="{bh:.1f}"/>')
            if part_label and i == 0:
                out.append(text(26, y + 38 + bh / 2 + 8, part_label, "in"))
        out.append("</g>")
    if ref is not None:
        rx = 10 + x(ref)
        out += [f'<path class="r" d="M{rx:.1f} 0V{H}"/>', text(rx - 8, 22, ref_label, "rl", "end")]
    return svg(out)


def ranges(rows, hi, ref, ref_label):
    """rows: (label, low, high, value text, highlight). A thick bar from low to high per row, against one reference line."""
    x = lambda v: 10 + v / hi * (W - 20)
    top, step = 58, (H - 58) / len(rows)
    line = "M%.1f 0V28" % x(ref) + "".join(f"M{x(ref):.1f} {top + i * step + 26:.1f}v34" for i in range(len(rows)))  # broken, so it never crosses a label
    out = [text(x(ref) + 8, 22, ref_label, "rl")]
    for i, (label, a, b, val, hot) in enumerate(rows):
        y, k = top + i * step, "h" if hot else "m"
        out.append(f'<g class="row" style="--i:{i}">{text(10, y + 16, label)}{text(W - 10, y + 16, val, "v", "end")}'
                   f'<rect class="bar {k}" x="{x(a):.1f}" y="{y + 30:.1f}" width="{x(b) - x(a):.1f}" height="26"/></g>')
    return svg(out + [f'<path class="r" d="{line}"/>'])


def cells(n, cols, size, ox, oy, start=0, count=None):
    """Path for `count` squares of a grid with `cols` columns, beginning at cell `start`."""
    g = size * .16
    s = size - g
    return "".join(f"M{ox + (k % cols) * size:.1f} {oy + (k // cols) * size:.1f}h{s:.1f}v{s:.1f}h-{s:.1f}z"
                   for k in range(start, start + (n if count is None else count)))


def chart(rid, lang, D):
    en = lang == "en"
    t = lambda a, b: a if en else b
    if rid == "h1":
        name = {"gsm8k": "GSM8K", "math500": "MATH-500"}
        rows = [(f'{name[c["dataset"]]} · {c["model"]}', c["backfire"] * 100, c["ci"][0] * 100, c["ci"][1] * 100, True) for c in D["h1_condB"]["conditions"]]
        return intervals(rows, 0, 60, 50, t("hypothesis: above 50%", "가설: 50% 초과"), "%", 0)
    if rid == "context-compaction":
        G = {r[0]: r[2]["G5"] for r in D["context"]["rel_g0"]}
        pick = [("Sonnet T4", "Sonnet · 98K"), ("Sonnet T5", "Sonnet · 235K"), ("Opus T3", "Opus · 206K"), ("Haiku T3", "Haiku · 247K")]
        return intervals([(l, *G[k], k == "Haiku T3") for k, l in pick], 0, 2, 1, t("cost of keeping everything = 1", "전부 유지할 때의 비용 = 1"), "×")
    if rid == "ai-forgetting-review":
        F = D["forgetting"]
        rows = [(t("Content vs recency", "내용 기준 vs 최근성"), *F["d"]["h5"]["diff"], True),
                (t("Policy vs shortest-first", "학습 정책 vs 짧은 것 우선"), *F["e"]["perword_minus_shortest"], False),
                (t("Learned vs uniform rehearsal", "학습한 복습 vs 균등 복습"), *F["f"]["h10"], False)]
        return intervals(rows, -5, 15, 0, t("no difference", "차이 없음"), t(" pp", "%p"), 1, True)
    if rid == "paper5":
        P, B = D["paper5"]["phase1i"]["det_d0_lf"], D["paper5"]["phase2b"]["main"]
        rows = [(t("First look", "처음 본 신호"), P["total"]["v"], *P["total"]["ci"], False),
                (t("Training setting alone", "학습 설정만으로"), P["kscore"]["v"], *P["kscore"]["ci"], False),
                (t("What is left", "설정을 뺀 나머지"), P["resk"]["v"], *P["resk"]["ci"], False),
                (t("Stricter follow-up", "더 엄격한 후속 실험"), B["auroc"], *B["ci"], True)]
        return intervals(rows, .4, 1, .5, t("chance = 0.5", "우연 = 0.5"), "", 3)
    if rid == "ai-creativity":
        E = D["creativity"]["exp2_recomputed"]
        return bars([(t("Expand as is", "그대로 발전"), E["expand"]["retention"], False, None),
                     (t("Anchor the core", "핵심을 고정"), E["anchor"]["retention"], False, None),
                     (t("Critique and improve", "비판하고 개선"), E["refine"]["retention"], True, None)], 5)
    if rid == "apts-x":
        C = D["aptsx"]["coverage_after_shift"]
        return bars([(t("Fixed 2×", "고정 2배"), C["fixed_2x"], False, None),
                     (t("Rolling", "롤링 재보정"), C["rolling_conformal_90"], True, None),
                     (t("Adaptive", "적응형 재보정"), C["aci_90"], True, None)], 100, 90, t("target 90%", "목표 90%"), "%")
    if rid == "world-model":
        Q = D["study4"]["probe"]
        a, b = Q["maze3000"], Q["maze24000"]
        return bars([(t("3,000 steps", "3,000스텝"), a["full"], True, a["untrained"]), (t("24,000 steps", "24,000스텝"), b["full"], True, b["untrained"])], .5, None, "", "", 3, t("untrained network", "학습하지 않은 네트워크"))
    if rid == "anc-fxapa":
        A = D["anc"]
        rows = [(t("Simulated, whole run", "시뮬레이션, 전체 구간"), A["mimo_whole_run_db"], *A["mimo_ci"], False),
                (t("Measured rooms, tones", "실측 방, 톤 소음"), A["measured_tonal_db"], None, None, True),
                (t("Measured rooms, broadband", "실측 방, 광대역 소음"), A["measured_broadband_db"], None, None, True)]
        return intervals(rows, -1.5, 4.5, 0, t("same as FxNLMS", "FxNLMS와 같음"), " dB", 2, True)
    if rid == "algorithm-innovation":
        pts = D["algorithm"]["h1"]
        x = lambda b: 40 + (b - 8) / 14 * 580
        y = lambda r: 44 + (1 - r) * 316
        path = "M" + "L".join(f"{x(b):.1f} {y(r):.1f}" for b, r in pts)
        out = [f'<path class="r" d="M10 44H630"/>', text(10, 26, t("blocked Bloom filter = 1", "blocked Bloom 필터 = 1"), "rl"),
               f'<path class="line h" pathLength="1" d="{path}"/>']
        for i, (b, r) in enumerate(pts):
            out.append(f'<g class="row" style="--i:{i}"><circle class="dot h" cx="{x(b):.1f}" cy="{y(r):.1f}" r="11"/>'
                       + (text(x(b) + 20, y(r) - 8, f"{r:.3f}", "v") if i == 0 else text(x(b) - 6, y(r) - 24, f"{r:.3f}", "v", "middle") if i == len(pts) - 1 else "") + "</g>")
        out.append(text(630, 394, t("bits per key →", "키당 비트 →"), "", "end"))
        return svg(out)
    if rid == "ai-responsibility":
        R = D["responsibility"]["red_team"]
        n, k = R["attacks"], R["succeeded"]
        return svg([f'<path class="cells h" d="{cells(n, 7, 57, 10, 0, 0, k)}"/>', f'<path class="cells s" d="{cells(n, 7, 57, 10, 0, k, n - k)}"/>',
                    text(436, 66, str(k), "big"), text(436, 98, t("attacks got through", "뚫린 공격")),
                    text(436, 300, str(n - k), "big"), text(436, 332, t("held", "막은 공격"))])
    if rid == "llm-internal-computing":
        L = D["llm_internal"]
        out = []
        for name, q, oy, rows_ in (("QwenPU", L["qwenpu"], 36, 6), ("Qwenputer", L["qwenputer"], 196, 12)):
            cols, size = 47, 13.1
            out += [text(10, oy - 12, name), text(W - 10, oy - 12, f'{q["passed"]} / {q["collected"]}', "v", "end"),
                    f'<path class="cells h" d="{cells(0, cols, size, 10, oy, 0, q["passed"])}"/>',
                    f'<path class="cells s" d="{cells(0, cols, size, 10, oy, q["passed"], q["collected"] - q["passed"])}"/>']
        return svg(out)
    if rid == "kore":
        docs = "".join(f"M{10 + (k % 3) * 52} {60 + (k // 3) * 60}h40v46h-40z" for k in range(15))
        keep = "".join(f"M{10 + (k % 3) * 52} {60 + (k // 3) * 60}h40v46h-40z" for k in (4, 6, 11))
        sel = "".join(f"M300 {120 + j * 60}h40v46h-40z" for j in range(3))
        links = "".join(f"M{10 + (k % 3) * 52 + 40} {83 + (k // 3) * 60}L300 {143 + j * 60}" for j, k in enumerate((4, 6, 11)))
        return svg([text(10, 34, t("Retrieve", "검색")), text(300, 34, t("Select", "선택")), text(480, 34, t("Answer", "답변")),
                    f'<path class="cells s" d="{docs}"/>', f'<path class="thin" d="{links}M340 143L480 203M340 203H480M340 263L480 203"/>',
                    f'<path class="cells h" d="{keep}{sel}"/>', '<circle class="dot m" cx="550" cy="203" r="70"/>'])
    if rid == "rom-weight":
        V = D["rom"]["rivals"]
        pick = [(0, t("Strongest SRAM, not buildable", "가장 강한 SRAM, 제작 불가"), True), (1, t("Strongest regarded as buildable", "제작 가능하다고 보는 최강"), True),
                (3, t("Layout reported on silicon", "칩에서 동작이 보고된 배치"), False), (6, t("Published macro, untouched", "공개 매크로 그대로"), False)]
        return ranges([(l, V[i][0], V[i][1], f"{V[i][0]}–{V[i][1]}×", hot) for i, l, hot in pick], 11.5, D["rom"]["goal"], t("goal: 2× less energy", "목표: 에너지 2배 절감"))
    if rid == "recurrent-depth":
        O = D["depth"]
        return bars([(t("Oracle, best depth per problem", "오라클, 문제마다 최적 깊이"), O["saved_pct"], True, None), (t("Oracle, other prompt example", "오라클, 프롬프트 예시 변경"), O["other_example"]["saved_pct"], True, None),
                     (t("Oracle, exact text match", "오라클, 글자 그대로 비교"), O["string_match_pct"], True, None), (t("Always 4, 1.9 points less accurate", "항상 4회, 정확도 1.9점 하락"), O["fixed4"]["saved_pct"], False, None)],
                    55, O["bar_pct"], t("bar 40%", "기준 40%"), "%", 1)
    if rid == "ai-found-algorithms":
        r = {k: b for k, _, b in D["found"]["placement"]["rows"]}
        return bars([(t("Best hand-written rule", "사람이 만든 최고 규칙"), r["balanced"], False, None), ("First Fit", r["first_fit"], False, None),
                     (t("AI-found score, alone", "AI가 찾은 점수식 단독"), r["ai_score"], True, None)], 20000, None, "", t(" machines", "대"), 0)
    if rid == "newlang":
        S = D["newlang"]["safety"]
        return intervals([(t("First run, flawed code", "첫 측정, 결함 있는 코드"), *S["registered"], False), (t("Repaired, 4 KB pages", "수정 후, 4KB 페이지"), *S["fixed_4k"], True),
                          (t("Repaired, 2 MB pages", "수정 후, 2MB 페이지"), *S["fixed_2m"], True)], -6, 7, D["newlang"]["stop_pct"], t("stop below 5%", "5% 미만이면 중단"), "%", 1, True)
    if rid == "benchmark-graders":
        out, cx, top, step = [], (260, 390, 530), 76, (H - 76) / len(D["graders"]["rows"])
        for x, l in zip(cx, (t("Empty", "빈 풀이"), t("Correct", "맞는 풀이"), t("Broken", "망가진 풀이"))): out.append(text(x, 34, l))
        for i, r in enumerate(D["graders"]["rows"]):  # scores 0, 1, 1: the last column should have been 0
            y = top + i * step
            out.append(f'<g class="row" style="--i:{i}">{text(10, y + 32, r["task"])}' + "".join(f'<rect class="bar {k}" x="{x}" y="{y:.1f}" width="48" height="48"/>{text(x + 60, y + 32, v, "v")}' for x, k, v in zip(cx, "shm", "011")) + "</g>")
        return svg(out)
    raise KeyError(rid)


def key_figure(rid, D):
    """(figure, unit/caption pair) shown large on each panel."""
    F = D
    return {
        "h1": (f'{min(c["backfire"] for c in F["h1_condB"]["conditions"]) * 100:.0f}–{max(c["backfire"] for c in F["h1_condB"]["conditions"]) * 100:.0f}%', ("of these problems voted wrong", "다수결이 틀린 비율")),
        "context-compaction": (f'{dict((r[0], r[2]["G5"]) for r in F["context"]["rel_g0"])["Haiku T3"][0]:.2f}×', ("Haiku cost against keeping all", "Haiku 비용, 전부 유지 대비")),
        "kore": ("?", ("not settled yet", "아직 판단 불가")),
        "paper5": (f'{F["paper5"]["phase2b"]["main"]["auroc"]:.3f}', ("AUROC, chance is 0.5", "AUROC, 우연은 0.5")),
        "llm-internal-computing": (f'{F["llm_internal"]["qwenpu"]["passed"]}', (f'of {F["llm_internal"]["qwenpu"]["collected"]} tests passed', f'테스트 {F["llm_internal"]["qwenpu"]["collected"]}개 중 통과')),
        "world-model": (f'{F["study4"]["maze"]["untrained_share_pct"]}%', ("explained without training", "학습 없이 설명됨")),
        "ai-forgetting-review": (f'+{F["forgetting"]["d"]["h5"]["diff"][0]:.1f}', ("points over recency", "%p, 최근성 대비")),
        "ai-creativity": (f'{F["creativity"]["exp2_recomputed"]["refine"]["retention"]:.2f}', ("of 5.00 core kept", "핵심 유지도, 5.00에서 하락")),
        "ai-responsibility": (f'{F["responsibility"]["red_team"]["succeeded"]}/{F["responsibility"]["red_team"]["attacks"]}', ("attacks got through", "뚫린 공격")),
        "algorithm-innovation": (f'{F["algorithm"]["h1"][-1][1]:.3f}×', ("false positives, best case", "오탐률, 가장 좋은 지점")),
        "apts-x": (f'{F["aptsx"]["coverage_after_shift"]["aci_90"]:.1f}%', ("held after the shift, target 90%", "변화 후 유지, 목표 90%")),
        "anc-fxapa": (num(F["anc"]["measured_broadband_db"], 2), ("dB gain in real rooms", "dB, 실측 방에서의 이득")),
        "recurrent-depth": (f'{F["depth"]["saved_pct"]}%', ("fewer repeats at best", "반복 절약의 상한")),
        "ai-found-algorithms": (f'+{F["found"]["placement"]["extra_pct"]:.0f}%', ("machines, AI score alone", "기계 수, AI 점수식 단독")),
        "newlang": (f'{F["newlang"]["budget"]["rejected"]}/{F["newlang"]["budget"]["valid"]}', ("valid programs rejected", "거절된 정상 프로그램")),
        "benchmark-graders": (f'{len(F["graders"]["rows"])}/{len(F["graders"]["rows"])}', ("broken solutions, full marks", "만점 받은 망가진 풀이")),
        "rom-weight": (f'{F["rom"]["rivals"][0][0]}–{F["rom"]["rivals"][0][1]}×', ("less energy, goal 2×", "에너지 절감, 목표 2배")),
    }[rid]
