# -*- coding: utf-8 -*-
"""Projects page: how this site is kept fast. Numbers come from data["site_speed"]."""


def section(lang, D):
    S, en = D["site_speed"], lang == "en"
    K, E, tri = S["ko"], S["en"], S["triangles"]
    t = lambda a, b: a if en else b
    cards = [
        (t("Work out each block once", "블록은 한 번만 계산"), t("WebGL 2 transform feedback", "WebGL 2 변환 피드백"),
         t("The wall on the home page is tens of thousands of small boxes. The graphics chip used to repeat the full calculation for every corner of every box, once for the shadow and once for the picture. Now it does it once per box, keeps the answer and uses it twice.",
           "홈의 벽은 작은 상자 수만 개로 이루어집니다. 전에는 그래픽 칩이 상자의 꼭짓점마다, 그림자와 화면에 한 번씩 같은 계산을 되풀이했습니다. 이제는 상자마다 한 번 계산해 두고 두 번 꺼내 씁니다."),
         t(f"{S['blocks']:,} blocks on a desktop screen", f"데스크톱 화면에서 블록 {S['blocks']:,}개")),
        (t("Draw only what can be seen", "보이는 것만 그리기"), t("Face selection and culling", "면 고르기와 화면 밖 제외"),
         t("A box never shows more than three faces, so only those three are drawn. Boxes that are off the screen and cast no visible shadow are skipped. In our comparison the wall looked the same before and after.",
           "상자는 한 번에 세 면까지만 보이므로 그 세 면만 그립니다. 화면 밖에 있고 보이는 그림자도 없는 상자는 건너뜁니다. 전후 화면을 비교했을 때 벽의 모양은 같았습니다."),
         t(f"Triangles per frame: {tri[0]:,} → {tri[1]:,}", f"화면 한 장의 삼각형: {tri[0]:,} → {tri[1]:,}")),
        (t("Rest when nothing happens", "움직임이 없으면 쉬기"), t("Adaptive frame rate and quality", "상황에 맞춘 프레임과 화질"),
         t("While you scroll or move the pointer the wall runs at full speed. When only the slow swell is left, it draws half as often. A device that cannot keep up gets fewer pixels first, then fewer blocks, and shadows go last.",
           "스크롤하거나 포인터를 움직일 때는 제 속도로 그립니다. 느린 물결만 남으면 절반만 그립니다. 기기가 버거워하면 화소부터 줄이고, 다음에 블록을 줄이고, 그림자는 마지막에 뺍니다."),
         t(f"Frames per second at rest: {S['idle_fps'][0]} → {S['idle_fps'][1]}", f"쉴 때 초당 프레임: {S['idle_fps'][0]} → {S['idle_fps'][1]}")),
        (t("Send only the letters in use", "쓰는 글자만 보내기"), t("Font subsetting and unicode-range", "글꼴 부분 추출과 unicode-range"),
         t("The font files hold only the characters this site uses. Korean letters are in a separate file, so an English page does not download them.",
           "글꼴 파일에는 이 사이트에 나오는 글자만 들어 있습니다. 한글은 따로 떼어 놓아서 영어 페이지는 한글 글꼴을 받지 않습니다."),
         t(f"English home page download: {E['kb'][0]} KB → {E['kb'][1]} KB", f"영어 홈 전송량: {E['kb'][0]} KB → {E['kb'][1]} KB")),
        (t("Leave the rest of the page for later", "화면 밖은 나중에"), t("content-visibility and idle work", "content-visibility와 여유 시간 활용"),
         t("On the home page the browser lays out a section when it comes near the screen, not all of them at the start. The wall also prepares its later scenes in spare moments instead of all at once.",
           "홈에서는 브라우저가 처음부터 모든 구역을 배치하지 않고, 화면에 가까워진 구역만 배치합니다. 벽의 뒷장면도 한꺼번에 만들지 않고 틈이 날 때 하나씩 준비합니다."),
         t(f"Longest freeze while the Korean home page loads: {K['longest_task_ms'][0]} ms → {K['longest_task_ms'][1]} ms", f"한국어 홈을 열 때 가장 긴 멈춤: {K['longest_task_ms'][0]} ms → {K['longest_task_ms'][1]} ms")),
        (t("Get the next page ready", "다음 페이지 미리 준비"), t("Speculation Rules", "Speculation Rules"),
         t("When the pointer rests on a link, a supporting browser prepares that page in the background, so it opens at once. Other browsers ignore the rule and open the page as usual.",
           "링크에 포인터를 올리면, 이 기능을 지원하는 브라우저는 그 페이지를 뒤에서 미리 준비해 바로 엽니다. 지원하지 않는 브라우저는 평소처럼 엽니다."),
         t("No framework and no library: HTML, CSS and two scripts", "프레임워크와 라이브러리 없이 HTML, CSS, 스크립트 두 개")),
    ]
    lead = t(f"On a slowed-down test phone, the opening text of the Korean home page now appears after {K['text_shown_s'][1]} seconds instead of {K['text_shown_s'][0]}. Part of that is a shorter opening animation ({S['opening_s'][0]:.0f} → {S['opening_s'][1]} seconds); the rest is the work below.",
             f"일부러 느리게 만든 시험용 휴대폰 환경에서 한국어 홈의 첫 글이 {K['text_shown_s'][0]}초 대신 {K['text_shown_s'][1]}초 만에 보입니다. 일부는 여는 장면을 줄인 덕분이고({S['opening_s'][0]:.0f}초 → {S['opening_s'][1]}초), 나머지는 아래 작업의 결과입니다.")
    note = t("Measured on 2026-12-29 with a simulated phone (slow network, processor slowed four times, five loads, median). Real phones and graphics chips were not measured. An AI agent did the work and the measuring.",
             "2026-12-29에 모의 휴대폰 환경(느린 통신, 4배 느린 처리 속도, 다섯 번 열어 중앙값)에서 쟀습니다. 실제 휴대폰과 그래픽 칩에서는 재지 않았습니다. 작업과 측정은 AI 에이전트가 했습니다.")
    body = "".join(f'<article class="proj"><h3>{h}</h3><p class="sub">{s}</p><p>{p}</p><p>{r}</p></article>' for h, s, p, r in cards)
    return f'<section class="projs" id="speed"><h2>{t("How this site stays fast", "이 사이트가 빠른 이유")}</h2><p class="projs-p">{lead}</p><div>{body}</div><p class="projs-p fine">{note}</p></section>'
