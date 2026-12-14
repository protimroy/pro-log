---
slug: /alopex-consequence-driven-dynamics
title: "V — Consequence-Driven Dynamics"
description: "Conditional stochastic dynamics, normalization, fixed-step diffusion and the limits of finite consequence feedback."
date: 2026-12-14
canonical_url: "https://www.protimroy.com/pro-log/alopex-consequence-driven-dynamics/"
allow_html: true
options_toc: true
template: article.html
---

<nav class="research-thread-nav" aria-label="ALOPEX research series">
<a href="/pro-log/alopex-thread/">ALOPEX research thread</a> · <a href="/pro-log/alopex-evidence/">Evidence and technical appendix</a>
<span class="research-thread-meta">Chapter V of IX · December 14, 2026</span>
</nav>

## The change in research objective

The scaling and credit investigations do not justify using ALOPEX as a general replacement for backpropagation. This chapter instead treats the recovered rule as an experimental stochastic dynamical system. Which aspects of parameter variation does the consequence signal control?

## Conditional law

Let $v=\delta y$ with preceding sign vector $x$, and define $p$ and $m$ as in Chapter I. If $h$ is the Hamming distance between $x$ and $y$, the probability of a particular next vector is
$$
P(y\mid\mathcal H)=p^{d-h}(1-p)^h.
$$
Here $\mathcal H$ denotes the full history. The conditional moments follow from independent sign draws:
$$
\mathbb E[v\mid\mathcal H]=\delta m x,\quad
\operatorname{Cov}(v\mid\mathcal H)=\delta^2(1-m^2)I.
$$
$$
\|\mathbb E[v\mid\mathcal H]\|^2+
\operatorname{tr}\operatorname{Cov}(v\mid\mathcal H)=d\delta^2.
$$
The last identity partitions squared step magnitude, not physical energy. Improvement encourages persistence; deterioration reversal; neutral feedback maximizes innovation. A common scalar creates a rank-one term in the uncentered second moment, not separately identified coordinate credit. Conditional independence need not imply independence across time.

<figure class="scientific-figure">
<svg viewBox="0 0 340 215" role="img" aria-labelledby="mom-title mom-desc" xmlns="http://www.w3.org/2000/svg" style="width:100%;height:auto;color:inherit">
<title id="mom-title">Conditional squared-step allocation</title><desc id="mom-desc">As the magnitude of m rises from zero to one, directed fraction m squared rises quadratically and innovation fraction one minus m squared falls. Curves are exact theoretical quantities, not measured data.</desc>
<path d="M40 15V175H320" stroke="currentColor" fill="none"/>
<path d="M40 175Q180 175 320 15" stroke="currentColor" stroke-width="2.5" fill="none"/>
<path d="M40 15Q180 15 320 175" stroke="currentColor" stroke-width="2.5" stroke-dasharray="6 4" fill="none"/>
<g font-family="inherit" font-size="12" fill="currentColor"><text x="35" y="19" text-anchor="end">1</text><text x="35" y="178" text-anchor="end">0</text><text x="40" y="191" text-anchor="middle">0</text><text x="320" y="191" text-anchor="middle">1</text><text x="180" y="207" text-anchor="middle">Persistence magnitude |m|</text><text x="62" y="32">Innovation (dashed)</text><text x="188" y="145">Directed (solid)</text></g>
</svg>
<figcaption><span class="figure-label">Figure 1. Theoretical squared-step partition.</span><span class="figure-explanation">Directed fraction is m² and innovation fraction is 1 − m². The sign of m reverses the mean without changing these fractions.</span></figcaption>
</figure>

The kernel is exactly a history-conditioned binary mutation process. Matching its mean and covariance with Gaussian noise does not reproduce its full law. A constant nonzero step norm precludes convergence of the parameter iterates to a finite point; bounded trajectories, distributional convergence and stable functions are separate possibilities. An exactly flat objective yields independent signs and expected squared displacement $td\delta^2$ after $t$ steps. Relative normalization preserves the probability law under positive objective rescaling only when its state and floor are scaled consistently.

## Finite work and curvature

For a quadratic loss with gradient $g$ and Hessian $H$ at the current state,
$$
\mathbb E[\Delta L\mid\mathcal H]=
\delta m g^\top x+
\frac{\delta^2}{2}\{\operatorname{tr}H+m^2(x^\top Hx-\operatorname{tr}H)\}.
$$
The prior scalar change does not generally specify the optimal persistence. Endpoint trapezoidal work is exact for quadratics, not for arbitrary smooth objectives.

## Early screens and post-mastery dynamics

<div class="scientific-table-scroll" role="region" aria-label="Bounded VRA screens" tabindex="0" style="overflow-x:auto">
<table class="scientific-data-table" style="font-variant-numeric:tabular-nums">
<caption>Bounded VRA screens</caption>
<thead><tr><th scope="col">Record</th><th scope="col">Observation</th><th scope="col">Interpretation</th></tr></thead>
<tbody>
<tr><th scope="row">VRA-01</th><td>0/576 orientation disagreements against trapezoidal work at each tested radius</td><td>Simplified global reversal, not the full coordinatewise kernel</td></tr>
<tr><th scope="row">VRA-03</th><td>Hybrid endpoint CE 0.206138 vs BP 0.206975 and replay 0.208573</td><td>Replay comparison missed its 2% gate; no distinct hybrid effect established</td></tr>
<tr><th scope="row">VRA-05–07</th><td>No convincing representation, first-order same-state or truth-recovery advantage</td><td>Negative or inconclusive within their respective small cohorts</td></tr>
<tr><th scope="row">VRA-09A</th><td>24/24 intact margin growth greater than fixed-denominator control</td><td>Adaptive normalization sustains relative feedback; not evidence of plasticity</td></tr>
</tbody></table>
</div>

VRA-09A cloned 24 mastered XOR states into six continuation arms, 1,500 additional steps, with the same coordinate amplitude 0.02 where applicable. Median margin reached 23.54 (intact), 11.63 (fixed denominator), 4.02 (IID), 69.73 (gradient signs), 22.94 (head-only intact) and 9.08 (frozen). Median absolute persistence was 0.444 intact and 0.124 fixed-denominator. The head-only arm shows substantial margin growth without hidden changes; gradient signs show historical consequence feedback is not necessary for margin growth. Different active coordinates and paths limit causal attribution. Binary cross-entropy continues to reward margins beyond perfect classification, and tanh saturation can suppress feature changes.

## Conclusion

The recovered mechanism regulates directional coherence and stochastic innovation, not a separate memory-consolidation objective. Continuing to move does not establish useful exploration. [VRA Phase I](https://github.com/protimroy/alopex_2026/blob/research/manifold-credit-synthesis-2026-12-11/research/consequence_driven_variation/VRA_PHASE_I_SYNTHESIS.md) · [VRA09A](https://github.com/protimroy/alopex_2026/blob/research/manifold-credit-synthesis-2026-12-11/research/consequence_driven_variation/VRA09A_report.md).
## Continue reading

Previous: [IV — Neural Manifold ALOPEX](/pro-log/neural-manifold-alopex-v1/).

Next: [VI — Formation of Neural Computation](/pro-log/alopex-formation-of-computation/).

[Complete research thread](/pro-log/alopex-thread/) · [Evidence and technical appendix](/pro-log/alopex-evidence/).
