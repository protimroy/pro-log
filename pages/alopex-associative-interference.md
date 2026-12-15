---
slug: /alopex-associative-interference
title: "VII — Associative Interference"
description: "Aggregate improvement, association-specific conflict and the limits of recovery claims."
date: 2026-12-14
canonical_url: "https://www.protimroy.com/pro-log/alopex-associative-interference/"
allow_html: true
options_toc: true
template: article.html
---

<nav class="research-thread-nav" aria-label="ALOPEX research series">
<a href="/pro-log/alopex-thread/">ALOPEX research thread</a> · <a href="/pro-log/alopex-evidence/">Evidence and technical appendix</a>
<span class="research-thread-meta">Chapter VII of IX · December 14, 2026</span>
</nav>

<aside class="research-audit-erratum" aria-label="December 15 research audit"><p><strong>Technical erratum — December 15, 2026.</strong> Aggregate harm and storage/accessibility are distinct. The T-maze final gate failed even though every frozen-GRU seed reached over 99% peak deterministic accuracy with some linear-head arm (99.80%, 99.61%, 99.32%). At tiny margins, balanced expected probability is first-order insensitive to a common logit offset; drift is consistent with the observed dense/argmax divergence, not a proven unique cause. SPSA used one eighth of ARS/BIA episode budgets. These are objective-alignment and comparison limitations, not evidence of absent stored representations. <a href="https://github.com/protimroy/alopex_2026/blob/5a2780df1ff2398fec5a274b68dd6e0835d37ccc/docs/AUDIT_ERRATA_2026-12-15.md">Source-level audit and evidence index</a>. <strong>Final archival review: PASS.</strong> A subsequent local re-audit of research commit <a href="https://github.com/protimroy/alopex_2026/commit/5a2780df1ff2398fec5a274b68dd6e0835d37ccc">5a2780d</a> reported all four residual corrections resolved, both repaired notebooks passing Python AST checks with no stale outputs, and historical files unchanged. This closes the documentation and source-integrity audit, not empirical validation of the repairs. <a href="/pro-log/alopex-evidence/#final-archival-audit">Verification scope</a>.</p></aside>



## Abstract

An update can improve mean loss while harming particular associations; a memory write can preserve every stored vector while degrading retrieval at nearby queries. These are distinct forms of interference. In the recovered sign-rule study, intact feedback harmed a median 44.35% of keys at globally improving steps, and same-state interventions show that previous harm can be compounded. In independent constructed-memory experiments, Gram-matrix correction improves noisy-query retrieval and exact projected writes preserve anchor outputs while lowering old-query accuracy. The evidence is consistent with established observation and projection geometry, not a new forgetting or repair mechanism.

## Introduction

Interference is often used for several different phenomena. Here we separate conflict in an objective's per-association changes, interference between overlapping feature keys, and off-anchor changes to a stored mapping. An aggregate loss can hide the first even with exact measurements; exact vector retention can coexist with the third. Neither is automatically catastrophic forgetting.

## Mathematical framework

The objective-level analysis uses the recovered conditional sign law of Chapter V. The memory-side analysis fixes a gated feature map and treats value storage as a linear readout problem. We use the first-order loss change to define local conflict; finite loss changes and query accuracy are separate measurements.

### The scientific question

Can a globally improving movement reinforce an individually harmful change? Let $L=n^{-1}\sum_i\ell_i$ with per-association losses $\ell_i$. The conditional first-order next work is

<span class="cnd-equation-number" id="eq-vii-1">Equation (VII.1)</span>

$$
\mathbb E[\Delta\ell_i^{(1)}\mid\mathcal H]=
\delta m\nabla\ell_i(w)^\top x.
$$

After a globally successful prior movement, $m\gt 0$. This reinforces its directional effects, including positive derivatives on some associations. Zero-sum changes across associations are invisible in the mean difference on that step. This is not a claim that every improving update harms a key, or that scalar feedback cannot learn the aggregate objective.

### Why harm need not repeat

A previously harmed key is identified by a finite difference. Equation (VII.1) uses a derivative at the end of that move. For a step $\delta x$ ending at $w_t$, Taylor expansion backwards with bounded third derivatives gives

<span class="cnd-equation-number" id="eq-vii-1a">Equation (VII.1a)</span>

