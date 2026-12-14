---
slug: /alopex-formation-of-computation
title: "VI — Formation of Neural Computation"
description: "Nonlinear feature formation, co-evolution and controls for generic stochastic motion."
date: 2026-12-14
canonical_url: "https://www.protimroy.com/pro-log/alopex-formation-of-computation/"
allow_html: true
options_toc: true
template: article.html
---

<nav class="research-thread-nav" aria-label="ALOPEX research series">
<a href="/pro-log/alopex-thread/">ALOPEX research thread</a> · <a href="/pro-log/alopex-evidence/">Evidence and technical appendix</a>
<span class="research-thread-meta">Chapter VI of IX · December 14, 2026</span>
</nav>

## Can consequence feedback form nonlinear computation?

The central test is whether an intact scalar-feedback process constructs a task-relevant mapping, not whether it beats gradient-based learning. VRA-08A, 10A and 11A used a 17-parameter 2–4–1 tanh MLP on the full XOR table; VRA-12A extended this to a 52-parameter 3–6–4 MLP with eight bipolar keys and four values. The latter keys share labels in antipodal pairs. All inputs are observed during learning, so these are acquisition tests, not generalization or capacity benchmarks.

## Controls

For the XOR experiments, compare intact feedback with independent signs, blockwise permutations or rotations of archived normalized scores, gradient-sign-biased movement, and full-batch SGD. Offline score schedules preserve blockwise marginals but not the full joint temporal law; gradient-biased controls have additional derivative information. Neither is a deployable equal-cost comparator.

<div class="scientific-table-scroll" role="region" aria-label="Acquisition at cross-entropy ≤ 0.1 (seed counts)" tabindex="0" style="overflow-x:auto">
<table class="scientific-data-table" style="font-variant-numeric:tabular-nums">
<caption>Acquisition at cross-entropy ≤ 0.1 (seed counts)</caption>
<thead><tr><th scope="col">Cohort</th><th scope="col" style="text-align:right">Intact</th><th scope="col" style="text-align:right">Rotated / permuted</th><th scope="col" style="text-align:right">IID</th><th scope="col" style="text-align:right">SGD</th></tr></thead>
<tbody>
<tr><th scope="row">VRA-08A XOR (24)</th><td style="text-align:right;white-space:nowrap">24/24</td><td style="text-align:right;white-space:nowrap">0/24</td><td style="text-align:right;white-space:nowrap">0/24</td><td style="text-align:right;white-space:nowrap">24/24</td></tr>
<tr><th scope="row">VRA-11A XOR (24)</th><td style="text-align:right;white-space:nowrap">24/24</td><td style="text-align:right;white-space:nowrap">0/24</td><td style="text-align:right;white-space:nowrap">0/24</td><td style="text-align:right;white-space:nowrap">24/24</td></tr>
<tr><th scope="row">VRA-12A multi-key (16)</th><td style="text-align:right;white-space:nowrap">16/16</td><td style="text-align:right;white-space:nowrap">0/16</td><td style="text-align:right;white-space:nowrap">0/16</td><td style="text-align:right;white-space:nowrap">16/16</td></tr>
</tbody></table>
</div>

In VRA-12A intact and rotated controls had the same median mean absolute persistence (0.446363) and similar lag-one movement cosine (0.062949 vs 0.063747), yet only intact feedback learned. Thus the alignment of feedback with experienced movement matters beyond aggregate persistence.

## Feature and readout co-evolution

On XOR, write the parity coefficient of the logit as $c=a^\top k$, where $k$ contains hidden-feature parity coefficients and $a$ is the readout. The finite midpoint identity is
$$
\Delta c=\bar a^\top\Delta k+\bar k^\top\Delta a.
$$
It is exact but coordinate dependent, descriptive rather than causal allocation. At matched BCE 0.1 in VRA-10A, median net feature contributions were 2.037 intact vs 1.936 SGD; readout contributions 2.703 vs 2.698. Intact cumulative feature path/net ratio was 3.954 versus 1 for SGD. From identical early states after 300 additional steps, median BCE was 0.126 intact, 0.247 head-only, 0.332 hidden-only, 0.618 disrupted-feedback, 0.499 frozen. Changing both blocks was useful in these forks, not universally necessary or unique to ALOPEX.

