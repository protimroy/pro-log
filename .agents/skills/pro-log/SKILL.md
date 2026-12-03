---
name: pro-log
description: Author, illustrate, validate and publish rigorous multimedia research articles on Pro-Log using the pinned Goku static site generator. Use for new research reports, thread chapters, diagrams, plots, Manim animations, narrated videos, interactive figures, and gh-pages deployments.
---

# Pro-Log scientific publishing

Read `docs/site-design-system.md` and `assets/site-design.css` before adding any visual components. The Engineering Log index and Dagster article are the visual reference; new research articles inherit that ordinary page shell. Distill-style presentation belongs inside scientific components, not a separate page theme. Read root AGENTS.md, build.zig.zon, the target page and adjacent thread chapters, templates/article.html, and existing components before editing. Preserve the site's minimal typography, spacing, responsive layout, and light/dark theme. Use Goku's native mechanisms first, and choose external rendering tools by explanatory purpose rather than decoration.

## Verified platform contract (audit: 2026-12-02)

Pro-Log consumes protimroy/goku v0.1.0-dev via the package hash in build.zig.zon. Audit the resolved dependency when changing capabilities, because a branch may move while the site pins a hash. Sources: Goku README.md, site/pages/docs/page.md and shortcode.md, src/markdown.zig, src/assets.zig, src/mustache.zig; Pro-Log build.zig, templates/article.html, components/research-plot.js and ALOPEX components.

- Markdown + YAML frontmatter, Mustache templates, page metadata, TOC, SEO, feeds and collection navigation.
- Markdown images and native figure/margin-figure directives; captions, inline citations, grouped citations, BibTeX/CSL JSON bibliography, footnotes, sidenotes, admonitions and expandable details.
- Interactive directive renders a component before Markdown. Components in components/ export render() returning HTML, optional style and script strings; server-side rendering runs in QuickJS, not a browser. DOM, D3 and Observable Plot usage belongs in client script. Scope selectors and state to each instance; avoid global IDs, repeated listeners and untrusted HTML.
- Pro-Log article template currently loads D3 7.9.0 and Observable Plot 0.6.17. Use them for data-driven and interactive charts rather than importing redundant libraries.
- Goku detects math/code and emits KaTeX and Highlight.js assets through page_assets.head/body. The scientific-publishing feature branch adds the content root ID and page asset hooks to all affected templates; the deployed version must still be verified. Verify inline and display equations, not only raw TeX presence. Native HTML code is not equivalent to typeset math.
- Goku copies and fingerprints all files beneath assets/; Markdown image/link resolution and Mustache asset helpers resolve paths. In raw HTML do not assume literal /assets/... paths are rewritten; use the asset helper with allow_html: true and verify generated URLs. Site prefix is /pro-log. Avoid hardcoded hash names when the helper works.
- HTML5 video/audio and GIF image playback are browser capabilities using static assets, not built-in media generation. MP4/WebM, captions, poster and fallback links must be tested in the actual output; no existing narrated Manim asset was located in the audited master tree.
- Pipe-table flags are not enabled in the existing pinned renderer. Continue using semantic HTML tables for all articles until the new Goku table support has passed tests and been pinned. Rich research tables may continue to use HTML thereafter.

## Choose the best representation for each claim

Start by identifying the question the reader should be able to answer. Include a visual when it clarifies mechanism, evidence, temporal evolution or comparison. Do not manufacture plots or insert decorative illustrations to satisfy a quota.

