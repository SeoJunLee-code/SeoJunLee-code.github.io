# -*- coding: utf-8 -*-
"""The six published studies in one frame (asked, did, found, earlier work, reproduce), and the sponsor page.
Numbers never appear as digits in the copy: {name} is filled from data/open.json, where each one carries its source sentence."""
import json, pathlib, re
from charts import W, svg, text, cells

ROOT = pathlib.Path(__file__).resolve().parent.parent
O = json.load(open(ROOT / "data/open.json", encoding="utf-8"))
S = json.load(open(ROOT / "data/support.json", encoding="utf-8"))
OIDS = tuple(O["studies"])
GH = "https://github.com/SeoJunLee-code/"
# Two repositories move to new addresses before they are published, so they have none yet.
REPOS = {"h1": GH + "h1-majority-vote-backfire", "rom-weights": GH + "rom-weight-llm-accelerator",
         "ai-found-algorithms": GH + "ai-found-algorithms-remeasured", "recurrent-depth": GH + "recurrent-depth-oracle"}

HEADS = {"en": ("Asked", "Did", "Found", "Earlier work", "Reproduce"), "ko": ("물은 것", "한 일", "나온 것", "겹치는 앞선 연구", "재현 방법")}
T = {
    "en": dict(section="Six studies, one minute each", lead="Each one is told in the same five parts, with the numbers, what fell short and a command to check it.",
               held="What held", short="What fell short", back="All research", copy="Copy", copied="Copied", replay="Play again", repo="Repository", soon="not public yet",
               run="Run this from the top folder of the repository.", older="Twelve earlier studies", older_lead="Grouped into four themes. The colour of each poster is its verdict, and its picture is its own data.",
               cta="Liked this study?", cta_p="Sponsors help choose the next one and read results before they are published.", cta_a="Sponsor the research", more="Longer page on this study"),
    "ko": dict(section="1분이면 읽는 연구 여섯 건", lead="여섯 건 모두 같은 다섯 칸으로 적었습니다. 숫자와 함께 못 미친 점, 직접 확인하는 명령까지 있습니다.",
               held="성과", short="못 미친 점", back="연구 목록", copy="복사", copied="복사했습니다", replay="다시 보기", repo="저장소", soon="공개 예정",
               run="저장소 맨 위 폴더에서 실행합니다.", older="먼저 한 연구 열두 건", older_lead="네 주제로 묶었습니다. 포스터의 색은 판정이고, 그림은 그 연구의 실제 데이터입니다.",
               cta="이 연구가 마음에 드셨나요?", cta_p="후원자는 다음 연구를 함께 고르고, 공개하기 전에 결과를 먼저 읽습니다.", cta_a="연구 후원하기", more="이 연구를 더 자세히 보기"),
}

