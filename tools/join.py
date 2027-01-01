# -*- coding: utf-8 -*-
"""The page for people who would rather lend a computer, a GPU or an AI agent than money. Copy only here; the frame is the sponsor page's."""
import html

from openstudies import GH, REPOS, stage

KILN = GH + "kiln"
CMD = {
    "pc": "git clone https://github.com/SeoJunLee-code/kiln\ncd kiln\nnpm ci --prefix backends/rapier\nnode --min-semi-space-size=128 --max-semi-space-size=128 bench/kilnbench.ts --out kilnbench.json",
    "agent": {"en": "Clone https://github.com/SeoJunLee-code/kiln and read CONTRIBUTING.md. Pick one open issue labelled \"good first issue\" that nobody is working on, and fix only that. Run the checks CONTRIBUTING.md asks for. Show me the change and the results before you send a pull request.",
              "ko": "https://github.com/SeoJunLee-code/kiln 을 받아서 CONTRIBUTING.md를 읽어 줘. \"good first issue\" 표시가 붙은 이슈 중에 아무도 안 하고 있는 것 하나만 골라서 고쳐 줘. CONTRIBUTING.md에 적힌 검사를 돌리고, 풀 리퀘스트를 보내기 전에 바뀐 내용과 결과를 나한테 먼저 보여 줘."},
}
JOIN = {
 "ko": dict(title="함께 실험하기", h1="노는 GPU가 있다면 같이 실험해요", lead="돈 대신 컴퓨터나 AI를 보태는 방법입니다. 내 기기에서 돌리고 결과만 보내 주세요.",
   ease="하나만 하셔도 됩니다. 실패한 결과도 도움이 됩니다.", art="세 기기가 같은 실험을 돌려 결과 블록을 하나씩 쌓는다. 마지막 줄의 블록 하나는 색이 다르다.",
   caps=("저마다 자기 기기에서 같은 실험을 돌립니다.", "결과를 모아 서로 맞춰 봅니다.", "다르게 나온 결과도 그대로 남깁니다."), labels=dict(example="예시", dev=["휴대폰", "컴퓨터", "GPU"]),
   jobs_h="지금 할 수 있는 일", copy="복사", copied="복사했습니다", soon="저장소를 공개하면 시작합니다",
   jobs=(("휴대폰", "Kiln 게임 켜 보기", "휴대폰이나 Firefox, Safari에서 데모를 열고 잘 되는지 알려 주세요. 아직 휴대폰에서 돌려 본 기록이 없습니다."),
         ("컴퓨터", "Kiln 속도 재기", "Node 24가 있으면 됩니다. 4코어 클라우드 컴퓨터에서는 5분쯤 걸렸습니다. 나온 kilnbench.json을 그대로 붙여 주세요."),
         ("AI 에이전트", "Kiln 고치기", "쓰시는 AI 에이전트에 이 글을 붙여 넣으면 됩니다. 처음 하기 좋은 일을 골라 고칩니다."),
         ("GPU", "다수결 실험을 다른 AI로", "작은 AI 두 개로만 해 본 실험입니다. 다른 모델에서도 다수결이 틀리는지 봅니다. 조건 하나에 Colab GPU로 40~150분 걸립니다.")),
   go=(("데모 열기", "결과 알려 주기"), ("결과 보내기",), ("이슈 보기",), ("실험 읽어 보기",)),
   safe_h="이것만 지켜 주세요", safe=("내 계정과 내 기기에서만 돌립니다. 비밀번호나 API 키는 보내지 마세요.", "보낸 결과는 누구나 볼 수 있습니다. 개인정보는 빼 주세요.", "회사나 학교 장비는 허락을 받고, GPU 서비스는 이용 규칙과 나이 조건을 확인하고 써 주세요."),
   use_h="보낸 결과는 이렇게 씁니다", use=("다시 돌려 보거나 다른 사람의 결과와 맞춰 본 뒤에 씁니다.", "코드나 결과를 쓰면 보낸 분의 GitHub 이름을 적습니다. 원하지 않으면 빼 드립니다.", "1월 16일부터는 제가 쉬어서 답이 늦습니다."),
   org="GPU나 클라우드, API 크레딧을 지원하고 싶은 회사도 환영합니다.", org_a="연락하기", org_w="연락 창구는 곧 엽니다.", src="여럿이 GPU와 AI를 보태는 방식은 {a}를 보고 배웠습니다."),
 "en": dict(title="Join in", h1="Got a spare GPU? Let’s run it together", lead="A way to help with a computer or an AI instead of money. Run it on your own machine and send the result.",
   ease="One run is plenty. A failed run helps too.", art="Three devices run the same experiment and stack one result block each. One block in the last row has another colour.",
   caps=("Everyone runs the same experiment on their own machine.", "The results are put side by side.", "A result that differs is kept too."), labels=dict(example="Example", dev=["Phone", "Computer", "GPU"]),
   jobs_h="What you can do now", copy="Copy", copied="Copied", soon="Starts when the repository opens",
   jobs=(("Phone", "Open a Kiln game", "Open the demo on a phone, or in Firefox or Safari, and say whether it works. There is no record of it running on a phone yet."),
         ("Computer", "Time Kiln", "All you need is Node 24. It took about five minutes on a 4-core cloud machine. Paste kilnbench.json as it comes out."),
         ("AI agent", "Fix something in Kiln", "Paste this into the AI agent you use. It picks a good first issue and fixes it."),
         ("GPU", "Majority vote, another model", "This was only tried with two small models. Does the vote go wrong with others too? One setting takes 40–150 minutes on a Colab GPU.")),
   go=(("Open the demo", "Say what happened"), ("Send the result",), ("See the issues",), ("Read the study",)),
   safe_h="Please keep to this", safe=("Use only your own account and your own machine. Never send a password or an API key.", "Anyone can see what you send, so leave personal details out.", "Ask first before using a company’s or school’s machine, and check a GPU service’s rules and age limit."),
   use_h="What happens to your result", use=("I run it again or compare it with someone else’s before using it.", "If I use your code or result, I credit your GitHub name, unless you’d rather not.", "I’m on a break from January 16, so replies will be slow."),
   org="Companies that want to give GPU time, cloud or API credits are welcome too.", org_a="Get in touch", org_w="The contact form opens soon.", src="The idea of pooling GPUs and AI agents comes from {a}."),
}