## Is feature turnover special?

<div class="scientific-table-scroll" role="region" aria-label="Matched-loss feature turnover (median per seed)" tabindex="0" style="overflow-x:auto">
<table class="scientific-data-table" style="font-variant-numeric:tabular-nums">
<caption>Matched-loss feature turnover (median per seed)</caption>
<thead><tr><th scope="col">Cohort</th><th scope="col">Measure</th><th scope="col" style="text-align:right">Intact</th><th scope="col" style="text-align:right">Stochastic gradient signs</th><th scope="col" style="text-align:right">SGD</th></tr></thead>
<tbody>
<tr><th scope="row">VRA-11A XOR</th><td>Hidden sign flips per 100 updates</td><td style="text-align:right;white-space:nowrap">13.75</td><td style="text-align:right;white-space:nowrap">9.34</td><td style="text-align:right;white-space:nowrap">0.96</td></tr>
<tr><th scope="row">VRA-12A multi-key</th><td>Hidden sign flips per 100 updates</td><td style="text-align:right;white-space:nowrap">24.98</td><td style="text-align:right;white-space:nowrap">25.50</td><td style="text-align:right;white-space:nowrap">2.83</td></tr>
<tr><th scope="row">VRA-12A multi-key</th><td>Feature path/net ratio</td><td style="text-align:right;white-space:nowrap">6.30</td><td style="text-align:right;white-space:nowrap">1.23</td><td style="text-align:right;white-space:nowrap">1.00</td></tr>
</tbody></table>
</div>

Intact feedback traversed a more nonmonotonic formation path than SGD, but turnover per update was comparable to the stochastic-gradient control on the multi-key task. VRA-08A found both intact and SGD networks ended with 92 of 96 hidden units exhibiting a 3:1 sign pattern; neither contained a single-unit XOR sign pattern. Shared motifs are consistent with task and architecture, not an exclusive feature type. Comparing at matched loss does not match path length or training time.

## Evidence boundaries

The nonlinear mappings form under intact consequence feedback, and disrupted controls fail in these settings. This establishes mechanism-specific feedback alignment relative to those controls, not a universal property of stochastic dynamics. No observed feature motif establishes better storage, generalization, or future adaptability. [VRA08A](https://github.com/protimroy/alopex_2026/blob/research/manifold-credit-synthesis-2026-12-11/research/consequence_driven_variation/VRA08A_report.md) · [VRA10A](https://github.com/protimroy/alopex_2026/blob/research/manifold-credit-synthesis-2026-12-11/research/consequence_driven_variation/VRA10A_report.md) · [VRA11A](https://github.com/protimroy/alopex_2026/blob/research/manifold-credit-synthesis-2026-12-11/research/consequence_driven_variation/VRA11A_report.md) · [VRA12A](https://github.com/protimroy/alopex_2026/blob/research/manifold-credit-synthesis-2026-12-11/research/consequence_driven_variation/VRA12A_report.md) · [VRA_PHASE_II_SYNTHESIS](https://github.com/protimroy/alopex_2026/blob/research/manifold-credit-synthesis-2026-12-11/research/consequence_driven_variation/VRA_PHASE_II_SYNTHESIS.md).
## Continue reading

Previous: <a href="/pro-log/alopex-consequence-driven-dynamics/">V — Consequence-Driven Dynamics</a>.

Next: <a href="/pro-log/alopex-associative-interference/">VII — Associative Interference</a>.

<a href="/pro-log/alopex-thread/">Complete research thread</a> · <a href="/pro-log/alopex-evidence/">Evidence and technical appendix</a>.
