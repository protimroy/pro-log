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

## The scientific question

Can a globally improving movement reinforce an individually harmful change? Let $L=n^{-1}\sum_i\ell_i$ with per-association losses $\ell_i$. The conditional first-order next work is
$$
\mathbb E[\Delta\ell_i^{(1)}\mid\mathcal H]=
\delta m\nabla\ell_i(w)^\top x.
$$
After a globally successful prior movement, $m>0$. This reinforces its directional effects, including positive derivatives on some associations. Zero-sum changes across associations are invisible in the mean difference on that step. This is not a claim that every improving update harms a key, or that scalar feedback cannot learn the aggregate objective.

## Acquisition conflicts

In VRA-12A, all intact, stochastic-gradient-sign and SGD runs reached CE 0.1 (16 paired seeds). At globally improving steps before matched competence, the median seed-level mean fraction of keys harmed was 44.35%, 34.62%, and 3.37%, respectively. The stochastic-gradient comparator also shows interference; the learning schedules and trajectory lengths differ.

## Same-state intervention

VRA-13A replayed the 16 intact trajectories exactly and selected 12,539 preceding globally improving events with at least one harmed association. On 634 sampled shared states, 64 common random draws were evaluated for each of four arms (162,304 finite candidates). These are nested observations, not independent training runs.

<div class="scientific-table-scroll" role="region" aria-label="Median seed-level finite next-step loss changes" tabindex="0" style="overflow-x:auto">
<table class="scientific-data-table" style="font-variant-numeric:tabular-nums">
<caption>Median seed-level finite next-step loss changes</caption>
<thead><tr><th scope="col">Feedback</th><th scope="col" style="text-align:right">Aggregate</th><th scope="col" style="text-align:right">Previously harmed keys</th><th scope="col" style="text-align:right">Previously helped keys</th></tr></thead>
<tbody>
<tr><th scope="row">Intact</th><td style="text-align:right;white-space:nowrap">−0.000699</td><td style="text-align:right;white-space:nowrap">+0.009365</td><td style="text-align:right;white-space:nowrap">−0.008374</td></tr>
<tr><th scope="row">Rotated score</th><td style="text-align:right;white-space:nowrap">+0.000837</td><td style="text-align:right;white-space:nowrap">+0.003397</td><td style="text-align:right;white-space:nowrap">−0.001902</td></tr>
<tr><th scope="row">IID</th><td style="text-align:right;white-space:nowrap">+0.001025</td><td style="text-align:right;white-space:nowrap">+0.000958</td><td style="text-align:right;white-space:nowrap">+0.001189</td></tr>
<tr><th scope="row">Stochastic gradient signs</th><td style="text-align:right;white-space:nowrap">−0.009787</td><td style="text-align:right;white-space:nowrap">−0.007691</td><td style="text-align:right;white-space:nowrap">−0.010979</td></tr>
</tbody></table>
</div>

For intact feedback, a median 99.77% of previously harmed occurrences had positive conditional expected **first-order** next work; realized next harm occurred for a median 65.86% of such occurrences. The first statistic is not a probability of finite harm. Intact harmed-group work exceeded IID and rotated controls in all 16 seed comparisons, while its aggregate work was lower than IID. Gradient-directed movement uses additional derivative information.

## What about recovery?

The fraction of previously harmed occurrences at or below their pre-harm loss at horizons 1, 10 and 50 was 17.67%, 40.57%, and 56.24% (median seed summaries). Eligible sets change with horizon; these are endpoints, not first-recovery times. Ordinary progress and regression to the mean are not separated. There is no evidence here for an explicit repair or memory coordination mechanism.

## What information is missing?

At fixed state, if $G$ stacks association gradients, and $a$ is a fixed aggregation vector, arbitrarily many directional measurements identify at most $a^\top G$ in the linearized model. Adding any $Z$ with $a^\top Z=0$ leaves the observations unchanged. This is ordinary inverse-problem geometry, not a new identifiability theorem. Known component losses or structured exposures can change the information available. Gradient-conflict methods already study related interference ([PCGrad](https://arxiv.org/abs/2001.06782)).

The bounded empirical finding is that intact global feedback can compound local harm while improving the mean. It is not forgetting, capacity, or evidence of a beneficial interference mechanism. [VRA12A](https://github.com/protimroy/alopex_2026/blob/research/manifold-credit-synthesis-2026-12-11/research/consequence_driven_variation/VRA12A_report.md) · [VRA13A](https://github.com/protimroy/alopex_2026/blob/research/manifold-credit-synthesis-2026-12-11/research/consequence_driven_variation/VRA13A_report.md).
## Continue reading

Previous: <a href="/pro-log/alopex-formation-of-computation/">VI — Formation of Neural Computation</a>.

Next: <a href="/pro-log/alopex-stability-adaptability/">VIII — Stability and Adaptability</a>.

<a href="/pro-log/alopex-thread/">Complete research thread</a> · <a href="/pro-log/alopex-evidence/">Evidence and technical appendix</a>.
