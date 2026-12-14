---
slug: /alopex-evidence
title: "ALOPEX — Evidence and Technical Appendix"
description: "Shared notation, experiment registry, historical sources, and reproducibility boundaries."
date: 2026-12-14
canonical_url: "https://www.protimroy.com/pro-log/alopex-evidence/"
allow_html: true
options_toc: true
template: article.html
---

[ALOPEX research thread](/pro-log/alopex-thread/)

## How to read the evidence

Each chapter distinguishes exact mathematical identities, intervention-supported findings, descriptive observations, negative or inconclusive results, and open hypotheses. The reports are the source of cohort statistics; the publication does not re-run training. Paired seed bootstrap intervals are descriptive and unadjusted, and nested events, draws, swaps and replays are not independent seeds.

## Shared notation

<div class="scientific-table-scroll" role="region" aria-label="Notation" tabindex="0" style="overflow-x:auto">
<table class="scientific-data-table" style="font-variant-numeric:tabular-nums">
<caption>Notation</caption>
<thead><tr><th scope="col">Symbol</th><th scope="col">Meaning</th></tr></thead>
<tbody>
<tr><th scope="row">w</th><td>Parameter vector</td></tr>
<tr><th scope="row">d</th><td>Parameter dimension</td></tr>
<tr><th scope="row">x, y</th><td>Preceding and next sign vectors</td></tr>
<tr><th scope="row">δ</th><td>Fixed coordinate amplitude</td></tr>
<tr><th scope="row">e</th><td>Preceding same-objective loss difference</td></tr>
<tr><th scope="row">D</th><td>Positive adaptive normalization scale</td></tr>
<tr><th scope="row">p, m</th><td>Keep probability and signed persistence</td></tr>
<tr><th scope="row">J</th><td>Observable Jacobian</td></tr>
<tr><th scope="row">CE / BCE</th><td>Multiclass / binary cross-entropy</td></tr>
<tr><th scope="row">IID</th><td>Independent identically distributed draws</td></tr>
</tbody></table>
</div>

## Experiment registry

<div class="scientific-table-scroll" role="region" aria-label="Consequence-driven variation campaign" tabindex="0" style="overflow-x:auto">
<table class="scientific-data-table" style="font-variant-numeric:tabular-nums">
<caption>Consequence-driven variation campaign</caption>
<thead><tr><th scope="col">Identifier</th><th scope="col">Question</th><th scope="col">Chapter</th></tr></thead>
<tbody>
<tr><th scope="row">VRA-01</th><td>Simplified global orientation</td><td>V</td></tr>
<tr><th scope="row">VRA-02A</th><td>Sensitivity estimation; separate perturbation diagnostic</td><td>V</td></tr>
<tr><th scope="row">VRA-03A</th><td>Hybrid loss/replay</td><td>V</td></tr>
<tr><th scope="row">VRA-04</th><td>Conditional binary kernel and gradient-work ambiguity</td><td>I, V</td></tr>
<tr><th scope="row">VRA-05</th><td>Representation drift screen</td><td>V</td></tr>
<tr><th scope="row">VRA-06A</th><td>Drift/innovation decomposition and same-state screen</td><td>V</td></tr>
<tr><th scope="row">VRA-07A</th><td>Underdetermined implicit-bias screen</td><td>V</td></tr>
<tr><th scope="row">VRA-08A</th><td>Pure XOR feature formation</td><td>VI</td></tr>
<tr><th scope="row">VRA-09A</th><td>Post-mastery movement and normalization</td><td>V</td></tr>
<tr><th scope="row">VRA-10A</th><td>Feature/readout co-evolution</td><td>VI</td></tr>
<tr><th scope="row">VRA-11A</th><td>Feedback specificity</td><td>VI</td></tr>
<tr><th scope="row">VRA-12A</th><td>Multiple associative mappings</td><td>VI, VII</td></tr>
<tr><th scope="row">VRA-13A</th><td>Association conflict</td><td>VII</td></tr>
<tr><th scope="row">VRA-14A</th><td>Intrinsic functional sensitivity</td><td>VIII</td></tr>
<tr><th scope="row">VRA-15A</th><td>Movement-conditioned sensitivity</td><td>VIII</td></tr>
<tr><th scope="row">VRA-16A</th><td>Objective-switch diagnostic</td><td>VIII</td></tr>
<tr><th scope="row">VRA-17A</th><td>Common-optimizer remapping</td><td>VIII</td></tr>
</tbody></table>
</div>

Earlier ALOPEX and activation-space evidence is preserved at [Chapter II](/pro-log/alopex-partial-negative-result/) and [Chapter III](/pro-log/activation-space-alopex/); the frozen NMA v1 specification and separate Transformer diagnostic remain in [Chapter IV](/pro-log/neural-manifold-alopex-v1/). The imported historical article includes its own extended mathematical appendix and evidence snapshot. Different cohorts must not be combined into one performance leaderboard.

## Source records and reproducibility

- [VRA_PHASE_I_SYNTHESIS](https://github.com/protimroy/alopex_2026/blob/research/manifold-credit-synthesis-2026-12-11/research/consequence_driven_variation/VRA_PHASE_I_SYNTHESIS.md) · [VRA_PHASE_II_SYNTHESIS](https://github.com/protimroy/alopex_2026/blob/research/manifold-credit-synthesis-2026-12-11/research/consequence_driven_variation/VRA_PHASE_II_SYNTHESIS.md) · [VRA_PHASE_III_SYNTHESIS](https://github.com/protimroy/alopex_2026/blob/research/manifold-credit-synthesis-2026-12-11/research/consequence_driven_variation/VRA_PHASE_III_SYNTHESIS.md).
- [Full consequence-driven variation report directory](https://github.com/protimroy/alopex_2026/blob/research/manifold-credit-synthesis-2026-12-11/research/consequence_driven_variation/).
- [Research repository](https://github.com/protimroy/alopex_2026) and [historical reader source](https://github.com/protimroy/alopex_article).
- [MSc thesis](https://hdl.handle.net/10214/27818), [Bia 2001 abstract](https://pubmed.ncbi.nlm.nih.gov/11852435/), [Haykin et al. 2004](https://doi.org/10.1109/TSP.2004.831067), [OUA](https://pmc.ncbi.nlm.nih.gov/articles/PMC11675197/).

The historical Bia full recurrence has not been verified. Raw experimental archives and independent environment reproduction are not all publicly available. Do not equate the public reports with a complete reproducibility package. Frozen MLP RC1 and later NMA variants are separate mechanisms. This registry is a navigation and provenance aid, not a claim of complete historical coverage.

## Editorial provenance

December 14, 2026: nine-chapter consolidation. Preserve existing historical reader and article routes. New prose synthesizes recorded results and does not alter underlying experiments.
