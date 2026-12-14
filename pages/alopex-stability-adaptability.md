---
slug: /alopex-stability-adaptability
title: "VIII — Stability and Adaptability"
description: "Functional sensitivity, stale feedback and learned-state remapping: why movement is not plasticity."
date: 2026-12-14
canonical_url: "https://www.protimroy.com/pro-log/alopex-stability-adaptability/"
allow_html: true
options_toc: true
template: article.html
---

<nav class="research-thread-nav" aria-label="ALOPEX research series">
<a href="/pro-log/alopex-thread/">ALOPEX research thread</a> · <a href="/pro-log/alopex-evidence/">Evidence and technical appendix</a>
<span class="research-thread-meta">Chapter VIII of IX · December 14, 2026</span>
</nav>

## Three distinct questions

Continued parameter movement, preservation of computation, and capacity for new learning are not equivalent. VRA-14A–17A reuse the 16-seed VRA-12A cohort rather than provide four independent acquisition replications. The first two studies distinguish intrinsic geometry from direction-conditioned variation; the latter two distinguish inherited optimizer state from learned-network adaptation.

## Intrinsic and direction-conditioned sensitivity

For a differentiable observable with Jacobian $J$, the linearized conditional squared output change is
$$
\begin{aligned}
\mathbb E[\|Jv\|^2\mid\mathcal H]
&=\delta^2(1-m^2)\|J\|_F^2\\
&+\delta^2m^2\|Jx\|^2.
\end{aligned}
$$
For a fixed state and magnitude of $m$, reversing its sign changes first-order objective work but not this squared sensitivity. The equation is exact for the linearized observable, not arbitrary finite nonlinear steps.

<div class="scientific-table-scroll" role="region" aria-label="Matched competence and late-state diagnostics" tabindex="0" style="overflow-x:auto">
<table class="scientific-data-table" style="font-variant-numeric:tabular-nums">
<caption>Matched competence and late-state diagnostics</caption>
<thead><tr><th scope="col">Study</th><th scope="col">Measure</th><th scope="col" style="text-align:right">Intact</th><th scope="col">Reference</th><th scope="col">Boundary</th></tr></thead>
<tbody>
<tr><th scope="row">VRA-14A</th><td>Matched CE 0.1 absolute centered-logit Jacobian sensitivity</td><td style="text-align:right;white-space:nowrap">0.1562</td><td>0.1381 SGD</td><td>Paired ratio interval includes 1</td></tr>
<tr><th scope="row">VRA-14A</th><td>Matched CE 0.1 relative angular sensitivity ratio to SGD</td><td style="text-align:right;white-space:nowrap">1.480</td><td>1.000</td><td>95% descriptive interval 1.110–1.627; parameterization dependent</td></tr>
<tr><th scope="row">VRA-15A</th><td>Late conditional angular sensitivity relative to IID</td><td style="text-align:right;white-space:nowrap">1.0121</td><td>1.0000 IID</td><td>Paired difference interval −0.0205 to +0.0196</td></tr>
<tr><th scope="row">VRA-15A</th><td>Late conditional angular sensitivity relative to IID</td><td style="text-align:right;white-space:nowrap">1.0121</td><td>0.9930 rotated</td><td>Paired difference interval −0.0039 to +0.0152</td></tr>
</tbody></table>
</div>

Neither intrinsic reduced sensitivity nor systematic selection of insensitive directions was demonstrated. Saturation may reduce changes to probabilities while larger readout weights amplify changes to logits. Small changes along a trajectory do not imply arbitrary perturbation robustness.

## The objective-switch problem

A change of objective from A to B can make a historical consequence irrelevant or harmful:
$$
\begin{aligned}
e&=L_B(w_t)-L_A(w_{t-1}),\\
\Delta_B&=L_B(w_t)-L_B(w_{t-1}),\\
b&=L_B(w_{t-1})-L_A(w_{t-1}),\\
e&=\Delta_B+b.
\end{aligned}
$$
The term $b$ is objective drift, not movement consequence. Even an additive offset can contaminate cross-objective differences. This is a restriction of the observation, not a universal impossibility for adaptive learning.

VRA-16A evaluated 384 state/swap conditions nested within 64 late network states, four arms and 128 shared draws per condition (196,608 candidates). Inherited expected first-order movement was uphill in 58.59% of conditions, fresh-sign movement in 1.30%. Re-evaluation of the previous movement on the new objective requires additional access; holding the old persistence magnitude is a diagnostic, not a fair deployable algorithm.

