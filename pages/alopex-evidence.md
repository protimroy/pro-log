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

<a href="/pro-log/alopex-thread/">ALOPEX research thread</a>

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
<tr><th scope="row"><a href="https://github.com/protimroy/alopex_2026/blob/research/manifold-credit-synthesis-2026-12-11/research/consequence_driven_variation/VRA01_report.md">VRA-01</a></th><td>Simplified global orientation</td><td>V</td></tr>
<tr><th scope="row"><a href="https://github.com/protimroy/alopex_2026/blob/research/manifold-credit-synthesis-2026-12-11/research/consequence_driven_variation/VRA02A_report.md">VRA-02A</a></th><td>Sensitivity estimation; separate perturbation diagnostic</td><td>V</td></tr>
<tr><th scope="row"><a href="https://github.com/protimroy/alopex_2026/blob/research/manifold-credit-synthesis-2026-12-11/research/consequence_driven_variation/VRA03A_report.md">VRA-03A</a></th><td>Hybrid loss/replay</td><td>V</td></tr>
<tr><th scope="row"><a href="https://github.com/protimroy/alopex_2026/blob/research/manifold-credit-synthesis-2026-12-11/research/consequence_driven_variation/VRA04_report.md">VRA-04</a></th><td>Conditional binary kernel and gradient-work ambiguity</td><td>I, V</td></tr>
<tr><th scope="row"><a href="https://github.com/protimroy/alopex_2026/blob/research/manifold-credit-synthesis-2026-12-11/research/consequence_driven_variation/VRA05_report.md">VRA-05</a></th><td>Representation drift screen</td><td>V</td></tr>
<tr><th scope="row"><a href="https://github.com/protimroy/alopex_2026/blob/research/manifold-credit-synthesis-2026-12-11/research/consequence_driven_variation/VRA06A_report.md">VRA-06A</a></th><td>Drift/innovation decomposition and same-state screen</td><td>V</td></tr>
<tr><th scope="row"><a href="https://github.com/protimroy/alopex_2026/blob/research/manifold-credit-synthesis-2026-12-11/research/consequence_driven_variation/VRA07A_report.md">VRA-07A</a></th><td>Underdetermined implicit-bias screen</td><td>V</td></tr>
<tr><th scope="row"><a href="https://github.com/protimroy/alopex_2026/blob/research/manifold-credit-synthesis-2026-12-11/research/consequence_driven_variation/VRA08A_report.md">VRA-08A</a></th><td>Pure XOR feature formation</td><td>VI</td></tr>
<tr><th scope="row"><a href="https://github.com/protimroy/alopex_2026/blob/research/manifold-credit-synthesis-2026-12-11/research/consequence_driven_variation/VRA09A_report.md">VRA-09A</a></th><td>Post-mastery movement and normalization</td><td>V</td></tr>
<tr><th scope="row"><a href="https://github.com/protimroy/alopex_2026/blob/research/manifold-credit-synthesis-2026-12-11/research/consequence_driven_variation/VRA10A_report.md">VRA-10A</a></th><td>Feature/readout co-evolution</td><td>VI</td></tr>
<tr><th scope="row"><a href="https://github.com/protimroy/alopex_2026/blob/research/manifold-credit-synthesis-2026-12-11/research/consequence_driven_variation/VRA11A_report.md">VRA-11A</a></th><td>Feedback specificity</td><td>VI</td></tr>
<tr><th scope="row"><a href="https://github.com/protimroy/alopex_2026/blob/research/manifold-credit-synthesis-2026-12-11/research/consequence_driven_variation/VRA12A_report.md">VRA-12A</a></th><td>Multiple associative mappings</td><td>VI, VII</td></tr>
<tr><th scope="row"><a href="https://github.com/protimroy/alopex_2026/blob/research/manifold-credit-synthesis-2026-12-11/research/consequence_driven_variation/VRA13A_report.md">VRA-13A</a></th><td>Association conflict</td><td>VII</td></tr>
<tr><th scope="row"><a href="https://github.com/protimroy/alopex_2026/blob/research/manifold-credit-synthesis-2026-12-11/research/consequence_driven_variation/VRA14A_report.md">VRA-14A</a></th><td>Intrinsic functional sensitivity</td><td>VIII</td></tr>
<tr><th scope="row"><a href="https://github.com/protimroy/alopex_2026/blob/research/manifold-credit-synthesis-2026-12-11/research/consequence_driven_variation/VRA15A_report.md">VRA-15A</a></th><td>Movement-conditioned sensitivity</td><td>VIII</td></tr>
<tr><th scope="row"><a href="https://github.com/protimroy/alopex_2026/blob/research/manifold-credit-synthesis-2026-12-11/research/consequence_driven_variation/VRA16A_report.md">VRA-16A</a></th><td>Objective-switch diagnostic</td><td>VIII</td></tr>
<tr><th scope="row"><a href="https://github.com/protimroy/alopex_2026/blob/research/manifold-credit-synthesis-2026-12-11/research/consequence_driven_variation/VRA17A_report.md">VRA-17A</a></th><td>Common-optimizer remapping</td><td>VIII</td></tr>
</tbody></table>
</div>