COPY = {
 "h1": dict(kind="refuted", big="{bf15}", cmd="python code/recompute.py && python code/check.py",
  en=dict(name="Majority vote", tag="Hypothesis refuted", title="Can a majority vote make an AI worse?", answer="On hard maths, sometimes. Never more than half the time.",
   cap="of the problems the {m15} model sometimes solves, the vote picked a wrong answer",
   asked=["Ask a model the same question many times, take the most common answer, and accuracy usually goes up. But if the model only solves a problem now and then, the vote can push the right answer out. I expected that to happen more than half the time."],
   did=["Two small language models (Qwen2.5 {m15} and {m3}) solved {n} maths problems per condition, {k} answers each. Problems they never solved or always solved were left out."],
   held=["On hard maths (MATH-500) the vote was wrong on {bf15} of problems for the {m15} model and {bf3} for the {m3} model. Across all four conditions it was {all}.",
         "Most of that is arithmetic: the way the votes split already forces {fl15} and {fl3}. The models add {ex15} and {ex3} points on top."],
   short=["My guess of more than half was wrong.", "Only two small models and {n} problems per condition."],
   prior=["Majority voting over samples comes from self-consistency (Wang et al., 2022). Chen et al. (2024, arXiv 2403.02419) showed first that more samples help on easy problems and can hurt on hard ones. This study measures that per problem on two small models and separates the part that arithmetic makes unavoidable."],
   repro="No GPU needed. It finishes within {min} minute."),
  ko=dict(name="다수결 역효과", tag="가설 반증", title="다수결이 AI를 더 틀리게 만들까?", answer="어려운 수학에서는 가끔 그렇습니다. 절반을 넘지는 않았습니다.",
   cap="{m15} 모델이 가끔 맞히는 문제에서 다수결이 틀린 답을 고른 비율",
   asked=["같은 문제를 여러 번 풀게 하고 가장 많이 나온 답을 고르면 보통은 더 정확해집니다. 그런데 모델이 어쩌다 한 번 맞히는 문제라면, 다수결이 맞은 답을 밀어낼 수도 있습니다. 저는 그런 일이 절반 넘게 일어날 거라고 예상했습니다."],
   did=["작은 언어모델 두 개(Qwen2.5 {m15}, {m3})에 조건마다 수학 문제 {n}개를 주고 답을 {k}번씩 받았습니다. 한 번도 못 맞힌 문제와 매번 맞힌 문제는 뺐습니다."],
   held=["어려운 수학 문제(MATH-500)에서 다수결이 틀린 비율은 {m15} 모델이 {bf15}, {m3} 모델이 {bf3}였습니다. 네 조건을 모두 보면 {all}입니다.",
         "대부분은 산수 탓입니다. 표가 갈린 모양만으로 이미 {fl15}와 {fl3}는 틀릴 수밖에 없었습니다. 모델 때문에 더 틀린 몫은 {ex15}%p와 {ex3}%p입니다."],
   short=["절반을 넘을 거라는 예상은 틀렸습니다.", "작은 모델 두 개를 조건마다 {n}문제로 잰 결과입니다."],
   prior=["여러 번 뽑아 다수결을 하는 방식은 Wang 외(2022)의 self-consistency에서 나왔습니다. 표본을 늘리면 쉬운 문제에는 득이 되지만 어려운 문제에는 해가 될 수 있다는 점은 Chen 외(2024, arXiv 2403.02419)가 먼저 보였습니다. 이 연구는 그 현상을 작은 모델 두 개에서 문제 하나하나 재고, 산수만으로 피할 수 없는 몫을 따로 떼어 냈습니다."],
   repro="GPU 없이 {min}분 안에 끝납니다.")),
 "new-language": dict(kind="refuted", big="{slow}×", cmd="cd experiments/exp2-safety-cost\npython3 analyze.py",
  en=dict(name="A new language", tag="New language: stopped", title="Does AI-written code need a new programming language?", answer="Not from what I measured. The new language stops here.",
   cap="the running time of Rust written by an expert, with the memory limit kept",
   asked=["If AI writes the code, would a new language help? I tried two reasons to make one: dropping the safety checks to gain speed, and guaranteeing that a program never goes over its memory budget."],
   did=["First I wrote the same calculations in Rust with safety checks, Rust without them and C, and timed all three.", "Then I built a small language that enforces a memory budget, with a runtime library under it, and compared programs on that library with Rust written by an expert reviewer. That reviewer was also an AI."],
   held=["Safety checks cost only {cost}, so there is little speed to win by dropping them.", "Programs on the runtime library finished with the right answer inside the budget in all {runs} runs."],
   short=["It was the library that kept the budget, not the language. The language also refused programs that were fine, so I stopped it.", "Those programs took {slow} times as long as the expert's Rust, timed with temporary files still in the cache.", "My first reading of the safety test had the sign wrong. The figure here is the corrected one."],
   prior=["The cost of safety checks has been measured many times. The repository lists those studies in research/prior-art.md. The first test here checks their conclusion again with the same calculations in three forms."],
   repro="This rebuilds the safety-check table from the saved timings. The memory test has its own steps in experiments/exp4-memory-budget/harness/README.md."),
  ko=dict(name="새 프로그래밍 언어", tag="새 언어는 중단", title="AI가 쓰는 코드에 새 언어가 필요할까?", answer="제가 잰 범위에서는 아닙니다. 새 언어는 여기서 멈춥니다.",
   cap="메모리 한도를 지킨 프로그램의 실행 시간, 숙련자가 쓴 Rust와 비교",
   asked=["코드를 AI가 쓴다면 언어도 새로 만드는 편이 나을까요? 만들 만한 이유 두 가지를 시험했습니다. 안전 검사를 빼서 빨라지는 것, 그리고 정해 둔 메모리를 절대 넘지 않게 하는 것입니다."],
   did=["먼저 같은 계산을 안전 검사가 있는 Rust, 검사를 뺀 Rust, C로 짜서 시간을 쟀습니다.", "그다음 메모리 한도를 지키게 하는 작은 언어와 그 밑에서 도는 라이브러리를 만들었습니다. 라이브러리로 돌린 프로그램을 숙련자 역할의 심사자가 쓴 Rust와 견줬습니다. 심사자도 AI입니다."],
   held=["안전 검사 때문에 느려지는 정도는 {cost}뿐이었습니다. 검사를 빼도 얻을 게 별로 없습니다.", "라이브러리로 돌린 {runs}건은 모두 메모리 한도 안에서 정답을 냈습니다."],
   short=["한도를 지킨 것은 언어가 아니라 라이브러리였습니다. 언어는 멀쩡한 프로그램까지 막아서 중단했습니다.", "시간은 숙련자가 쓴 Rust의 {slow}배가 걸렸습니다. 임시 파일이 캐시에 남아 있을 때 잰 값입니다.", "안전 검사 실험은 처음에 결과를 반대로 읽었습니다. 여기 적은 것은 고친 값입니다."],
   prior=["안전 검사의 비용을 잰 연구는 이미 여럿 있고, 저장소의 research/prior-art.md에 정리했습니다. 첫 실험은 같은 계산을 세 가지로 짜서 그 결론을 다시 확인한 것입니다."],
   repro="저장된 측정값으로 안전 검사 표를 다시 만듭니다. 메모리 실험은 experiments/exp4-memory-budget/harness/README.md에 순서가 있습니다.")),
 "concept-engine": dict(kind="mixed", big="{won}", cmd="python experiments/verify_concepts.py",
  en=dict(name="Concept engine", tag="Proved, but not new mathematics", title="Can an AI invent an idea and prove something with it?", answer="Yes. It is not new mathematics, though.",
   cap="of {all} word pairs proved different with a concept the AI made up",
   asked=["Take a rule that swaps parts of a word for other parts. Can one word ever turn into another? Showing that it cannot takes a new way of looking at the words. I asked whether a language model could come up with one by itself."],
   did=["The language model invents the shape of a concept as runnable code, a solver fills in the constants, and a separate program checks the proof.", "The test used only pairs that every method without a language model had failed on."],
   held=["The engine proved {won} of the {all} pairs different.", "A checker that shares no code with the engine confirmed all {runs} saved runs."],
   short=["Two parts I added to help, a library of earlier concepts and feedback on failures, did not help.", "One concept can settle many pairs at once, so {won} pairs does not mean {won} separate ideas."],
   prior=["Experts already know how to decide these {probs} word problems. I did not check whether the concepts the AI made are already in the literature. What this shows is that it made up a concept and carried it through to a proof, not that the mathematics is new."],
   repro="This checks every saved proof again. No model calls and nothing to install."),
  ko=dict(name="개념 엔진", tag="증명은 됨, 새 수학은 아님", title="AI가 개념을 지어내 증명까지 할 수 있을까?", answer="할 수 있었습니다. 새로운 수학은 아닙니다.",
   cap="단어 쌍 {all}개 중 AI가 지어낸 개념으로 증명한 것",
   asked=["단어의 일부를 다른 글자로 바꾸는 규칙이 있습니다. 이 규칙으로 한 단어를 다른 단어로 바꿀 수 있을까요? 절대 안 된다는 걸 보이려면 단어를 보는 새로운 방법이 필요합니다. 언어모델이 그 방법을 스스로 지어낼 수 있는지 물었습니다."],
   did=["언어모델이 개념의 틀을 코드로 지어내면, 풀이 프로그램이 빈칸의 숫자를 채우고, 따로 짠 프로그램이 증명이 맞는지 검사합니다.", "언어모델 없이 푸는 방법이 모두 실패한 단어 쌍만 골라 시험했습니다."],
   held=["{all}쌍 가운데 {won}쌍이 서로 다르다는 것을 증명했습니다.", "엔진과 코드를 함께 쓰지 않는 검사 프로그램으로 저장된 실행 {runs}개를 다시 확인했고, 모두 맞았습니다."],
   short=["도움이 될 줄 알고 붙인 두 가지, 앞서 만든 개념 모아 두기와 실패 알려 주기는 도움이 되지 않았습니다.", "개념 하나가 여러 쌍을 한꺼번에 풀기도 합니다. {won}쌍을 풀었다고 개념이 {won}개인 것은 아닙니다."],
   prior=["여기서 쓴 단어 문제 {probs}개는 전문가가 이미 판정법을 아는 문제입니다. AI가 만든 개념이 기존 문헌에 있는지는 확인하지 않았습니다. 이 연구가 보여 주는 것은 개념을 지어내 증명까지 갔다는 것이지, 새 수학이 아닙니다."],
   repro="저장된 증명을 모두 다시 검사합니다. 모델을 부르지 않고, 설치할 것도 없습니다.")),
 "rom-weights": dict(kind="mixed", big="{best}×", cmd="python3 -m venv .venv && . .venv/bin/activate\npip install numpy pytest\ncd a4_sim && python3 -m pytest -q test_sim.py",
  en=dict(name="Weights in ROM", tag="{goal}× goal missed, real gains, continuing", title="How much energy does carving an AI into a chip save?", answer="It is {best} times as efficient as the strongest rival. The goal was {goal} times.",
   cap="energy efficiency against the strongest rival of the same area",
   asked=["Moving a model's weights around takes energy. If the weights are fixed into the chip itself, so they never move, how much less energy does each word take than on a normal memory chip of the same area?"],
   did=["I drew the design, simulated its circuits and ran a small language model through a cycle-by-cycle simulator.", "I lined up seven rival designs, from strongest to weakest, and let the strongest one decide."],
   held=["It beat every rival that does not compress its weights: {best} times the energy efficiency of the strongest, and {build} times that of the strongest one that could really be built.",
         "A small version with {small} weights fits into {tiles} tiles of the Tiny Tapeout chip service once one setting is added. An independent rerun gave the same values.",
         "A whole letter-by-letter language model ({bits} bits, {sym} symbols) fits into a single tile."],
   short=["The {goal}× goal was missed. If the strongest rival compresses its weights, the figure drops to {bestc}.",
          "The single-tile model loses on energy to its strongest rival ({a6e} times).",
          "The small version still breaks a few electrical limits, on capacitance and signal slope.",
          "The version with {mid} weights misses its timing by {miss} ns, and the largest one was never fully wired. That is what I work on next.",
          "Shrinking the weights this far makes the model's predictions about {ppl} worse than the 8-bit version, and {pplu} worse than the original.",
          "There is no real chip. These are calculated values."],
   prior=["YOLoC (arXiv 2206.00379) already compared the two at equal area and reported {yres} and {yyolo} times on image models, and about {ymulti} against several memory chips that hold everything. Its process, circuit and models differ from mine, so the figures cannot be put side by side."],
   repro="This runs the tests of the simulator behind the table. The other commands are in the README."),
  ko=dict(name="가중치를 새긴 칩", tag="{goal}배 목표는 미달, 성과는 있음, 이어 감", title="AI를 칩에 새기면 전기를 얼마나 아낄까?", answer="에너지 효율이 가장 센 상대의 {best}배입니다. 목표는 {goal}배였습니다.",
   cap="같은 넓이의 가장 센 상대와 비교한 에너지 효율",
   asked=["AI 모델은 가중치를 메모리에서 꺼내 나르는 데 전기를 씁니다. 가중치를 칩에 새겨서 아예 나르지 않게 하면, 같은 넓이의 보통 메모리(SRAM) 칩보다 전기를 얼마나 덜 쓸까요?"],
   did=["회로를 그려 모의로 돌리고, 작은 언어모델을 사이클 단위 시뮬레이터에 넣어 계산했습니다.", "상대가 될 설계 일곱 개를 센 순서로 늘어놓고, 가장 센 상대를 기준으로 판정했습니다."],
   held=["가중치를 압축하지 않는 상대에게는 모두 이겼습니다. 에너지 효율이 가장 센 상대의 {best}배, 실제로 만들 수 있다고 본 것 중 가장 센 상대의 {build}배입니다.",
         "가중치 {small}개짜리 작은 판은 설정을 하나 더하면 Tiny Tapeout 타일 {tiles}개에 들어갑니다. 따로 다시 돌려도 같은 값이 나왔습니다.",
         "글자 단위 언어모델 하나({bits}비트, 글자 {sym}개)는 통째로 타일 하나에 들어갑니다."],
   short=["{goal}배 목표는 못 채웠습니다. 가장 센 상대가 가중치를 압축하면 {bestc}배로 내려갑니다.",
          "타일 하나짜리 모델은 가장 센 상대에게 에너지로 집니다({a6e}배).",
          "작은 판에도 신호 기울기와 용량이 한도를 넘는 곳이 남아 있습니다.",
          "가중치 {mid}개짜리 판은 신호가 {miss}ns 늦고, 가장 큰 판은 배선을 끝내지 못했습니다. 다음에 할 일이 이것입니다.",
          "가중치를 이만큼 줄이면 모델의 예측이 8비트 판보다 {ppl}쯤, 원래 모델보다 {pplu}쯤 나빠집니다.",
          "실제 칩은 없습니다. 모두 계산한 값입니다."],
   prior=["YOLoC(arXiv 2206.00379)가 같은 넓이에서 이미 견줬습니다. 이미지 모델에서 {yres}배와 {yyolo}배, 가중치를 다 담도록 메모리 칩을 여럿 둔 상대보다는 {ymulti}쯤 좋다고 적었습니다. 공정과 회로, 모델이 달라 제 값과 나란히 놓을 수는 없습니다."],
   repro="표를 계산한 시뮬레이터의 테스트를 돌립니다. 나머지 명령은 README에 있습니다.")),
 "ai-found-algorithms": dict(kind="refuted", big="+{more}", cmd="python3 -m venv .venv && . .venv/bin/activate\npip install numpy==2.5.3\ncd b4_placement && python3 analyze.py out/need_test.txt k8s_balanced",
  en=dict(name="AI-found algorithms", tag="Nothing passed the {bar} bar", title="Are algorithms found by AI really faster?", answer="I measured four again. None of them won.",
   cap="more machines than the best hand-written rule, with the AI formula used alone",
   asked=["AI systems keep reporting better algorithms and formulas. If I build them and measure under the same conditions, do they beat what people already use? I set the bar at {bar} better on a real bottleneck."],
   did=["I built or searched for four kinds: a scheduling method from an AI-written paper, AlphaEvolve's formula for placing jobs on machines, formulas for clearing a cache, and shortcuts for multiplying matrices.", "A second agent then measured each one again."],
   held=["Four of the {made} results I made held up when measured again, so those are the ones I publish.", "Placing jobs: on Google's public {year} trace, the AI formula used alone needed {ai} machines and the best hand-written rule {hand}."],
   short=["Nothing passed the {bar} bar.", "The scheduling method only starts to pay off beyond {cross} jobs.", "The cache formulas lost to the hand-written rule, and the matrix shortcuts lost to the standard library on this machine.", "This does not refute Google's reported gain of {goog}. Google used the formula together with other goals, on jobs it has not published."],
   prior=["For three-machine scheduling, Jansen (arXiv 2611.09392) later gave a method with a proven limit. For the matrix product, Arrigoni et al. (arXiv 2110.13042) and Dumas et al. (arXiv 2001.04109) describe other constructions that do win on large matrices or other number systems. I did not measure those."],
   repro="This rebuilds the machine-placement table from the saved runs."),
  ko=dict(name="AI가 찾은 알고리즘", tag="{bar} 기준을 넘은 것 없음", title="AI가 찾은 알고리즘은 정말 더 빠를까?", answer="네 가지를 다시 쟀습니다. 이긴 것은 없었습니다.",
   cap="AI가 찾은 식을 혼자 썼을 때 더 든 기계, 사람이 만든 가장 좋은 규칙과 비교",
   asked=["AI가 더 좋은 알고리즘이나 식을 찾았다는 발표가 이어집니다. 직접 만들어 같은 조건에서 재면 원래 쓰던 방법보다 나을까요? 실제로 막히는 곳에서 {bar} 넘게 좋아지는지를 기준으로 삼았습니다."],
   did=["네 가지를 만들거나 찾아 쟀습니다. AI가 쓴 논문의 작업 순서 짜기, AlphaEvolve의 기계 고르기 식, 캐시에서 버릴 것을 고르는 식, 행렬을 덜 곱하는 방법입니다.", "잰 결과는 다른 에이전트가 따로 다시 쟀습니다."],
   held=["만든 결과 {made}개 가운데 다시 재도 결론이 같은 {sent}개만 공개합니다.", "기계 고르기: 구글이 공개한 {year}년 기록에서 AI의 식을 혼자 쓰면 기계가 {ai}대, 사람이 만든 가장 좋은 규칙은 {hand}대 필요했습니다."],
   short=["{bar} 기준을 넘은 것은 없습니다.", "작업 순서 짜기는 작업이 {cross}개는 되어야 이득이 보이기 시작합니다.", "캐시 식은 사람이 만든 규칙에 졌고, 행렬 곱은 이 컴퓨터의 기본 라이브러리보다 느렸습니다.", "구글이 발표한 {goog} 개선이 틀렸다는 뜻은 아닙니다. 구글은 이 식을 다른 목표와 함께 썼고, 그때 쓴 작업은 공개하지 않았습니다."],
   prior=["세 기계 작업 순서는 뒤에 나온 Jansen(arXiv 2611.09392)이 한계가 증명된 방법을 적었습니다. 행렬 곱은 Arrigoni 외(arXiv 2110.13042)와 Dumas 외(arXiv 2001.04109)가 큰 행렬이나 다른 수 체계에서 이득이 나는 다른 구성을 적었습니다. 이 방법들은 재지 않았습니다."],
   repro="저장된 실행 기록으로 기계 고르기 표를 다시 만듭니다.")),
 "recurrent-depth": dict(kind="mixed", big="{cut}", cmd="python3 c_depth/recount.py c_depth/results/main.jsonl.gz",
  en=dict(name="Thinking depth", tag="Passed the {bar} bar, upper limit only", title="What if an AI knew how long to think?", answer="A perfect choice would save {cut}. Nobody has built the chooser.",
   cap="fewer repeats than always using {fix8}, if every choice were perfect",
   asked=["Some language models run the same layers several times to think longer. If the model knew exactly how many repeats each problem needs, how much work would it save?"],
   did=["Recurrent-OLMo-2 solved {n} school maths problems (GSM8K) at different numbers of repeats. For each problem I counted the fewest repeats that already give the final answer.", "The {bar} pass mark was set before the test."],
   held=["A perfect choice cuts repeats by {cut} (95% interval {lo} to {hi}). That passes the {bar} mark."],
   short=["This is an upper limit, not a method. I did not build anything that chooses.", "Change the example in the prompt and only {same} of problems keep the same number.", "Simply using {fix4} repeats every time already saves {half}, for {drop} points of accuracy. A real chooser has to beat that."],
   prior=["The original paper (arXiv 2511.07384) already shows this trade in its table: {p4} correct at {fix4} repeats and {p8} at {fix8}. Perfect choosers have been studied before, per token (arXiv 2511.08577) and per request (arXiv 2610.15218)."],
   repro="This recounts the saved answers with Python alone. No GPU."),
  ko=dict(name="생각하는 횟수", tag="{bar} 기준은 넘음, 최댓값일 뿐", title="AI가 얼마나 생각할지 미리 안다면?", answer="완벽하게 고르면 {cut}를 아낍니다. 고르는 장치는 아직 없습니다.",
   cap="늘 {fix8}번 반복할 때보다 줄어드는 계산, 완벽하게 골랐을 때",
   asked=["어떤 언어모델은 같은 층을 여러 번 돌려 더 오래 생각합니다. 문제마다 몇 번이면 충분한지 정확히 안다면 계산을 얼마나 아낄 수 있을까요?"],
   did=["Recurrent-OLMo-2에게 초등 수학 문제(GSM8K) {n}개를 반복 횟수를 바꿔 가며 풀게 했습니다. 그리고 문제마다 마지막 답이 이미 나오는 가장 적은 횟수를 셌습니다.", "통과 기준 {bar}는 시험하기 전에 정했습니다."],
   held=["완벽하게 고르면 반복이 {cut} 줄어듭니다(95% 구간 {lo}~{hi}%). {bar} 기준을 넘었습니다."],
   short=["아낄 수 있는 최댓값이지 방법이 아닙니다. 횟수를 고르는 장치는 만들지 않았습니다.", "프롬프트의 예시만 바꿔도 같은 횟수로 남는 문제는 {same}뿐입니다.", "그냥 늘 {fix4}번만 돌려도 {half}를 아끼고, 정확도는 {drop}점 떨어집니다. 고르는 장치를 만든다면 이보다 나아야 합니다."],
   prior=["원 논문(arXiv 2511.07384)의 표에 이 맞바꿈이 이미 나옵니다. {fix4}번이면 {p4}, {fix8}번이면 {p8}를 맞힙니다. 완벽하게 고르는 경우를 가정한 연구도 토큰 단위(arXiv 2511.08577)와 요청 단위(arXiv 2610.15218)로 이미 있습니다."],
   repro="저장된 답을 파이썬만으로 다시 셉니다. GPU는 필요 없습니다.")),
}
DETAIL = {"h1": "research/h1/"}  # a longer page about the same study


