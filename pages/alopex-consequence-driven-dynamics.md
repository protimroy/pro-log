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
\begin{aligned}
\mathbb E[v\mid\mathcal H]&=\delta m x,\\
\operatorname{Cov}(v\mid\mathcal H)&=\delta^2(1-m^2)I.
\end{aligned}
$$
$$
\begin{aligned}
&\|\mathbb E[v\mid\mathcal H]\|^2\\
&+\operatorname{tr}\operatorname{Cov}(v\mid\mathcal H)
=d\delta^2.
\end{aligned}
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
\begin{aligned}
A&=\operatorname{tr}H,\\
B&=x^\top Hx-A,\\
\mathbb E[\Delta L\mid\mathcal H]&=\delta m g^\top x\\
&+\frac{\delta^2}{2}(A+m^2 B).
\end{aligned}
$$
The prior scalar change does not generally specify the optimal persistence. Endpoint trapezoidal work is exact for quadratics, not for arbitrary smooth objectives. As a counterexample, the one-dimensional path $L_a(t)=a(3t^2-2t^3)$ on $[0,1]$ has zero derivative at both endpoints but net change $a$. Similar one-step probabilities do not guarantee identical trajectories: with common uniforms and two fixed probabilities $p,q$, the expected number of differing sign decisions is $d|p-q|$.

## Early screens and post-mastery dynamics

<div class="scientific-table-scroll" role="region" aria-label="Bounded VRA screens" tabindex="0" style="overflow-x:auto">
<table class="scientific-data-table" style="font-variant-numeric:tabular-nums">
<caption>Bounded VRA screens</caption>
<thead><tr><th scope="col">Record</th><th scope="col">Observation</th><th scope="col">Interpretation</th></tr></thead>
<tbody>
<tr><th scope="row"><a href="https://github.com/protimroy/alopex_2026/blob/research/manifold-credit-synthesis-2026-12-11/research/consequence_driven_variation/VRA01_report.md">VRA-01</a></th><td>0/576 orientation disagreements with trapezoidal work at each radius; 3 seeds</td><td>Simplified global reversal, not coordinatewise keep/flip</td></tr>
<tr><th scope="row"><a href="https://github.com/protimroy/alopex_2026/blob/research/manifold-credit-synthesis-2026-12-11/research/consequence_driven_variation/VRA02A_report.md">VRA-02A</a></th><td>Historical finite drift 0.000315 vs current JVP 0.000317; 0/5 joint adaptation utility passes</td><td>Old associations incompletely fitted; primary incremental-information gate failed</td></tr>
<tr><th scope="row"><a href="https://github.com/protimroy/alopex_2026/blob/research/manifold-credit-synthesis-2026-12-11/research/consequence_driven_variation/VRA03A_report.md">VRA-03A</a></th><td>Mean endpoint CE 0.206138 intact hybrid, 0.206975 BP, 0.208573 replay</td><td>1.17% gain vs replay missed 2% gate; pure arm near chance</td></tr>
<tr><th scope="row"><a href="https://github.com/protimroy/alopex_2026/blob/research/manifold-credit-synthesis-2026-12-11/research/consequence_driven_variation/VRA04_report.md">VRA-04</a></th><td>Exact binary kernel and quadratic moment identity; endpoint-gradient counterexample</td><td>Theoretical equivalence, not a historical reproduction</td></tr>
<tr><th scope="row"><a href="https://github.com/protimroy/alopex_2026/blob/research/manifold-credit-synthesis-2026-12-11/research/consequence_driven_variation/VRA05_report.md">VRA-05</a></th><td>Mean final layer-2 1−CKA to BP: 0.000854 intact, 0.000883 yoke</td><td>Ten paired seeds; coarse organization gate failed, not equivalence</td></tr>
<tr><th scope="row"><a href="https://github.com/protimroy/alopex_2026/blob/research/manifold-credit-synthesis-2026-12-11/research/consequence_driven_variation/VRA06A_report.md">VRA-06A</a></th><td>Same-state first-order contrast negative in 5/10 seeds; primary required ≥8/10</td><td>Descriptive across-state drift accounted for 75.4% of mean signed-work difference; not causal mediation; post-hoc extension cannot rescue primary gate</td></tr>
<tr><th scope="row"><a href="https://github.com/protimroy/alopex_2026/blob/research/manifold-credit-synthesis-2026-12-11/research/consequence_driven_variation/VRA07A_report.md">VRA-07A</a></th><td>Corrected sparse-diagonal analytic test MSE 0.562723 intact vs 0.548971 BP</td><td>No useful truth recovery; null diffusion lower than IID in direct sparse setting</td></tr>
<tr><th scope="row"><a href="https://github.com/protimroy/alopex_2026/blob/research/manifold-credit-synthesis-2026-12-11/research/consequence_driven_variation/VRA09A_report.md">VRA-09A</a></th><td>24/24 intact margin growth greater than fixed-denominator control</td><td>Adaptive normalization sustains relative feedback; not evidence of plasticity</td></tr>
</tbody></table>
</div>

VRA-09A cloned 24 mastered XOR states into six continuation arms, 1,500 additional steps, with the same coordinate amplitude 0.02 where applicable. Median margin reached 23.54 (intact), 11.63 (fixed denominator), 4.02 (IID), 69.73 (gradient signs), 22.94 (head-only intact) and 9.08 (frozen). Median absolute persistence was 0.444 intact and 0.124 fixed-denominator. The head-only arm shows substantial margin growth without hidden changes; gradient signs show historical consequence feedback is not necessary for margin growth. Different active coordinates and paths limit causal attribution. Binary cross-entropy continues to reward margins beyond perfect classification, and tanh saturation can suppress feature changes.

## Conclusion

The recovered mechanism regulates directional coherence and stochastic innovation, not a separate memory-consolidation objective. Continuing to move does not establish useful exploration. [VRA Phase I](https://github.com/protimroy/alopex_2026/blob/research/manifold-credit-synthesis-2026-12-11/research/consequence_driven_variation/VRA_PHASE_I_SYNTHESIS.md) · [VRA09A](https://github.com/protimroy/alopex_2026/blob/research/manifold-credit-synthesis-2026-12-11/research/consequence_driven_variation/VRA09A_report.md).
## Continue reading

Previous: <a href="/pro-log/neural-manifold-alopex-v1/">IV — Neural Manifold ALOPEX</a>.

Next: <a href="/pro-log/alopex-formation-of-computation/">VI — Formation of Neural Computation</a>.

<a href="/pro-log/alopex-thread/">Complete research thread</a> · <a href="/pro-log/alopex-evidence/">Evidence and technical appendix</a>.
