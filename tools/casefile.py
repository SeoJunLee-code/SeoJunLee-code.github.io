# -*- coding: utf-8 -*-
"""The seven-question case file shown on every study page, and the evidence map page.

Every row restates what the study page already says (numbers come from data/research.json through D); nothing here
adds a claim the page does not make. Where a study has no record for a question, the row says so instead of staying empty.
Characters: non-Hangul text must stay inside tools/font_chars.txt."""

STEPS = {
    "en": [("Problem", "What was the problem, and why was it worth solving?"),
           ("Research", "What solutions existed, and what were their limits?"),
           ("Approach", "Which approach was chosen, and why not the alternatives?"),
           ("Implementation", "What was actually built, and where does the author's contribution end?"),
           ("Verification", "How were correctness and reliability checked? What failed?"),
           ("Impact", "What improved? Is there a user or outside evaluation?"),
           ("Reflection", "What is still missing, and what would be improved next?")],
    "ko": [("문제 정의", "어떤 문제가 있었으며, 왜 해결할 가치가 있었는가?"),
           ("조사와 분석", "기존 해결책은 무엇이었고, 어떤 한계가 있었는가?"),
           ("해결 전략", "어떤 접근법을 선택했고, 다른 대안은 왜 선택하지 않았는가?"),
           ("구현", "실제로 무엇을 만들었으며, 자신의 기여는 어디까지인가?"),
           ("검증", "어떻게 정확성과 신뢰성을 확인했는가? 어떤 실패 사례가 있었는가?"),
           ("결과", "실제로 무엇이 개선되었는가? 사용자나 외부 평가가 존재하는가?"),
           ("한계와 개선", "무엇이 아직 부족하고, 다음에는 무엇을 개선할 것인가?")],
}
LABELS = {"en": dict(head="Case file", nofile="No outside evaluation."), "ko": dict(head="사례 정리", nofile="외부 평가는 없습니다.")}