| Purpose | Preferred tool and output |
|---|---|
| Quantitative results and uncertainty | Python/matplotlib from frozen JSON/CSV; SVG or PNG; use Observable Plot when filtering/zoom/parameter exploration adds insight |
| Architecture, data flow, circuits, dependency graphs | Graphviz or hand-authored SVG; use consistent notation, labeled arrows and meaningful grouping; D3 for interactive graph exploration |
| Mathematical derivation, recursion, optimization trajectories, attention or circuit interventions over time | Manim Community; reproducible Python scene + rendered MP4; add captions and narration when the explanation benefits from voice |
| Short looping step-by-step visual | Manim or Python frame generation + FFmpeg palettegen/paletteuse GIF; readable embedded labels, concise frame timing, static fallback; no audio in GIF |
| Narrated mathematical explainer | Manim + manim-voiceover (when installed and configured), or separately recorded/synthesized licensed narration synchronized and muxed with FFmpeg; MP4 H.264/AAC and optional WebM |
| Interactive hypothesis or threshold exploration | Goku interactive figure + Observable Plot/D3; actual controls update the chart and computed quantities |
| Real-world imagery or conceptual illustration | Licensed/source-attributed image or image generation for explicitly illustrative material; never use generated imagery as experimental evidence |
| Exact values, ablations, experimental conditions | Semantic HTML table, scroll wrapper, right-aligned numerical columns and theme tokens |
| Detailed derivations, code, evidence | Native math, code fences, details, citations and links to executable artifacts |

This table is skill documentation, not a Goku page. For published articles always use native HTML tables.

For each major result ask whether a plot, diagram, animation or interactive explorer would improve understanding beyond text. For the current FSP program, useful examples include paired held-out errors (log scale with appropriate zero handling), circuit DAGs, observed vs extrapolation function curves, and an interactive mechanism-disagreement explorer. Distinguish illustrative curves from measured predictions. Do not retrofit experimental conclusions.

## Media workflow

1. Make a figure plan with claim, audience question, data source, modality, caption, alt text, and validation criterion. Use a figure number for important results.
2. Keep editable render scripts and scene sources under scripts/ or an evidence/ subdirectory; store final assets beneath assets/<article-slug>/. Record source run path, commit/hash, seed, units, plotting parameters, environment and asset provenance. Keep heavyweight rendering dependencies separate from the normal Zig site build; use existing Python/uv environments or an isolated optional media environment, no Docker required. Do not download Torch/CUDA unnecessarily.
3. Plot directly from the recorded data. Include axes, units, legends, actual denominators, appropriate log-scale labels, uncertainty only when justified, and source data links. Preserve missing/failed cases. For graph/animation use accurate mathematical notation and clearly label conceptual examples.
4. For Manim: storyboard, use named scenes, choose legible text sizes and restrained colors, render a low-quality preview before final render, then inspect final frames. If narration is useful, write a transcript first; synchronize scene timing, use an authorized voice, and check pronunciation, audio levels and timing. Manim-voiceover/TTS backends are optional, not assumed available; check installed versions, licenses and credentials. Never promise rendered media when tooling is unavailable.
5. Use FFmpeg/ffprobe to encode and inspect duration, dimensions, audio tracks and codec. Prefer optimized SVG for line diagrams, PNG/WebP for raster, short GIFs only when useful, and compressed MP4 for longer animations. Avoid large Git blobs; check GitHub Pages size limits and use permitted hosting when needed. Provide a poster and static alternative for moving content.
6. Provide video controls, playsinline, preload="metadata", caption track (WebVTT) and transcript. Do not autoplay audio. Avoid mandatory autoplay/looping movement, respect prefers-reduced-motion for interactive animations, and provide accessible static equivalents for GIFs. Use alt text and meaningful captions. Do not embed secrets, private checkpoints, customer data or unlicensed media.

## Goku authoring patterns

Frontmatter:
```yaml
---
slug: /example
title: "Research title"
description: "Accurate evidence-based summary."
date: 2026-12-02
canonical_url: "https://www.protimroy.com/pro-log/example/"
allow_html: true
options_toc: true
template: article.html
---
```

Static figure (asset path relative to site assets directory):
```md
:::figure Figure 1. Held-out error by task.
![Paired results for each held-out task](/assets/example/error.svg)
:::
```

Native interactive figure:
```md
:::interactive research-plot.js Threshold sweep
Drag the threshold to inspect the confusion counts.
:::
```

For raw HTML media, use the Mustache asset helper. Example pattern to validate against the pinned build (files must actually exist):
```html
<figure class="article-figure">
  <video controls playsinline preload="metadata" style="width:100%;height:auto" poster="{{asset example/poster.png}}">
    <source src="{{asset example/explainer.mp4}}" type="video/mp4">
    <track kind="captions" src="{{asset example/explainer.vtt}}" srclang="en" label="English" default>
    <a href="{{asset example/explainer.mp4}}">Open the video</a>
  </video>
  <figcaption>Figure 2. Mechanism illustration. <a href="{{asset example/transcript.txt}}">Transcript</a>.</figcaption>
</figure>
```