<div class="scientific-table-scroll" role="region" aria-label="VRA-16A finite objective work after a switch" tabindex="0" style="overflow-x:auto">
<table class="scientific-data-table" style="font-variant-numeric:tabular-nums">
<caption>VRA-16A finite objective work after a switch</caption>
<thead><tr><th scope="col">Condition</th><th scope="col" style="text-align:right">Median seed-mean loss change</th></tr></thead>
<tbody>
<tr><th scope="row">Inherited</th><td style="text-align:right;white-space:nowrap">+0.001432</td></tr>
<tr><th scope="row">Reset</th><td style="text-align:right;white-space:nowrap">−0.000629</td></tr>
<tr><th scope="row">Fresh sign</th><td style="text-align:right;white-space:nowrap">−0.009933</td></tr>
</tbody></table>
</div>

Paired inherited minus fresh median +0.01158, descriptive interval +0.00867 to +0.01763; positive in all 16 seeds. This is an initial misalignment effect, not a measured adaptation delay.

## Does learned organization help subsequent learning?

VRA-17A discarded optimizer state and ran fresh SGD for 600 steps from matched CE 0.1 checkpoints. Six pairwise value-label swaps, three acquisition rules and three interventions yield 864 continuations (not independent seeds). The metric is time-averaged new-task cross-entropy.

<div class="scientific-table-scroll" role="region" aria-label="VRA-17A median seed-level adaptation loss" tabindex="0" style="overflow-x:auto">
<table class="scientific-data-table" style="font-variant-numeric:tabular-nums">
<caption>VRA-17A median seed-level adaptation loss</caption>
<thead><tr><th scope="col">Condition</th><th scope="col" style="text-align:right">Intact-trained</th><th scope="col" style="text-align:right">Stochastic-gradient-trained</th><th scope="col" style="text-align:right">SGD-trained</th></tr></thead>
<tbody>
<tr><th scope="row">Retained readout</th><td style="text-align:right;white-space:nowrap">0.190766</td><td style="text-align:right;white-space:nowrap">0.197847</td><td style="text-align:right;white-space:nowrap">0.193185</td></tr>
<tr><th scope="row">Zeroed readout</th><td style="text-align:right;white-space:nowrap">0.189602</td><td style="text-align:right;white-space:nowrap">0.189919</td><td style="text-align:right;white-space:nowrap">0.193366</td></tr>
<tr><th scope="row">Zeroed readout, frozen features</th><td style="text-align:right;white-space:nowrap">0.209950</td><td style="text-align:right;white-space:nowrap">0.204100</td><td style="text-align:right;white-space:nowrap">0.214502</td></tr>
</tbody></table>
</div>

The retained-readout contrast with stochastic-gradient signs favored intact (paired median −0.015385; interval −0.031646 to −0.003441), but initial new-task loss also differed. Both zero-readout comparisons were inconclusive. For $z=Ah+b$, a class permutation $P$ is exactly implementable as $z'=PAh+Pb$. This tests reassignment, not new feature acquisition; six swaps are redundant when the readout starts at zero.

## Decision

Close the bounded stability and remapping investigations. Nonvanishing synaptic movement is established by the fixed-amplitude rule; functional plasticity is not. These findings neither demonstrate equivalence nor rule out every other correlative mechanism. [VRA14A](https://github.com/protimroy/alopex_2026/blob/research/manifold-credit-synthesis-2026-12-11/research/consequence_driven_variation/VRA14A_report.md) · [VRA15A](https://github.com/protimroy/alopex_2026/blob/research/manifold-credit-synthesis-2026-12-11/research/consequence_driven_variation/VRA15A_report.md) · [VRA16A](https://github.com/protimroy/alopex_2026/blob/research/manifold-credit-synthesis-2026-12-11/research/consequence_driven_variation/VRA16A_report.md) · [VRA17A](https://github.com/protimroy/alopex_2026/blob/research/manifold-credit-synthesis-2026-12-11/research/consequence_driven_variation/VRA17A_report.md) · [VRA_PHASE_III_SYNTHESIS](https://github.com/protimroy/alopex_2026/blob/research/manifold-credit-synthesis-2026-12-11/research/consequence_driven_variation/VRA_PHASE_III_SYNTHESIS.md).
## Continue reading

Previous: <a href="/pro-log/alopex-associative-interference/">VII — Associative Interference</a>.

Next: <a href="/pro-log/alopex-beyond/">IX — Beyond ALOPEX</a>.

<a href="/pro-log/alopex-thread/">Complete research thread</a> · <a href="/pro-log/alopex-evidence/">Evidence and technical appendix</a>.