def rows(lang, D):
    """{study id: [text for questions 2..7]}; question 1 is the study's own research question."""
    en = lang == "en"
    f3 = lambda x: f"{x:.3f}"
    pct = lambda x: f"{x*100:.0f}%"
    h, p5, ll, s4 = D["h1"], D["paper5"], D["llm_internal"], D["study4"]
    Al, Fo, Cr, Rs, Cx = D["algorithm"], D["forgetting"], D["creativity"], D["responsibility"], D["context"]
    bk = [c["backfire"] for c in D["h1_condB"]["conditions"]]; nd = [c["n_nondegenerate"] for c in h["conditions"]]
    d1, b2 = p5["phase1i"]["det_d0_lf"], p5["phase2b"]["main"]
    qp, qq = ll["qwenpu"], ll["qwenputer"]
    mz = s4["maze"]
    ov = Cx["overhead"]
    cx2 = Cr["exp2_recomputed"]
    sr, rt = Rs["sources"], Rs["red_team"]
    hu = Cr["human"]
    ci = lambda a, b: (a if en else b)

    R = {}
    R["context-compaction"] = [
        ci("NVIDIA's long-context paper reports large savings from frequent compaction, but from a modelled price that rises with context length. Closest prior work, on other setups: CliffCompaction and TokenPilot.",
           "NVIDIA의 긴 컨텍스트 논문은 자주 압축하면 비용이 크게 준다고 보고하지만, 이는 컨텍스트가 길수록 단가가 오르는 모형 가격에서 나온 값입니다. 다른 환경에서 나온 가장 가까운 선행연구는 CliffCompaction과 TokenPilot입니다."),
        ci("Test the claim on Claude Code itself: scripted multi-turn tasks, six context strategies, and success criteria written before the runs. Plan usage reads in whole percent, so per-condition comparisons use cache-aware API-equivalent cost instead.",
           "Claude Code에서 직접 시험합니다. 미리 작성한 멀티턴 과제, 컨텍스트 전략 6가지, 실행 전에 정한 성공 기준을 씁니다. 요금제 사용량은 1%p 단위로만 읽혀서, 조건별 비교에는 캐시를 반영한 API 환산 비용을 썼습니다."),
        ci(f"An AI agent (Claude Code) built the harness, ran {Cx['runs']['total']} graded runs and wrote the report. The author set the question, approved the usage budget and chose the Phase 3 design.",
           f"AI 에이전트(Claude Code)가 하네스를 만들고 채점된 실행 {Cx['runs']['total']}회를 수행했으며 보고서를 썼습니다. 저자는 연구 질문을 정하고, 사용량 예산을 승인하고, 3단계 설계를 선택했습니다."),
        ci("A pre-registered prediction was falsified. A harness bug (cost counted twice when a session resumed) and a grader bug (Korean answers such as “<span lang=\"ko\">9개</span>” broke number matching) were found and fixed. Table figures were copied from the final report, not re-run.",
           "사전등록한 예측 하나가 반증됐습니다. 하네스 버그(세션을 재개할 때 비용이 이중 집계됨)와 채점기 버그(“9개” 같은 한국어 답에서 숫자 매칭이 실패함)를 찾아 고쳤습니다. 표의 수치는 최종 보고서에서 옮긴 것이며 재실행하지 않았습니다."),
        ci(f"Trimming the fixed per-call context cut cost by {ov['saving_pct'][0]}–{ov['saving_pct'][1]}% with identical scores; compaction did not save on Sonnet or Opus. No outside evaluation; code and raw data are private.",
           f"호출마다 붙는 고정 컨텍스트를 줄이자 점수는 같으면서 비용이 {ov['saving_pct'][0]}~{ov['saving_pct'][1]}% 줄었습니다. 압축은 Sonnet·Opus에서 비용을 줄이지 못했습니다. 외부 평가는 없고, 코드와 원본 데이터는 비공개입니다."),
        ci("Synthetic tasks only, one Claude Code version, fixed thresholds, at most two compactions per run. The project's own verdict: a short technical note, not a research paper. Not validated on a real workload.",
           "합성 과제만 사용했고, Claude Code 버전은 하나이며, 임계값은 고정이고, 실행당 압축은 최대 두 번입니다. 프로젝트 스스로의 평가는 연구 논문이 아니라 짧은 기술 노트감이라는 것입니다. 실제 작업 환경에서는 검증하지 않았습니다."),
    ]
    An, Ap = D["anc"], D["aptsx"]
    cv = Ap["coverage_after_shift"]
    R["anc-fxapa"] = [
        ci("FxNLMS is the usual adaptive filter for noise control. No prior-work review is recorded on this page.",
           "소음 제어에는 보통 적응 필터 FxNLMS를 씁니다. 이 페이지에는 선행연구 검토 기록이 없습니다."),
        ci("Compare a low-order affine-projection filter (K = 2) with FxNLMS tuned per trial, which makes the baseline an oracle, first on simulated plants and then on measured room responses.",
           "저차 아핀 투영 필터(K = 2)를 FxNLMS와 비교합니다. FxNLMS는 시행마다 가장 좋은 스텝을 고르므로 오라클 수준의 기준선입니다. 시뮬레이션 플랜트로 먼저, 실측 방 응답으로 그다음에 시험했습니다."),
        ci("Simulation code only; no headphone, car or real-time audio hardware. AI-assisted implementation, with a multi-agent review recorded in the commit history.",
           "시뮬레이션 코드만 있고 헤드폰, 차량, 실시간 오디오 장비는 쓰지 않았습니다. 구현에는 AI의 도움을 받았고, 커밋 이력에 멀티 에이전트 검토가 기록되어 있습니다."),
        ci(f"The default step size {An['mu']} diverged in {An['diverged']} trials. An earlier synthetic test averaged +{An['synthetic_mean_db']} dB, and the later validation overrides it. Figures quoted from the repository, not re-run.",
           f"기본 스텝 크기 {An['mu']}는 {An['diverged']} 시행에서 발산했습니다. 앞선 합성 실험의 평균은 +{An['synthetic_mean_db']} dB였지만 뒤의 검증 결과가 우선합니다. 수치는 저장소에서 인용했고 다시 돌리지 않았습니다."),
        ci(f"Faster convergence in simulation (+{An['mimo_whole_run_db']} dB over the whole run), but {An['measured_broadband_db']} dB for broadband noise on {An['measured_plants']} measured responses. No outside evaluation.",
           f"시뮬레이션에서는 수렴이 빨랐지만(전체 구간 +{An['mimo_whole_run_db']} dB), 실측 방 응답 {An['measured_plants']}개에서 광대역 소음은 {An['measured_broadband_db']} dB였습니다. 외부 평가는 없습니다."),
        ci("The measured responses come from one room and one head angle. Open: a truncation bug in secondary-path estimation and an acceptance test for the online nonlinear model.",
           "실측 응답은 방 하나, 머리 각도 하나에서 나왔습니다. 2차 경로 추정의 잘림 버그와 온라인 비선형 모델의 수락 검사가 남아 있습니다."),
    ]
    R["apts-x"] = [
        ci("The comparison point is a fixed rule such as twice the estimate. It is simple, but it does not react when runtimes drift. No prior-work review is recorded on this page.",
           "비교 대상은 추정치의 두 배 같은 고정 규칙입니다. 단순하지만 실행 시간 분포가 바뀌어도 따라가지 못합니다. 이 페이지에는 선행연구 검토 기록이 없습니다."),
        ci("Recalibrate an upper bound online from recent jobs (rolling and adaptive conformal) and measure how often it holds after a shift, against a 90% target.",
           "최근 작업으로 상한을 온라인 재보정합니다(롤링, 적응형 conformal). 분포가 바뀐 뒤 상한이 지켜지는 비율을 목표 90%와 비교합니다."),
        ci("A research prototype, not a scheduler or an energy optimiser. AI-assisted implementation.",
           "연구 프로토타입이며 스케줄러나 에너지 최적화기가 아닙니다. 구현에는 AI의 도움을 받았습니다."),
        ci(f"The change detector missed the shift in {Ap['seeds_no_reset']} of {Ap['seeds']} seeds. An audit of {Ap['sample_rows']:,} public rows found only {Ap['unique_job_ids']} unique job IDs. An earlier “Pareto” claim was withdrawn after review.",
           f"변화 탐지기는 시드 {Ap['seeds']}개 중 {Ap['seeds_no_reset']}개에서 변화를 놓쳤습니다. 공개 표본 {Ap['sample_rows']:,}행을 감사하니 고유 작업 ID는 {Ap['unique_job_ids']}개뿐이었습니다. 앞선 버전의 “Pareto” 주장은 검토 뒤 철회했습니다."),
        ci(f"After the synthetic shift, coverage was {cv['aci_90']}% for the adaptive bound and {cv['fixed_2x']}% for fixed 2×. No outside evaluation.",
           f"합성 분포 변화 뒤 coverage는 적응형 {cv['aci_90']}%, 고정 2배 {cv['fixed_2x']}%였습니다. 외부 평가는 없습니다."),
        ci("The full public trace, a time-split evaluation, timed-out jobs and any scheduler simulation are not done. Coverage here is an empirical result, not a guarantee.",
           "공개 trace 전체, 시간 분할 평가, 시간 초과 작업, 스케줄러 시뮬레이션은 하지 않았습니다. 여기의 coverage는 보장이 아니라 경험적 결과입니다."),
    ]
    R["algorithm-innovation"] = [
        ci("Prior art was checked after the work began: the core mechanism had already been published as TinySet (2015/2017). Blocked Bloom, Cuckoo and Prefix filters are the comparison points.",
           "선행연구는 작업을 시작한 뒤에 확인했고, 핵심 메커니즘은 이미 TinySet(2015/2017)으로 발표되어 있었습니다. 비교 대상은 blocked Bloom, Cuckoo, Prefix filter입니다."),
        ci("A one-cache-line filter whose fingerprint length follows block load. Hypotheses H1–H4 and their pass limits were written in a plan before the confirmatory runs. Baselines are the author's own implementations, because downloading third-party code was not allowed.",
           "블록 부하에 따라 지문 길이를 바꾸고 캐시 라인 하나만 읽는 필터입니다. 가설 H1–H4와 통과 기준은 확증 실험 전에 계획서에 적었습니다. 외부 코드를 내려받을 수 없어서 기준선은 모두 직접 구현했습니다."),
        ci("A C++17 header implementation. The repository logs describe an orchestrator with sub-agent roles; it has no AI-use statement and no licence file. AI-assisted implementation.",
           "C++17 헤더로 구현했습니다. 저장소 로그에는 오케스트레이터와 하위 에이전트 역할이 적혀 있고, AI 활용 설명과 라이선스 파일은 없습니다. 구현에는 AI의 도움을 받았습니다."),
        ci("Figures checked by hand against the repository's results file. Deterministic metrics (instruction and miss counts) are kept apart from noisy wall-clock time. H4c was rejected, H2 could not be tested, and the second-phase speed study missed five of its six pre-registered goals.",
           "수치는 저장소의 결과 파일과 직접 대조했습니다. 결정론적 지표(명령어 수, 미스 수)와 잡음이 섞이는 경과 시간은 따로 다뤘습니다. H4c는 기각됐고, H2는 검증할 수 없었으며, 2단계 속도 연구는 사전등록한 목표 여섯 개 중 다섯 개를 놓쳤습니다."),
        ci(f"False-positive rate {f3(Al['h1'][-1][1])}–{f3(Al['h1'][0][1])} of blocked Bloom at equal memory, but slower. Prefetching cut negative queries from {Al['phase2']['neg_before'][0]}–{Al['phase2']['neg_before'][1]} to {Al['phase2']['neg_after'][0]}–{Al['phase2']['neg_after'][1]} ns. Novelty was not achieved. No outside evaluation.",
           f"같은 메모리에서 오탐률이 blocked Bloom의 {f3(Al['h1'][-1][1])}~{f3(Al['h1'][0][1])}배였지만 속도는 더 느렸습니다. 선행 인출로 음성 질의는 {Al['phase2']['neg_before'][0]}~{Al['phase2']['neg_before'][1]}ns에서 {Al['phase2']['neg_after'][0]}~{Al['phase2']['neg_after'][1]}ns로 줄었습니다. 신규성은 확보하지 못했습니다. 외부 평가는 없습니다."),
        ci("Only the author's own baselines were measured. Speed was measured on one shared machine. The large-n runs have few seeds, and the filter is insert-only.",
           "직접 구현한 기준선만 측정했습니다. 속도는 공유 머신 한 대에서만 측정했습니다. 큰 n의 실행은 시드가 적고, 필터는 삽입 전용입니다."),
    ]
    R["ai-responsibility"] = [
        ci(f"A web-based survey of {sr['total']} candidate sources, checked against Crossref, arXiv and the Stanford Encyclopedia of Philosophy. Paid or blocked sources were not read.",
           f"후보 출처 {sr['total']}건을 웹으로 조사하고 Crossref, arXiv, 스탠퍼드 철학 백과사전과 대조했습니다. 유료이거나 막힌 출처는 읽지 못했습니다."),
        ci("The thesis is attacked from four sides: the survey, a check of quotations and attributed claims, a Python reference implementation under a red-team agent, and a liability model with an LLM behavioural experiment.",
           "논지를 네 방향에서 공격합니다. 문헌 조사, 인용문·귀속 주장 대조, 레드팀 에이전트가 공격하는 파이썬 참조 구현, 책임 체제 모형과 LLM 행동 실험입니다."),
        ci("The repository's README states that an AI (Claude) did the survey, design, implementation, experiments and writing. A human made four decisions and did not read the sources or review the manuscript.",
           "저장소 README에 따르면 조사, 설계, 구현, 실험, 집필은 AI(Claude)가 맡았습니다. 사람은 결정 네 가지를 내렸고, 원문을 읽거나 원고를 검토하지는 않았습니다."),
        ci(f"Counts checked against the repository's audit and claim-check files. The red team succeeded in {rt['succeeded']} of {rt['attacks']} attacks on the first implementation; no fresh attack ran after it was strengthened. The repository's own tests were not run by us.",
           f"개수는 저장소의 감사 파일·인용 대조 파일과 대조했습니다. 레드팀은 첫 구현에 대한 공격 {rt['attacks']}개 중 {rt['succeeded']}개를 성공시켰고, 구현을 보강한 뒤 새로 공격하지는 않았습니다. 저장소의 테스트는 직접 실행하지 않았습니다."),
        ci("The thesis was rejected as stated. What survives works without the agent: the deployer's liability and records. No outside evaluation; a working draft, not a finished manuscript.",
           "처음 세운 형태의 논지는 기각됐습니다. 남은 것은 에이전트가 없어도 작동하는 배포자의 책임과 기록입니다. 외부 평가는 없고, 완성된 원고가 아니라 작업 중인 초안입니다."),
        ci("Verification is at metadata and abstract level. One model, one task and one instruction in the experiment. The same model family wrote, attacked, scored and reviewed the work. A second phase is designed but not run.",
           "검증은 메타데이터와 초록 수준입니다. 실험은 모델 하나, 과제 하나, 지시문 하나로 진행했습니다. 같은 계열의 모델이 글을 쓰고, 공격하고, 채점하고, 검토했습니다. 2단계는 설계만 했고 실행하지 않았습니다."),
    ]
    d5, h9 = Fo["d"]["h5"], Fo["e"]
    R["ai-forgetting-review"] = [
        ci("Random, first-in-first-out, LRU, LFU, forgetting-curve and ACT-R rules are the baselines. GA-proxy (a generative-agents-style rule) is the closest competitor and sits outside the pre-registered set. Four 2025–26 papers on agent memory were read as abstracts only.",
           "무작위, 선입선출, LRU, LFU, 망각 곡선, ACT-R 규칙이 기준선입니다. GA-proxy(generative agents 방식의 규칙)는 가장 근접한 경쟁 정책이며 사전등록된 집합에는 들어 있지 않습니다. 에이전트 기억에 관한 2025–26년 논문 네 편은 초록으로만 확인했습니다."),
        ci(f"One learned per-item need score decides eviction and review together, compared with those baselines at the same budget. Pass criteria were committed before the deciding runs. The model was trained on LoCoMo only, then frozen and applied to REALTALK.",
           f"항목별 필요도 점수 하나로 삭제와 복습을 함께 정하고, 같은 예산의 기준선과 비교합니다. 통과 기준은 판정에 쓰는 실행 전에 커밋했습니다. 모델은 LoCoMo로만 학습한 뒤 고정해서 REALTALK에 적용했습니다."),
        ci("Eviction simulations with a paired bootstrap over conversations (studies A, D, E) and compute-matched replay on image benchmarks (B, F). The repository's logs record sub-agents for the literature survey and a design approval given by delegation. AI-assisted implementation.",
           "대화 단위 대응 부트스트랩을 쓴 삭제 시뮬레이션(연구 A, D, E)과 연산량을 맞춘 이미지 벤치마크 리플레이(연구 B, F)입니다. 저장소 로그에는 문헌 조사에 하위 에이전트를 썼고 설계 승인이 위임을 통해 이루어졌다고 기록되어 있습니다. 구현에는 AI의 도움을 받았습니다."),
        ci(f"Key figures checked against the reports and intervals recomputed from stored results; the studies were not re-run. A length control added afterwards showed that one large pre-registered effect (H9) was an artefact: keeping the shortest turns scores {h9['shortest_first']}%, the policy {h9['perword']}%.",
           f"핵심 수치는 보고서와 대조했고 구간은 저장된 결과에서 다시 계산했습니다. 연구를 재실행하지는 않았습니다. 나중에 추가한 길이 대조에서, 사전등록한 큰 효과 하나(H9)가 착시로 드러났습니다. 가장 짧은 턴만 남기는 규칙이 {h9['shortest_first']}%, 정책이 {h9['perword']}%였습니다."),
        ci(f"On conversations the model never saw, it kept {d5['perword']}% of the needed turns against {d5['lru']}% for LRU (+{d5['diff'][0]} pp, word budget). Learned rehearsal gave no gain on three benchmarks. No outside evaluation.",
           f"모델이 본 적 없는 대화에서 필요한 턴의 {d5['perword']}%를 남겼고 LRU는 {d5['lru']}%였습니다(단어 예산, +{d5['diff'][0]}%p). 학습한 복습은 벤치마크 세 곳에서 이득이 없었습니다. 외부 평가는 없습니다."),
        ci(f"Each dataset has {Fo['conversations']} conversations, and the word-budget analysis was added after seeing study A. Study C is exploratory and uses synthetic traces.",
           f"데이터셋마다 대화는 {Fo['conversations']}개이고, 단어 예산 분석은 연구 A의 결과를 본 뒤에 추가했습니다. 연구 C는 합성 트레이스를 쓴 탐색적 연구입니다."),
    ]
    R["ai-creativity"] = [
        ci("Idea generators tend to repeat the same ideas. Earlier work reports that LLM judgments of novelty agree only weakly with experts. The review of earlier work relied on abstracts and secondary summaries.",
           "아이디어 생성기는 같은 아이디어를 되풀이하는 경향이 있습니다. 선행연구에 따르면 LLM의 참신성 판단은 전문가 판단과 약하게만 일치합니다. 선행연구 검토는 초록과 2차 요약에 기댔습니다."),
        ci("The proposed method (deny + extract and negate assumptions) is compared with six controls, among them the same pipeline without the negation step. Hypotheses were pre-registered; two LLM judges score blind.",
           "제안 방법(deny + 가정 추출·부정)을 대조군 6가지와 비교합니다. 그중에는 부정 단계만 뺀 같은 파이프라인도 있습니다. 가설은 사전등록했고, LLM 심사 모델 2개가 블라인드로 채점합니다."),
        ci("AI-assisted implementation; the repository does not say how much of the code and report was AI-written. Idea generation and judging are done by LLMs by design.",
           "구현에는 AI의 도움을 받았으며, 코드와 보고서 중 어느 정도를 AI가 썼는지는 저장소에 적혀 있지 않습니다. 아이디어 생성과 심사는 설계상 LLM이 맡습니다."),
        ci(f"Experiment 1 and 2 means recomputed from the raw score files and matching the report; p-values were not recomputed. One human rater later scored {hu['items']} items blind to condition and did not reproduce the LLM ranking.",
           f"실험 1과 2의 평균은 원점수 파일에서 다시 계산했고 보고서와 일치합니다. p값은 다시 계산하지 않았습니다. 나중에 사람 평가자 한 명이 조건을 모른 채 {hu['items']}개를 채점했고, LLM 순위는 재현되지 않았습니다."),
        ci(f"The pre-registered core hypothesis was rejected. The common critique-and-improve loop cut core retention from {cx2['expand']['retention']:.2f} to {cx2['refine']['retention']:.2f}. No outside evaluation.",
           f"사전등록한 핵심 가설은 기각됐습니다. 흔히 쓰는 비판·개선 루프는 핵심 유지도를 {cx2['expand']['retention']:.2f}에서 {cx2['refine']['retention']:.2f}로 떨어뜨렸습니다. 외부 평가는 없습니다."),
        ci("The LLM judges are the generator's own model family, and one human rater is too few to validate them. One generator model and 8 tasks. Experiment 3 ran 6 of 12 designed generations; experiment 2 ran 24 of 40 designed seeds.",
           "LLM 심사자는 생성 모델과 같은 계열이고, 사람 평가자 한 명으로는 검증하기에 부족합니다. 생성 모델은 하나, 과제는 8개입니다. 실험 3은 설계한 12세대 중 6세대, 실험 2는 설계한 씨앗 40개 중 24개만 실행했습니다."),
    ]
    R["kore"] = [
        ci("Retrieval often returns text that looks relevant without helping. The comparison point is plain RAG under identical conditions. The originality claim is untested.",
           "검색은 관련 있어 보이지만 도움이 되지 않는 글을 가져오기도 합니다. 비교 대상은 같은 조건의 단순 RAG입니다. 독창성 주장은 시험하지 않았습니다."),
        ci("BM25 retrieval plus a weighted selector, compared with plain RAG under identical conditions. Choices among alternatives have not been tested one by one.",
           "BM25 검색과 가중 점수 선택기를 쓰고, 같은 조건에서 단순 RAG와 비교합니다. 대안 사이의 선택을 하나씩 시험하지는 않았습니다."),
        ci("A three-person project; the author did development and integration. In the repository history, 24 of 32 commits are authored by an AI assistant, 6 by the author and 2 by a placeholder account.",
           "세 명이 함께한 프로젝트이며 저자는 개발과 통합을 맡았습니다. 저장소 이력의 커밋 32개 중 24개는 AI 어시스턴트, 6개는 저자, 2개는 플레이스홀더 계정으로 커밋되었습니다."),
        ci("Nothing is validated yet. The sample data (15 documents, 9 questions) only checks that the pipeline runs. The repository's own test counts were not reproduced.",
           "검증된 것은 없습니다. 샘플 데이터(문서 15개, 질문 9개)는 파이프라인이 동작하는지만 확인합니다. 저장소 자체의 테스트 개수는 재현하지 않았습니다."),
        ci("Submitted to IMLO 2026 on December 7, 2026. On questions written with AI help it scored above the strongest baseline, but the 95% interval of the difference includes zero. No outside evaluation yet.",
           "2026년 12월 7일 IMLO 2026에 제출했습니다. AI의 도움으로 만든 문항에서 가장 강한 비교 대상보다 높게 나왔지만, 차이의 95% 구간이 0을 포함합니다. 외부 평가는 아직 없습니다."),
        ci("The comparison on human-written questions and the originality claim are untested. No approved evaluation set exists, and no large GPU runs were done.",
           "사람이 쓴 질문으로 한 비교와 독창성 주장은 시험하지 않았습니다. 승인된 평가 세트가 없고, GPU를 쓰는 대규모 실행도 하지 못했습니다."),
    ]
    R["h1"] = [
        ci("Majority voting usually raises accuracy. The hypothesis is that, on problems a model solves only sometimes, it fails on more than half. No prior-work review is recorded for this study.",
           "다수결은 보통 정확도를 높입니다. 가설은 모델이 가끔만 푸는 문제에서는 다수결이 절반 넘게 틀린다는 것입니다. 이 연구에 대한 선행연구 검토 기록은 없습니다."),
        ci("A decision rule written in the experiment code: refuted if the 95% interval's upper bound is below 0.50. Problem-level bootstrap on two Qwen models, GSM8K and MATH-500 (levels 3–4). An arithmetic floor separates unavoidable backfire from the excess.",
           "실험 코드에 적힌 판정 규칙을 따릅니다. 95% 구간 상한이 0.50 미만이면 반증입니다. Qwen 모델 2종, GSM8K와 MATH-500(레벨 3–4)에서 문제 단위 부트스트랩을 씁니다. 산술 하한으로 피할 수 없는 역효과와 초과분을 나눕니다."),
        ci("AI-assisted implementation; the page does not itemise who wrote which lines.",
           "구현에는 AI의 도움을 받았으며, 어느 줄을 누가 썼는지는 따로 적지 않았습니다."),
        ci("Figures were generated from the analysis files by script and checked by tests against the same files. No independent review.",
           "수치는 분석 파일에서 스크립트로 생성했고, 같은 파일과 대조하는 테스트로 확인했습니다. 독립적인 검토는 받지 않았습니다."),
        ci(f"Refuted in all {len(bk)} conditions; backfire {pct(min(bk))}–{pct(max(bk))}. No outside evaluation.",
           f"{len(bk)}개 조건 모두에서 반증됐고, 역효과 비율은 {pct(min(bk))}~{pct(max(bk))}입니다. 외부 평가는 없습니다."),
        ci(f"Two small models, one temperature; only {min(nd)}–{max(nd)} non-degenerate problems per condition, so intervals are wide. No pre-registration document was found, and an earlier level-5 run is not included.",
           f"모델은 작은 것 2종, temperature는 1개입니다. 조건당 비축퇴 문제가 {min(nd)}~{max(nd)}개뿐이라 구간이 넓습니다. 사전등록 문서는 찾지 못했고, 이전의 레벨 5 실행은 포함하지 않았습니다."),
    ]
    R["paper5"] = [
        ci("Whether an early internal signal (maxQ) is “confidence” or only reflects how well the agent was trained. No prior-work review is recorded for this study.",
           "초기 내부 신호(maxQ)가 ‘자신감’인지, 아니면 학습이 얼마나 되었는지만 반영하는지가 질문입니다. 이 연구에 대한 선행연구 검토 기록은 없습니다."),
        ci("Stratified AUROC compares successes and failures only within the same run and distance, then splits the signal into the training setting k alone and what remains. Phase 2b is stricter, and its pre-registration was locked before the new seeds ran.",
           "층화 AUROC는 같은 실행, 같은 거리 안에서만 성공과 실패를 비교하고, 신호를 학습 설정 k만으로 설명되는 부분과 나머지로 나눕니다. Phase 2b는 더 엄격하며 사전등록을 새 시드를 돌리기 전에 확정했습니다."),
        ci("The environment and agent are re-implementations. Code for steps 1b–1h lives only in notebooks. AI-assisted implementation.",
           "환경과 에이전트는 다시 구현한 것입니다. 1b–1h 단계의 코드는 노트북에만 있습니다. 구현에는 AI의 도움을 받았습니다."),
        ci("Steps 1g–1i figures were generated by script and checked by tests; Phase 2b figures were checked by hand against the original report. Only step 1f was pre-registered, and its text is not kept.",
           "1g–1i 단계의 수치는 스크립트로 생성하고 테스트로 확인했으며, Phase 2b 수치는 원본 보고서와 직접 대조했습니다. 사전등록한 단계는 1f뿐이고 그 원문은 보관되어 있지 않습니다."),
        ci(f"An early AUROC of {f3(d1['total']['v'])} is mostly the training setting; the stricter follow-up found no detectable signal ({f3(b2['auroc'])}). No outside evaluation.",
           f"초기 AUROC {f3(d1['total']['v'])}은 대부분 학습 설정으로 설명되고, 더 엄격한 후속 실험에서는 신호가 검출되지 않았습니다({f3(b2['auroc'])}). 외부 평가는 없습니다."),
        ci("The pre-registered next step 1j has not been run. Results hold for this environment only, and no multiple-comparison correction is on record for step 1c.",
           "사전등록한 다음 단계 1j는 아직 실행하지 않았습니다. 결과는 이 환경에만 해당하며, 1c 단계에는 다중 비교 보정을 했다는 기록이 없습니다."),
    ]
    R["llm-internal-computing"] = [
        ci("Two open projects, QwenPU and Qwenputer, embed a deterministic computer in a language model. Their claims about circuits, riscv-tests and benchmarks were not reproduced.",
           "공개 프로젝트인 QwenPU와 Qwenputer는 언어모델 안에 결정론적 컴퓨터를 내장합니다. 회로, riscv-tests, 벤치마크에 관한 주장은 재현하지 않았습니다."),
        ci("Pin the upstream commits, run their own unit tests in a container and again on Colab, and report pass and fail counts with causes. No performance claims.",
           "업스트림 커밋을 고정하고, 두 프로젝트의 단위 테스트를 컨테이너와 Colab에서 실행해 통과·실패 개수와 원인을 보고합니다. 성능에 대한 주장은 하지 않습니다."),
        ci("No upstream code is copied; the page points to the commits, and the upstream author is credited. AI-assisted implementation.",
           "업스트림 코드는 복사하지 않고 해당 커밋만 가리키며, 업스트림 저자를 밝혔습니다. 구현에는 AI의 도움을 받았습니다."),
        ci("Counts checked against the project's test report. Failures fall into four causes: tests out of step with upstream code, missing input files, a process killed for memory, and the time limit.",
           "개수는 프로젝트의 테스트 보고서와 대조했습니다. 실패는 네 가지 원인으로 나뉩니다. 업스트림 코드와 맞지 않는 테스트, 누락된 입력 파일, 메모리 부족으로 강제 종료된 프로세스, 시간 제한입니다."),
        ci(f"First run: {qp['passed']} of {qp['collected']} and {qq['passed']} of {qq['collected']} tests passed; the memory-heavy tests that the container could not finish all passed on Colab. No outside evaluation.",
           f"첫 실행에서는 테스트 {qp['collected']}개 중 {qp['passed']}개, {qq['collected']}개 중 {qq['passed']}개가 통과했고, 컨테이너에서 끝내지 못한 메모리 집약 테스트는 Colab에서 모두 통과했습니다. 외부 평가는 없습니다."),
        ci("Unit tests only. Some failures may be tests left behind by upstream changes, which is a judgment and not a verified cause. One test file stopped again at a longer limit, and why is untested.",
           "단위 테스트만 실행했습니다. 일부 실패는 업스트림 변경으로 갱신되지 않은 테스트 때문일 수 있으나 이는 판단이며 확인된 원인이 아닙니다. 테스트 파일 하나는 더 긴 제한에서도 멈췄고, 그 이유는 시험하지 않았습니다."),
    ]
    R["world-model"] = [
        ci("The original report measures blocked-move prediction, a position probe and a causal intervention at three training lengths in two environments. This page adds no interpretation beyond the report's own judgment rules.",
           "원본 보고서는 두 환경에서 학습 길이 세 가지에 대해 막힘 예측, 위치 프로브, 인과 개입을 측정합니다. 이 페이지는 보고서의 판정 규칙을 넘어서는 해석을 덧붙이지 않습니다."),
        ci("The original experiment script is re-run with only the step count and output folder changed. The probe has an untrained-network control, and the decision rule was fixed before the run.",
           "원본 실험 스크립트에서 스텝 수와 저장 폴더만 바꿔 실행했습니다. 프로브에는 학습하지 않은 네트워크 대조군이 있고, 판정 규칙은 실행 전에 정했습니다."),
        ci("The 3000-step rows were not retrained in that run; they are original results stored earlier. AI-assisted implementation.",
           "3000스텝 행은 그 실행에서 다시 학습한 것이 아니라 앞서 저장해 둔 원본 결과입니다. 구현에는 AI의 도움을 받았습니다."),
        ci("Figures were checked by hand against the original report file. No independent review.",
           "수치는 원본 보고서 파일과 직접 대조했습니다. 독립적인 검토는 받지 않았습니다."),
        ci(f"maze at 3000 steps: position probe {f3(mz['probe3000'])}, untrained network {f3(mz['probe3000_untrained'])}, so the untrained network explains {mz['untrained_share_pct']}%. No outside evaluation.",
           f"maze 3000스텝에서 위치 프로브는 {f3(mz['probe3000'])}, 학습하지 않은 네트워크는 {f3(mz['probe3000_untrained'])}로, 학습하지 않은 네트워크가 {mz['untrained_share_pct']}%를 설명합니다. 외부 평가는 없습니다."),
        ci("Three seeds and no significance tests. The GPU setting and runs beyond 24000 steps are not covered, and the layer-0 effect may come from touching time-step information.",
           "시드는 3개이고 유의성 검정은 없습니다. GPU 설정과 24000스텝을 넘는 실행은 다루지 않았고, L0에서 나타난 효과는 시점 정보를 건드린 결과일 수 있습니다."),
    ]
    return R


