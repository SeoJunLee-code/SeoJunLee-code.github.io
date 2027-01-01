# -*- coding: utf-8 -*-
"""Each study in one breath: a short question, the short answer, and the fact behind it.
The home ledger, the posters, the study headers and the pager all use these, so a study reads the same everywhere.
Decimal numbers must exist in data/research.json (see test_answers_come_from_data)."""

ANSWERS = {
    "en": {
        "h1": ("Does majority voting fail more than half the time?", "No.", "It failed on 13–20% of the problems, in all four conditions."),
        "context-compaction": ("Does compacting a chat save Claude Code usage?", "It depends on the model.", "Haiku fell to 0.33× above 100K tokens. Sonnet saved nothing."),
        "kore": ("Does picking only the useful knowledge beat plain RAG?", "Not known yet.", "The 95% interval of the difference includes zero."),
        "paper5": ("Can an agent’s inner signal tell early that it will succeed?", "No evidence so far.", "A stricter follow-up found no detectable signal."),
        "llm-internal-computing": ("Do the tests of a computer inside an LLM pass when rerun?", "Most do.", "246 of 282 and 479 of 562 passed in the first run."),
        "world-model": ("Does the position probe score come from training?", "Early on, mostly not.", "At 3,000 steps an untrained network explains 83% of it."),
        "ai-forgetting-review": ("What should an AI forget first?", "Judge by content, not by age.", "It kept 9.7 points more of the needed turns."),
        "ai-creativity": ("Does negating shared assumptions make AI more creative?", "No.", "The core hypothesis was rejected. Critique loops cut core retention to 1.88 of 5."),
        "ai-responsibility": ("Can AI agents perform the functions of responsibility?", "Not as the thesis was stated.", "What held up works without the agent: the deployer’s liability and records."),
        "algorithm-innovation": ("Can a filter that reads one cache line beat blocked Bloom?", "Only on false positives.", "It made fewer errors at equal memory, but it was slower."),
        "apts-x": ("Can a runtime limit hold at 90% while jobs change?", "Almost, in a synthetic test.", "Adaptive held 89.8%, a fixed 2× rule 49.9%."),
        "anc-fxapa": ("Does a filter that learns faster also cancel more noise?", "Not in measured rooms.", "The broadband gain was −0.08 dB, about none."),
        "recurrent-depth": ("Could a perfect choice of depth save 40% of the repeats?", "Yes, at best.", "The ceiling is 43.2%, but nothing that makes the choice was built."),
        "ai-found-algorithms": ("Do algorithms found by AI win under equal conditions?", "None that we tried.", "One placement score needed 32.6% more machines than a hand-written rule."),
        "newlang": ("Is a new programming language worth building?", "Not on this evidence.", "Safe Rust cost 2.6–3.5%, and a memory-budget language rejected 8 of 10 valid programs."),
        "benchmark-graders": ("Does a coding benchmark notice a broken solution?", "Not on these five tasks.", "All five broken solutions got full marks. One of them crashes on import."),
        "rom-weight": ("Do weights fixed in ROM halve the energy per token?", "Not against the strongest rival.", "The ratio was 1.2–1.7×, short of the 2× goal. Simulated, no chip."),
    },
    "ko": {
        "h1": ("다수결은 절반 넘게 틀릴까?", "아니요.", "네 조건 모두 틀린 비율은 13~20%였습니다."),
        "context-compaction": ("대화를 압축하면 Claude Code 사용량이 줄까?", "모델에 따라 다릅니다.", "100K 토큰을 넘으면 Haiku는 0.33배로 줄었고, Sonnet은 줄지 않았습니다."),
        "kore": ("도움이 되는 지식만 고르면 단순 RAG보다 나을까?", "아직 모릅니다.", "차이의 95% 구간이 0을 포함합니다."),
        "paper5": ("에이전트의 내부 신호로 성공을 미리 알 수 있을까?", "아직 근거가 없습니다.", "더 엄격한 후속 실험에서는 신호가 검출되지 않았습니다."),
        "llm-internal-computing": ("LLM 속 컴퓨터의 테스트는 다시 돌려도 통과할까?", "대부분 통과합니다.", "첫 실행에서 282개 중 246개, 562개 중 479개가 통과했습니다."),
        "world-model": ("위치 프로브 점수는 학습 덕분일까?", "초반에는 대부분 아닙니다.", "3,000스텝에서는 학습하지 않은 네트워크가 83%를 설명합니다."),
        "ai-forgetting-review": ("AI는 무엇부터 잊어야 할까?", "오래된 순서가 아니라 내용으로.", "필요한 턴을 최근성 기준보다 9.7%p 더 남겼습니다."),
        "ai-creativity": ("공유된 가정을 뒤집으면 AI가 더 창의적일까?", "아니요.", "핵심 가설은 기각됐고, 비판·개선 루프는 핵심 유지도를 5점 중 1.88로 떨어뜨렸습니다."),
        "ai-responsibility": ("AI 에이전트가 책임의 기능을 맡을 수 있을까?", "처음 세운 논지로는 아니요.", "남은 것은 에이전트 없이도 작동하는 배포자의 책임과 기록입니다."),
        "algorithm-innovation": ("캐시 라인 하나만 읽는 필터가 blocked Bloom을 이길까?", "오탐률에서만 이겼습니다.", "같은 메모리에서 덜 틀렸지만 속도는 더 느렸습니다."),
        "apts-x": ("작업이 달라져도 실행 시간 상한을 90%로 지킬 수 있을까?", "합성 실험에서는 거의 지켰습니다.", "적응형은 89.8%, 고정 2배 규칙은 49.9%였습니다."),
        "anc-fxapa": ("더 빨리 배우는 필터가 소음도 더 잘 지울까?", "실측한 방에서는 아니요.", "광대역 소음에서 이득은 −0.08 dB로 거의 없었습니다."),
        "recurrent-depth": ("반복 수를 완벽하게 고르면 40%를 아낄 수 있을까?", "최대로는 그렇습니다.", "상한은 43.2%지만, 실제로 고르는 장치는 만들지 않았습니다."),
        "ai-found-algorithms": ("AI가 찾은 알고리즘은 같은 조건에서도 이길까?", "시험한 것 중에는 없습니다.", "배치 점수식 하나는 사람이 만든 규칙보다 기계가 32.6% 더 필요했습니다."),
        "newlang": ("새 프로그래밍 언어를 만들 만할까?", "지금 근거로는 아니요.", "안전한 Rust의 비용은 2.6~3.5%였고, 메모리 예산 언어는 정상 프로그램 10개 중 8개를 거절했습니다."),
        "benchmark-graders": ("코딩 벤치마크는 망가진 풀이를 알아챌까?", "이 다섯 과제에서는 아니요.", "망가진 풀이 다섯 개가 모두 만점을 받았습니다. 하나는 불러오기만 해도 죽습니다."),
        "rom-weight": ("가중치를 ROM에 박으면 토큰당 에너지가 절반이 될까?", "가장 강한 상대와는 아니요.", "비율은 1.2~1.7배로 목표 2배에 못 미쳤습니다. 모의실험 값이며 칩은 없습니다."),
    },
}
