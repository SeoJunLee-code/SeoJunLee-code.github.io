# -*- coding: utf-8 -*-
"""The six published studies in one frame (asked, did, found, earlier work, reproduce), and the sponsor page.
Numbers never appear as digits in the copy: {name} is filled from data/open.json, where each one carries its source sentence."""
import html, json, pathlib, re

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
    "en": dict(section="Six studies to read first", held="What held", short="What fell short", back="All research", copy="Copy", copied="Copied", repo="Repository", soon="The repository is being prepared. The command works once it is public.",
               run="Run this from the top folder of the repository.", older="Twelve earlier studies", older_lead="Grouped into four themes. The picture on each poster is that study's own data.",
               cta="Want to see the next one?", cta_p="Sponsor money runs the AI agents that do experiments like this.", cta_a="Sponsor from ₩10,000 a month", more="Longer page on this study", next="Next study",
               play="Play", pause="Pause", again="Play again", steps="Steps of the animation"),
    "ko": dict(section="먼저 읽어 볼 연구 여섯 건", held="성과", short="못 미친 점", back="연구 목록", copy="복사", copied="복사했습니다", repo="저장소", soon="저장소는 공개를 준비하고 있습니다. 공개하면 이 명령을 바로 돌려 볼 수 있습니다.",
               run="저장소 맨 위 폴더에서 실행합니다.", older="이전 연구 열두 건", older_lead="네 주제로 묶었습니다. 포스터의 그림은 그 연구의 실제 데이터입니다.",
               cta="다음 실험도 보고 싶으신가요?", cta_p="후원금은 이런 실험을 하는 AI 에이전트를 돌리는 데 씁니다.", cta_a="월 1만 원으로 후원하기", more="이 연구를 더 자세히 보기", next="다음 연구",
               play="재생", pause="멈춤", again="다시 보기", steps="움직이는 그림의 순서"),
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
  ko=dict(name="다수결 역효과", tag="예상이 틀림", title="다수결이 AI를 더 틀리게 만들까?", answer="어려운 수학에서는 가끔 그렇습니다. 절반을 넘지는 않았습니다.",
   cap="{m15} 모델이 가끔 맞히는 문제에서 다수결이 틀린 답을 고른 비율",
   asked=["같은 문제를 여러 번 풀게 하고 가장 많이 나온 답을 고르면 보통은 더 정확해집니다. 그런데 모델이 어쩌다 한 번 맞히는 문제라면, 다수결이 맞은 답을 밀어낼 수도 있습니다. 저는 그런 일이 절반 넘게 일어날 거라고 예상했습니다."],
   did=["작은 언어모델 두 개(Qwen2.5 {m15}, {m3})에 조건마다 수학 문제 {n}개를 주고 답을 {k}번씩 받았습니다. 한 번도 못 맞힌 문제와 매번 맞힌 문제는 뺐습니다."],
   held=["어려운 수학 문제(MATH-500)에서 다수결이 틀린 비율은 {m15} 모델이 {bf15}, {m3} 모델이 {bf3}였습니다. 네 조건을 모두 보면 {all}입니다.",
         "대부분은 어떤 모델이든 피할 수 없는 몫입니다. 표가 갈린 모양만으로 {fl15}와 {fl3}는 틀릴 수밖에 없었습니다. 모델 때문에 더 틀린 몫은 {ex15}%p와 {ex3}%p입니다."],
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
  ko=dict(name="새 프로그래밍 언어", tag="새 언어는 중단", title="AI가 쓰는 코드에 새 언어가 필요할까?", answer="제가 잰 범위에서는 아닙니다. 새 언어 만들기는 그만뒀습니다.",
   cap="메모리 한도를 지킨 프로그램의 실행 시간, 숙련자가 쓴 Rust와 비교",
   asked=["코드를 AI가 쓴다면 언어도 새로 만드는 편이 나을까요? 만들 만한 이유 두 가지를 시험했습니다. 안전 검사를 빼서 빨라지는 것, 그리고 정해 둔 메모리를 절대 넘지 않게 하는 것입니다."],
   did=["먼저 같은 계산을 안전 검사가 있는 Rust, 검사를 뺀 Rust, C로 짜서 시간을 쟀습니다.", "그다음 메모리 한도를 지키게 하는 작은 언어와 그 밑에서 도는 라이브러리를 만들었습니다. 라이브러리로 돌린 프로그램을 숙련자 역할의 심사자가 쓴 Rust와 견줬습니다. 심사자도 AI입니다."],
   held=["안전 검사 때문에 느려지는 정도는 {cost}뿐이었습니다. 검사를 빼도 얻을 것이 별로 없습니다.", "라이브러리로 돌린 {runs}건은 모두 메모리 한도 안에서 정답을 냈습니다."],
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
  ko=dict(name="개념 엔진", tag="증명 성공, 새로운 수학은 아님", title="AI가 개념을 지어내 증명까지 할 수 있을까?", answer="할 수 있었습니다. 새로운 수학은 아닙니다.",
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
  ko=dict(name="가중치를 새긴 칩", tag="{goal}배 목표는 미달, 성과는 있음, 이어 감", title="AI를 칩에 새기면 전기를 얼마나 아낄까?", answer="에너지 효율이 가장 강한 상대의 {best}배입니다. 목표는 {goal}배였습니다.",
   cap="같은 넓이의 가장 강한 상대와 비교한 에너지 효율",
   asked=["AI 모델은 가중치를 메모리에서 꺼내 나르는 데 전기를 씁니다. 가중치를 칩에 새겨서 아예 나르지 않게 하면, 같은 넓이의 보통 메모리(SRAM) 칩보다 전기를 얼마나 덜 쓸까요?"],
   did=["회로를 그려 모의로 돌리고, 작은 언어모델을 사이클 단위 시뮬레이터에 넣어 계산했습니다.", "상대가 될 설계 일곱 개를 강한 순서로 늘어놓고, 가장 강한 상대를 기준으로 판정했습니다."],
   held=["가중치를 압축하지 않는 상대에게는 모두 이겼습니다. 에너지 효율이 가장 강한 상대의 {best}배, 실제로 만들 수 있다고 본 것 중 가장 강한 상대의 {build}배입니다.",
         "가중치 {small}개짜리 작은 판은 설정을 하나 더하면 Tiny Tapeout 타일 {tiles}개에 들어갑니다. 따로 다시 돌려도 같은 값이 나왔습니다.",
         "글자 단위 언어모델 하나({bits}비트, 글자 {sym}개)는 통째로 타일 하나에 들어갑니다."],
   short=["{goal}배 목표는 못 채웠습니다. 가장 강한 상대가 가중치를 압축하면 {bestc}배로 내려갑니다.",
          "타일 하나짜리 모델은 가장 강한 상대에게 에너지로 집니다({a6e}배).",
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
  ko=dict(name="AI가 찾은 알고리즘", tag="{bar} 기준을 넘은 것 없음", title="AI가 찾은 알고리즘은 정말 더 빠를까?", answer="네 가지를 다시 쟀습니다. 기존 방법을 이긴 것은 없었습니다.",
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
  ko=dict(name="생각하는 횟수", tag="{bar} 기준 통과, 이론상 최댓값", title="AI가 얼마나 생각할지 미리 안다면?", answer="완벽하게 고르면 {cut}를 아낍니다. 골라 주는 방법은 아직 없습니다.",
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


# ---------------------------------------------------------------- scenes: captions and labels for assets/js/motion.js
# (captions KO, captions EN, labels KO, labels EN, note KO, note EN). A demonstration is marked 예시 / Example in the picture.
SCENES = {
 "h1": (("같은 문제를 {k}번 풀게 합니다.", "틀린 답이 하나로 몰리면 다수결은 그 답을 고릅니다.", "틀린 답이 흩어졌다면 정답이 이깁니다.", "어려운 수학에서는 {bf15}가 이렇게 뒤집혔습니다."),
        ("The model answers one problem {k} times.", "When wrong answers pile up on one, the vote picks it.", "Had they scattered, the right answer would win.", "On hard maths, {bf15} of problems flipped this way."),
        dict(right="정답", wrong="오답", pick="다수결", example="예시", whatif="만약", m15="{m15} 모델", m3="{m3} 모델"), dict(right="right", wrong="wrong", pick="the vote", example="Example", whatif="What if", m15="{m15} model", m3="{m3} model"),
        "한 칸은 1%입니다. 검은 칸은 다수결이 틀린 문제입니다.", "One block is 1%. Dark blocks are problems the vote got wrong."),
 "new-language": (("메모리가 차면 라이브러리가 임시 파일로 옮깁니다.", "{runs}건 모두 한도 안에서 정답을 냈습니다.", "새 언어는 멀쩡한 프로그램까지 막았습니다.", "대신 시간은 숙련자가 쓴 Rust의 {slow}배입니다."),
        ("When memory fills up, the library moves data to files.", "All {runs} runs were right and within the limit.", "The new language turned good programs away.", "The price: {slow} times as long as expert Rust."),
        dict(limit="메모리 한도", files="임시 파일", runs="{runs}건", ok="모두 정답", good="멀쩡한 프로그램", lang="새 언어", example="예시", rust="숙련자가 쓴 Rust", lib="한도를 지키는 라이브러리", stop="새 언어는 중단"),
        dict(limit="Memory limit", files="Temporary files", runs="{runs} runs", ok="all correct", good="Good programs", lang="New language", example="Example", rust="Rust by an expert", lib="Library that keeps the limit", stop="New language: stopped"),
        "길수록 오래 걸립니다. 점선은 잰 값의 폭입니다.", "Longer means slower. The dashed part is the measured range."),
 "concept-engine": (("규칙으로만 글자를 바꿀 수 있습니다. 두 단어는 같아질까요?", "AI는 단어를 원판 위의 자리로 읽는 방법을 지어냈습니다.", "규칙대로 바꾼 단어는 늘 같은 자리에 섭니다.", "이 두 단어는 다른 자리에 섰으니 절대 같아질 수 없습니다.", "이렇게 {all}쌍 가운데 {won}쌍을 증명했습니다."),
        ("Letters change only by the rules. Can these two words ever match?", "The AI made up a way to read a word as a place on a dial.", "Words that the rules connect always stop at the same place.", "These two stop at different places, so they can never match.", "It proved {won} of {all} pairs this way."),
        dict(rule="바꾸는 규칙", ask="같아질 수 있을까?", a="a: 거울처럼 맞은편으로", b="b: 한 칸 옆으로", same="같은 자리", diff="다른 자리", of="{all}쌍 가운데"), dict(rule="The rules", ask="Can they match?", a="a: across the mirror", b="b: one step round", same="same place", diff="different places", of="of {all} pairs"),
        "흰 칸이 증명한 쌍입니다. 원판은 AI가 실제로 지어낸 개념 가운데 하나입니다.", "White blocks are proved pairs. The dial is one of the concepts the AI really made up."),
 "rom-weights": (("보통 칩은 다 담지 못한 가중치를 밖에서 날라 옵니다.", "가중치를 칩에 새기면 그 자리에서 읽습니다.", "강한 상대와 견줄수록 이득은 줄어듭니다.", "가장 강한 상대에게는 {best}배, 목표 {goal}배에 못 미쳤습니다."),
        ("An ordinary chip hauls in the weights it cannot hold.", "Carve them into the chip and they are read in place.", "The stronger the rival, the smaller the gain.", "Against the strongest it is {best}×, short of the {goal}× goal."),
        dict(chip="칩", mem="칩 밖 메모리", sum="더하기", sketch="원리를 그린 그림입니다", goal="목표 {goal}배", rivals=["가장 강한 상대 (만들 수 없는 배열)", "만들 수 있는 것 중 가장 강한 상대", "세 번째 상대 (만들 수 없는 배열)", "칩에서 동작했다고 보고된 구조", "공개 메모리, 불필요한 부분 제거", "약한 상대, 생성기 그대로", "공개 메모리 그대로"]),
        dict(chip="Chip", mem="Outside memory", sum="Sum", sketch="A drawing of the principle", goal="goal {goal}×", rivals=["Strongest rival (cannot be built)", "Strongest that could be built", "Third (cannot be built)", "Layout reported to work on a chip", "Public memory, trimmed", "Weak rival, as generated", "Public memory, untouched"]),
        "모두 계산한 값이고 실제 칩은 없습니다. 가는 줄은 상대가 가중치를 압축했을 때입니다.", "All calculated; there is no real chip. Thin bars: the rival compresses its weights."),
 "ai-found-algorithms": (("작업을 기계에 채웁니다. 기계를 적게 쓸수록 좋습니다.", "AI의 식은 작은 작업을 다른 기계에 넣었습니다.", "마지막 작업이 들어갈 자리가 없어 기계가 하나 더 듭니다.", "실제 기록에서도 기계가 {more} 더 들었습니다."),
        ("Pack jobs into machines. Fewer machines is better.", "The AI formula puts the small job somewhere else.", "The last job no longer fits, so it takes one more machine.", "On the real trace it needed {more} more machines."),
        dict(hand="사람이 만든 규칙", ai="AI가 찾은 식", more="하나 더", example="예시", names=["사람이 만든 규칙", "먼저 맞는 기계", "AI가 찾은 식"]), dict(hand="Hand-written rule", ai="AI formula", more="one more", example="Example", names=["Hand-written", "First that fits", "AI formula"]),
        "한 칸은 기계 200대입니다. AI의 식을 혼자 썼을 때이고, 구글의 {goog} 개선을 반박하는 결과는 아닙니다.", "One block is 200 machines. The AI formula is used alone here; this does not refute Google's {goog} gain."),
 "recurrent-depth": (("모델은 문제마다 {fix8}번 되풀이하며 답을 고칩니다.", "답이 일찍 굳은 문제는 나머지가 필요 없었습니다.", "문제마다 완벽하게 고르면 {cut}를 아낍니다.", "그냥 늘 {fix4}번만 돌려도 {half}를 아끼지만 정확도가 떨어집니다."),
        ("The model goes round {fix8} times per problem, revising its answer.", "Where the answer settled early, the rest was not needed.", "A perfect choice for each problem saves {cut}.", "Always stopping at {fix4} saves {half} but costs accuracy."),
        dict(example="예시", steps="문제마다 {fix8}번", right="흰 칸은 마지막 답과 같은 답입니다", names=["늘 {fix8}번", "완벽하게 고르면", "늘 {fix4}번"], bar="{bar} 기준", drop="정확도 −{drop}점"), dict(example="Example", steps="{fix8} rounds each", right="White: same as the final answer", names=["Always {fix8}", "Perfect choice", "Always {fix4}"], bar="{bar} mark", drop="accuracy −{drop} pts"),
        "점선은 시험 전에 정한 {bar} 기준입니다. 완벽하게 골라 주는 방법은 아직 없습니다.", "The dashed line is the {bar} mark set before the test. Nothing that chooses perfectly exists yet."),
}
def fill(x, n):
    if isinstance(x, str): return x.format_map(n)
    if isinstance(x, dict): return {k: fill(v, n) for k, v in x.items()}
    return [fill(i, n) for i in x]

def scene_data(rid, lang):
    ko = lang == "ko"; n = shown(rid); st = O["studies"][rid]; sc = SCENES[rid]; num = st["numbers"]
    v = {k: x["v"] for k, x in num.items() if "v" in x}
    if rid == "new-language": v = dict(runs=int(num["runs"]["show"]), lo=num["slow"]["lo"], hi=num["slow"]["hi"])
    if rid == "ai-found-algorithms": v["per"] = 200
    d = dict(id=rid, labels=fill(sc[2 if ko else 3], n), s=n, v=v)
    if rid == "rom-weights": d["rows"] = [dict(a=r["a"], b=r["b"]) for r in st["rows"]]
    return d

def stage(d, ground, lang, label, poster, attr, caps, note=""):
    """The picture, its caption steps and its controls. Captions are always all on the page; the script only marks the current one."""
    t = T[lang]
    beats = "".join(f'<li><button type="button">{c}</button></li>' for c in caps)
    return (f'<div class="mo" role="img" aria-label="{attr(label)}" data-ground="{ground}" data-scene="{html.escape(json.dumps(d, ensure_ascii=False), quote=True)}"><noscript><img src="{poster}" alt="" width="600" height="560"></noscript></div>',
            f'<div class="mo-c">{f"<p class=o-note>{note}</p>" if note else ""}<button type="button" class="pp" hidden data-play="{t["play"]}" data-pause="{t["pause"]}" data-again="{t["again"]}"></button></div>',
            f'<ol class="beats" aria-label="{t["steps"]}" style="--n:{len(caps)}">{beats}</ol>')


# ---------------------------------------------------------------- pages
def glue(x): return re.sub(r"([\d.,~]*\d%)([가-힣]+)", r'<span class="nw">\1\2</span>', x)  # a line never breaks between 16.4% and its particle
def items(xs): return "".join(f"<li>{glue(x)}</li>" for x in xs)
def paras(xs): return "".join(f"<p>{glue(x)}</p>" for x in xs)
def bignum(x):  # digits in the narrow numeral face, the unit small
    return re.sub(r"(배|%|×|개|가지|약 |About )", r"<i>\1</i>", x)

def open_list(lang, href, assets):
    """The top of the research index: six objects standing on one slab."""
    t = T[lang]; out = []
    for rid in OIDS:
        r = study(rid, lang)
        out.append(f'<li class="o-{r["kind"]}"><a href="{href(f"open/{rid}/")}"><span class="sk-img"><img src="{assets}/img/open/{rid}.webp" alt="" width="600" height="560"></span><span class="sk-t"><b class="sk-n">{bignum(r["big"])}</b><h3>{r["title"]}</h3><span class="sk-v">{r["tag"]}</span></span></a></li>')
    return f'<section class="open" id="open"><h2 class="vh">{t["section"]}</h2><ul class="sky">{"".join(out)}</ul></section>'

def open_page(rid, lang, href, attr, public, pills, back, assets):
    r, t, H, sc, n = study(rid, lang), T[lang], HEADS[lang], SCENES[rid], shown(rid)
    ko = lang == "ko"; ground = "red" if r["kind"] == "refuted" else "blue"; repo = r["repo"]
    rp = f'<p><a href="{repo}" rel="noopener">{t["repo"]} ↗</a></p>' if repo and public.get(repo) else f'<p class="fine">{t["soon"]}</p>'
    more = f'<p><a href="{href(DETAIL[rid])}">{t["more"]} →</a></p>' if rid in DETAIL else ""
    fig, ctl, beats = stage(scene_data(rid, lang), ground, lang, r["big"] + ". " + r["cap"], f"{assets}/img/open/{rid}-{lang}.webp", attr, fill(sc[0 if ko else 1], n), fill(sc[4 if ko else 5], n))
    head = (f'<header class="study oh g-{ground}" data-stagehost><div class="oh-t"><a class="back" href="{href("research/")}#open">← {t["back"]}</a><h1>{r["title"]}</h1><p class="result">{r["answer"]}</p>'
            f'<p class="oh-n"><b>{bignum(r["big"])}</b><span>{r["cap"]}</span></p><p class="tags"><span>{r["tag"]}</span>{pills}</p></div><div class="oh-f">{fig}{ctl}</div>{beats}</header>')
    lead = lambda xs: f'<p class="say">{glue(xs[0])}</p>' + (f"<ul>{items(xs[1:])}</ul>" if xs[1:] else "")
    five = (f'<div class="five"><div class="spread"><section class="ask"><h2>{H[0]}</h2>{paras(r["asked"])}</section><section><h2>{H[1]}</h2>{paras(r["did"])}</section></div>'
            f'<section class="found"><h2>{H[2]}</h2><div class="held"><h3>{t["held"]}</h3>{lead(r["held"])}</div><div class="short"><h3>{t["short"]}</h3>{lead(r["short"])}</div></section>'
            f'<div class="spread quiet"><section><h2>{H[3]}</h2>{paras(r["prior"])}</section><section><h2>{H[4]}</h2><p>{t["run"]} {r["repro"]}</p>'
            f'<div class="code"><pre><code>{r["cmd"].replace("&", "&amp;")}</code></pre><button type="button" class="copy" data-done="{t["copied"]}" hidden>{t["copy"]}</button></div>{rp}{more}</section></div></div>')
    x = study(OIDS[(OIDS.index(rid) + 1) % len(OIDS)], lang)
    cta = (f'<section class="cta g-blue"><div><h2>{t["cta"]}</h2><p>{t["cta_p"]}</p><a class="btn" href="{href("support/")}">{t["cta_a"]}</a></div></section>'
           f'<nav class="onext o-{x["kind"]}" aria-label="{back}"><a class="pg" rel="next" href="{href(f"open/{x["id"]}/")}"><img src="{assets}/img/open/{x["id"]}.webp" alt="" width="600" height="560"><span><span>{t["next"]} →</span><b>{x["title"]}</b></span></a></nav>')
    return f'<main id="main" tabindex="-1">{head}{five}{cta}</main>', r


# ---------------------------------------------------------------- the sponsor page
def won(n, lang):
    if lang == "en": return f"₩{n:,}"
    return f"{n // 10000}만 원" if n % 10000 == 0 else f"{n:,}원"

SUP = {
 "ko": dict(title="연구 후원", h1="다음 실험을 함께 돌려 주세요", lead="AI로 작은 실험을 하고, 틀린 결과까지 그대로 공개합니다. 후원금은 실험하는 AI 에이전트를 돌리는 데 씁니다.",
   go="후원 계좌 보기", go0="후원 방법 보기", read="연구 먼저 읽기", kl="Kiln 후원은 아래에 따로 있습니다", left="지금 {n}명, 앞으로 {m}명이면 투표를 시작합니다.", none="첫 칸이 비어 있습니다. {g}명이 모이면 투표를 시작합니다.", asof="{d} 기준",
   caps=("한 칸이 후원자 한 명입니다. 월 {a}씩 {g}명이면 월 {won}이 됩니다.", "{g}명이 모이면 다음 연구 주제 하나를 투표로 정합니다.", "물음표가 다 차면 다음 연구가 시작됩니다."), cand=("후보 가", "후보 나", "후보 다"), ex="예시",
   how_h="얼마씩 후원할까요?", opts=("월 {a}", "월 {b}", "자유 금액"), opt_n=("기본", "", "원하는 만큼"), goal_p="최소 목표는 월 {won}입니다. {a}씩 {g}명이나 {b}씩 {h}명이면 채워집니다. 상한은 없습니다.",
   acc="연구 후원 계좌", kacc="Kiln 후원 계좌", bank="은행", num="계좌번호", holder="예금주", amt="보낼 금액", free="정한 만큼", cp="계좌번호 복사", cpd="복사했습니다", cpf="번호를 길게 눌러 복사해 주세요",
   chk="보내기 전에 은행 앱에 뜨는 예금주가 위와 같은지 확인해 주세요.", kr="지금은 한국 계좌이체만 받습니다.", wait_h="계좌를 준비하고 있습니다", wait="등록하면 은행, 계좌번호, 예금주가 여기에 나옵니다. 아직 돈을 보내지 말아 주세요.",
   auto_h="다달이 보내려면", auto=("은행 앱에서 자동이체를 엽니다.", "계좌와 금액, 보낼 날짜를 넣습니다.", "끝나는 달을 정하면 그달까지만 나갑니다."), auto_p="금액을 바꾸거나 그만둘 때도 은행 앱에서 하시면 됩니다.",
   tell_h="보내셨다면 알려 주세요", tell_p="입금 내역만 봐서는 누구신지, 어디로 연락해야 하는지 알 수 없습니다. 네 가지를 보내 주세요.", tell=("입금자명", "금액과 보낸 날짜", "연락받을 곳", "명단에 실을 이름 (싣지 않아도 됩니다)"), tell_a="입금 알리기", tell_w="연락 창구를 준비하고 있습니다. 열리면 여기에 버튼이 생깁니다.", tell_g="궁금한 점은 GitHub에 남겨 주세요. 누구나 보는 곳이니 실명, 연락처, 계좌번호는 적지 말아 주세요.",
   perks_h="후원하면 달라지는 것", perks=(("다음 실험 투표", "{g}명이 모이면 다음 연구 주제 하나를 투표로 정합니다."), ("결과 먼저 읽기", "공개하기 전에 결과를 보내 드립니다. 실패한 실험의 기록도 함께 보냅니다."), ("원하는 사람만 명단", "이름이나 별명을 싣습니다. 원하지 않으면 싣지 않습니다.")),
   use_h="돈을 쓰는 곳", use=("연구 후원금은 AI 에이전트를 돌리는 데 씁니다. 에이전트가 코드를 쓰고, 실험을 돌리고, 나온 결과를 다시 확인합니다.", "Kiln 후원금과는 섞지 않습니다."), gift="후원에는 상품이나 수익이 따르지 않습니다. 후원하지 않아도 공개한 연구와 코드는 모두 볼 수 있습니다.",
   rest_h="1월 16일부터 저는 쉽니다. 에이전트는 계속 돌아갑니다.", rest_p="2027년 1월 16일부터 제가 쉬는 동안, 연구 후원금은 에이전트를 계속 돌리는 데 씁니다.",
   on_h="계속하는 일", on=("하던 실험과 다시 재기", "실패까지 포함한 결과 기록"), off_h="멈추는 일", off=("새 연구 방향 정하기", "결과 공개와 먼저 보내기, 후원자 투표", "X 새 글 (예약해 둔 글은 올라갑니다)"), off_p="답장과 입금 확인도 늦어집니다. 투표와 먼저 읽기는 제가 돌아온 뒤에 이어집니다.",
   k_h="Kiln에 불꽃을 보태 주세요", k_sub="Kiln은 AI가 첫 사용자인 게임 엔진입니다.", k_p="AI가 글로 게임을 쓰면 바로 돌려 보고 틀린 곳을 알려 줍니다.",
   k_goal="구멍 하나가 후원자 한 명입니다. 목표는 {g}명, 불꽃 {f}개({w})입니다. {lit}", k_lit=("아직 불이 켜진 구멍은 없습니다.", "지금 {n}개에 불이 켜져 있습니다."), k_pick="불꽃 하나에 {s}", k_out="불꽃 {n}개, {w}", less="불꽃 하나 빼기", more="불꽃 하나 더하기", k_sep="연구 후원과는 계좌도 목표도 다릅니다. 후원하지 않아도 Kiln은 누구나 무료로 씁니다.", k_art="벽돌 구멍 {g}개 가운데 {n}개에 불이 켜진 가마. 아궁이에서 블록 불꽃이 탑니다.",
   k_rec="다시 돌려 확인한 것만 적습니다", k_items=(("{scenes}개", "예제 장면이 Linux, macOS, Windows에서 똑같은 결과로 끝납니다."), ("{states}가지", "이만큼의 상태를 뒤져 엔진이 게임의 첫 단계를 스스로 깼습니다."), ("약 {phys}배", "2D 물리가 예전 Kiln보다 빨라졌습니다. {core}코어 VM 한 대에서 쟀고 장면마다 다릅니다.")),
   k_prior="물리 계산은 Box2D와 Jolt 같은 기존 엔진이 합니다. 그 엔진을 병렬로 돌리면서 결과가 매번 같게 만든 것이 Kiln이 한 일입니다.", k_demo="브라우저에서 해 보기", gh="GitHub"),
 "en": dict(title="Sponsor", h1="Help run the next experiment", lead="I run small experiments on AI and publish everything, wrong results included. Sponsor money runs the AI agents that do them.",
   go="See the account", go0="How sponsoring works", read="Read a study first", kl="Kiln has its own section below", left="{n} now. {m} more and the vote opens.", none="The first place is open. The vote starts at {g} people.", asof="As of {d}",
   caps=("One block is one sponsor. {g} people at {a} a month make {won}.", "At {g} people, sponsors vote on one next topic.", "When the question mark is full, the next study begins."), cand=("Topic A", "Topic B", "Topic C"), ex="Example",
   how_h="How much a month?", opts=("{a} a month", "{b} a month", "Any amount"), opt_n=("basic", "", "you choose"), goal_p="The minimum goal is {won} a month: {g} people at {a}, or {h} at {b}. There is no upper limit.",
   acc="Research account", kacc="Kiln account", bank="Bank", num="Account number", holder="Account holder", amt="Amount", free="as you like", cp="Copy the number", cpd="Copied", cpf="Press and hold the number to copy it",
   chk="Before sending, check that your bank app shows the same holder.", kr="Korean bank transfer only for now.", wait_h="The account is being set up", wait="The bank, number and holder will appear here. Please do not send money yet.",
   auto_h="To give every month", auto=("Open standing transfers in your bank app.", "Enter the account, the amount and the day.", "Set a last month if you want it to stop by itself."), auto_p="Change or stop it in your bank app at any time.",
   tell_h="Sent it? Let me know", tell_p="A deposit alone does not tell me who you are or how to reach you. Please send four things.", tell=("Name on the transfer", "Amount and date", "Where to reach you", "Name for the sponsor list (optional)"), tell_a="Tell me about a transfer", tell_w="The contact window is being set up. A button will appear here when it opens.", tell_g="For questions, use GitHub. Anyone can read it, so leave out your real name, contact details and account number.",
   perks_h="What sponsoring changes", perks=(("Vote on the next experiment", "At {g} people, sponsors choose one next topic."), ("Read results first", "I send results before they are published, failed experiments included."), ("A name on the list, if you want", "A real name or a nickname. Nothing is listed unless you ask.")),
   use_h="Where the money goes", use=("Research money runs the AI agents. They write the code, run the experiments and check the results again.", "It is never mixed with Kiln money."), gift="Sponsoring buys no product and no return. Published research and code are open to everyone either way.",
   rest_h="From January 16 I rest. The agents keep going.", rest_p="While I rest from January 16, 2027, research money keeps the agents running.",
   on_h="Goes on", on=("Current experiments and measuring them again", "Notes on every result, failures included"), off_h="Stops", off=("Setting new directions", "Publishing, early results and sponsor votes", "New posts on X (scheduled ones still go out)"), off_p="Replies and deposit checks will be slower. Votes and early results resume when I am back.",
   k_h="Add a flame to Kiln", k_sub="Kiln is a game engine whose first user is an AI.", k_p="An AI writes a game as text. Kiln runs it at once and says what is wrong.",
   k_goal="One hole is one sponsor. The goal is {g} people and {f} flames ({w}). {lit}", k_lit=("No hole is lit yet.", "{n} lit so far."), k_pick="{s} a flame", k_out="{n} × flame, {w}", less="One flame fewer", more="One flame more", k_sep="It has its own account and goal, apart from the research. Kiln stays free for everyone either way.", k_art="A kiln with {n} of {g} holes lit and block flames burning in its mouth.",
   k_rec="Only what was run again and confirmed", k_items=(("{scenes}", "example scenes end in exactly the same result on Linux, macOS and Windows."), ("{states}", "states searched before the engine beat the first level of a game by itself."), ("About {phys}×", "faster 2D physics than the old Kiln, on one {core}-core VM. It depends on the scene.")),
   k_prior="The physics is done by existing engines such as Box2D and Jolt. What Kiln adds is running them in parallel with the same result every time.", k_demo="Try it in the browser", gh="GitHub"),
}

def account(c, a, title, amount, cls=""):
    """Account card: complete or clearly not there yet. Never half an account."""
    if not all(a.get(k) for k in ("bank", "number", "holder")):
        return f'<div class="acc off {cls}"><h3>{title}</h3><p class="acc-w">{c["wait_h"]}</p><p>{c["wait"]} {c["kr"]}</p></div>'
    e = html.escape
    return (f'<div class="acc {cls}"><h3>{title}</h3><p class="acc-n" id="{cls or "r"}-num"><span class="vh">{c["num"]} </span>{e(a["number"])}</p><dl><dt>{c["bank"]}</dt><dd lang="ko">{e(a["bank"])}</dd><dt>{c["holder"]}</dt><dd lang="ko">{e(a["holder"])}</dd><dt>{c["amt"]}</dt><dd data-amt aria-live="polite">{amount}</dd></dl>'
            f'<button type="button" class="btn cp" data-num="{re.sub(r"[^0-9]", "", a["number"])}" data-done="{c["cpd"]}" data-fail="{c["cpf"]}" hidden>{c["cp"]}</button><p class="fine">{c["chk"]} {c["kr"]}</p></div>')

def support_page(lang, href, github, kiln, attr, assets):
    c, R, K, A = SUP[lang], S["research"], S["kiln"], S["accounts"]; N = shown("kiln")
    a, b = R["tiers_won"]; g, n = R["goal_people"], R["people"]
    assert a * g == R["goal_won"], "goal and basic amount disagree"
    v = dict(n=n, m=max(0, g - n), g=g, h=R["goal_won"] // b, a=won(a, lang), b=won(b, lang), won=won(R["goal_won"], lang), d=S["as_of"])
    f = lambda s, d=v: s.format_map(d)
    kv = dict(n=K["people"], g=K["goal_people"], f=f'{K["goal_sparks"]:,}', s=won(K["spark_won"], lang), w=won(K["goal_sparks"] * K["spark_won"], lang))
    kv["lit"] = c["k_lit"][K["people"] > 0].format_map(kv)
    open_ = all(A["research"].values())
    count = f(c["left"] if n else c["none"])
    fig, ctl, beats = stage(dict(id="support", labels=dict(example=c["ex"], cand=c["cand"]), v=dict(people=min(n, g))), "blue", lang, count, f"{assets}/img/open/support-{lang}.webp", attr, [f(x) for x in c["caps"]])
    url = S["contact"]["url"]
    tell = f'<a class="btn" href="{url}" rel="noopener">{c["tell_a"]}</a>' if url else f'<p class="wait">{c["tell_w"]}</p>'
    opts = "".join(f'<label><input type="radio" name="amt" value="{x}"{" checked" if i == 0 else ""}><span>{f(o)}</span>{f"<small>{m}</small>" if m else ""}</label>' for i, (o, m, x) in enumerate(zip(c["opts"], c["opt_n"], (won(a, lang), won(b, lang), c["free"]))))
    kd = dict(id="kiln", v=dict(people=min(K["people"], K["goal_people"])))
    return (f'<main id="main" tabindex="-1" class="sup"><header class="oh sh g-blue" data-stagehost><div class="oh-t"><h1>{c["h1"]}</h1><p class="result">{c["lead"]}</p><p class="sh-b"><a class="btn" href="#how">{c["go"] if open_ else c["go0"]}</a><a class="go" href="{href("research/")}#open">{c["read"]}</a></p>'
            f'<p class="sh-c"><b>{count}</b> <span class="nw">{f(c["asof"])}</span></p><p><a class="go" href="#kiln">{c["kl"]} ↓</a></p></div><div class="oh-f">{fig}{ctl}</div>{beats}</header>'
            f'<section class="pay" id="how"><fieldset><legend><h2>{c["how_h"]}</h2></legend><div class="opts">{opts}</div><p>{f(c["goal_p"])}</p></fieldset>{account(c, A["research"], c["acc"], won(a, lang))}</section>'
            f'<section class="after"><div><h2>{c["auto_h"]}</h2><ol>{items(c["auto"])}</ol><p>{c["auto_p"]}</p></div><div><h2>{c["tell_h"]}</h2><p>{c["tell_p"]}</p><ol>{items(c["tell"])}</ol>{tell}<p class="fine">{c["tell_g"]} <a href="{github}" rel="noopener">GitHub ↗</a></p></div></section>'
            f'<section class="get"><h2>{c["perks_h"]}</h2><ol>' + "".join(f"<li><h3>{h}</h3><p>{f(p)}</p></li>" for h, p in c["perks"]) + f'</ol></section>'
            f'<section class="use"><h2>{c["use_h"]}</h2><p class="say">{c["use"][0]}</p><p>{c["use"][1]} {c["gift"]}</p></section>'
            f'<section class="rest"><h2>{c["rest_h"]}</h2><p>{c["rest_p"]}</p><div><h3>{c["on_h"]}</h3><ul>{items(c["on"])}</ul></div><div><h3>{c["off_h"]}</h3><ul>{items(c["off"])}</ul></div><p>{c["off_p"]}</p></section>'
            f'<section class="kn" id="kiln" data-stagehost><div class="mo" role="img" aria-label="{attr(f(c["k_art"], kv))}" data-ground="night" data-scene="{html.escape(json.dumps(kd), quote=True)}"><noscript><img src="{assets}/img/open/kiln.webp" alt="" width="600" height="560"></noscript></div>'
            f'<div class="kn-t"><h2>{c["k_h"]}</h2><p class="say">{c["k_sub"]}</p><p>{c["k_p"]}</p><div class="sparks" data-won="{K["spark_won"]}" data-out="{attr(c["k_out"])}" data-lang="{lang}"><p>{f(c["k_pick"], kv)}</p><div class="sp-row" hidden><button type="button" data-d="-1" aria-label="{c["less"]}">−</button><output aria-live="polite">{c["k_out"].format(n=1, w=won(K["spark_won"], lang))}</output><button type="button" data-d="1" aria-label="{c["more"]}">+</button></div></div>'
            f'{account(c, A["kiln"], c["kacc"], won(K["spark_won"], lang), "k")}<p>{f(c["k_goal"], kv)}</p><p>{c["k_sep"]}</p></div>'
            f'<div class="kn-p"><h3>{c["k_rec"]}</h3><ul>' + "".join(f"<li><b>{bignum(f(h, N))}</b><p>{f(p, N)}</p></li>" for h, p in c["k_items"]) + f'</ul><p>{c["k_prior"]}</p><p class="links"><a class="go" href="{kiln["demo"]}" rel="noopener">{c["k_demo"]} ↗</a><a class="go" href="{kiln["repo"]}" rel="noopener">{c["gh"]} ↗</a></p></div></section></main>')
