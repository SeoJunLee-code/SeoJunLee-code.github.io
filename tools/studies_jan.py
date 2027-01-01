# -*- coding: utf-8 -*-
"""The benchmark-grader study added on 2027-01-01 (EN / KO). Same format as studies_dec.py; every number comes from D["graders"]."""


def build(lang, D, T):
    """Returns (cards, pages, case). T(kind) renders an evidence label."""
    en = lang == "en"
    ci = lambda a, b: (a if en else b)
    L = lambda u, t: f'<a href="{u}" rel="noopener">{t}</a>'
    H = lambda a, b: ("h2", ci(a, b))
    P = lambda a, b: ("p", ci(a, b))
    U = lambda a, b: ("ul", ci(a, b))
    G = D["graders"]
    rows, n, new = G["rows"], len(G["rows"]), sum(1 for r in G["rows"] if r["first"] is None)
    DS, issue = "https://github.com/datacurve-ai/deep-swe", L(G["issue"], "issue #162")
    pr = L(f"{DS}/pull/146", "PR #146")
    tk = L("https://github.com/tokenless-ai/envcheck-findings/tree/main/posts/2026-10-grader-defects/findings/httpx-json-stream-delivery-unchecked", "Tokenless")
    broke = {"true-myth": ci("Every module throws as soon as it is imported", "모든 모듈이 불러오자마자 오류를 냄"),
             "httpx": ci("Values arrive only after the whole stream is read", "값을 조금씩 주지 않고 다 받은 뒤에 줌"),
             "kombu": ci("One of three transports does not clear its state", "전송 방식 셋 중 하나가 상태를 비우지 않음"),
             "katex": ci("Cell alignment is ignored in HTML output", "HTML 출력에서 칸 정렬이 무시됨"),
             "dynamodb-toolbox": ci("The new method is missing on two schema types", "두 가지 타입에 새 기능이 아예 없음")}
    first = {"pr146": pr, "tokenless": tk, None: ci("No earlier report found", "앞선 보고를 찾지 못함")}
    a = G["equivalent"]
    cards = [dict(
        id="benchmark-graders", badge="mixed", title=ci("Benchmark Graders", "벤치마크 채점기"),
        sub=ci("Broken solutions that get full marks on DeepSWE", "DeepSWE에서 만점을 받는 망가진 풀이"),
        q=ci("If a solution breaks a requirement written in the task, does the hidden test suite of a coding benchmark notice?",
             "과제에 적힌 요구를 어긴 풀이를 코딩 벤치마크의 숨은 시험이 알아챌까?"),
        one=ci(f"On {n} DeepSWE tasks it did not: deliberately broken solutions got full marks, including one that crashes on import. Two of the {n} had been reported by others first.",
               f"DeepSWE 과제 {n}개에서는 알아채지 못했습니다. 일부러 망가뜨린 풀이가 만점을 받았고, 그중 하나는 불러오기만 해도 죽습니다. {n}개 중 2개는 다른 사람이 먼저 알렸습니다."),
        blurb=ci("The cases were built by hand; no model run was checked.", "직접 만든 사례이며, 실제 모델의 실행은 확인하지 않았습니다."))]
    pages = {"benchmark-graders": [
        ("note", ci("<b>The broken solutions were built on purpose.</b> This shows that the graders can be passed this way, not that any model has done so, and it says nothing about how common the problem is.",
                    "<b>망가진 풀이는 일부러 만들었습니다.</b> 채점기를 이렇게 통과할 수 있다는 뜻이며, 실제로 그렇게 한 모델이 있다거나 이런 흠이 흔하다는 뜻은 아닙니다."), "warn"),
        H("Background", "배경"),
        P(f"{L(DS, 'DeepSWE')} 1.1 has {G['tasks_total']} tasks. An AI changes a real code base and hidden tests give the result 0 or 1. Scores like these are used to compare models, so a test suite that misses a stated requirement rewards work that does not do it.",
          f"{L(DS, 'DeepSWE')} 1.1에는 과제가 {G['tasks_total']}개 있습니다. AI가 실제 코드를 고치면 숨은 시험이 0점이나 1점을 줍니다. 이런 점수로 모델을 비교하므로, 적힌 요구를 시험이 놓치면 그 요구를 지키지 않은 결과에도 상을 주게 됩니다."),
        H("Method", "방법"),
        U(["Start from the task's own reference solution and remove one behaviour that the instruction asks for",
           "Grade it with the published image and the unmodified grading script in Docker: no network, 2 CPUs, 8 GB",
           f"Grade the empty and the reference solution in the same setup, and run everything twice ({G['gradings']} gradings in all)"],
          ["과제의 기준 풀이에서 시작해, 과제 글이 요구하는 동작을 하나 뺍니다",
           "공개된 이미지와 고치지 않은 채점 스크립트를 도커에서 돌립니다. 네트워크는 끊고 CPU 2개, 메모리 8GB로 맞췄습니다",
           f"같은 환경에서 빈 풀이와 기준 풀이도 채점하고, 모두 두 번씩 돌렸습니다(채점 {G['gradings']}번)"]),
        H(f"Result {T('m')}", f"결과 {T('m')}"),
        P(f"The empty solution scored 0 and the reference scored 1 on all {n} tasks. All {n} broken solutions also scored 1, with every hidden test passing.",
          f"과제 {n}개 모두 빈 풀이는 0점, 기준 풀이는 1점이었습니다. 망가진 풀이 {n}개도 모두 1점이었고, 숨은 시험을 전부 통과했습니다."),
        ("table", ci(["Task", "What was broken", "New tests passed", "Old tests passed", "Reported first by"], ["과제", "망가뜨린 것", "통과한 새 시험", "통과한 옛 시험", "먼저 알린 곳"]),
         [[r["task"], broke[r["task"]], f'<span class="nw">{r["new"]}/{r["new"]}</span>', f'<span class="nw">{r["old"]}/{r["old"]}</span>', first[r["first"]]] for r in rows]),
        H("Why they pass", "왜 통과하나"),
        U([f"true-myth: type checks report a pass under the same names as the runtime tests, so the names are filled in even though no runtime test could run. With the grading script from {pr} the broken solution scores 0 and the reference still scores 1",
           "The other four: no hidden test looks at the requirement. The word pyro never appears in the kombu tests, and the dynamodb-toolbox tests never use a binary or record schema",
           f"The opposite also happens. In dynamodb-toolbox, writing the same condition in a logically equal form scores 0 ({a['passed']} of {a['total']} new tests), because a test looks for certain keywords"],
          [f"true-myth: 타입 검사가 실행 시험과 같은 이름으로 통과를 보고합니다. 실행 시험이 하나도 돌지 못해도 이름이 채워집니다. {pr}의 채점 스크립트로 바꾸면 망가진 풀이는 0점, 기준 풀이는 그대로 1점입니다",
           "나머지 넷: 그 요구를 보는 숨은 시험이 없습니다. kombu의 시험에는 pyro라는 낱말이 없고, dynamodb-toolbox의 시험은 binary와 record를 쓰지 않습니다",
           f"반대 경우도 있습니다. dynamodb-toolbox에서 같은 조건을 논리가 같은 다른 꼴로 쓰면 0점입니다(새 시험 {a['total']}개 중 {a['passed']}개 통과). 시험이 특정 낱말을 찾기 때문입니다"]),
        H("Who found what", "누가 찾았나"),
        P(f"The true-myth case was first reported by Shreshth Rajan in {pr} (2026-11-22) and the httpx case by {tk} (2026-10-02). For the other {new} no earlier report was found in the repository's pull requests or the Tokenless list; other places were not searched. They were reported to the maintainers as {issue} on 2027-01-01. Flaws in the other direction, correct solutions marked wrong, were documented for 23 tasks by {L('https://epoch.ai/benchmarks/deepswe/review', 'Epoch AI')}.",
          f"true-myth는 Shreshth Rajan이 {pr}(2026-11-22)에서, httpx는 {tk}가 2026-10-02에 먼저 알렸습니다. 나머지 {new}개는 저장소의 풀 리퀘스트와 Tokenless 목록에서 앞선 보고를 찾지 못했고, 다른 곳은 찾아보지 않았습니다. 이 {new}개는 2027-01-01에 {issue}로 만든 쪽에 알렸습니다. 맞는 풀이를 틀렸다고 하는 반대쪽 흠은 {L('https://epoch.ai/benchmarks/deepswe/review', 'Epoch AI')}가 과제 23개에서 정리했습니다."),
        H("Limitations", "한계"),
        U(["Whether any real model run gained points this way was not checked", "The tasks were not a random sample, so no rate of flawed tasks can be read from this",
           "The httpx case is the weakest: “incrementally” appears in the opening paragraph of the task, not in its list of requirements",
           "For kombu and dynamodb-toolbox the broken behaviour was confirmed by reading the code and the tests, not by a separate run"],
          ["실제 모델이 이렇게 점수를 얻은 적이 있는지는 확인하지 않았습니다", "과제를 무작위로 고르지 않았으므로 흠이 있는 과제의 비율은 알 수 없습니다",
           "httpx가 근거가 가장 약합니다. “조금씩”이라는 말은 요구 목록이 아니라 과제의 첫 문단에 있습니다",
           "kombu와 dynamodb-toolbox가 요구를 어긴 것은 코드와 시험을 읽어 확인했고, 동작을 따로 돌려 보지는 않았습니다"]),
        H("Verification and AI use", "검증과 AI 활용"),
        P(f"The commands are in the public {issue}, so a reader can repeat the check with Docker. AI agents built and ran the checks, and a second agent rewrote the broken solutions from a short description. No independent human review.",
          f"명령은 공개된 {issue}에 있으므로 도커만 있으면 다시 해 볼 수 있습니다. 검사는 AI 에이전트가 만들고 돌렸고, 다른 에이전트가 짧은 설명만 보고 망가진 풀이를 새로 썼습니다. 사람의 독립적인 검토는 없었습니다."),
    ]}
    case = {"benchmark-graders": [
        ci("Benchmark graders are usually checked for rejecting correct work. Two of these cases had been reported before, and Epoch AI had reviewed the same benchmark for the opposite error.",
           "벤치마크 채점기는 보통 맞는 풀이를 틀렸다고 하는지를 점검합니다. 사례 중 둘은 이미 알려져 있었고, Epoch AI는 같은 벤치마크에서 반대쪽 오류를 검토했습니다."),
        ci("Break one written requirement at a time in a solution known to be right, and see whether the score changes.",
           "맞다고 알려진 풀이에서 적힌 요구를 하나씩 어기고 점수가 바뀌는지 봤습니다."),
        ci("The broken solutions and the script that grades them with the official images, written and run by AI agents.",
           "망가진 풀이와, 공식 이미지로 채점하는 스크립트를 AI 에이전트가 작성하고 실행했습니다."),
        ci(f"Empty and reference solutions were graded alongside as controls, each case twice, {G['gradings']} gradings in all. The scores match an earlier run without Docker.",
           f"빈 풀이와 기준 풀이를 대조군으로 함께 채점했고, 모두 두 번씩 {G['gradings']}번 채점했습니다. 도커 없이 잰 이전 점수와 같습니다."),
        ci(f"All {n} broken solutions got full marks. {new} were reported to the maintainers in a public issue; there is no answer yet.",
           f"망가진 풀이 {n}개가 모두 만점을 받았습니다. {new}개는 공개 이슈로 만든 쪽에 알렸고, 아직 답은 없습니다."),
        ci("The cases are constructed, and the tasks were not sampled at random. Whether models exploit these gaps is not known.",
           "일부러 만든 사례이고 과제도 무작위로 고르지 않았습니다. 모델이 이 틈을 이용하는지는 모릅니다."),
    ]}
    return cards, pages, case