$$
\begin{aligned}
\ell_i(w_t)-\ell_i(w_{t-1})
&=\delta\nabla\ell_i(w_t)^\top x\\
&\quad-\tfrac12\delta^2 x^\top H_i(w_t)x\\
&\quad+O(\delta^3\|x\|^3).
\end{aligned}
$$

Here $H_i$ is the individual loss Hessian. A positive preceding difference need not imply a positive endpoint slope. The [VRA-13A analysis](https://github.com/protimroy/alopex_2026/blob/173a98e262485944a932dc203865e42ffa654242/research/consequence_driven_variation/replay/vra13.py) records both signs. The 99.77% agreement below is an empirical frequency. The expansion shows a possible source of disagreement without attributing the exceptions to a particular term. The realized next move adds another source of variation because its signs are sampled.

### What information is missing?

At fixed state, if $G$ stacks association gradients, and $a$ is a fixed aggregation vector, arbitrarily many directional measurements identify at most $a^\top G$ in the linearized model. Adding any $Z$ with $a^\top Z=0$ leaves the observations unchanged. This is ordinary inverse-problem geometry, not a new identifiability theorem. Known component losses or structured exposures can change the information available. Gradient-conflict methods already study related interference ([PCGrad](https://arxiv.org/abs/2001.06782)).

## Study A — Association conflict during acquisition

VRA-12A and VRA-13A compare intact feedback to rotated and IID histories and a derivative-informed stochastic sign control. The latter is an information-rich control, not an equal-access method.

### Acquisition conflicts

In VRA-12A, all intact, stochastic-gradient-sign and SGD runs reached CE 0.1 (16 paired seeds). At globally improving steps before matched competence, the median seed-level mean fraction of keys harmed was 44.35%, 34.62%, and 3.37%, respectively. The stochastic-gradient comparator also shows interference; the learning schedules and trajectory lengths differ.

### Same-state intervention

VRA-13A replayed the 16 intact trajectories exactly and selected 12,539 preceding globally improving events with at least one harmed association. On 634 sampled shared states, 64 common random draws were evaluated for each of four arms (162,304 finite candidates). These are nested observations, not independent training runs.

<div class="scientific-table-scroll" role="region" aria-label="Median seed-level finite next-step loss changes" tabindex="0" style="overflow-x:auto">
<table class="scientific-data-table" style="font-variant-numeric:tabular-nums">
<caption>Table VII.1. Median seed-level finite next-step loss changes</caption>
<thead><tr><th scope="col">Feedback</th><th scope="col" style="text-align:right">Aggregate</th><th scope="col" style="text-align:right">Previously harmed keys</th><th scope="col" style="text-align:right">Previously helped keys</th></tr></thead>
<tbody>
<tr><th scope="row">Intact</th><td style="text-align:right;white-space:nowrap">−0.000699</td><td style="text-align:right;white-space:nowrap">+0.009365</td><td style="text-align:right;white-space:nowrap">−0.008374</td></tr>
<tr><th scope="row">Rotated score</th><td style="text-align:right;white-space:nowrap">+0.000837</td><td style="text-align:right;white-space:nowrap">+0.003397</td><td style="text-align:right;white-space:nowrap">−0.001902</td></tr>
<tr><th scope="row">IID</th><td style="text-align:right;white-space:nowrap">+0.001025</td><td style="text-align:right;white-space:nowrap">+0.000958</td><td style="text-align:right;white-space:nowrap">+0.001189</td></tr>
<tr><th scope="row">Stochastic gradient signs</th><td style="text-align:right;white-space:nowrap">−0.009787</td><td style="text-align:right;white-space:nowrap">−0.007691</td><td style="text-align:right;white-space:nowrap">−0.010979</td></tr>
</tbody></table>
</div>

For intact feedback, a median 99.77% of previously harmed occurrences had positive conditional expected **first-order** next work; realized next harm occurred for a median 65.86% of such occurrences. The first statistic is not a probability of finite harm. Intact harmed-group work exceeded IID and rotated controls in all 16 seed comparisons, while its aggregate work was lower than IID. Gradient-directed movement uses additional derivative information.

### Which observations count as evidence of harm?

The acquisition and replay studies use different denominators. In [VRA-12A](https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/consequence_driven_variation/VRA12A_report.md), the 44.35% figure counts the share of all eight keys whose cross-entropy rose on a globally improving step. In [VRA-13A](https://github.com/protimroy/alopex_2026/blob/173a98e262485944a932dc203865e42ffa654242/research/consequence_driven_variation/VRA13A_report.md), the question is conditional. Given that a specific key just got worse, what happens to that key next?

We selected mean-improving steps before the first crossing of cross-entropy 0.1 and required at least one key to worsen by more than one trillionth. The 12,539 selected steps contain 44,455 harmed and 55,857 helped key occurrences. A single key can appear repeatedly. For the intervention, we kept eligible states whose update number was divisible by 20 and reused each random draw across feedback rules. This pairing holds the current network fixed while changing the rule that selects its next move.

Three quantities answer different questions. The sign of expected first-order work describes local direction. The observed next loss includes both the sampled signs and curvature. The 64-draw comparison estimates the average effect of changing the feedback at a shared state. For intact feedback, the median estimated global first-order work over the sampled states was −0.001766, compared with a finite loss change of −0.000699. The difference includes Monte Carlo error. Following each alternative for many steps would also change the states it visits.

### What about recovery?

The fraction of previously harmed occurrences at or below their pre-harm loss at horizons 1, 10 and 50 was 17.67%, 40.57%, and 56.24% (median seed summaries). Eligible sets change with horizon; these are endpoints, not first-recovery times. Ordinary progress and regression to the mean are not separated. There is no evidence here for an explicit repair or memory coordination mechanism.

## Study B — Storage geometry and neighborhood interference

The AND studies hold the feature map and query distributions fixed; they introduce no ALOPEX dynamics. Their controls distinguish retrieval at stored keys from retrieval under angular displacement. Exact output fidelity is stronger than correct classification at those keys.

### AND-02 and AND-03 — Memory geometry and exact retention

The independent AND experiments distinguish consequence-level interference from memory-side retrieval geometry. In AND-02, 64 random unit key/value pairs in dimension 32 use 512 frozen gated quadratic features. Let $F$ contain feature rows, $V$ value rows, $S=FF^\top$, and $c=\operatorname{tr}(S)/64$. For readout matrix $W$ (features by values), compare

<span class="cnd-equation-number" id="eq-vii-2">Equation (VII.2)</span>

$$
\begin{aligned}
W_H&=F^\top V/c,\\
W_R&=F^\top(S+0.1cI)^{-1}V,\\
W_L&=F^\top S^{-1}V.
\end{aligned}
$$

All 1,024 exact keys are classified correctly by all three rules, but clean relative value residuals are 0.564857, 0.128107 and approximately $2\times10^{-15}$. Exact classification is not exact vector storage. At full row rank, gradient descent from zero on $\|FW-V\|_F^2/2$ gives

<span class="cnd-equation-number" id="eq-vii-3">Equation (VII.3)</span>

$$
FW_t=[I-(I-\eta S)^t]V
$$

for step size $0\lt \eta\lt 2/\lambda_{\max}(S)$. The first step is proportional to the Hebbian construction and the limit is minimum-norm regression. Gram inversion removes key cross-talk; ridge regularization shrinks low-eigenvalue modes. This is established spectral filtering.

<figure class="scientific-figure cnd-figure" data-cnd-figure="and02-angle">
<div class="cnd-chart-scroll" tabindex="0" role="region" aria-label="AND-02 · Retrieval versus angular displacement; complete chart">
<svg viewBox="0 0 370 270" role="img" aria-label="AND-02 · Retrieval versus angular displacement; Hebbian, Ridge, Least squares; Accuracy (%) from 0 to 100" xmlns="http://www.w3.org/2000/svg" style="display:block;width:100%;max-width:500px;height:auto;color:inherit"><g font-family="inherit" font-size="13.5" fill="currentColor"><path d="M54 215H352" stroke="currentColor" opacity="0.5" fill="none"/><text x="46" y="219" text-anchor="end">0</text><path d="M54 166.25H352" stroke="currentColor" opacity="0.16" fill="none"/><text x="46" y="170.25" text-anchor="end">25</text><path d="M54 117.5H352" stroke="currentColor" opacity="0.16" fill="none"/><text x="46" y="121.5" text-anchor="end">50</text><path d="M54 68.75H352" stroke="currentColor" opacity="0.16" fill="none"/><text x="46" y="72.75" text-anchor="end">75</text><path d="M54 20H352" stroke="currentColor" opacity="0.16" fill="none"/><text x="46" y="24" text-anchor="end">100</text><path d="M54 20V215H352" stroke="currentColor" fill="none"/><text x="54" y="234" text-anchor="middle">0</text><text x="128.5" y="234" text-anchor="middle">0.25</text><text x="203" y="234" text-anchor="middle">0.5</text><text x="277.5" y="234" text-anchor="middle">0.75</text><text x="352" y="234" text-anchor="middle">1</text><polyline points="54,20 128.5,20 203,20.381 277.5,31.854 352,128.402" fill="none" stroke="var(--site-data-positive,currentColor)" stroke-width="2.1"/><circle cx="54" cy="20" r="2.7" fill="var(--site-data-positive,currentColor)" data-value="100"><title>Hebbian: 0, 100</title></circle><circle cx="128.5" cy="20" r="2.7" fill="var(--site-data-positive,currentColor)" data-value="100"><title>Hebbian: 0.25, 100</title></circle><circle cx="203" cy="20.381" r="2.7" fill="var(--site-data-positive,currentColor)" data-value="99.8047"><title>Hebbian: 0.5, 99.8047</title></circle><circle cx="277.5" cy="31.854" r="2.7" fill="var(--site-data-positive,currentColor)" data-value="93.9209"><title>Hebbian: 0.75, 93.9209</title></circle><circle cx="352" cy="128.402" r="2.7" fill="var(--site-data-positive,currentColor)" data-value="44.4092"><title>Hebbian: 1, 44.4092</title></circle><polyline points="54,20 128.5,20 203,20 277.5,22.618 352,119.357" fill="none" stroke="var(--site-data-negative,currentColor)" stroke-width="2.1" stroke-dasharray="6 4"/><circle cx="54" cy="20" r="2.7" fill="var(--site-data-negative,currentColor)" data-value="100"><title>Ridge: 0, 100</title></circle><circle cx="128.5" cy="20" r="2.7" fill="var(--site-data-negative,currentColor)" data-value="100"><title>Ridge: 0.25, 100</title></circle><circle cx="203" cy="20" r="2.7" fill="var(--site-data-negative,currentColor)" data-value="100"><title>Ridge: 0.5, 100</title></circle><circle cx="277.5" cy="22.618" r="2.7" fill="var(--site-data-negative,currentColor)" data-value="98.6572"><title>Ridge: 0.75, 98.6572</title></circle><circle cx="352" cy="119.357" r="2.7" fill="var(--site-data-negative,currentColor)" data-value="49.0479"><title>Ridge: 1, 49.0479</title></circle><polyline points="54,20 128.5,20 203,20 277.5,22.999 352,121.832" fill="none" stroke="currentColor" stroke-width="2.1" stroke-dasharray="2 4"/><circle cx="54" cy="20" r="2.7" fill="currentColor" data-value="100"><title>Least squares: 0, 100</title></circle><circle cx="128.5" cy="20" r="2.7" fill="currentColor" data-value="100"><title>Least squares: 0.25, 100</title></circle><circle cx="203" cy="20" r="2.7" fill="currentColor" data-value="100"><title>Least squares: 0.5, 100</title></circle><circle cx="277.5" cy="22.999" r="2.7" fill="currentColor" data-value="98.4619"><title>Least squares: 0.75, 98.4619</title></circle><circle cx="352" cy="121.832" r="2.7" fill="currentColor" data-value="47.7783"><title>Least squares: 1, 47.7783</title></circle><text x="203" y="260" text-anchor="middle">Query angle (radians)</text><text transform="translate(13 117.5) rotate(-90)" text-anchor="middle">Accuracy (%)</text></g></svg>
</div><div class="cnd-legend"><span><span class="cnd-legend-key" style="border-top:solid 3px var(--site-data-positive,currentColor)" aria-hidden="true"></span>Hebbian</span><span><span class="cnd-legend-key" style="border-top:dashed 3px var(--site-data-negative,currentColor)" aria-hidden="true"></span>Ridge</span><span><span class="cnd-legend-key" style="border-top:dotted 3px currentColor" aria-hidden="true"></span>Least squares</span></div><figcaption><span class="figure-label">Figure VII.1. AND-02 · Retrieval versus angular displacement</span><span class="figure-explanation">16 fresh seeds; common query set and cosine decoder. Seed medians at recorded angles. Construction uses different access to the full association set.</span><span class="figure-source"><a href="https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/associative_neural_dynamics/AND02_report.md">Source record</a></span></figcaption></figure>

<div class="scientific-table-scroll" role="region" aria-label="AND-02 — Primary angle 0.75 rad" tabindex="0" style="overflow-x:auto">
<table class="scientific-data-table" style="font-variant-numeric:tabular-nums">
<caption>Table VII.2. AND-02 — Primary angle 0.75 rad</caption>
<thead><tr><th scope="col">Readout</th><th scope="col" style="text-align:right">Accuracy (%)</th><th scope="col" style="text-align:right">Cosine margin</th><th scope="col">Clean relative residual</th></tr></thead>
<tbody>
<tr><th scope="row">Hebbian</th><td style="text-align:right;white-space:nowrap">93.92</td><td style="text-align:right;white-space:nowrap">0.237322</td><td>0.564857</td></tr>
<tr><th scope="row">Ridge</th><td style="text-align:right;white-space:nowrap">98.66</td><td style="text-align:right;white-space:nowrap">0.320710</td><td>0.128107</td></tr>
<tr><th scope="row">Least squares</th><td style="text-align:right;white-space:nowrap">98.46</td><td style="text-align:right;white-space:nowrap">0.315190</td><td>≈ 2e−15</td></tr>
</tbody></table>
</div>

Paired gains relative to Hebbian are +4.7607 pp ridge and +4.3701 pp least squares, positive in all 16 seeds. The quadratic feature map aliases $q$ and $-q$ exactly; contradictory antipodal values cannot be distinguished by any readout. These are fixed constructed features, not an MLP generalization theorem.

### AND-03 — Exact anchor preservation does not preserve query neighborhoods

Start with a minimum-norm memory on 64 keys and insert 16 independent associations. For existing feature rows $F$, define $P=I-F^+F$. Given new feature column $a$ and residual $r=v-W^\top a$, the exact protected write is

<span class="cnd-equation-number" id="eq-vii-4">Equation (VII.4)</span>

$$
\begin{aligned}
u&=Pa,\\
\Delta W&=ur^\top/\|u\|^2.
\end{aligned}
$$

If $u\ne0$, old exact outputs are unchanged and the new target is achieved. For another query feature $b$, the output change is $r(b^\top u)/\|u\|^2$. Exact keys have zero overlap with $u$, whereas imperfect queries need not. The recursive minimum-norm update equals batch minimum norm for independent feature rows; no novel algorithm is proposed.

<figure class="scientific-figure cnd-figure" data-cnd-figure="and03-sequential">
<div class="cnd-chart-scroll" tabindex="0" role="region" aria-label="AND-03 · Accessibility during exact sequential writes; complete chart">
<svg viewBox="0 0 370 270" role="img" aria-label="AND-03 · Accessibility during exact sequential writes; Old-only decoder, Expanded decoder; Accuracy (%) from 94 to 100" xmlns="http://www.w3.org/2000/svg" style="display:block;width:100%;max-width:500px;height:auto;color:inherit"><g font-family="inherit" font-size="13.5" fill="currentColor"><path d="M54 215H352" stroke="currentColor" opacity="0.16" fill="none"/><text x="46" y="219" text-anchor="end">94</text><path d="M54 182.5H352" stroke="currentColor" opacity="0.16" fill="none"/><text x="46" y="186.5" text-anchor="end">95</text><path d="M54 150H352" stroke="currentColor" opacity="0.16" fill="none"/><text x="46" y="154" text-anchor="end">96</text><path d="M54 117.5H352" stroke="currentColor" opacity="0.16" fill="none"/><text x="46" y="121.5" text-anchor="end">97</text><path d="M54 85H352" stroke="currentColor" opacity="0.16" fill="none"/><text x="46" y="89" text-anchor="end">98</text><path d="M54 52.5H352" stroke="currentColor" opacity="0.16" fill="none"/><text x="46" y="56.5" text-anchor="end">99</text><path d="M54 20H352" stroke="currentColor" opacity="0.16" fill="none"/><text x="46" y="24" text-anchor="end">100</text><path d="M54 20V215H352" stroke="currentColor" fill="none"/><text x="54" y="234" text-anchor="middle">0</text><text x="72.625" y="234" text-anchor="middle">1</text><text x="128.5" y="234" text-anchor="middle">4</text><text x="203" y="234" text-anchor="middle">8</text><text x="352" y="234" text-anchor="middle">16</text><polyline points="54,65.227 72.625,69.195 128.5,78.715 203,89.823 352,120.769" fill="none" stroke="var(--site-data-positive,currentColor)" stroke-width="2.1"/><circle cx="54" cy="65.227" r="2.7" fill="var(--site-data-positive,currentColor)" data-value="98.6084"><title>Old-only decoder: 0, 98.6084</title></circle><circle cx="72.625" cy="69.195" r="2.7" fill="var(--site-data-positive,currentColor)" data-value="98.4863"><title>Old-only decoder: 1, 98.4863</title></circle><circle cx="128.5" cy="78.715" r="2.7" fill="var(--site-data-positive,currentColor)" data-value="98.1934"><title>Old-only decoder: 4, 98.1934</title></circle><circle cx="203" cy="89.823" r="2.7" fill="var(--site-data-positive,currentColor)" data-value="97.8516"><title>Old-only decoder: 8, 97.8516</title></circle><circle cx="352" cy="120.769" r="2.7" fill="var(--site-data-positive,currentColor)" data-value="96.8994"><title>Old-only decoder: 16, 96.8994</title></circle><polyline points="54,65.227 72.625,69.988 128.5,81.097 203,98.553 352,137.432" fill="none" stroke="var(--site-data-negative,currentColor)" stroke-width="2.1" stroke-dasharray="6 4"/><circle cx="54" cy="65.227" r="2.7" fill="var(--site-data-negative,currentColor)" data-value="98.6084"><title>Expanded decoder: 0, 98.6084</title></circle><circle cx="72.625" cy="69.988" r="2.7" fill="var(--site-data-negative,currentColor)" data-value="98.4619"><title>Expanded decoder: 1, 98.4619</title></circle><circle cx="128.5" cy="81.097" r="2.7" fill="var(--site-data-negative,currentColor)" data-value="98.1201"><title>Expanded decoder: 4, 98.1201</title></circle><circle cx="203" cy="98.553" r="2.7" fill="var(--site-data-negative,currentColor)" data-value="97.583"><title>Expanded decoder: 8, 97.583</title></circle><circle cx="352" cy="137.432" r="2.7" fill="var(--site-data-negative,currentColor)" data-value="96.3867"><title>Expanded decoder: 16, 96.3867</title></circle><text x="203" y="260" text-anchor="middle">Number of new writes</text><text transform="translate(13 117.5) rotate(-90)" text-anchor="middle">Accuracy (%)</text></g></svg>
</div><div class="cnd-legend"><span><span class="cnd-legend-key" style="border-top:solid 3px var(--site-data-positive,currentColor)" aria-hidden="true"></span>Old-only decoder</span><span><span class="cnd-legend-key" style="border-top:dashed 3px var(--site-data-negative,currentColor)" aria-hidden="true"></span>Expanded decoder</span></div><figcaption><span class="figure-label">Figure VII.2. AND-03 · Accessibility during exact sequential writes</span><span class="figure-explanation">Seed medians; 16 fresh seeds and fixed 0.75-rad queries per old key. The old-only decoder controls added distractors. Focused vertical scale: 94–100%; exact values below.</span><span class="figure-source"><a href="https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/associative_neural_dynamics/AND03_report.md">Source record</a></span></figcaption></figure>

<div class="scientific-table-scroll" role="region" aria-label="AND-03 — Median query accuracy (%)" tabindex="0" style="overflow-x:auto">
<table class="scientific-data-table" style="font-variant-numeric:tabular-nums">
<caption>Table VII.3. AND-03 — Median query accuracy (%)</caption>
<thead><tr><th scope="col">New writes</th><th scope="col" style="text-align:right">Old-only</th><th scope="col" style="text-align:right">Expanded</th></tr></thead>
<tbody>
<tr><th scope="row">0</th><td style="text-align:right;white-space:nowrap">98.608</td><td style="text-align:right;white-space:nowrap">98.608</td></tr>
<tr><th scope="row">1</th><td style="text-align:right;white-space:nowrap">98.486</td><td style="text-align:right;white-space:nowrap">98.462</td></tr>
<tr><th scope="row">4</th><td style="text-align:right;white-space:nowrap">98.193</td><td style="text-align:right;white-space:nowrap">98.120</td></tr>
<tr><th scope="row">8</th><td style="text-align:right;white-space:nowrap">97.852</td><td style="text-align:right;white-space:nowrap">97.583</td></tr>
<tr><th scope="row">16</th><td style="text-align:right;white-space:nowrap">96.899</td><td style="text-align:right;white-space:nowrap">96.387</td></tr>
</tbody></table>
</div>

All 256 new writes achieved exact targets and preserved prior anchor outputs (maximum prior error $1.166\times10^{-15}$). The paired median old-only decline after 16 writes is −1.6602 pp (descriptive interval −1.8555 to −1.5137 pp), negative in all seeds. Some queries improve; the 452 old keys with lower sampled accuracy, 59 higher and 513 unchanged show heterogeneity. The effect is off-anchor interference under exact storage, not erasure of stored values. It is explained by established projection geometry.

### Tracking the same old queries through sixteen writes

AND-03 used 16 independent memories and held 32 perturbed queries per original key fixed across five checkpoints. Each memory began with 64 keys. At each checkpoint the primary decoder compared predictions with just the 64 original values. A second decoder also admitted the newly written values. This design tests whether extra competitors alone can explain an apparent loss of access.

With the original decoder, all 16 memories lost accuracy after the final write. The paired median change was −1.66 percentage points, with a descriptive 95% bootstrap interval of −1.86 to −1.51 points across seeds. Across the 1,024 original keys, 452 lost accuracy on their sampled queries, 59 gained and 513 stayed level. The mean direction of change therefore conceals individual gains as well as many ties. [Sequential-write record](https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/associative_neural_dynamics/AND03_report.md)

Two numerical checks constrain the explanation. Previously written outputs changed by at most 1.17 × 10⁻¹⁵ in absolute error, and the recursive solution agreed with a batch minimum-norm fit to within 2.43 × 10⁻¹⁷ in the weights. Drift at neighboring queries remained even with the original decoder. It follows directly from their overlap with the new write direction in Equation (VII.4).

## Discussion

The two studies have a useful structural analogy: an aggregate statistic does not uniquely specify its components, and a set of anchor constraints does not uniquely specify the surrounding function. The first ambiguity is about observation; the second is about functional constraints. They must not be conflated. The exact projected-write formula predicts off-anchor drift from the overlap with the new residual direction, while the conditional sign law predicts only expected first-order work. Neither establishes a memory-repair policy.

## Limitations

The bounded empirical finding is that intact global feedback can compound local harm while improving the mean. It is not forgetting, capacity, or evidence of a beneficial interference mechanism. Recovery horizons use different eligible event sets, and ordinary progress is not separated from regression to the mean. The AND feature map is fixed and aliases antipodal inputs; its synthetic random keys are not a pretrained language-model memory. Seed comparisons are descriptive and observations within a seed are nested.

## Conclusion

Global improvement is compatible with local harm, and exact anchor retention is compatible with reduced accessibility. These findings justify measuring individual losses and query neighborhoods rather than interpreting mean loss or exact-key accuracy as sufficient evidence of memory health. Conventional inverse and projection methods account for the demonstrated effects.

## References and reproducibility

[VRA12A](https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/consequence_driven_variation/VRA12A_report.md) · [VRA13A](https://github.com/protimroy/alopex_2026/blob/173a98e262485944a932dc203865e42ffa654242/research/consequence_driven_variation/VRA13A_report.md).

Source records: <a href="https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/associative_neural_dynamics/AND02_report.md">AND02</a> · <a href="https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/associative_neural_dynamics/AND03_report.md">AND03</a>.

Related work: <a href="https://arxiv.org/abs/2001.06782">PCGrad</a>; <a href="https://doi.org/10.1103/PhysRevA.34.4217">Personnaz et al., projection associative memory</a>; <a href="https://epubs.siam.org/doi/10.1137/S0895479801388194">recursive pseudoinverse</a>. <a href="/pro-log/alopex-evidence/">Evidence and technical appendix</a>.

## Continue reading

Previous: <a href="/pro-log/alopex-formation-of-computation/">VI — Formation of Neural Computation</a>.

Next: <a href="/pro-log/alopex-stability-adaptability/">VIII — Stability and Adaptability</a>.

<a href="/pro-log/alopex-thread/">Complete research thread</a> · <a href="/pro-log/alopex-evidence/">Evidence and technical appendix</a>.