Use classed native HTML data tables and semantic headers; scroll wrapper uses overflow-x:auto, table uses display:table, width:100%, border-collapse:collapse; numeric columns use text-align:right, white-space:nowrap and font-variant-numeric:tabular-nums. Reuse the established .fsp-table-scroll/.fsp-data-table style or extract a shared style after checking existing consumers. Never add raw Markdown pipes to page content.

## Publication and validation

- Maintain separate dated thread chapters and homepage links. Preserve negative results and prior evidence. Label exploratory, retrospective and confirmatory results precisely.
- Build from the source branch using the pinned Zig version: ~/Documents/zig-x86_64-linux-0.15.0-dev.885+e83776595/zig build site. Use node scripts/preview-alopex.mjs for the prefix-aware preview when appropriate.
- Inspect generated HTML for real table/figure/video elements, no literal pipe separators or unresolved Mustache, working math, correct hashed asset references and /pro-log prefix, no broken links.
- Browser-check desktop and narrow mobile in light/dark modes. Use Playwright when available; check console errors, media loadedmetadata/captions, responsive overflow, interactive controls and reduced motion. Capture screenshots as evidence; do not claim visual validation if it was not run. For generated videos check that audio/captions match and are intelligible.
- Commit source and asset provenance to master (or a reviewed PR); publish build/ to gh-pages using the existing workflow. Verify the generated page and every new media file on gh-pages, plus live HTTP and playback where possible. If CI quota fails, locally build and publish the complete generated output from a clean worktree; preserve unrelated pages and .nojekyll. Do not overwrite source with generated HTML. Report any build or browser blockers.
- If a capability is absent or broken in Goku, prefer a small reproducible consumer-site fix or upstream issue over silently switching frameworks.

## Scope

This skill records the audited repository capabilities and recommended authoring tools. It is not a claim that every external renderer is installed or that the multimedia embed examples have already been browser-tested. Recheck tools and pinned versions before generating media.

## Cross-site publishing foundation

Goku supplies the common primitives; Pro-Log, Engineering Log and the personal site preserve distinct editorial layouts. The feature/scientific-publishing-foundation branches introduce shared scoped scientific media styles, content-root and page-assets hooks, regression fixtures and an immutable dependency upgrade helper. Run `python3 scripts/check-publishing.py` with the pinned Zig compiler. After the upstream Goku changes are tested, run `bash scripts/upgrade-goku.sh <full-commit-sha>` to compute the real Zig hash and validate the new pin. No new pin or deployment may be claimed until checked. The smoke fixture is disposable and must never be published.

## Editorial component styling

Keep the Dagster reference shell and Bulma theme. Use shared figure captions (label, explanation, provenance), quiet metric rows, inline controls, responsive evidence tables, and native disclosures. Adopt Distill's explanatory methods and Anthropic's restrained technical presentation, not their color schemes or global brand styling. See `docs/site-design-system.md` for reusable classes and spacing tokens.

The accepted typography is the original Dagster reference; do not enlarge or replace the global font scale. Long articles inherit the sticky right-hand Contents rail (inline on small screens). Preserve figure-led explanations, captions, interactive evidence, and existing diagram assets. Do not fabricate visuals or create a separate article theme.


## Publication-quality figure design (editorial standard)

Design scientific figures as information graphics, not generic generated illustrations. Keep the established site shell, font and theme; never imitate another publication's brand. For every figure first identify the question, the evidence, the comparison, and the single takeaway. Use consistent visual grammar across a research thread.