Earlier ALOPEX and activation-space evidence is preserved at <a href="/pro-log/alopex-partial-negative-result/">Chapter II</a> and <a href="/pro-log/activation-space-alopex/">Chapter III</a>; the frozen NMA v1 specification and separate Transformer diagnostic remain in <a href="/pro-log/neural-manifold-alopex-v1/">Chapter IV</a>. The imported historical article includes its own extended mathematical appendix and evidence snapshot. Different cohorts must not be combined into one performance leaderboard.


## Supplemental scaling audit

The historical Chapter II reader is retained intact. The later verifier-gated and directional-credit investigations below supplement its original evidence snapshot.

For a fixed nonzero gradient $g\in\mathbb R^d$ and a vector of independent, equiprobable signs $s$, the directional cosine $c=g^\top s/(\|g\|\sqrt d)$ has mean zero and second moment $1/d$. Thus its RMS magnitude is $1/\sqrt d$, approximately 0.886% at $d=12{,}730$. This is an isotropic random-direction reference, not a bound on adaptive, structured or gradient-conditioned directions. A better directional cosine alone is not a sufficient condition for a better finite step: for quadratic objectives the first-order work and directional curvature both enter the exact loss change (see <a href="/pro-log/alopex-consequence-driven-dynamics/">Chapter V</a>). A scalar consequence does not identify the separate coordinate derivatives.

<div class="scientific-table-scroll" role="region" aria-label="ALOPEX-U null gate" tabindex="0" style="overflow-x:auto">
<table class="scientific-data-table" style="font-variant-numeric:tabular-nums">
<caption>ALOPEX-U frozen Phase B null gate (December 2, 2026)</caption>
<thead><tr><th scope="col">Criterion</th><th scope="col">Observed</th><th scope="col">Decision</th></tr></thead>
<tbody>
<tr><th scope="row">Fresh U probe events</th><td>75 across five seeds</td><td>Pass</td></tr>
<tr><th scope="row">Accepted corrections</th><td>0/75</td><td>Pass</td></tr>
<tr><th scope="row">Frozen example-based compute proxy</th><td>480 PE per run</td><td>Pass</td></tr>
<tr><th scope="row">Median relative loss degradation ≤1%</th><td>51.421687%</td><td>Fail; archive</td></tr>
</tbody></table>
</div>

The known-gradient arm executed 240 base steps, versus 120 base steps in the probe/verification arm. All five reported equal-step losses matched exactly, and the U coefficients and applied corrections were zero. This supports the fixed overhead explanation, not a general impossibility result about recovering hidden gradients. PE is the protocol's example-based proxy, not a wall-time or FLOP equivalence. The archived stop record transcribes the workstation audit; raw Parquet files and execution logs were not independently inspected. No later regimes or v0.1 release were authorized by that gate.

<a href="https://github.com/protimroy/alopex_2026/blob/c76e64026d22565538d7930144b77e394d675ee6/alopex-u/docs/STOP_DECISION_2026-12-02.md">Frozen stop decision and paired endpoints</a> · <a href="https://github.com/protimroy/alopex_2026/blob/c76e64026d22565538d7930144b77e394d675ee6/alopex-u/docs/triage_diagnostic_predictions_2026-12-01.md">Predeclared directional-estimation predictions and scope</a>.

## Source records and reproducibility

- [VRA_PHASE_I_SYNTHESIS](https://github.com/protimroy/alopex_2026/blob/research/manifold-credit-synthesis-2026-12-11/research/consequence_driven_variation/VRA_PHASE_I_SYNTHESIS.md) · [VRA_PHASE_II_SYNTHESIS](https://github.com/protimroy/alopex_2026/blob/research/manifold-credit-synthesis-2026-12-11/research/consequence_driven_variation/VRA_PHASE_II_SYNTHESIS.md) · [VRA_PHASE_III_SYNTHESIS](https://github.com/protimroy/alopex_2026/blob/research/manifold-credit-synthesis-2026-12-11/research/consequence_driven_variation/VRA_PHASE_III_SYNTHESIS.md).
- [Full consequence-driven variation report directory](https://github.com/protimroy/alopex_2026/tree/research/manifold-credit-synthesis-2026-12-11/research/consequence_driven_variation/).
- [Research repository](https://github.com/protimroy/alopex_2026) and [historical reader source](https://github.com/protimroy/alopex_article).
- [MSc thesis](https://hdl.handle.net/10214/27818), [Bia 2001 abstract](https://pubmed.ncbi.nlm.nih.gov/11852435/), [Haykin et al. 2004](https://doi.org/10.1109/TSP.2004.831067), [OUA](https://pmc.ncbi.nlm.nih.gov/articles/PMC11675197/).

The historical Bia full recurrence has not been verified. Raw experimental archives and independent environment reproduction are not all publicly available. Do not equate the public reports with a complete reproducibility package. Frozen MLP RC1 and later NMA variants are separate mechanisms. This registry is a navigation and provenance aid, not a claim of complete historical coverage.

## Editorial provenance

December 14, 2026: nine-chapter consolidation. Preserve existing historical reader and article routes. New prose synthesizes recorded results and does not alter underlying experiments.
