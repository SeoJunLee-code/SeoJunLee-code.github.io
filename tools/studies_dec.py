# -*- coding: utf-8 -*-
"""The four studies added on 2026-12-29: card text, page blocks and case-file rows (EN / KO).
Same block format as content.py; every number comes from data/research.json through D."""


def build(lang, D, T):
    """Returns (cards, pages, case) for the four studies. T(kind) renders an evidence label."""
    en = lang == "en"
    ci = lambda a, b: (a if en else b)
    M = lambda v, d=2: f"{v:.{d}f}".replace("-", "\u2212")
    S = lambda v, d=2: ("+" if v > 0 else "") + M(v, d)
    dash = "–" if en else "~"
    rng = lambda a, b, d=1, u="": f'<span class="nw">{M(a, d)}{dash}{M(b, d)}{u}</span>'
    A = lambda n: f'<a href="https://arxiv.org/abs/{n}" rel="noopener">arXiv {n}</a>'
    H = lambda a, b: ("h2", ci(a, b))
    P = lambda a, b: ("p", ci(a, b))
    U = lambda a, b: ("ul", ci(a, b))
    W, O, F, N = D["rom"], D["depth"], D["found"], D["newlang"]
    cards, pages, case = [], {}, {}

    # ================================================================== weights in ROM
    r1, r2, L, Ch, Px = W["rivals"][0], W["rivals"][1], W["layout"], W["char_model"], W["perplexity_pct"]
    cards.append(dict(
        id="rom-weight", badge="progress", title=ci("Weights in ROM", "ROM에 박은 가중치"),
        sub=ci("A language-model accelerator with hard-wired weights", "가중치를 회로에 고정한 언어모델 가속기"),
        q=ci("If the low-bit weights of a small language model are fixed in on-chip ROM and summed by an adder tree, how much less energy per token does it use than an SRAM design of the same area?",
             "작은 언어모델의 저비트 가중치를 칩 안 ROM에 고정하고 덧셈 나무로 더하면, 같은 면적의 SRAM 구조보다 토큰당 에너지가 얼마나 덜 들까?"),
        one=ci(f"Against the strongest SRAM rival the saving is {r1[0]}–{r1[1]}×, below the 2× goal. These are values from circuit simulation and a cycle simulator; there is no chip.",
               f"가장 강한 SRAM 상대와 비교하면 {r1[0]}~{r1[1]}배로 목표 2배에 못 미칩니다. 회로 모의실험과 사이클 시뮬레이터로 계산한 값이며, 만든 칩은 없습니다."),
        blurb=ci("Simulation, synthesis and small layouts; no silicon.", "모의실험, 합성, 작은 배치까지 했고 실제 칩은 없습니다.")))
    names = ci(["Best case for SRAM: later timing fix, sparse contacts", "Same fix, a layout regarded as buildable", "Fix written down in advance, sparse contacts", "Later fix, a cell layout reported to work on silicon",
                "Published Sram22 macro with overhead removed", "SRAM exactly as the open generator draws it", "Published Sram22 macro, untouched"],
               ["SRAM에 가장 유리한 경우: 나중에 더한 타이밍 수정, 성긴 접점", "같은 수정, 만들 수 있다고 보는 배치", "미리 적어 둔 수정, 성긴 접점", "나중에 더한 수정, 칩에서 동작했다고 보고된 배치",
                "공개된 Sram22 매크로에서 부가 회로를 뺀 것", "공개 생성기가 그린 그대로의 SRAM", "공개된 Sram22 매크로 그대로"])
    tag = ci(["Cannot be built", "Estimate, not drawn", "Cannot be built", "Estimate, not drawn", "Not sized for this use", "Weak rival, timing flaw", "Not sized for this use"],
             ["만들 수 없음", "추정, 그려 보지 않음", "만들 수 없음", "추정, 그려 보지 않음", "이 용도에 맞춘 것이 아님", "약한 상대, 타이밍 결함", "이 용도에 맞춘 것이 아님"])
    dg = lambda v: 2 if v[1] in (7.89, 10.99) else 1
    pages["rom-weight"] = [
        ("note", ci("<b>The 2× goal is not met, and the work continues.</b> The verdict uses the strongest rival. That rule was set on 2026-12-28, after the values were known, and the 2× goal itself was confirmed after the first simulator result.",
                    "<b>2배 목표는 달성하지 못했고, 연구는 계속합니다.</b> 판정은 가장 강한 상대를 기준으로 합니다. 이 규칙은 값을 모두 본 뒤인 2026년 12월 28일에 정했고, 2배라는 목표도 첫 시뮬레이터 결과가 나온 뒤에 확정했습니다."), "warn"),
        H("Background", "배경"),
        P("When a language model writes one token at a time, most of the energy goes into moving weights, not multiplying them. ROM is denser than SRAM, so fixing the weights in it keeps more of them on the chip. The price is that the model can no longer be changed.",
          "언어모델이 토큰을 하나씩 만들 때 에너지는 대부분 곱셈이 아니라 가중치를 옮기는 데 듭니다. ROM은 SRAM보다 촘촘해서, 가중치를 ROM에 고정하면 더 많은 가중치를 칩 안에 둘 수 있습니다. 대신 모델을 바꿀 수 없게 됩니다."),
        H("Method", "방법"),
        U([f'Target: {W["model"]} generating one token at a time, 4-bit weights, {W["process"]} process at one operating point',
           "ROM and SRAM arrays drawn by an open generator and solved in circuit simulation, then fed into a cycle simulator",
           "SRAM rivals get the same area. Weights that do not fit are read from off-chip memory",
           "Every rival is listed and the strongest one decides"],
          [f'대상: 토큰을 하나씩 생성하는 {W["model"]}, 4비트 가중치, {W["process"]} 공정의 한 동작 조건',
           "공개 생성기로 그린 ROM과 SRAM 배열을 회로 모의실험으로 풀고, 그 값을 사이클 시뮬레이터에 넣었습니다",
           "SRAM 상대에게는 같은 면적을 줍니다. 다 담지 못한 가중치는 칩 밖 메모리에서 읽습니다",
           "모든 상대를 나란히 적고, 가장 강한 상대로 판정합니다"]),
        H(f"Result: energy of the rival divided by this design {T('r')}", f"결과: 상대의 에너지 ÷ 이 구조의 에너지 {T('r')}"),
        ("table", ci(["SRAM rival, strongest first", "Ratio", "If the rival compresses its weights", "Status of the rival"], ["SRAM 상대 (강한 순)", "비율", "상대가 가중치를 압축할 때", "상대의 상태"]),
         [[n, rng(v[0], v[1], dg(v), "×"), rng(v[2], v[3], dg(v), "×"), t] for n, v, t in zip(names, W["rivals"], tag)]),
        P(f"Against the strongest rival the whole range is below 2. That rival cannot be built; against the strongest one regarded as buildable the range is {rng(r2[0], r2[1])}×, which straddles 2, and it falls below 2 if the rival compresses its weights. The first four rivals are repaired versions of an open SRAM that were never drawn, so this does not say how a well-made commercial SRAM would do. A second AI agent recomputed the table with its own code and got {rng(*W['redone'][0], 2)}× for the strongest rival and {rng(*W['redone'][1], 2)}× for the strongest buildable one, because it read an unmeasured joining cost differently. At the low end there is no gain over the strongest rival.",
          f"가장 강한 상대와는 범위 전체가 2 아래입니다. 이 상대는 만들 수 없는 배열입니다. 만들 수 있다고 보는 것 중 가장 강한 상대와는 {rng(r2[0], r2[1])}배로 2에 걸치고, 상대가 가중치를 압축하면 2 아래로 내려갑니다. 앞의 네 상대는 공개 SRAM을 고쳤다고 가정한 추정이고 실제로 그려 보지 않았습니다. 잘 만든 상용 SRAM과의 비교는 아닙니다. 다른 AI 에이전트가 자기 코드로 표를 다시 계산하니 가장 강한 상대와는 {rng(*W['redone'][0], 2)}배, 만들 수 있는 가장 강한 상대와는 {rng(*W['redone'][1], 2)}배가 나왔습니다. 재지 않은 연결 비용을 다르게 읽은 탓입니다. 낮은 쪽이 맞다면 가장 강한 상대보다 나은 점이 없습니다."),
        H(f"Accuracy cost {T('r')}", f"정확도 손실 {T('r')}"),
        P(f"In the integer arithmetic the circuit performs, 4-bit weights raise perplexity by {Px['vs_int8'][0]} ± {Px['vs_int8'][1]}% against INT8 on the same circuit and by {Px['vs_full'][0]} ± {Px['vs_full'][1]}% against the original model. In the setting the energy ratio assumes, it is {Px['vs_full_kv4'][0]} ± {Px['vs_full_kv4'][1]}%. There was no retraining.",
          f"이 회로가 실제로 하는 정수 연산에서 4비트 가중치의 혼란도는 같은 회로의 INT8보다 {Px['vs_int8'][0]} ± {Px['vs_int8'][1]}%, 원래 모델보다 {Px['vs_full'][0]} ± {Px['vs_full'][1]}% 나쁩니다. 에너지 비율을 계산한 조건에서는 {Px['vs_full_kv4'][0]} ± {Px['vs_full_kv4'][1]}% 나쁩니다. 재학습은 하지 않았습니다."),
        H(f"Small layouts {T('r')}", f"작은 배치 {T('r')}"),
        U([f"512 weights: failed timing in the unmodified Tiny Tapeout flow; fits {L['w512_tiles']} tiles with one setting added after seeing that result",
           f"2,048 weights: missed timing by {L['w2048_miss_ns']} ns. The margin was thin, and the tool had underestimated wire capacitance up to {L['wire_cap_underestimate']}×. One register stage and no delay cells gave +{L['w2048_fixed_ns']} ns, and {L['w2048_outputs']:,} outputs matched. The circuit changed and answers one cycle later",
           "8,192 weights: routing was not completed",
           f"The passing 2,048-weight run still has {L['slew_left'][0]:,}–{L['slew_left'][1]:,} slew violations in the slow corner. Across {L['w2048_layouts']} target densities the changed circuit always met timing and the original did {L['w2048_ok_before']} times"],
          [f"가중치 512개: 수정하지 않은 Tiny Tapeout 공식 흐름에서는 타이밍을 맞추지 못했고, 그 결과를 본 뒤 설정 하나를 더하니 타일 {L['w512_tiles']}개에 들어갔습니다",
           f"가중치 2,048개: 타이밍이 {L['w2048_miss_ns']} ns 모자랐습니다. 여유가 본래 적은 데다 도구가 배선 용량을 최대 {L['wire_cap_underestimate']}배 작게 추정했습니다. 레지스터 한 단을 넣고 지연 셀을 빼니 +{L['w2048_fixed_ns']} ns가 됐고 출력 {L['w2048_outputs']:,}개가 모두 일치했습니다. 회로가 바뀌었고 출력은 한 사이클 늦습니다",
           "가중치 8,192개: 배선을 끝내지 못했습니다",
           f"통과한 2,048개 실행에도 느린 조건에서 신호 기울기 위반이 {L['slew_left'][0]:,}~{L['slew_left'][1]:,}건 남아 있습니다. 목표 밀도를 바꿔 {L['w2048_layouts']}번 배치했을 때 고친 회로는 모두 타이밍을 맞췄고, 고치기 전 회로는 {L['w2048_ok_before']}번만 맞췄습니다"]),
        H(f"A whole character model in one tile {T('r')}", f"타일 하나에 들어간 글자 모델 {T('r')}"),
        P(f"A separate design puts a complete character-level model ({Ch['bits']:,} fixed bits, {Ch['symbols']} symbols) in one Tiny Tapeout tile. After layout it produces the same {Ch['checked_chars']:,} characters as the integer reference. Timing passes only with four settings added to the official template, and one fanout violation remains. The text looks like English but does not form sentences. Computed energy is {Ch['nj']} nJ per character ({Ch['nj_other']} nJ by a second method). Against a bit array that cannot be built, area is {rng(*Ch['area'], 2)}× and energy {rng(*Ch['energy'], 2)}×, a loss. It is not claimed as a new finding.",
          f"별도 설계에서는 글자 단위 언어모델 전체(고정 비트 {Ch['bits']:,}개, 글자 {Ch['symbols']}종)를 Tiny Tapeout 타일 하나에 넣었습니다. 배치 뒤 회로는 정수 기준 구현과 글자 {Ch['checked_chars']:,}개까지 같은 결과를 냈습니다. 타이밍은 공식 틀에 설정 네 개를 더한 실행에서만 통과했고 팬아웃 위반이 하나 남아 있습니다. 나오는 글은 영어처럼 보이지만 문장은 아닙니다. 계산한 에너지는 글자당 {Ch['nj']} nJ(다른 방법으로는 {Ch['nj_other']} nJ)입니다. 만들 수 없는 비트 배열과 비교하면 면적은 {rng(*Ch['area'], 2)}배, 에너지는 {rng(*Ch['energy'], 2)}배로 집니다. 새로운 발견이라고 주장하지 않습니다."),
        H("Earlier work", "선행연구"),
        P(f"YOLoC ({A(W['yoloc']['arxiv'])}) reports {W['yoloc']['resnet']}× and {W['yoloc']['yolo']}× over an SRAM chip of the same area, but only about {W['yoloc']['multi_chip_pct']}% over enough SRAM chips to hold every weight. It uses analog in-memory computing and image models, so the two results are not directly comparable. The structure itself is not new: BitROM, TOM, ROMA and others came first.",
          f"YOLoC({A(W['yoloc']['arxiv'])})은 같은 면적의 SRAM 칩보다 {W['yoloc']['resnet']}배와 {W['yoloc']['yolo']}배 좋지만, 가중치를 모두 담을 만큼 SRAM 칩을 여럿 쓴 상대보다는 약 {W['yoloc']['multi_chip_pct']}% 좋을 뿐이라고 보고했습니다. 아날로그 메모리 내 연산과 이미지 모델에서 얻은 값이라 직접 비교할 수는 없습니다. 구조 자체도 새롭지 않습니다. BitROM, TOM, ROMA 등이 먼저 나왔습니다."),
        H("Limitations", "한계"),
        U(["No chip was made. Energy is computed, not measured", "One model, one process and one operating point; no retrained model was tried",
           "The adder tree and the whole-model energy come from the simulator's own model, and wiring to the memory was not laid out",
           f"{W['results']['made']} results were produced and {W['results']['reproduced']} were redone or checked by a second AI agent; the rest were computed once"],
          ["칩은 만들지 않았습니다. 에너지는 측정값이 아니라 계산값입니다", "모델 하나, 공정 하나, 동작 조건 하나입니다. 재학습한 모델은 시험하지 않았습니다",
           "덧셈 나무와 모델 전체의 에너지는 시뮬레이터 모형의 값이고, 메모리까지의 배선은 배치하지 않았습니다",
           f"결과 {W['results']['made']}개 중 {W['results']['reproduced']}개는 다른 AI 에이전트가 다시 계산하거나 원문과 대조했고, 나머지는 한 번만 계산했습니다"]),
        H("Verification and AI use", "검증과 AI 활용"),
        P("The figures here were copied from the repository's README. The simulations and layouts were not re-run for this site. AI agents did the design, simulation and reproduction; a person set the question, the scope, the goal and the rule for choosing the rival. No independent human review.",
          "이 페이지의 수치는 저장소 README에서 옮겼습니다. 이 사이트를 위해 모의실험이나 배치를 다시 돌리지는 않았습니다. 설계, 모의실험, 재현은 AI 에이전트가 했고 질문, 범위, 목표, 상대를 고르는 규칙은 사람이 정했습니다. 사람의 독립적인 검토는 없었습니다."),
    ]
    case["rom-weight"] = [
        ci(f"Weights in ROM are an existing idea (BitROM, TOM, ROMA). YOLoC reports {W['yoloc']['resnet']}× and {W['yoloc']['yolo']}× over same-area SRAM for image models; language models with a digital adder tree are a different case.",
           f"가중치를 ROM에 두는 것은 이미 있는 생각입니다(BitROM, TOM, ROMA). YOLoC은 이미지 모델에서 같은 면적의 SRAM보다 {W['yoloc']['resnet']}배, {W['yoloc']['yolo']}배 좋다고 보고했습니다. 디지털 덧셈 나무를 쓰는 언어모델은 조건이 다릅니다."),
        ci("List every SRAM rival, including repaired ones that favour SRAM, and let the strongest decide. An easy rival would have given a much larger number.",
           "SRAM에 유리하게 고친 것까지 모든 상대를 나열하고 가장 강한 상대로 판정합니다. 쉬운 상대를 골랐다면 훨씬 큰 숫자가 나왔을 것입니다."),
        ci("An energy model, a cycle simulator, circuit simulations, RTL and small sky130 layouts, all by AI agents. The author set the question, the scope and the 2× goal.",
           "에너지 모형, 사이클 시뮬레이터, 회로 모의실험, RTL, 작은 sky130 배치를 AI 에이전트가 만들었습니다. 저자는 질문, 범위, 2배 목표를 정했습니다."),
        ci(f"A second agent redid {W['results']['reproduced']} of {W['results']['made']} results. The 2,048-weight layout missed timing by {L['w2048_miss_ns']} ns; the cause was found and a changed circuit passed. The 8,192-weight layout never finished routing.",
           f"다른 에이전트가 결과 {W['results']['made']}개 중 {W['results']['reproduced']}개를 다시 확인했습니다. 2,048개 배치는 타이밍이 {L['w2048_miss_ns']} ns 모자랐고, 원인을 찾아 회로를 바꾼 뒤 통과했습니다. 8,192개 배치는 배선을 끝내지 못했습니다."),
        ci(f"{r1[0]}–{r1[1]}× against the strongest rival, {r2[0]}–{r2[1]}× against the strongest regarded as buildable. The 2× goal was missed. No outside evaluation.",
           f"가장 강한 상대와는 {r1[0]}~{r1[1]}배, 만들 수 있다고 보는 가장 강한 상대와는 {r2[0]}~{r2[1]}배입니다. 2배 목표는 놓쳤습니다. 외부 평가는 없습니다."),
        ci("No silicon, one model and one process. The strong SRAM rivals are estimates that were never drawn, and a full weight block has not been laid out.",
           "실제 칩이 없고 모델과 공정은 하나씩입니다. 강한 SRAM 상대는 그려 보지 않은 추정이고, 가중치 묶음 전체는 아직 배치하지 않았습니다."),
    ]

    # ================================================================== recurrent depth
    ac, pa, x4, ot = O["accuracy"], O["paper"], O["fixed4"], O["other_example"]
    cards.append(dict(
        id="recurrent-depth", badge="mixed", title=ci("Depth Oracle", "반복 깊이 오라클"),
        sub=ci("How many repeats a recurrent language model needs per problem", "반복형 언어모델이 문제마다 필요한 반복 수"),
        q=ci("If a recurrent-depth language model always knew the smallest number of repeats each problem needs, how many repeats would it save against a fixed 8?",
             "반복형 언어모델이 문제마다 필요한 최소 반복 수를 미리 안다면, 항상 8번 반복할 때보다 반복을 얼마나 줄일 수 있을까?"),
        one=ci(f"On {O['problems']:,} GSM8K problems a perfect choice saves {O['saved_pct']}% of the repeats, above the 40% bar. It is an upper bound: no selector was built, and always using 4 repeats already saves 50%.",
               f"GSM8K {O['problems']:,}문제에서 완벽하게 고르면 반복이 {O['saved_pct']}% 줄어 기준 40%를 넘었습니다. 고르는 장치는 만들지 않은 상한값이며, 항상 4번만 반복해도 이미 50%가 줄어듭니다."),
        blurb=ci("An upper bound, not a method.", "방법이 아니라 상한값입니다.")))
    pages["recurrent-depth"] = [
        ("note", ci("<b>This is an upper bound, not a method.</b> The pre-set bar was passed, but nothing here chooses the depth in practice, and the depth depends heavily on the prompt.",
                    "<b>방법이 아니라 상한값입니다.</b> 미리 정한 기준은 넘었지만 실제로 깊이를 고르는 장치는 없고, 깊이는 프롬프트에 크게 좌우됩니다."), "warn"),
        H("Background", "배경"),
        P("A recurrent-depth model runs the same block of layers several times for each token. More repeats cost more and may help. If easy problems need fewer repeats, choosing the number per problem could save work. This study asks how large that saving could be at best, before building anything.",
          "반복형 모델은 토큰마다 같은 층 묶음을 여러 번 돌립니다. 반복이 많으면 비용이 늘고 성능은 좋아질 수 있습니다. 쉬운 문제에 반복이 덜 필요하다면 문제마다 횟수를 골라 계산을 아낄 수 있습니다. 이 연구는 무엇을 만들기 전에 그 절약이 최대 얼마인지부터 쟀습니다."),
        H("Method", "방법"),
        U([f"Model: Recurrent-OLMo-2. Data: {O['problems']:,} GSM8K test problems, {O['seeds']} seeds, 1, 2, 4, 8 and 16 repeats",
           "Depth of a problem: the smallest number of repeats from which the answer stays equal to the answer at 8",
           f"Bar written before the test run: at least {O['bar_pct']}% fewer repeats in every seed and at the lower end of the 95% interval"],
          [f"모델: Recurrent-OLMo-2. 데이터: GSM8K 시험 {O['problems']:,}문제, 시드 {O['seeds']}개, 반복 1, 2, 4, 8, 16회",
           "문제의 깊이: 그 횟수부터 8회까지 답이 8회의 답과 계속 같은 가장 작은 반복 수",
           f"시험 전에 적은 기준: 모든 시드와 95% 구간의 아래쪽 끝에서 반복이 {O['bar_pct']}% 이상 줄어들 것"]),
        H(f"Result {T('m')}", f"결과 {T('m')}"),
        P(f"The oracle saves {O['saved_pct']}% of the repeats (95% interval {rng(*O['ci'])}%), and {O['layer_saved_pct']:.0f}% when counted in layer computations. Accuracy equals that of a fixed 8 by definition.",
          f"오라클은 반복을 {O['saved_pct']}% 줄입니다(95% 구간 {rng(*O['ci'])}%). 층 계산량으로 환산하면 {O['layer_saved_pct']:.0f}%입니다. 정의에 따라 정확도는 고정 8회와 같습니다."),
        ("table", ci(["Repeats", "Accuracy here", "Accuracy in the paper"], ["반복 수", "이 실험의 정확도", "원 논문의 정확도"]), [[k, f"{ac[k]:.2f}%", f"{pa[k]:.1f}%"] for k in ("1", "2", "4", "8", "16")]),
        H("What weakens it", "결과를 약하게 만드는 것"),
        U([f"Always using 4 repeats saves {x4['saved_pct']}% and costs {x4['accuracy_drop']:.2f} accuracy points. The original paper's table already shows this trade-off, and a real selector has to beat it",
           f"With a different example in the prompt, only {ot['same_depth_pct']}% of problems keep the same depth ({ot['chance_pct']}% would by chance). Reusing the old depths there loses {ot['accuracy_drop']} points",
           f"If answers are compared as exact text instead of normalised, the saving is {O['string_match_pct']}%, below the bar. The normalisation was fixed in advance",
           f"{O['right_then_wrong_pct']}% of problems are right at some depth and then wrong with more repeats",
           f"Against a fixed 4 the saving is {O['reference']['4']}%; against a fixed 16 it is {O['reference']['16']:.0f}%"],
          [f"항상 4번만 반복해도 {x4['saved_pct']}%가 줄고 정확도는 {x4['accuracy_drop']:.2f}점 낮아집니다. 이 관계는 원 논문의 표에 이미 나와 있으며, 실제 장치는 이것보다 나아야 합니다",
           f"프롬프트의 예시를 바꾸면 깊이가 그대로인 문제는 {ot['same_depth_pct']}%뿐입니다(우연이면 {ot['chance_pct']}%). 원래 깊이를 그대로 쓰면 {ot['accuracy_drop']}점을 잃습니다",
           f"답을 정규화하지 않고 글자 그대로 비교하면 절약은 {O['string_match_pct']}%로 기준에 못 미칩니다. 정규화 방식은 미리 정해 두었습니다",
           f"문제의 {O['right_then_wrong_pct']}%는 어떤 깊이에서 맞혔다가 더 반복하면 틀립니다",
           f"기준을 고정 4회로 바꾸면 절약은 {O['reference']['4']}%, 고정 16회로 바꾸면 {O['reference']['16']:.0f}%입니다"]),
        H("Earlier work", "선행연구"),
        P(f"Oracle selectors have been measured before: at token level ({A('2511.08577')}) and per request ({A('2610.15218')}). The model and its accuracy table come from {A('2511.07384')}. The search was narrow, so this page does not claim to be first.",
          f"완벽한 선택기를 가정한 측정은 전에도 있었습니다. 토큰 단위({A('2511.08577')})와 요청 단위({A('2610.15218')})입니다. 모델과 정확도 표는 {A('2511.07384')}에서 가져왔습니다. 선행연구 검색이 좁았으므로 처음이라고 주장하지 않습니다."),
        H("Limitations", "한계"),
        U(["One model, one dataset, depth chosen per problem; stopping token by token was not measured", "Repeats of 3, 6 and 12 were not run, and the changed-prompt run has one seed",
           "The setup differs from the paper: half precision, at most 512 new tokens and a custom inference program"],
          ["모델 하나, 데이터 하나이고 깊이는 문제 단위로 골랐습니다. 토큰마다 멈추는 방식은 재지 않았습니다", "반복 3, 6, 12회는 돌리지 않았고, 프롬프트를 바꾼 실행은 시드가 하나입니다",
           "논문과 설정이 다릅니다. 반정밀도, 최대 512토큰 생성, 직접 만든 추론 프로그램을 썼습니다"]),
        H("Verification and AI use", "검증과 AI 활용"),
        P("The saving, its interval and the accuracy table were recomputed for this site from the stored per-problem outputs and match. The model was not run again. AI agents wrote the code and ran the experiment, and a second agent recounted the results with its own code. No independent human review.",
          "절약 비율, 구간, 정확도 표는 저장된 문제별 출력에서 이 사이트를 위해 다시 계산했고 일치했습니다. 모델을 다시 돌리지는 않았습니다. 코드 작성과 실험은 AI 에이전트가 했고, 다른 에이전트가 자기 코드로 결과를 다시 셌습니다. 사람의 독립적인 검토는 없었습니다."),
    ]
    case["recurrent-depth"] = [
        ci("Fixed depths are the usual setting, and the paper's own table shows 4 repeats nearly match 8. Oracle selectors were already studied per token and per request, on other models or tasks.",
           "보통은 반복 수를 고정하며, 논문의 표에서도 4회가 8회에 거의 근접합니다. 완벽한 선택기는 다른 모델이나 과제에서 토큰 단위와 요청 단위로 이미 연구됐습니다."),
        ci(f"Measure the ceiling before building a selector. If even perfect knowledge saved less than {O['bar_pct']}%, the idea would be dropped.",
           f"선택기를 만들기 전에 한계치부터 쟀습니다. 완벽하게 알아도 {O['bar_pct']}%를 못 줄이면 접기로 했습니다."),
        ci("An inference program, a grader and the analysis, written and run by AI agents. The author fixed in advance that the project would close at this first gate.",
           "추론 프로그램, 채점기, 분석을 AI 에이전트가 작성하고 실행했습니다. 첫 관문의 판정에서 이 연구를 닫는다는 것은 저자가 미리 정했습니다."),
        ci(f"Accuracy at 1, 8 and 16 repeats reproduced the paper within about a point. A changed prompt example kept the same depth for only {ot['same_depth_pct']}% of problems, and exact text matching gives {O['string_match_pct']}%.",
           f"반복 1, 8, 16회의 정확도는 논문과 약 1점 안에서 일치했습니다. 프롬프트 예시를 바꾸면 깊이가 같은 문제는 {ot['same_depth_pct']}%뿐이고, 글자 그대로 비교하면 절약은 {O['string_match_pct']}%입니다."),
        ci(f"An upper bound of {O['saved_pct']}% fewer repeats, above the {O['bar_pct']}% bar. A fixed 4 already saves {x4['saved_pct']}% for {x4['accuracy_drop']:.2f} points. No outside evaluation.",
           f"상한값으로 반복이 {O['saved_pct']}% 줄어 기준 {O['bar_pct']}%를 넘었습니다. 고정 4회는 {x4['accuracy_drop']:.2f}점을 잃고 {x4['saved_pct']}%를 줄입니다. 외부 평가는 없습니다."),
        ci("No selector exists, so no practical saving is shown. The next test would have to beat a fixed 4 repeats.",
           "선택기가 없으므로 실제 절약은 보여 주지 못했습니다. 다음 시험은 고정 4회보다 나아야 합니다."),
    ]

    # ================================================================== algorithms found by AI
    Sc, Pl, Ca = F["scheduling"], F["placement"], F["cache"]
    cards.append(dict(
        id="ai-found-algorithms", badge="refuted", title=ci("AI-Found Algorithms", "AI가 찾은 알고리즘"),
        sub=ci("Algorithms reported by AI systems, measured again", "AI가 내놓은 알고리즘을 다시 재기"),
        q=ci("When algorithms and formulas reported by AI systems are implemented and measured under the same conditions, do they beat existing methods by at least 10% on a real bottleneck?",
             "AI가 내놓은 알고리즘과 식을 구현해 같은 조건에서 재면, 실제 병목에서 기존 방법보다 10% 이상 나을까?"),
        one=ci(f"Nothing passed the 10% bar. An AI-found placement score, used alone, needed {Pl['extra_pct']}% more machines than the best hand-written rule on a public Google trace.",
               f"10% 기준을 넘은 것은 없었습니다. AI가 찾은 배치 점수식을 단독으로 쓰면 구글 공개 기록에서 사람이 만든 가장 좋은 규칙보다 기계가 {Pl['extra_pct']}% 더 필요했습니다."),
        blurb=ci("Four tests, no wins.", "네 가지를 시험했고 이긴 것은 없습니다.")))
    rule = {"balanced": ci("BalancedAllocation, the best hand-written rule", "BalancedAllocation (사람이 만든 규칙 중 최고)"), "first_fit": "First Fit", "ai_score": ci("AlphaEvolve score, used alone", "AlphaEvolve 점수식 단독")}
    arm = [("llm_scores", ci("Language model, sees the scores", "언어모델, 점수를 봄")), ("llm_blind", ci("Language model, does not see the scores", "언어모델, 점수를 보지 않음")),
           ("random_1", ci("Random edits, seed 1", "무작위 수정, 시드 1")), ("random_2", ci("Random edits, seed 2", "무작위 수정, 시드 2"))]
    pages["ai-found-algorithms"] = [
        ("note", ci("<b>No win in any of the four tests.</b> This does not show that the original claims are wrong. Each was tested in one setting of ours, which may differ from the authors'.",
                    "<b>네 가지 시험에서 이긴 것은 없었습니다.</b> 원래 주장이 틀렸다는 뜻은 아닙니다. 각각을 저희가 정한 한 가지 조건에서 시험했고, 원 저자의 조건과 다를 수 있습니다."), "bad"),
        H("Background", "배경"),
        P(f"AI systems now report new algorithms, often with a bound or a benchmark in the authors' own setting. This study implements some of them and measures them against ordinary methods. The bar to continue was {F['bar_pct']}% on an operation that is a real bottleneck. It was fixed partway through, after the first two verdicts; no verdict depends on it, because nothing won.",
          f"요즘은 AI가 새 알고리즘을 내놓았다는 보고가 나옵니다. 근거는 대개 이론적 상한이나 저자 환경의 벤치마크입니다. 이 연구는 그중 몇 가지를 구현해 평범한 방법과 비교했습니다. 계속할 기준은 실제 병목인 연산에서 {F['bar_pct']}% 이상 개선이었습니다. 이 숫자는 처음 두 판정이 나온 뒤에 정했지만, 이긴 것이 없어 판정에 영향을 주지는 않았습니다."),
        H(f"1. A scheduling algorithm from an AI-written manuscript {T('r')}", f"1. AI가 쓴 원고의 스케줄링 알고리즘 {T('r')}"),
        P(f"The manuscript gives a polynomial-time algorithm for three machines. Its bound becomes smaller than 2<sup>N</sup> only from {Sc['crossover_jobs']:,} jobs; at every size that can be run it does the same work as exhaustive search. All {Sc['checked_cases']:,} checked cases agree with exhaustive search, so the answers are right but not faster. With {Sc['jobs']} jobs and {Sc['limit_s']} seconds, the free solver CP-SAT solved {Sc['cpsat'][0]} of {Sc['cpsat'][1]} and this implementation {Sc['impl'][0]} of {Sc['impl'][1]} (measured once).",
          f"원고는 기계 세 대의 문제를 다항 시간에 푸는 알고리즘을 제시합니다. 원고의 상한이 2<sup>N</sup>보다 작아지는 것은 작업이 {Sc['crossover_jobs']:,}개일 때부터이고, 실행할 수 있는 크기에서는 완전 탐색과 같은 일을 합니다. 확인한 {Sc['checked_cases']:,}건은 완전 탐색과 답이 모두 같아서 정답은 맞지만 더 빠르지 않습니다. 작업 {Sc['jobs']}개, 제한 시간 {Sc['limit_s']}초에서 무료 풀이기 CP-SAT는 {Sc['cpsat'][1]}개 중 {Sc['cpsat'][0]}개, 이 구현은 {Sc['impl'][1]}개 중 {Sc['impl'][0]}개를 풀었습니다(한 번 측정)."),
        H(f"2. A machine-placement score {T('m')}", f"2. 기계 배치 점수식 {T('m')}"),
        ("table", ci(["Rule", "Machines needed, first run", "Second implementation"], ["규칙", "필요한 기계 수 (첫 측정)", "따로 만든 재생기"]), [[rule[k], f"{a:,}", f"{b:,}"] for k, a, b in Pl["rows"]]),
        P(f"Machines needed to accept 99% of the requests in the public 2011 Google cluster trace. The AI score needs {Pl['extra_pct']}% more (95% interval {rng(*Pl['ci'])}%). Google reported a {Pl['google_gain_pct']}% gain using the score together with other goals on private jobs, so this does not refute it.",
          f"2011년 구글 클러스터 공개 기록에서 요청의 99%를 받는 데 필요한 기계 수입니다. AI 점수식은 {Pl['extra_pct']}% 더 필요했습니다(95% 구간 {rng(*Pl['ci'])}%). 구글은 이 식을 다른 목표와 함께, 비공개 작업에 써서 {Pl['google_gain_pct']}% 개선을 보고했으므로 그 결과를 반박하는 것은 아닙니다."),
        H(f"3. Searching for cache-eviction formulas {T('m')}", f"3. 캐시 교체 식 탐색 {T('m')}"),
        ("table", ci(["Search", "Against the best hand-written rule", "95% interval"], ["탐색 방식", "사람이 만든 최고 규칙 대비", "95% 구간"]), [[n, f"{M(Ca[k][0])}%", f"[{M(Ca[k][1])}, {M(Ca[k][2])}]"] for k, n in arm]),
        P("Negative means worse than Clock2QPlus, the best hand-written rule here. There was no evidence that a language model searches better than random edits.",
          "음수면 여기서 가장 좋은 규칙인 Clock2QPlus보다 나쁩니다. 언어모델의 탐색이 무작위 수정보다 낫다는 증거는 없었습니다."),
        H(f"4. Multiplying a matrix by its own transpose {T('m')}", f"4. 행렬과 그 전치의 곱 {T('m')}"),
        ("table", ci(["n", "RXTX", "Flip-graph, 141 terms"], ["n", "RXTX", "뒤집기 탐색 141항"]), [[f"{n:,}", f"{M(a, 1)}%", f"{M(b, 1)}%"] for n, a, b in F["xxt"]]),
        P("Speed against the library routine dsyrk, second measurement. These are ceilings that count every cost outside the additions as zero, and they are still slower. The result depends on the library kernel: with an AVX2 kernel RXTX ties at n = 6,144 (measured once).",
          "라이브러리 함수 dsyrk 대비 속도이며 두 번째 측정값입니다. 덧셈 밖의 비용을 모두 0으로 친 상한인데도 더 느립니다. 결과는 라이브러리 커널에 따라 달라집니다. AVX2 커널에서는 RXTX가 n = 6,144에서 비깁니다(한 번 측정)."),
        H("Limitations", "한계"),
        U(["All timing was done on one shared 4-CPU machine and moves with load", "One trace and one formula alone for placement; one seed per language-model search and 300 scored formulas per seed",
           f"{F['results']['made']} results were produced and {F['results']['reproduced']} measured again by a second AI agent, sometimes of the same model. The survey of candidates was not exhaustive"],
          ["속도는 모두 CPU 4개짜리 공유 기계 한 대에서 쟀고 부하에 따라 흔들립니다", "배치 시험은 기록 하나와 식 하나뿐이고, 언어모델 탐색은 시드가 하나이며 시드마다 식 300개를 채점했습니다",
           f"결과 {F['results']['made']}개 중 {F['results']['reproduced']}개를 다른 AI 에이전트가 다시 쟀고, 같은 모델이 맡은 경우도 있습니다. 후보를 빠짐없이 조사한 것은 아닙니다"]),
        H("Verification and AI use", "검증과 AI 활용"),
        P("The tables were rebuilt for this site from the stored raw results and match; the measurements themselves were not repeated. AI agents did the implementation and measurement. The author set the question, the 10% bar and the decision to stop. No independent human review.",
          "표는 저장된 원자료에서 이 사이트를 위해 다시 만들었고 일치했습니다. 측정 자체를 반복하지는 않았습니다. 구현과 측정은 AI 에이전트가 했고 질문, 10% 기준, 중단 결정은 저자가 했습니다. 사람의 독립적인 검토는 없었습니다."),
    ]
    case["ai-found-algorithms"] = [
        ci("Reports of AI-found algorithms usually give a theoretical bound or the authors' own benchmark. Ordinary rivals such as CP-SAT, hand-written rules and library routines are the comparison points here.",
           "AI가 찾은 알고리즘의 보고는 대개 이론적 상한이나 저자 자신의 벤치마크를 근거로 듭니다. 여기서는 CP-SAT, 사람이 만든 규칙, 라이브러리 함수 같은 평범한 상대와 비교했습니다."),
        ci("Implement each candidate and measure it under one set of conditions, starting with cheap ceilings. If even an idealised version loses, the full version is not built.",
           "후보를 구현해 같은 조건에서 재되, 값싼 상한 계산부터 합니다. 이상적으로 가정해도 이기지 못하는 후보는 끝까지 만들지 않습니다."),
        ci("A solver, a trace simulator, a cache scorer and a search loop, all by AI agents. The author chose the question and the bar.",
           "풀이기, 기록 재생기, 캐시 채점기, 탐색 루프를 AI 에이전트가 만들었습니다. 질문과 기준은 저자가 정했습니다."),
        ci(f"The four main results were measured again by a second agent, the placement and cache tests with separately written code. The other {F['results']['made'] - F['results']['reproduced']} were measured once or are not new, and are kept apart.",
           f"주요 결과 네 개는 다른 에이전트가 다시 쟀고, 배치와 캐시 시험은 따로 짠 코드로 확인했습니다. 나머지 {F['results']['made'] - F['results']['reproduced']}개는 한 번만 쟀거나 새 결과가 아니어서 따로 구분했습니다."),
        ci(f"No candidate reached {F['bar_pct']}%. The placement score needed {Pl['extra_pct']}% more machines, and all four cache searches lost to a hand-written rule. No outside evaluation.",
           f"{F['bar_pct']}%에 도달한 후보는 없었습니다. 배치 점수식은 기계가 {Pl['extra_pct']}% 더 필요했고, 캐시 탐색 네 가지는 모두 사람이 만든 규칙에 졌습니다. 외부 평가는 없습니다."),
        ci("One machine, one public trace and narrow formula shapes. The project stopped because no next candidate looked likely to reach the bar.",
           "기계 한 대, 공개 기록 하나, 좁은 형태의 식만 다뤘습니다. 기준에 도달할 만한 다음 후보를 찾지 못해 연구를 닫았습니다."),
    ]

    # ================================================================== a new language?
    Sa, Au, Bu, Sp = N["safety"], N["authoring"], N["budget"], N["spike"]
    lo, hi = Sa["fixed_4k"][0], Sa["fixed_2m"][0]
    cards.append(dict(
        id="newlang", badge="mixed", title=ci("A New Language?", "새 언어 타당성"),
        sub=ci("Measuring the gap before building a compiler", "컴파일러를 만들기 전에 여지를 재기"),
        q=ci("Do existing tools leave enough of a gap in safety cost, AI authoring or memory control to justify a new programming language?",
             "안전 비용, AI의 코드 작성, 메모리 제어에서 기존 도구가 남긴 여지는 새 프로그래밍 언어를 만들 만큼 클까?"),
        one=ci(f"Careful safe Rust cost {lo}–{hi}% on average, and a memory-budget language rejected {Bu['rejected']} of {Bu['valid']} valid programs. The GPU-memory question was not tested.",
               f"공들여 쓴 안전한 Rust는 평균 {lo}~{hi}% 느릴 뿐이었고, 메모리 예산 언어는 정상 프로그램 {Bu['valid']}개 중 {Bu['rejected']}개를 거절했습니다. GPU 메모리는 시험하지 못했습니다."),
        blurb=ci("Three tests with stop rules written first.", "중단 규칙을 먼저 적고 세 가지를 시험했습니다.")))
    sec = Au["seconds"]
    pages["newlang"] = [
        ("note", ci("<b>The language was stopped.</b> Two of three experiments gave a stop verdict, and one could not tell the languages apart. The experiment on GPU memory was never run, because there was no GPU.",
                    "<b>언어 개발은 중단했습니다.</b> 실험 세 개 중 두 개는 중단 판정이 나왔고, 하나는 언어 사이의 차이를 가려내지 못했습니다. GPU 메모리 실험은 GPU가 없어 하지 못했습니다."), "warn"),
        H("Background", "배경"),
        P("The starting idea was one language with Python's ease, C++'s speed, Rust's safety and tight GPU memory use. Before building it, the study measured whether existing tools leave room for it. Stop rules were written before each measurement.",
          "처음 생각은 Python의 편함, C++의 속도, Rust의 안전성, 알뜰한 GPU 메모리 사용을 한 언어에 담는 것이었습니다. 만들기 전에 기존 도구가 그만한 여지를 남겼는지부터 쟀고, 중단 규칙은 측정 전에 적었습니다."),
        H(f"What does safety cost? {T('m')}", f"안전의 비용은 얼마인가 {T('m')}"),
        ("table", ci(["Measurement", "Safe Rust against unsafe Rust", "95% interval"], ["측정", "unsafe Rust 대비 안전한 Rust", "95% 구간"]),
         [[ci("Pre-registered run", "사전등록한 본 측정"), S(Sa["registered"][0], 1) + "%", f"[{M(Sa['registered'][1], 1)}, {M(Sa['registered'][2], 1)}]"],
          [ci("After repair, 4 KB pages", "수정 후, 4KB 페이지"), S(lo, 1) + "%", f"[{Sa['fixed_4k'][1]}, {Sa['fixed_4k'][2]}]"], [ci("After repair, 2 MB pages", "수정 후, 2MB 페이지"), S(hi, 1) + "%", f"[{Sa['fixed_2m'][1]}, {Sa['fixed_2m'][2]}]"]]),
        P(f"{N['kernels']} numeric kernels, {N['measurements']:,} timings. The rule was to stop below {N['stop_pct']}%. The first number said safe code was faster; a review found that three unsafe versions were badly written, and the sign flipped after repair. The repaired values were measured after seeing the results, so they are not pre-registered. All three are below the stop line.",
          f"수치 커널 {N['kernels']}개를 {N['measurements']:,}번 쟀습니다. {N['stop_pct']}% 미만이면 중단하는 규칙이었습니다. 처음에는 안전한 코드가 더 빠르다고 나왔지만, 검토에서 unsafe 코드 세 개가 허술하게 작성된 것을 찾아 고치자 부호가 바뀌었습니다. 고친 값은 결과를 본 뒤에 잰 것이라 사전등록 결과가 아닙니다. 세 값 모두 중단선 아래입니다."),
        P(f"The cost is not even. Breadth-first search was about {N['bfs_pct'][1]:.0f}% slower, and safe code that only used plain indexing was {rng(*N['index_only_pct'])}% slower. A kernel added later, which reads through an index array, cost {N['gather_pct'][0]}–{N['gather_pct'][1]}%; it is not part of the verdict.",
          f"비용은 고르지 않습니다. 너비 우선 탐색은 약 {N['bfs_pct'][1]:.0f}% 느렸고, 단순 색인만 쓴 안전한 코드는 {rng(*N['index_only_pct'])}% 느렸습니다. 나중에 추가한, 색인 배열을 거쳐 읽는 커널은 {N['gather_pct'][0]}~{N['gather_pct'][1]}% 느렸으며 판정에는 넣지 않았습니다."),
        H(f"Can AI write in an unfamiliar language? {T('m')}", f"AI는 처음 보는 언어로 코드를 쓸 수 있는가 {T('m')}"),
        P(f"{Au['tasks']} small tasks in three languages, three rounds, a new AI agent each time: {Au['runs']} of {Au['runs']} passed the hidden tests on the first try. Median time was {sec['new']} s in the new language, {sec['python']} s in Python and {sec['rust']} s in Rust. The tasks were too easy to separate the languages, and the new syntax resembled Rust.",
          f"작은 과제 {Au['tasks']}개를 세 언어로 세 번씩, 매번 새 AI 에이전트가 풀었습니다. {Au['runs']}건 모두 숨긴 시험을 첫 시도에 통과했습니다. 시간 중앙값은 새 언어 {sec['new']}초, Python {sec['python']}초, Rust {sec['rust']}초였습니다. 과제가 쉬워서 언어 차이를 가려내지 못했고, 새 문법은 Rust와 비슷했습니다."),
        H(f"A language that never exceeds its memory budget {T('r')}", f"메모리 예산을 넘지 않는 언어 {T('r')}"),
        U([f"The language rejected {Bu['rejected']} of {Bu['valid']} valid programs; the rule was to fail at {Bu['limit']}. Verdict: stop the language",
           f"The runtime library alone kept all {Bu['library_runs']} runs inside the budget plus {Bu['overhead_mib']} MiB of address space, with correct answers",
           f"It took {rng(*Bu['vs_expert'], 2)}× the time of Rust written by an expert reviewer, and {Bu['vs_expert_cached']}× when the file cache also counted against the budget",
           "Temporary storage is not bounded in advance, so “never runs out” would be a false claim"],
          [f"언어는 정상 프로그램 {Bu['valid']}개 중 {Bu['rejected']}개를 거절했습니다. {Bu['limit']}개 이상이면 실패라는 규칙이었으므로 언어는 중단했습니다",
           f"실행 라이브러리만으로도 {Bu['library_runs']}건 모두 주소 공간을 예산 + {Bu['overhead_mib']} MiB 안에서 지키고 정답을 냈습니다",
           f"검토자가 숙련된 방식으로 쓴 Rust보다 {rng(*Bu['vs_expert'], 2)}배, 파일 캐시까지 예산에 넣으면 {Bu['vs_expert_cached']}배의 시간이 걸렸습니다",
           "임시 저장 공간은 미리 한정할 수 없으므로 “절대 넘치지 않는다”고 말할 수는 없습니다"]),
        H("What was built", "만든 것"),
        P(f"A small test compiler ({Sp['lines']:,} lines, {Sp['tests']} tests) that turns source into LLVM code and an executable, the benchmark kernels, the memory-budget language and its library.",
          f"소스를 LLVM 코드와 실행 파일로 바꾸는 작은 시험용 컴파일러({Sp['lines']:,}줄, 테스트 {Sp['tests']}개), 벤치마크 커널, 메모리 예산 언어와 그 라이브러리를 만들었습니다."),
        H("Limitations", "한계"),
        U(["One virtual machine. Without hardware counters, some explanations of the timings are inference", "No GPU measurement at all, though GPU memory was the main open question",
           "Programs, languages, library and review all came from the same family of AI models"],
          ["가상 머신 한 대에서 쟀습니다. 하드웨어 계수기를 쓸 수 없어 속도의 원인 설명 일부는 추론입니다", "GPU 측정은 전혀 없습니다. 가장 중요한 질문이 GPU 메모리였는데도 그렇습니다",
           "프로그램, 언어, 라이브러리, 검토를 모두 같은 계열의 AI 모델이 맡았습니다"]),
        H("Verification and AI use", "검증과 AI 활용"),
        P("The safety-cost and authoring tables were rebuilt for this site from the stored measurements and match. The memory-budget results were read from the report, not re-run. AI agents did the research, code and measurements, with separate agents for criticism and the verdict. No independent human review.",
          "안전 비용 표와 코드 작성 표는 저장된 측정값에서 이 사이트를 위해 다시 만들었고 일치했습니다. 메모리 예산 결과는 보고서에서 읽었고 다시 돌리지 않았습니다. 조사, 코드, 측정은 AI 에이전트가 했고 비판과 판정은 다른 에이전트가 맡았습니다. 사람의 독립적인 검토는 없었습니다."),
    ]
    case["newlang"] = [
        ci("Rust, C and Python with type checking are the existing options. Many facts in the literature survey were checked only through search summaries, so the survey is not used as evidence here.",
           "이미 있는 선택지는 Rust, C, 타입 검사를 붙인 Python입니다. 문헌 조사의 상당 부분은 검색 요약으로만 확인해서 여기서는 근거로 쓰지 않습니다."),
        ci("Measure the gap first and build later. Each experiment had a stop rule written before the run, and the same memory promise was also tried as a plain library.",
           "여지를 먼저 재고 만드는 일은 나중으로 미뤘습니다. 실험마다 실행 전에 중단 규칙을 적었고, 같은 메모리 약속을 평범한 라이브러리로도 시험했습니다."),
        ci(f"A test compiler, {N['kernels']} kernels in five variants, a small budgeted language and its library, built by AI agents. The verdict followed the rules written in advance.",
           f"시험용 컴파일러, 커널 {N['kernels']}개의 다섯 가지 판, 예산이 있는 작은 언어와 라이브러리를 AI 에이전트가 만들었습니다. 판정은 미리 적은 규칙을 따랐습니다."),
        ci(f"A review by an agent outside the build found that the first safety figure ({S(Sa['registered'][0], 1)}%) was wrong because three unsafe versions were poorly written. It was repaired and measured again.",
           f"제작에 참여하지 않은 에이전트가 검토해, unsafe 코드 세 개가 허술해서 첫 안전 비용({S(Sa['registered'][0], 1)}%)이 틀렸음을 찾았습니다. 코드를 고쳐 다시 쟀습니다."),
        ci(f"Safety cost {lo}–{hi}%, below the {N['stop_pct']}% stop line. The budget language rejected {Bu['rejected']} of {Bu['valid']} valid programs while a library kept all {Bu['library_runs']} runs in budget. No outside evaluation.",
           f"안전 비용은 {lo}~{hi}%로 중단선 {N['stop_pct']}% 아래입니다. 예산 언어는 정상 프로그램 {Bu['valid']}개 중 {Bu['rejected']}개를 거절했고, 라이브러리는 {Bu['library_runs']}건 모두 예산을 지켰습니다. 외부 평가는 없습니다."),
        ci("The GPU-memory experiment, which was meant to decide the project, needs a 24 GB GPU and was not run. The AI-authoring tasks were too easy.",
           "프로젝트의 향방을 정할 GPU 메모리 실험은 24GB급 GPU가 필요해 하지 못했습니다. AI 코드 작성 과제는 너무 쉬웠습니다."),
    ]
    return cards, pages, case