def join_page(lang, href, attr, public, assets, demo, contact):
    c = JOIN[lang]; e = html.escape
    fig, ctl, beats = stage(dict(id="join", labels=c["labels"], v={}), "blue", lang, c["art"], f"{assets}/img/open/join-{lang}.webp", attr, c["caps"])
    issues = KILN + "/issues"
    urls = ((demo, issues + "/49"), (issues + "/new?template=benchmark.yml",), (issues + "?q=is%3Aissue+is%3Aopen+label%3A%22good+first+issue%22",), (href("open/h1/"),))
    code = (None, CMD["pc"], CMD["agent"][lang], None); h1_open = public.get(REPOS["h1"])
    if h1_open: urls = (*urls[:3], (*urls[3], REPOS["h1"]))
    rows = ""
    for i, ((who, what, how), us, x) in enumerate(zip(c["jobs"], urls, code)):
        names = c["go"][i] + (("GitHub",) if i == 3 and h1_open else ())
        links = "".join(f'<a class="go" href="{e(u)}"{" rel=noopener" if u.startswith("http") else ""}>{n}{" ↗" if u.startswith("http") else " →"}</a>' for n, u in zip(names, us))
        wait = f'<p class="j-w">{c["soon"]}</p>' if i == 3 and not h1_open else ""
        box = f'<div class="code"><pre><code>{e(x, quote=False)}</code></pre><button type="button" class="copy" data-done="{c["copied"]}" hidden>{c["copy"]}</button></div>' if x else ""
        rows += f'<li><p class="j-who">{who}</p><div><h3>{what}</h3>{wait}<p>{how}</p>{box}<p class="links">{links}</p></div></li>'
    ul = lambda xs: "<ul>" + "".join(f"<li>{x}</li>" for x in xs) + "</ul>"
    org = f'<a href="{contact}" rel="noopener">{c["org_a"]}</a>' if contact else c["org_w"]
    src = c["src"].format(a='<a href="https://github.com/sokrypton/colabfold-agents" rel="noopener">colabfold-agents</a>')
    return (f'<main id="main" tabindex="-1" class="sup"><header class="oh vote g-blue" data-stagehost><div class="oh-t"><h1>{c["h1"]}</h1><p class="say">{c["lead"]}</p><p>{c["ease"]}</p></div><div class="oh-f">{fig}{ctl}</div>{beats}</header>'
            f'<section class="jobs"><h2>{c["jobs_h"]}</h2><ol>{rows}</ol></section>'
            f'<section class="use rules"><div><h2>{c["safe_h"]}</h2>{ul(c["safe"])}</div><div><h2>{c["use_h"]}</h2>{ul(c["use"])}</div><p class="fine">{c["org"]} {org}<br>{src}</p></section></main>')
