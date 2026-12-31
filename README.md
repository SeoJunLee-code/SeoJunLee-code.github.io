# AEVORIN — Independent AI Research & Engineering

Static portfolio site (EN at `/`, KO at `/ko/`): https://seojunlee-code.github.io

## Design
Two inks on cold paper. Blue means a result held up, red means it was refuted, white means still open, and a mixed study is blue with a red foot.
Each study's picture is a chart of its own data; there are no decorative illustrations.

The home page stands in front of a wall of blocks (`assets/js/wall.js`, plain WebGL 2, no library). It spells the wordmark, then turns over into a relief chart for each featured study as you scroll.
A featured study is told in order: the question stands next to what it assumes, the blocks that differ move as you scroll and the numbers count along, then the answer appears.
A button in the opening section stops the motion and the choice is remembered.
Sections opt in with `data-wall`; the numbers and labels come from `wall()` in `tools/build.py`, which reads `data/research.json`.
Without WebGL 2 the page shows the still SVG charts. With reduced motion the wall is drawn but does not move. A slow machine gets bigger blocks, then no shadows.
The colours of a study are set once, by its `badge`, in the `.p-*` rules of `assets/css/site.css`.

The research index filters by verdict from the legend; the choice is in the address (`research/?verdict=refuted`).

## Where things are
| What | Where |
| --- | --- |
| Numbers | `data/research.json` (made by `tools/extract.py`), `data/contrib.json` |
| Page text | `tools/content.py`; the seven-question case files and the evidence map in `tools/casefile.py`; short design copy in `UI` in `tools/build.py` |
| Short question and answer of each study | `tools/answers.py`, used by the home list, posters, study headers and pager |
| Charts | `tools/charts.py`, one per study |
| Block wall | `assets/js/wall.js`; letter shapes from `tools/letters.py` |
| Themes and order of studies | `THEMES` in `tools/build.py` |
| Which repositories may be linked | `tools/public_repos.json` |

Do not edit the generated files by hand: every `.html`, `sitemap.xml`, `robots.txt`, `favicon.svg`.

```bash
python3 -I tools/build.py --no-fonts                       # build the pages
python3 -I -m unittest discover -s tests -v                # links, numbers traced to data, structure, metadata, fonts
python3 -m http.server 8000                                # preview
python3 -I tools/extract.py /path/to/Nexus-.github.io      # regenerate data/research.json from the source files
node tools/og.js                                           # share image, after a visible change to the home page
```

## Fonts (both OFL)
Wanted Sans for text and Anybody (width axis) for the wordmark and figures, subset to the characters the site uses.
When new Korean syllables are added, the font test fails. Put the two sources in `tools/fontsrc/` (git-ignored) and build without `--no-fonts`:

- `WantedSansVariable.ttf`: `fonts/variable/` in the npm package `wanted-sans` 1.0.3
- `Anybody.ttf`: `ofl/anybody/Anybody[wdth,wght].ttf` in github.com/google/fonts

Needs `pip install fonttools brotli`.

## The six published studies and the sponsor page

- `open/<id>/` and `support/` are written in `tools/openstudies.py`. The copy holds no digits: every number is a `{name}` filled from `data/open.json`, next to the source sentence it was read from.
- The moving pictures are in `assets/js/motion.js`: one scene per study, drawn with the blocks of the home wall. Each scene is a function of time, and its last frame is the still for reduced motion. After changing a scene or a number, run `node tools/stills.js` to renew the pictures in `assets/img/open/`.
- `/join/` (copy in `tools/join.py`) lists what helpers can run on their own machines. The GPU task gets its repository link when `tools/public_repos.json` says the repository is public.
- Bank accounts, sponsor counts, goals and the contact link are in `data/support.json`. An account appears only when bank, number and holder are all filled in. After checking deposits, change `people` and `as_of`, then build. On a branch other than `main`, `.github/workflows/support.yml` builds, tests and commits the pages after `data/support.json` is edited on GitHub. The bank and holder are drawn in the system font, so no font build is needed. That commit does not start `site tests` again, because the same tests already ran before it.
- `tests/test_open.py` checks the source sentences against the source repositories when they sit next to this one (or under `OPEN_SOURCES`), and checks wording, money, scenes and colours.
- When a repository becomes public, set it to `true` in `tools/public_repos.json` and build; the page then links to it.