def engine_blocks(lang, D, T):
    """The concept-engine follow-up on the AI Creativity page."""
    en = lang == "en"
    ci = lambda a, b: (a if en else b)
    E = D["creativity"]["engine"]; k, n = E["beyond_controls"]; m = E["mean_pct"]
    return [
        ("h2", ci(f"Follow-up: a concept engine {T('m')}", f"후속 연구: 개념 엔진 {T('m')}")),
        ("p", ci("A second study drops judges and scores only what a program can prove. The task is to show that two words can never be turned into each other by given rewriting rules, on hard problems from a public list. A language model invents the form of a concept as runnable code, a solver fills in its constants, and a checker goes through every state.",
                 "두 번째 연구는 심사 점수를 쓰지 않고 프로그램이 증명한 것만 셉니다. 과제는 주어진 바꿔쓰기 규칙으로 두 단어가 서로 바뀔 수 없음을 보이는 것이고, 공개 목록의 어려운 문제를 썼습니다. 언어모델이 개념의 형태를 실행 코드로 만들고, 풀이기가 상수를 채우고, 검사기가 모든 상태를 확인합니다.")),
        ("table", ci(["Task", "Word pairs", "No model, bigger numbers", "Model alone", "Model + feedback", "Model + feedback + concept library", "Beyond every control"],
                     ["문제", "단어 쌍", "모델 없이 숫자만 키움", "모델 단독", "모델 + 피드백", "모델 + 피드백 + 개념 쌓기", "모든 대조군을 넘은 증명"]), [[str(c) for c in r] for r in E["rows"]]),
        ("p", ci(f"On {E['worlds_with_gain']} of the problems, invented concepts proved {k} of the {n} pairs that every control without a model failed on. The added machinery did not help: the mean share was {m['solo']}% for the model alone, {m['loop']}% with feedback and {m['library']}% with the concept library, and {E['library_built_on_earlier'][0]} of {E['library_built_on_earlier'][1]} accepted concepts built on an earlier one.",
                 f"문제 {E['worlds_with_gain']}개에서, 모델 없는 대조군이 모두 실패한 {n}쌍 중 {k}쌍을 AI가 만든 개념으로 증명했습니다. 덧붙인 장치는 도움이 되지 않았습니다. 평균 해결 비율은 모델 단독 {m['solo']}%, 피드백 {m['loop']}%, 개념 쌓기 {m['library']}%였고, 채택된 개념 {E['library_built_on_earlier'][1]}개 중 앞선 개념 위에 세운 것은 {E['library_built_on_earlier'][0]}개였습니다.")),
        ("ul", ci([f"{E['worlds_done']} of {E['worlds_planned']} planned problems were finished, one run per cell. No difference between methods is significant (library against no model: p = {E['p_library_vs_wide']:.3f})",
                   "The controls behind the last column were added after registration. No open problem was solved: experts already know how to decide the four problems, and whether the concepts are new to the literature was not checked",
                   "The proofs were checked again for this site and all 28 stored runs match; no new model runs were made"],
                  [f"계획한 문제 {E['worlds_planned']}개 중 {E['worlds_done']}개만 마쳤고 칸마다 한 번씩 실행했습니다. 방식 사이의 차이는 모두 유의하지 않습니다(개념 쌓기와 모델 없는 방식: p = {E['p_library_vs_wide']:.3f})",
                   "마지막 열에 쓴 대조군은 사전등록 뒤에 추가했습니다. 미해결 문제를 푼 것은 아닙니다. 네 문제의 판정법은 전문가들이 이미 알고 있고, 만든 개념이 문헌에 있는지는 확인하지 않았습니다",
                   "저장된 28개 실행의 증명은 이 사이트를 위해 다시 검사했고 모두 일치했습니다. 모델을 새로 실행하지는 않았습니다"])),
    ]