- Use one meaningful accent from the site data tokens, neutral baselines, fine rules, generous whitespace, clear figure numbering or experiment identifiers, and concise takeaway titles. Reserve color for semantic differences; also encode distinctions with labels, line styles or shapes. No gradient backgrounds, glowing shapes, decorative iconography, stock imagery, generic AI dashboard cards or ornamental complexity.
- Choose plots by inference task: aligned horizontal bars with zero baseline for magnitude, paired dots/slopes for per-case changes, line plots for ordered budgets, small multiples for mechanisms, distributions for uncertainty. Label units, sample size, scales and the primary versus exploratory comparisons. Use honest axes and exact source values; never fabricate uncertainty or evidence. Separate visual emphasis from inferential claims.
- Use HTML/CSS for responsive annotated charts and tables; SVG for geometric diagrams and data-driven plots, Observable Plot or D3 for genuinely useful interaction. Keep labels readable at phone widths: reflow label/value/bar rows rather than shrink all SVG text. Use existing theme tokens, direct labels, tabular numerals and captions with source links. Keep complete data available.
- For architectural diagrams use consistent symbols, orthogonal or clearly routed edges, labeled boundaries and a dominant reading direction. Show actual tensors, operators, dependencies and interfaces rather than vague boxes named AI or intelligence. Annotations should explain the computational mechanism, not decorate it. Prefer hand-designed vector composition or deterministic plotting to generative raster imagery for scientific evidence.
- Inspect desktop and mobile in both color schemes, checking clipped labels, overlap, baseline, contrast, chart-to-caption relationships, keyboard interaction, reduced-motion fallbacks and provenance. Do not claim screenshot validation unless performed. Do not add gratuitous animations; motion must convey a process or changing state.
- The FSP article's scoped `fsp-editorial` figures are a concrete responsive example: a labeled line chart, grouped magnitude comparison and a cost comparison. Reuse the design pattern, not the experiment data. Source all empirical values from the committed run and keep the publication in sync with gh-pages.



## Reference library: explanatory research publishing

Use these as complementary editorial references, not as templates to copy. Preserve Pro-Log's own Goku/Bulma shell, typography, palette and navigation.

- **Exstill** — https://exstill.ai/co-processor — evidence-led technical arguments, replayable side-by-side execution, labeled measurement versus simulation/projection, and linked technical chapters. Use synchronized experiment replays only from actual recorded traces; label replay speed and projected quantities. Never present projected hardware performance or provider-reported tokens as measured training energy.
- **David Ha / hardmaru** — https://blog.otoro.net/ ; https://worldmodels.github.io/ ; https://blog.otoro.net/2017/01/01/recurrent-neural-network-artist/ — executable models, small interactive experiments, approachable code and emergent behavior. Prefer a small browser-executable numerical model with real controls over a passive animation when experimentation improves understanding. Use vanilla JS/SVG/Canvas, D3, Observable Plot, or p5.js when justified; use a Web Worker for expensive computations when available and preserve static fallbacks.
- **Christopher Olah** — https://colah.github.io/posts/2015-08-Understanding-LSTMs/ ; https://colah.github.io/posts/2015-08-Backprop/ — progressive visual explanations: introduce variables and operation glyphs, assemble a graph, evaluate it, then highlight relevant paths and interventions. Keep the same node/edge semantics across successive illustrations. Use a small, carefully chosen example before the general derivation.
- **Research Debt** — https://distill.pub/2017/research-debt/ — invest in explanatory abstractions and synthesis of accumulated results, not merely more reports. Connect every experimental chapter to the research question, and distinguish established mechanisms, negative results, and unresolved questions.

### Figure and demonstration commissioning

For each substantial research chapter, select a useful combination of (1) a mechanism illustration, (2) an evidence figure, and (3) an interactive experiment or replay if warranted. Do not impose a quota. Storyboard the sequence before implementation, choose the simplest tool that conveys the computation, and make the reader's action change actual computed quantities. Use progressive disclosure for derivations and run details. Label conceptual examples, simulations, recorded replays and new live executions separately. Include provenance and the experimental denominator. Do not fabricate timing, energy, loss trajectories, intermediate activations or performance data to make a demo compelling. Review the actual rendered page on desktop/mobile and both color schemes before claiming visual completion.

FSP candidate examples: an executable odd-projection/AST evaluator; paired observed versus extrapolated functions; an incumbent-relative gate explorer using stored paired losses; a replay of candidate-bank search using recorded timestamps; a circuit replacement animation showing frozen versus replaced computation. Where artifacts are unavailable, label a small deterministic illustrative example or omit the empirical visualization.