def shown(rid): return {k: v["show"] for k, v in (O["kiln"] if rid == "kiln" else O["studies"][rid])["numbers"].items()}
def study(rid, lang):
    """The study's copy with every {name} filled in."""
    c, n = COPY[rid], shown(rid)
    f = lambda x: x.format_map(n) if isinstance(x, str) else [f(i) for i in x]
    out = {k: f(v) for k, v in c[lang].items()}
    big = f(c["big"])
    if lang == "ko": big = big.replace("×", "배").replace("+", "")
    return dict(out, id=rid, kind=c["kind"], big=big, cmd=c["cmd"], repo=REPOS.get(rid))


# ---------------------------------------------------------------- charts: the same 640-wide drawing as charts.py, one per study
def note(s): return f"<!--{s}-->"  # the caption, moved below the drawing by fig()
def tall(parts, h): return f'<svg class="chart" viewBox="0 0 {W} {h}" focusable="false">{"".join(parts)}</svg>'
def row(i, inner, cls="row"): return f'<g class="{cls}" style="--i:{i}">{inner}</g>'
def bar(x, y, w, h, k): return f'<rect class="bar {k}" x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h}"/>'

def open_chart(rid, lang):
    ko = lang == "ko"; t = lambda a, b: b if ko else a
    N = O["studies"][rid]["numbers"]; V = lambda k: N[k]["v"]; H = shown(rid)
    if rid == "h1":  # a hundred problems per model; the dark ones turned wrong by the vote
        out = []
        for j, (m, k) in enumerate((("m15", "bf15"), ("m3", "bf3"))):
            oy, bad = 44 + j * 208, round(V(k) * 100)
            spots = [((i * 37 + 11 * j + 5) % 100) for i in range(bad)]
            out += [text(10, oy - 14, t(f"{H[m]} model", f"{H[m]} 모델")), text(W - 10, oy - 14, t(f"{H[k]} wrong", f"{H[k]} 틀림"), "v", "end"), f'<path class="cells h" d="{cells(100, 20, 31, 10, oy)}"/>']
            out += [row(4 + n * .5, f'<path class="flip m" d="{cells(0, 20, 31, 10, oy, s, 1)}"/>') for n, s in enumerate(sorted(spots))]
        return tall(out, 400)
    if rid == "new-language":  # two runners over the same course: length is time
        lo, hi = N["slow"]["lo"], N["slow"]["hi"]; u = (W - 20) / hi
        return tall([row(0, text(10, 40, t("Rust by an expert", "숙련자가 쓴 Rust")) + text(W - 10, 40, "1", "v", "end") + bar(10, 58, u, 92, "h")),
                     row(2, text(10, 214, t("Library that keeps the memory budget", "메모리 한도를 지키는 라이브러리")) + text(W - 10, 214, H["slow"], "v", "end") + bar(10, 232, u * lo, 92, "m")
                         + f'<rect class="bar span" x="{10 + u * lo:.1f}" y="232" width="{u * (hi - lo):.1f}" height="92"/>'),
                     note(t("Longer bar, more time", "막대가 길수록 오래 걸립니다"))], 336)
    if rid == "concept-engine":
        n, k, c, s = V("all"), V("won"), 24, 25.8
        out = [text(10, 28, t("Proved", "증명함")), text(W - 10, 28, f"{k} / {n}", "v", "end"), f'<path class="cells s now" d="{cells(n, c, s, 10, 46)}"/>']
        out += [row(1 + i, f'<path class="cells h" d="{cells(0, c, s, 10, 46, i * c, min(c, k - i * c))}"/>') for i in range(-(-k // c))]
        return tall(out + [note(t("Each square is a word pair every other method failed on", "한 칸은 다른 방법이 모두 실패한 단어 쌍 하나입니다"))], 360)
    if rid == "rom-weights":
        R = O["studies"][rid]["rows"]; x = lambda v: 10 + v / 11 * (W - 20)
        names = (("Strongest rival (cannot be built)", "가장 센 상대 (만들 수 없는 배열)"), ("Strongest one that could be built", "만들 수 있다고 본 가장 센 상대"), ("Third strongest (cannot be built)", "세 번째로 센 상대 (만들 수 없는 배열)"),
                 ("Layout reported to work on a chip", "칩에서 동작했다고 적힌 꼴"), ("Public memory block, trimmed", "공개된 메모리 블록, 군더더기 뺌"), ("Weak rival, as generated", "약한 상대, 생성기가 그린 그대로"), ("Public memory block, untouched", "공개된 메모리 블록, 손대지 않음"))
        out = [text(x(V("goal")) + 10, 22, t(f"goal {H['goal']}×", f"목표 {H['goal']}배"), "v")]
        for i, (r, nm) in enumerate(zip(R, names)):
            y = 40 + i * 63; a, b = r["a"], r["b"]
            out.append(row(i, text(W - 10, y + 16, nm[ko], "rl", "end") + bar(x(a[0]), y + 28, x(a[1]) - x(a[0]), 13, "m" if i == 0 else "h") + bar(x(b[0]), y + 44, x(b[1]) - x(b[0]), 7, "s")))
        out.append(f'<path class="goal" d="M{x(V("goal")):.1f} 0V478"/>')
        return tall(out + [note(t("Energy efficiency (×). Thin line: the rival compresses its weights", "에너지 효율(배). 가는 줄은 상대가 가중치를 압축했을 때입니다"))], 486)
    if rid == "ai-found-algorithms":  # one square per 200 machines
        out, per = [], 200
        rows = (("hand", t("Best hand-written rule", "사람이 만든 가장 좋은 규칙")), ("ff", t("First machine that fits", "먼저 맞는 기계에 넣기")), ("ai", t("AI formula, used alone", "AI가 찾은 식, 혼자 썼을 때")))
        base = round(V("hand") / per); y = 0
        for i, (k, nm) in enumerate(rows):
            n = round(V(k) / per); lines = -(-n // 32)
            out.append(row(i * 2, text(10, y + 24, nm) + text(W - 10, y + 24, H[k], "v", "end") + f'<path class="cells {"m" if i else "h"}" d="{cells(0, 32, 19.4, 10, y + 38, 0, min(n, base) if i else n)}"/>'))
            if i: out[-1] = out[-1].replace('class="cells m"', 'class="cells h"') + row(i * 2 + 3, f'<path class="cells m" d="{cells(0, 32, 19.4, 10, y + 38, base, n - base)}"/>')
            y += 38 + lines * 19.4 + 30
        return tall(out + [note(t(f"One square is {per} machines. Dark: more than the best rule", f"한 칸은 기계 {per}대입니다. 검은 칸은 가장 좋은 규칙보다 더 든 만큼입니다"))], round(y - 24))
    if rid == "recurrent-depth":
        u = (W - 20) / V("fix8"); keep = V("fix8") * (1 - V("cut") / 100); out = []
        for i, (nm, n, val, k) in enumerate(((t(f"Always {H['fix8']} repeats", f"늘 {H['fix8']}번"), V("fix8"), "", "w"), (t("Perfect choice for each problem", "문제마다 완벽하게 고르면"), keep, "−" + H["cut"], "h"), (t(f"Always {H['fix4']} repeats", f"늘 {H['fix4']}번"), V("fix4"), "−" + H["half"], "w"))):
            y = 8 + i * 128; blocks = []
            for b in range(V("fix8")):
                w = max(0, min(1, n - b)); ox = 10 + b * u
                blocks.append(f'<rect class="slot" x="{ox + 1:.1f}" y="{y + 39}" width="{u - 10:.1f}" height="54"/>')
                if w: blocks.append(row(i * 2 + b * .8, f'<rect class="bar {k}" x="{ox:.1f}" y="{y + 38}" width="{(u - 8) * w:.1f}" height="56"/>'))
            out.append(text(10, y + 24, nm) + text(W - 10, y + 24, val, "v", "end") + "".join(blocks))
        gx = 10 + u * V("fix8") * (1 - V("bar") / 100) - 4
        return tall(out + [f'<path class="goal" d="M{gx:.1f} 158V250"/>', text(gx + 8, 262, t(f"{H['bar']} mark", f"{H['bar']} 기준"), "rl"), note(t(f"{H['fix4']} repeats cost {H['drop']} points of accuracy", f"늘 {H['fix4']}번이면 정확도가 {H['drop']}점 떨어집니다"))], 364)
    raise KeyError(rid)


# ---------------------------------------------------------------- pages
def items(xs): return "".join(f"<li>{x}</li>" for x in xs)
def paras(xs): return "".join(f"<p>{x}</p>" for x in xs)
def fig(r, lang, attr):
    c, n = re.subn(r"<!--(.*?)-->", "", open_chart(r["id"], lang)), re.findall(r"<!--(.*?)-->", open_chart(r["id"], lang))
    c = c[0]; cap = "".join(f'<p class="o-note">{x}</p>' for x in n)
    return f'<div class="o-fig"><div class="draw" role="img" aria-label="{attr(r["big"] + ". " + r["cap"])}">{c}</div>{cap}<button type="button" class="replay" hidden>{T[lang]["replay"]}</button></div>'

def open_list(lang, href):
    """The six at the top of the research index: question, answer, figure."""
    t = T[lang]; out = []
    for rid in OIDS:
        r = study(rid, lang)
        out.append(f'<li><a class="ocard panel p-{r["kind"]}" href="{href(f"open/{rid}/")}"><span class="ps-verdict">{r["tag"]}</span><h3>{r["title"]}</h3><p class="oc-a">{r["answer"]}</p>'
                   f'<span class="oc-fig"><b>{r["big"]}</b><span>{r["cap"]}</span></span></a></li>')
    return f'<section class="open" id="open"><h2>{t["section"]}</h2><p class="o-lead">{t["lead"]}</p><ul class="ocards">{"".join(out)}</ul></section>'

def open_page(rid, lang, href, attr, public, pills, back):
    r, t, H = study(rid, lang), T[lang], HEADS[lang]
    i = OIDS.index(rid); repo = r["repo"]
    rp = f'<a href="{repo}" rel="noopener">{t["repo"]} ↗</a>' if repo and public.get(repo) else f'<span>{t["repo"]}: {t["soon"]}</span>'
    more = f'<p><a href="{href(DETAIL[rid])}">{t["more"]} →</a></p>' if rid in DETAIL else ""
    body = (f'<div class="five"><section><h2>{H[0]}</h2><div>{paras(r["asked"])}</div></section>'
            f'<section><h2>{H[1]}</h2><div>{paras(r["did"])}</div></section>'
            f'<section class="found"><h2>{H[2]}</h2><div class="two"><div><h3>{t["held"]}</h3><ul>{items(r["held"])}</ul></div><div class="short"><h3>{t["short"]}</h3><ul>{items(r["short"])}</ul></div></div></section>'
            f'<section><h2>{H[3]}</h2><div>{paras(r["prior"])}</div></section>'
            f'<section><h2>{H[4]}</h2><div><p>{t["run"]} {r["repro"]}</p><div class="code"><pre><code>{r["cmd"].replace("&", "&amp;")}</code></pre><button type="button" class="copy" data-done="{t["copied"]}" hidden>{t["copy"]}</button></div><p class="fine">{rp}</p>{more}</div></section></div>')
    pg = "".join(f'<a class="pg panel p-{x["kind"]}" rel="{side}" href="{href(f"open/{x["id"]}/")}"><span>{lab}</span><b>{x["title"]}</b></a>'
                 for x, side, lab in ((study(OIDS[(i - 1) % len(OIDS)], lang), "prev", "← " + ("이전 연구" if lang == "ko" else "Previous")), (study(OIDS[(i + 1) % len(OIDS)], lang), "next", ("다음 연구" if lang == "ko" else "Next") + " →")))
    head = (f'<header class="study ostudy panel p-{r["kind"]}"><div class="st-t"><a class="back" href="{href("research/")}#open">← {t["back"]}</a><h1>{r["title"]}</h1><p class="result">{r["answer"]}</p>'
            f'<p class="o-big"><b>{r["big"]}</b><span>{r["cap"]}</span></p><p class="tags"><span>{r["tag"]}</span>{pills}</p></div>{fig(r, lang, attr)}</header>')
    cta = f'<section class="cta"><h2>{t["cta"]}</h2><p>{t["cta_p"]}</p><a class="btn" href="{href("support/")}">{t["cta_a"]}</a></section>'
    return f'<main id="main" tabindex="-1">{head}{body}{cta}<nav class="pager" aria-label="{back}">{pg}</nav></main>', r


# ---------------------------------------------------------------- the sponsor page
def won(n, lang):
    if lang == "en": return f"₩{n:,}"
    return f"{n // 10000}만 원" if n % 10000 == 0 else f"{n:,}원"

SUP = {
 "ko": dict(title="연구 후원", lead="AI로 작은 실험을 하고, 틀린 결과까지 그대로 공개합니다. 다달이 보태 주시면 다음 실험을 돌릴 수 있습니다.",
   go="후원하고 싶어요", now="지금 후원자", count="지금 후원자 {n}명", slots="칸 하나가 후원자 한 명입니다. {g}칸이 차면 다음 연구 주제 하나를 후원자 투표로 정합니다.", asof="{d} 기준",
   goal_h="최소 목표는 월 {won}입니다", goal_p="월 {a}씩 {g}명이면 채워집니다. 상한은 없습니다. 더 모이면 그만큼 실험을 더 돌립니다.",
   tiers_h="얼마를 후원할까요", tiers=(("기본", "월 {a}"), ("조금 더", "월 {b}"), ("자유 금액", "원하는 만큼")), tiers_p=("{g}명이 함께하면 최소 목표가 채워집니다.", "{h}명이 함께하면 최소 목표가 채워집니다.", "정해진 금액은 없습니다. 연락하실 때 알려 주세요."),
   perks_h="후원하면 달라지는 것", perks=(("다음 실험을 함께 고릅니다", "후원자가 {g}명이 되면 후보 가운데 다음 연구 주제 하나를 투표로 정합니다."), ("결과를 먼저 읽습니다", "공개하기 전에 결과를 먼저 보내 드립니다. 실패한 실험의 기록도 함께 보냅니다."), ("원하는 분만 이름을 싣습니다", "후원자 명단에 이름이나 별명을 올립니다. 원하지 않으면 싣지 않습니다.")),
   use_h="돈은 여기에 씁니다", use=("연구 후원금은 실험을 하는 AI 에이전트를 돌리는 데 씁니다. 에이전트가 코드를 쓰고, 실험을 돌리고, 나온 결과를 다시 확인합니다.", "Kiln 후원금과는 섞지 않습니다. 받는 곳도 따로입니다."),
   rest_h="1월 16일부터 저는 잠시 쉽니다", rest_p="2027년 1월 16일부터 제가 쉬는 동안 들어온 연구 후원금은 에이전트를 계속 돌리는 데 씁니다.",
   on_h="계속됩니다", on=("에이전트가 하던 실험과 다시 재기", "실패까지 포함한 결과 기록"), off_h="멈춥니다", off=("제가 직접 방향을 정하는 새 연구", "제 확인이 필요한 결과 공개와 후원자 투표", "X 새 글. 미리 예약해 둔 글만 올라갑니다"), off_p="문의 답장과 입금 확인은 평소보다 늦어질 수 있습니다.",
   how_h="후원하는 방법", how=(("연락하기", "연구와 Kiln 중 어느 쪽인지, 금액은 얼마인지, 명단에 이름을 실을지 알려 주세요."), ("계좌 받기", "제가 답장으로 계좌번호를 알려 드립니다. 이 페이지에는 계좌를 적지 않습니다."), ("보내기", "지금은 한국 계좌로만 받습니다.")),
   c_btn="후원 문의 보내기", c_wait="문의 창구를 준비하고 있습니다. 열리면 이 자리에 단추가 생깁니다.", c_alt="지금은 GitHub로 말을 걸 수 있습니다. 누구나 보는 곳이니 전화번호나 계좌번호 같은 개인 정보는 적지 마세요.",
   c_warn="여기 적힌 방법이 아닌 다른 곳에서 계좌를 받으셨다면 보내지 마세요.",
   k_h="Kiln에 불꽃을 보태 주세요", k_sub="Kiln은 AI가 첫 사용자인 게임 엔진입니다.", k_p="사람보다 AI 에이전트가 먼저 쓰도록 만들었습니다. 에이전트가 글로 게임을 쓰면 Kiln이 바로 돌려 보고, 틀린 곳을 알려 줍니다.",
   k_go="불꽃 보태기", k_unit="불꽃 하나에 {s}", k_count="{n}명", k_goal="목표는 {g}명, 불꽃 {f}개({w})입니다. 후원자가 한 명 늘 때마다 벽돌 구멍 하나에 불이 켜집니다.", k_fire="아궁이의 불은 제가 지펴 둔 것이라 세지 않습니다.",
   k_sep="연구 후원과 받는 곳, 금액, 목표가 모두 다릅니다. 연락하실 때 Kiln이라고 적어 주세요. 후원하지 않아도 Kiln은 누구나 무료로 씁니다.",
   k_pick="불꽃 몇 개를 보탤까요?", k_n="개면", less="불꽃 하나 빼기", more="불꽃 하나 더하기",
   k_rec="다시 돌려 확인한 것만 적습니다", k_items=(("{scenes}개", "예제 장면이 Linux, macOS, Windows에서 모두 똑같은 결과로 끝납니다."), ("{states}가지", "이만큼의 상태를 뒤져 엔진이 게임의 첫 단계를 스스로 깼습니다. 사람이 해 보지 않아도 깰 수 있는 단계인지 압니다."), ("약 {phys}배", "2D 물리 한 틱이 예전 Kiln보다 빨라졌습니다. {core}코어 VM 한 대에서 쟀고 장면마다 다릅니다.")),
   k_prior="물리 계산은 Box2D와 Jolt 같은 기존 엔진이 합니다. 빨라진 것은 그 엔진을 병렬로 돌리면서 결과가 매번 같게 만든 덕분입니다.", k_demo="브라우저에서 해 보기", gh="GitHub",
   note_h="보내기 전에", note=("후원은 그냥 보태 주시는 돈입니다. 물건을 사는 것도, 투자하는 것도 아닙니다.", "후원하지 않아도 공개한 연구와 코드는 누구나 볼 수 있습니다.")),
 "en": dict(title="Sponsor", lead="I run small experiments on AI and publish everything, including what turned out wrong. A little each month pays for the next experiment.",
   go="I want to sponsor", now="Sponsors now", count="{n} sponsors now", slots="One square is one sponsor. When all {g} are filled, sponsors vote on one next research topic.", asof="As of {d}",
   goal_h="The minimum goal is {won} a month", goal_p="{g} people at {a} a month reach it. There is no upper limit. Anything above it pays for more experiments.",
   tiers_h="How much", tiers=(("Basic", "{a} a month"), ("A bit more", "{b} a month"), ("Any amount", "You choose")), tiers_p=("{g} people reach the minimum goal.", "{h} people reach the minimum goal.", "There is no set figure. Tell me when you write."),
   perks_h="What sponsoring changes", perks=(("You help choose the next experiment", "Once there are {g} sponsors, they vote one next topic from a list of candidates."), ("You read results first", "I send results before they are published, with the notes on experiments that failed."), ("Your name, only if you want", "A name or nickname on the sponsor list. Nothing is listed unless you ask.")),
   use_h="Where the money goes", use=("Research money pays for running the AI agents that do the experiments. They write the code, run it and check the results again.", "It is never mixed with Kiln money, which goes to a separate place."),
   rest_h="I am away from January 16", rest_p="While I am away from January 16, 2027, research money keeps the agents running.",
   on_h="Goes on", on=("Experiments the agents are already running, and measuring them again", "Notes on every result, failures included"), off_h="Stops", off=("New research that needs me to set the direction", "Publishing results and sponsor votes, which need my check", "New posts on X, apart from ones already scheduled"), off_p="Replies and payment checks may take longer than usual.",
   how_h="How to sponsor", how=(("Write to me", "Say whether it is for the research or for Kiln, how much, and whether you want your name listed."), ("Get the account", "I reply with the account number. It is not written on this page."), ("Send", "For now I can only take transfers to a Korean bank account.")),
   c_btn="Send a sponsor inquiry", c_wait="The contact window is being set up. A button will appear here when it opens.", c_alt="For now you can reach me on GitHub. Anyone can read it, so leave out phone numbers, account numbers and other personal details.",
   c_warn="If you got an account number in any way other than the one described here, do not send money to it.",
   k_h="Add a flame to Kiln", k_sub="Kiln is a game engine whose first user is an AI.", k_p="It was built for AI agents before people. An agent writes a game as text, and Kiln runs it at once and says what is wrong.",
   k_go="Add a flame", k_unit="{s} a flame", k_count="{n} people", k_goal="The goal is {g} people and {f} flames ({w}). Each new sponsor lights one hole in the bricks.", k_fire="I lit the fire at the bottom myself, so it does not count.",
   k_sep="It has its own account, amounts and goal, apart from the research. Write Kiln in your message. Kiln stays free for everyone either way.",
   k_pick="How many flames?", k_n="comes to", less="One flame fewer", more="One flame more",
   k_rec="Only what was run again and confirmed", k_items=(("{scenes}", "example scenes end in exactly the same result on Linux, macOS and Windows."), ("{states}", "states searched before the engine beat the first level of a game by itself. It can tell whether a level can be finished before a person tries."), ("About {phys}×", "faster 2D physics per tick than the old Kiln, measured on one {core}-core VM. It depends on the scene.")),
   k_prior="The physics itself is done by existing engines such as Box2D and Jolt. The gain comes from running them in parallel while keeping every result identical.", k_demo="Try it in the browser", gh="GitHub",
   note_h="Before you send", note=("Sponsoring is a gift. It is not a purchase or an investment.", "Published research and code stay open to everyone, sponsor or not.")),
}

FLAME = "M0-100C6-62 46-46 46-8 46 22 24 40 0 40S-46 22-46-8C-46-46-6-62 0-100Z"
def kiln_wall(people, goal):
    """Bricks with one hole per sponsor of the goal, filled from the bottom row up, over a fire that is always lit."""
    cols, rows, bw, bh = 10, goal // 10, 80, 46; out = []
    tone = ("#c54d2a", "#b6441f", "#cf5a34")
    for r in range(rows):
        off = 20 if r % 2 else -20
        for c in range(-(r % 2), cols + 1 - r % 2):
            out.append(f'<path fill="{tone[(c * 7 + r * 5) % 3]}" d="M{off + c * bw + 2:g} {r * bh + 2}h{bw - 4}v{bh - 4}h-{bw - 4}z"/>')
        for c in range(cols):
            k = (rows - 1 - r) * cols + c; lit = k < people
            out.append(f'<path class="hole{" lit" if lit else ""}" d="M{off + c * bw + 30:g} {r * bh + 13}h20v20h-20z"/>')
    y = rows * bh
    fire = "".join(f'<g transform="translate({x} {y + b}) scale({s})"><path class="fl" style="--i:{i}" fill="{c}" d="{FLAME}"/></g>' for i, (x, b, s, c) in enumerate(((320, 132, .95, "#e8501c"), (480, 130, 1.02, "#e8501c"), (400, 126, 1.22, "#f26b21"), (356, 146, .6, "#ffb347"), (446, 146, .66, "#ffb347"), (400, 152, .46, "#ffefb5"))))
    return (f'<svg class="wall-k" viewBox="0 0 800 {y + 170}" preserveAspectRatio="xMidYMax meet" aria-hidden="true" focusable="false">{"".join(out)}<path fill="#7d2e18" d="M0 {y}h800v170H0z"/><path fill="#1c0f0a" d="M250 {y + 170}V{y + 76}Q250 {y + 12} 400 {y + 12}T550 {y + 76}V{y + 170}z"/>{fire}</svg>')

def support_page(lang, href, github, kiln):
    c, R, K = SUP[lang], S["research"], S["kiln"]; N = shown("kiln")
    a, b = R["tiers_won"]; g = R["goal_people"]
    assert a * g == R["goal_won"], "goal and basic amount disagree"
    v = dict(n=R["people"], g=g, h=R["goal_won"] // b, a=won(a, lang), b=won(b, lang), won=won(R["goal_won"], lang), d=S["as_of"])
    f = lambda s, d=v: s.format_map(d)
    kv = dict(n=K["people"], g=K["goal_people"], f=f'{K["goal_sparks"]:,}', s=won(K["spark_won"], lang), w=won(K["goal_sparks"] * K["spark_won"], lang))
    slots = "".join(f'<i class="{"on" if i < R["people"] else ""}" style="--i:{i}"></i>' for i in range(g))
    url = S["contact"]["url"]
    contact = (f'<a class="btn" href="{url}" rel="noopener">{c["c_btn"]}</a>' if url else f'<p class="wait">{c["c_wait"]}</p><p>{c["c_alt"]} <a href="{github}" rel="noopener">GitHub ↗</a></p>')
    return (f'<main id="main" tabindex="-1" class="sup"><header class="s-hero"><div><h1>{c["title"]}</h1><p class="s-lead">{c["lead"]}</p><a class="btn" href="#how">{c["go"]}</a></div>'
            f'<div class="s-slots"><p class="s-count"><span>{c["now"]}</span><b>{R["people"]}</b> / {g}</p><div class="slots draw" role="img" aria-label="{f(c["count"])}">{slots}</div><p>{f(c["slots"])}</p><p class="fine">{f(c["asof"])}</p></div></header>'
            f'<section class="s-goal"><h2>{f(c["goal_h"])}</h2><p>{f(c["goal_p"])}</p><h3 class="vh">{c["tiers_h"]}</h3><ul class="tiers">' + "".join(f'<li><span>{t[0]}</span><b>{f(t[1])}</b><p>{f(p)}</p></li>' for t, p in zip(c["tiers"], c["tiers_p"])) + "</ul></section>"
            f'<section class="s-row"><h2>{c["perks_h"]}</h2><ul class="perks">' + "".join(f"<li><h3>{h}</h3><p>{f(p)}</p></li>" for h, p in c["perks"]) + "</ul></section>"
            f'<section class="s-row white"><h2>{c["use_h"]}</h2><div>{paras(c["use"])}</div></section>'
            f'<section class="s-rest"><h2>{c["rest_h"]}</h2><p>{c["rest_p"]}</p><div class="onoff"><div class="on"><h3>{c["on_h"]}</h3><ul>{items(c["on"])}</ul></div><div class="off"><h3>{c["off_h"]}</h3><ul>{items(c["off"])}</ul></div></div><p>{c["off_p"]}</p></section>'
            f'<section class="s-row" id="how"><h2>{c["how_h"]}</h2><div><ol class="steps">' + "".join(f"<li><h3>{h}</h3><p>{p}</p></li>" for h, p in c["how"]) + f'</ol><div class="contact-box">{contact}</div><p class="fine">{c["c_warn"]}</p>{paras(c["note"])}</div></section>'
            f'<section class="s-kiln" id="kiln"><div class="k-art">{kiln_wall(K["people"], K["goal_people"])}</div><div class="k-txt"><h2>{c["k_h"]}</h2><p class="k-lead">{c["k_sub"]}</p><p>{c["k_p"]}</p>'
            f'<p class="k-now"><b>{f(c["k_count"], kv)}</b><span>{f(c["k_goal"], kv)} {c["k_fire"]}</span></p>'
            f'<div class="sparks" data-won="{K["spark_won"]}" data-lang="{lang}" hidden><p id="sp-l">{c["k_pick"]}</p><div class="sp-row"><button type="button" data-d="-1" aria-label="{c["less"]}">−</button><input id="sp-n" type="number" inputmode="numeric" min="1" max="{K["goal_sparks"]}" value="1" aria-labelledby="sp-l"><button type="button" data-d="1" aria-label="{c["more"]}">+</button><span>{c["k_n"]} <output for="sp-n">{won(K["spark_won"], lang)}</output></span></div><div class="sp-fire" aria-hidden="true"></div></div>'
            f'<p><a class="btn fire" href="#how">{c["k_go"]}</a> <span class="unit">{f(c["k_unit"], kv)}</span></p><p class="k-sep">{c["k_sep"]}</p></div>'
            f'<div class="k-proof"><h3>{c["k_rec"]}</h3><ul>' + "".join(f"<li><b>{f(h, N)}</b><p>{f(p, N)}</p></li>" for h, p in c["k_items"]) + f'</ul><p>{c["k_prior"]}</p><p class="links"><a class="go" href="{kiln["demo"]}" rel="noopener">{c["k_demo"]} ↗</a><a class="go" href="{kiln["repo"]}" rel="noopener">{c["gh"]} ↗</a></p></div></section></main>')