def evidence_page(lang, C):
    """Blocks for /evidence/: two tracks, each criterion with where it is shown, a plain status and what is missing."""
    en = lang == "en"
    ci = lambda a, b: (a if en else b)
    CB = C["contrib"]
    K = "https://github.com/SeoJunLee-code/kiln"
    A = lambda u, t: f'<a href="{u}" rel="noopener">{t}</a>'
    S = {"have": ci("Shown", "보여 줌"), "part": ci("Partly", "일부"), "gap": ci("Missing", "없음")}
    st = lambda k: f'<span class="gp gp-{k}">{S[k]}</span>'
    head_t = ci(["Criterion", "Where it is shown", "Status", "What is missing"], ["기준", "어디서 보여 주는가", "상태", "빠진 것"])
    study = lambda rid, t: f'<a href="../research/{rid}/">{t}</a>'

    research_rows = [
        [ci("Paper reproduction and independent experiments", "논문 재현과 독립 실험"),
         ci(f"{study('llm-internal-computing', 'Computer Inside an LLM')}: two upstream projects at pinned commits, unit tests re-run in a container and on Colab. {study('context-compaction', 'Context Compaction')}: tests a published claim on a different system and finds it does not carry over. {study('ai-found-algorithms', 'AI-Found Algorithms')}: four published or reported algorithms implemented and measured again.",
            f"{study('llm-internal-computing', 'LLM 속 컴퓨터')}: 업스트림 프로젝트 2건을 고정한 커밋에서 컨테이너와 Colab으로 재실행했습니다. {study('context-compaction', '컨텍스트 압축')}: 발표된 주장을 다른 시스템에서 시험했고 그대로 옮겨 오지 않음을 확인했습니다. {study('ai-found-algorithms', 'AI가 찾은 알고리즘')}: 발표되거나 보고된 알고리즘 네 가지를 구현해 다시 쟀습니다."),
         st("have"),
         ci("Only unit tests were reproduced. The upstream projects' performance claims were not.", "단위 테스트만 재현했고, 업스트림의 성능 주장은 재현하지 않았습니다.")],
        [ci("Comparison with baselines", "기존 모델 대비 성능 비교"),
         ci(f"{study('ai-forgetting-review', 'AI Forgetting &amp; Review')}: one learned policy against seven other policies on real conversations, with the pass criterion fixed in advance. {study('algorithm-innovation', 'Cache-Line Filter')}: false-positive rate against blocked Bloom at equal memory. {study('rom-weight', 'Weights in ROM')}: seven SRAM rivals of the same area, judged by the strongest.",
            f"{study('ai-forgetting-review', 'AI 망각과 복습')}: 학습한 정책 하나를 다른 정책 일곱 개와 실제 대화에서 비교했고 통과 기준은 미리 정했습니다. {study('algorithm-innovation', '캐시 라인 필터')}: 같은 메모리에서 blocked Bloom과 오탐률을 비교했습니다. {study('rom-weight', 'ROM에 박은 가중치')}: 같은 면적의 SRAM 상대 일곱 가지와 비교하고 가장 강한 상대로 판정했습니다."),
         st("part"),
         ci("In the filter study every baseline is the author's own implementation, and the Prefix filter could not be tested. The closest competitor in the forgetting study was outside the pre-registered set.",
            "필터 연구의 기준선은 모두 직접 구현한 것이고 Prefix filter는 검증할 수 없었습니다. 망각 연구에서 가장 근접한 경쟁 정책은 사전등록된 집합 밖에 있었습니다.")],
        [ci("Ablation and controls", "Ablation과 대조 실험"),
         ci(f"{study('ai-creativity', 'AI Creativity')}: the proposed method against the same pipeline without its negation step. {study('paper5', 'Success Signals')}: the signal split into the training setting alone and the remainder. {study('world-model', 'World Model')}: an untrained-network control. {study('context-compaction', 'Context Compaction')}: fixed per-call overhead isolated from compaction.",
            f"{study('ai-creativity', 'AI 창의성')}: 제안 방법을 부정 단계만 뺀 같은 파이프라인과 비교했습니다. {study('paper5', '성공 예측 신호')}: 신호를 학습 설정만으로 설명되는 부분과 나머지로 나눴습니다. {study('world-model', '월드 모델')}: 학습하지 않은 네트워크 대조군을 썼습니다. {study('context-compaction', '컨텍스트 압축')}: 호출마다 붙는 고정 오버헤드를 압축과 분리했습니다."),
         st("part"),
         ci("No study removes a proposed method's components one by one. The controls above are the closest equivalents.", "제안 방법의 구성 요소를 하나씩 빼는 ablation을 한 연구는 없습니다. 위의 대조 실험이 가장 가까운 것입니다.")],
        [ci("Datasets and experiment code", "데이터셋과 실험 코드"),
         ci("Every number on the study pages is generated from source files by script and checked by tests. LoCoMo, REALTALK and LongMemEval are credited to their authors.",
            "연구 페이지의 모든 수치는 원자료 파일에서 스크립트로 생성하고 테스트로 확인합니다. LoCoMo, REALTALK, LongMemEval은 만든 사람들을 밝혀 적었습니다."),
         st("gap"),
         ci("The code and raw data of all seventeen studies are in private repositories. Only the benchmark-grader check can be repeated today, from the commands in its public issue.",
            "연구 17건의 코드와 원본 데이터는 모두 비공개 저장소에 있습니다. 지금 독자가 다시 해 볼 수 있는 것은 공개 이슈에 명령을 적은 벤치마크 채점기 확인뿐입니다.")],
        [ci("Reproducible research environment", "재현 가능한 연구 환경"),
         ci("Upstream commits pinned, seeds and decision rules recorded, success criteria written before the runs, and the site's own numbers checked by tests.",
            "업스트림 커밋을 고정했고, 시드와 판정 규칙을 기록했으며, 성공 기준을 실행 전에 적었고, 이 사이트의 수치는 테스트로 확인합니다."),
         st("part"),
         ci("No published one-command re-run, and no environment file for any study.", "공개된 한 줄 재실행 명령도, 연구별 환경 파일도 없습니다.")],
    ]
    eng_rows = [
        [ci("AI model and service integration", "AI 모델과 서비스 통합"),
         ci(f"{A(K, 'Kiln')}: an agent drives the whole engine through one MCP tool. The Context Compaction harness runs scripted multi-turn tasks in headless Claude Code and grades the answers automatically.",
            f"{A(K, 'Kiln')}: 에이전트가 MCP 도구 하나로 엔진 전체를 씁니다. 컨텍스트 압축 하네스는 헤드리스 Claude Code로 미리 작성한 멀티턴 과제를 실행하고 답을 자동으로 채점합니다."),
         st("have"),
         ci("The harness is private.", "하네스는 비공개입니다.")],
        [ci("Architecture and data flow", "아키텍처와 데이터 흐름"),
         ci(f"{A(K + '/blob/main/docs/ARCHITECTURE.md', 'Kiln ARCHITECTURE.md')}: a run is a pure function, scene text and an input script in, state out. Layered modules; the shared ones use no Node or browser APIs, so the player and the command line cannot disagree.",
            f"{A(K + '/blob/main/docs/ARCHITECTURE.md', 'Kiln ARCHITECTURE.md')}: 한 번의 실행은 순수 함수로, 장면 텍스트와 입력 스크립트가 들어가면 상태가 나옵니다. 모듈은 계층으로 나뉘고, 공유 모듈은 Node나 브라우저 API를 쓰지 않아 플레이어와 명령줄이 서로 어긋날 수 없습니다."),
         st("have"),
         ci("Described in text only; there is no diagram.", "글로만 설명했고 그림은 없습니다.")],
        [ci("Tests and error analysis", "테스트와 오류 분석"),
         ci(f"Kiln has 62 test files; {A(K + '/blob/main/.github/workflows/ci.yml', 'CI')} runs them on Linux, macOS and Windows and checks that example state hashes match on all three. Failures are analysed in the studies: a harness cost bug and a grader bug in Context Compaction, four failure causes in Computer Inside an LLM.",
            f"Kiln에는 테스트 파일이 62개 있고, {A(K + '/blob/main/.github/workflows/ci.yml', 'CI')}가 Linux, macOS, Windows에서 이를 실행하며 예제의 상태 해시가 세 곳에서 같은지 확인합니다. 연구에서는 실패를 분석했습니다. 컨텍스트 압축에서는 하네스 비용 버그와 채점기 버그, LLM 속 컴퓨터에서는 실패 원인 네 가지입니다."),
         st("have"),
         ci("Test counts for the private research harnesses were not reproduced for this site.", "비공개 연구 하네스의 테스트 개수는 이 사이트를 위해 재현하지 않았습니다.")],
        [ci("Deployment and operations", "배포와 운영 기록"),
         ci("The Kiln demo is rebuilt with the engine's own build command and published to GitHub Pages on every push and once a day. This site is static, and its tests (forbidden strings, links, numbers traced to data, font coverage) run in CI on every push.",
            "Kiln 데모는 엔진의 빌드 명령으로 다시 만들어 푸시할 때마다, 그리고 하루에 한 번 GitHub Pages에 게시됩니다. 이 사이트는 정적 사이트이며, 테스트(금지 문자열, 링크, 데이터로 추적되는 수치, 폰트 범위)는 푸시할 때마다 CI에서 실행됩니다."),
         st("part"),
         ci("Nothing runs as a service, so there are no uptime or incident records.", "서비스로 운영하는 것이 없어서 가동률이나 장애 기록도 없습니다.")],
        [ci("Security, cost and latency", "보안, 비용, 지연시간 관리"),
         ci(f"Cost: {study('context-compaction', 'Context Compaction')} measures cache-aware cost per run, and Kiln records what an agent pays to build a game. Latency: Kiln's benchmark gives milliseconds per tick. Security: a hardening change sent to ModSecurity and a fix to an Elastic detection rule ({A('../projects/#contrib', 'contributions')}).",
            f"비용: {study('context-compaction', '컨텍스트 압축')}은 실행마다 캐시를 반영한 비용을 재고, Kiln은 에이전트가 게임 하나를 만드는 데 드는 비용을 기록합니다. 지연시간: Kiln의 벤치마크는 틱당 밀리초를 보여 줍니다. 보안: ModSecurity에 보낸 하드닝 수정과 Elastic 탐지 규칙 수정이 있습니다({A('../projects/#contrib', '기여 목록')})."),
         st("part"),
         ci("No threat model or security review was found for the author's own projects, and the ModSecurity change is still a draft.", "저자의 프로젝트에 대한 위협 모델이나 보안 검토는 찾지 못했고, ModSecurity 수정은 아직 초안입니다.")],
    ]
    return [
        ("p", ci("Two kinds of reader ask for different proof. This page lists each kind of proof, where this site shows it, and what is still missing. “Missing” is a finding, not an omission.",
                 "읽는 사람에 따라 요구하는 증거가 다릅니다. 이 페이지는 증거의 종류마다 이 사이트가 어디서 보여 주는지, 아직 무엇이 빠졌는지를 정리합니다. “없음”은 빠뜨린 것이 아니라 확인된 사실입니다.")),
        ("h2", ci("Research track: AI researcher and research engineer", "연구 트랙: AI 연구자·리서치 엔지니어")),
        ("p", ci("The core question is whether the author can produce new knowledge and check it.", "핵심은 새로운 지식을 만들어 내고 그 결과를 검증할 수 있는가입니다.")),
        ("table", head_t, research_rows),
        ("h2", ci("Engineering track: AI engineer and software engineer", "엔지니어링 트랙: AI 엔지니어·소프트웨어 엔지니어")),
        ("p", ci("The core question is whether the author can build a system that keeps working in real conditions.", "핵심은 실제 환경에서 안정적으로 동작하는 시스템을 만들 수 있는가입니다.")),
        ("table", head_t, eng_rows),
        ("h2", ci("The same seven questions on every case", "모든 사례에 같은 일곱 가지 질문")),
        ("p", ci("Every study page starts with a case file that answers these in order, and says so when a study has nothing to put under a question.",
                 "모든 연구 페이지는 이 질문에 순서대로 답하는 사례 정리로 시작하고, 어떤 질문에 쓸 내용이 없으면 없다고 적습니다.")),
        ("kv", [(f"{i + 1}. {a}", b) for i, (a, b) in enumerate(STEPS[lang])]),
        ("h2", ci("Impact: what outside people have said", "결과: 외부 사람들이 평가한 것")),
        ("p", ci(f"The only outside evaluation so far is from maintainers of other people's projects: {CB['counts']} ({A('../projects/#contrib', 'list')}). No study has had independent peer review, and no person has play-tested a game made with Kiln.",
                 f"지금까지 외부 평가는 다른 사람의 프로젝트를 관리하는 사람들에게서 온 것이 전부입니다. {CB['counts']}입니다({A('../projects/#contrib', '목록')}). 독립적인 동료 검토를 받은 연구는 없고, Kiln으로 만든 게임을 직접 해 본 사람도 아직 없습니다.")),
        ("h2", ci("Still open", "아직 남은 것")),
        ("ul", ci(["Code and data for the seventeen studies are private, so a reader can repeat only the benchmark-grader check.",
                   "No study has had an independent review. In at least three of them the same model family generated, scored or reviewed the work.",
                   "The comparison of Kiln with Godot on held-out specs has no verdict yet.",
                   "No security review or threat model was found for the author's own projects."],
                  ["연구 17건의 코드와 데이터는 비공개여서, 독자가 다시 해 볼 수 있는 것은 벤치마크 채점기 확인뿐입니다.",
                   "독립적인 검토를 받은 연구는 없습니다. 그중 적어도 세 건은 같은 계열의 모델이 작업을 생성하거나 채점하거나 검토했습니다.",
                   "Kiln과 Godot을 따로 둔 명세로 비교하는 일은 아직 판정이 나지 않았습니다.",
                   "저자의 프로젝트에 대한 보안 검토나 위협 모델은 찾지 못했습니다."])),
        ("note", ci("Checked 2026-12-05 against the study pages and the public Kiln repository; four studies were added on 2026-12-29 and one on 2027-01-01. The Kiln items were read from its documents and workflow files; its tests were not re-run for this page.",
                    "2026-12-05에 연구 페이지와 공개 Kiln 저장소를 기준으로 확인했고, 2026-12-29에 연구 4건, 2027-01-01에 1건을 더했습니다. Kiln 항목은 문서와 워크플로 파일에서 읽었고, 이 페이지를 위해 테스트를 다시 실행하지는 않았습니다."), "warn"),
    ]
