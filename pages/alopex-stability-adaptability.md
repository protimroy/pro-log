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

## Abstract

Continued parameter movement is not evidence of functional stability or capacity for future learning. Same-state sensitivity tests on the recovered ALOPEX acquisition cohort do not establish special robustness or selection of insensitive directions. After an objective switch, inherited consequence feedback can be strongly misaligned; fresh SGD remapping tests do not isolate superior feature plasticity. Independent alignment and constrained-write studies further separate unchanged stored memory from accessible queries, and quantify the acquisition cost of exact neighborhood protection. The combined evidence rejects treating mobility, retention and adaptability as interchangeable, while leaving selective feature persistence an open question.

<span id="three-distinct-questions"></span>

## Introduction

Continued parameter movement, preservation of computation, and capacity for new learning are not equivalent. VRA-14A–17A reuse the 16-seed VRA-12A cohort rather than provide four independent acquisition replications. The first two studies distinguish intrinsic geometry from direction-conditioned variation; the latter two distinguish inherited optimizer state from learned-network adaptation.

Stability concerns changes in an observable under perturbation; retention concerns a previously learned mapping; accessibility concerns queries to that mapping; plasticity concerns the capacity to acquire new computation under a defined learning budget. The experiments below distinguish these endpoints rather than infer any of them from nonzero synaptic movement.

## Study A — Sensitivity and functional stability

The conditional second-moment decomposition tests the contribution of direction selection separately from the local Jacobian. The interventions in VRA-14A and VRA-15A reuse previously acquired states.

### Intrinsic and direction-conditioned sensitivity

For a differentiable observable with Jacobian $J$, the linearized conditional squared output change is
$$
\begin{aligned}
\mathbb E[\|Jv\|^2\mid\mathcal H]
&=\delta^2(1-m^2)\|J\|_F^2\\
&+\delta^2m^2\|Jx\|^2.
\end{aligned}
\tag{VIII.1}
$$
For a fixed state and magnitude of $m$, reversing its sign changes first-order objective work but not this squared sensitivity. The equation is exact for the linearized observable, not arbitrary finite nonlinear steps.

<div class="scientific-table-scroll" role="region" aria-label="Matched competence and late-state diagnostics" tabindex="0" style="overflow-x:auto">
<table class="scientific-data-table" style="font-variant-numeric:tabular-nums">
<caption>Table VIII.1. Matched competence and late-state diagnostics</caption>
<thead><tr><th scope="col">Study</th><th scope="col">Measure</th><th scope="col" style="text-align:right">Intact</th><th scope="col">Reference</th><th scope="col">Boundary</th></tr></thead>
<tbody>
<tr><th scope="row">VRA-14A</th><td>Matched CE 0.1 absolute centered-logit Jacobian sensitivity</td><td style="text-align:right;white-space:nowrap">0.1562</td><td>0.1381 SGD</td><td>Paired ratio interval includes 1</td></tr>
<tr><th scope="row">VRA-14A</th><td>Matched CE 0.1 relative angular sensitivity ratio to SGD</td><td style="text-align:right;white-space:nowrap">1.480</td><td>1.000</td><td>95% descriptive interval 1.110–1.627; parameterization dependent</td></tr>
<tr><th scope="row">VRA-15A</th><td>Late conditional angular sensitivity relative to IID</td><td style="text-align:right;white-space:nowrap">1.0121</td><td>1.0000 IID</td><td>Paired difference interval −0.0205 to +0.0196</td></tr>
<tr><th scope="row">VRA-15A</th><td>Late conditional angular sensitivity relative to IID</td><td style="text-align:right;white-space:nowrap">1.0121</td><td>0.9930 rotated</td><td>Paired difference interval −0.0039 to +0.0152</td></tr>
</tbody></table>
</div>

Neither intrinsic reduced sensitivity nor systematic selection of insensitive directions was demonstrated. Saturation may reduce changes to probabilities while larger readout weights amplify changes to logits. Small changes along a trajectory do not imply arbitrary perturbation robustness.

## Study B — Retention and query neighborhoods

The separate AND-01 and AND-04 constructed-memory studies do not use the recovered sign learner. They test how accessibility changes without erasure and how exact protection changes the space of possible new writes.

### AND-01 and AND-04 — Accessibility protection is not plasticity

AND-01 isolates a query-side mechanism: 64 exact stored pairs with fixed gated Hebbian readout, 16 independent seeds, a shared imposed rotation and tangent noise. An orthogonal Procrustes alignment is fitted using 96 separate paired anchors (additional information, no fact labels). The memory weights never change. At rotation 1 rad and noise 0.25, median raw accuracy falls to 40.625%, and correctly aligned independent anchors recover 100%; shuffled anchors give 1.5625%, exact inverse rotation gives 100%. All 1,024 exact-key retrievals remain correct. This is an expected synthetic alignment calibration, not a pretrained dark-memory replication.

<figure class="scientific-figure cnd-figure" data-cnd-figure="and01-alignment" aria-label="AND-01 · Retrieval with the same stored memory">
<div class="cnd-bars" role="list" aria-label="AND-01 · Retrieval with the same stored memory; zero baseline, maximum 100 %">
<div class="cnd-bar-row" role="listitem" data-value="40.625"><div class="cnd-bar-label"><span>Raw rotated queries</span><strong>40.63%</strong></div><div class="cnd-bar-track" aria-hidden="true"><div class="cnd-bar-fill" style="width:40.625%"></div></div></div>
<div class="cnd-bar-row" role="listitem" data-value="100"><div class="cnd-bar-label"><span>Fitted alignment</span><strong>100.00%</strong></div><div class="cnd-bar-track" aria-hidden="true"><div class="cnd-bar-fill" style="width:100%"></div></div></div>
<div class="cnd-bar-row" role="listitem" data-value="1.5625"><div class="cnd-bar-label"><span>Shuffled anchors</span><strong>1.56%</strong></div><div class="cnd-bar-track" aria-hidden="true"><div class="cnd-bar-fill" style="width:1.5625%"></div></div></div>
<div class="cnd-bar-row" role="listitem" data-value="100"><div class="cnd-bar-label"><span>Exact inverse</span><strong>100.00%</strong></div><div class="cnd-bar-track" aria-hidden="true"><div class="cnd-bar-fill" style="width:100%"></div></div></div>
</div><figcaption><span class="figure-label">Figure VIII.1. AND-01 · Retrieval with the same stored memory</span><span class="figure-explanation">16 seed medians, 1-rad rotation with 0.25 angular noise. Readout hashes unchanged; fitted anchors supply extra information.</span><span class="figure-source"><a href="https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/associative_neural_dynamics/AND01_report.md">Source record</a></span></figcaption></figure>

### AND-04 — The cost of exact neighborhood protection

With old feature rows $F$ and protection-query rows $Q$, exact protection restricts new writes to the null space of the stacked matrix. If $P$ is the orthogonal projector onto that null space, $a$ is the new feature column and $r$ is the residual new value, the minimum-norm exact write has Frobenius norm
$$
\|\Delta W\|_F=\|r\|/\|Pa\|.
\tag{VIII.2}
$$
Nested constraints cannot increase $\|Pa\|$. When $Pa=0$ and $r\ne0$, exact acquisition is infeasible. In a homogeneous quadratic function class, exact vector protection on an open spherical cap implies the polynomial difference is zero everywhere (extend to an open cone by homogeneity). This is not a classification-margin impossibility.

AND-04 used 16 fresh seeds, 64 old keys, eight candidate new keys per seed, 512 fixed features and independent protection/held-out tangent queries at 0.75 rad. Candidate writes fork from the same original memory, not sequentially. There are 128 candidate writes per arm.

<div class="scientific-table-scroll" role="region" aria-label="AND-04 — Hard protection" tabindex="0" style="overflow-x:auto">
<table class="scientific-data-table" style="font-variant-numeric:tabular-nums">
<caption>Table VIII.2. AND-04 — Hard protection</caption>
<thead><tr><th scope="col">Queries/key</th><th scope="col" style="text-align:right">Remaining dimensions</th><th scope="col" style="text-align:right">Feasible/128</th><th scope="col" style="text-align:right">Write norm ratio</th><th scope="col" style="text-align:right">Held-out RMS drift</th></tr></thead>
<tbody>
<tr><th scope="row">0</th><td style="text-align:right;white-space:nowrap">448</td><td style="text-align:right;white-space:nowrap">128</td><td style="text-align:right;white-space:nowrap">1.000</td><td style="text-align:right;white-space:nowrap">0.011700</td></tr>
<tr><th scope="row">1</th><td style="text-align:right;white-space:nowrap">384</td><td style="text-align:right;white-space:nowrap">128</td><td style="text-align:right;white-space:nowrap">1.181</td><td style="text-align:right;white-space:nowrap">0.012553</td></tr>
<tr><th scope="row">2</th><td style="text-align:right;white-space:nowrap">320</td><td style="text-align:right;white-space:nowrap">128</td><td style="text-align:right;white-space:nowrap">1.425</td><td style="text-align:right;white-space:nowrap">0.013612</td></tr>
<tr><th scope="row">4</th><td style="text-align:right;white-space:nowrap">192</td><td style="text-align:right;white-space:nowrap">128</td><td style="text-align:right;white-space:nowrap">2.399</td><td style="text-align:right;white-space:nowrap">0.017347</td></tr>
<tr><th scope="row">6</th><td style="text-align:right;white-space:nowrap">64</td><td style="text-align:right;white-space:nowrap">128</td><td style="text-align:right;white-space:nowrap">6.870</td><td style="text-align:right;white-space:nowrap">0.028402</td></tr>
<tr><th scope="row">7</th><td style="text-align:right;white-space:nowrap">0</td><td style="text-align:right;white-space:nowrap">0</td><td style="text-align:right;white-space:nowrap">—</td><td style="text-align:right;white-space:nowrap">—</td></tr>
<tr><th scope="row">8</th><td style="text-align:right;white-space:nowrap">0</td><td style="text-align:right;white-space:nowrap">0</td><td style="text-align:right;white-space:nowrap">—</td><td style="text-align:right;white-space:nowrap">—</td></tr>
</tbody></table>
</div>

<figure class="scientific-figure cnd-figure" data-cnd-figure="and04-norm">
<div class="cnd-chart-scroll" tabindex="0" role="region" aria-label="AND-04 · Cost of exact protected writes; scroll horizontally on small screens">
<svg viewBox="0 0 520 286" role="img" aria-label="AND-04 · Cost of exact protected writes; Seed means then cohort medians. At seven and eight samples per key no candidate write was feasible; omitted from the curve, not treated as zero." xmlns="http://www.w3.org/2000/svg" style="display:block;width:100%;min-width:460px;height:auto;color:inherit"><g font-family="inherit" font-size="12" fill="currentColor"><path d="M62 224H500" stroke="currentColor" opacity="0.5" fill="none"/><text x="54" y="228" text-anchor="end">0</text><path d="M62 194.85714285714286H500" stroke="currentColor" opacity="0.15" fill="none"/><text x="54" y="198.85714285714286" text-anchor="end">1</text><path d="M62 165.71428571428572H500" stroke="currentColor" opacity="0.15" fill="none"/><text x="54" y="169.71428571428572" text-anchor="end">2</text><path d="M62 136.57142857142856H500" stroke="currentColor" opacity="0.15" fill="none"/><text x="54" y="140.57142857142856" text-anchor="end">3</text><path d="M62 107.42857142857143H500" stroke="currentColor" opacity="0.15" fill="none"/><text x="54" y="111.42857142857143" text-anchor="end">4</text><path d="M62 78.28571428571428H500" stroke="currentColor" opacity="0.15" fill="none"/><text x="54" y="82.28571428571428" text-anchor="end">5</text><path d="M62 49.14285714285714H500" stroke="currentColor" opacity="0.15" fill="none"/><text x="54" y="53.14285714285714" text-anchor="end">6</text><path d="M62 20H500" stroke="currentColor" opacity="0.15" fill="none"/><text x="54" y="24" text-anchor="end">7</text><path d="M62 20V224H500" stroke="currentColor" fill="none"/><text x="62" y="243" text-anchor="middle">0</text><text x="135" y="243" text-anchor="middle">1</text><text x="208" y="243" text-anchor="middle">2</text><text x="354" y="243" text-anchor="middle">4</text><text x="500" y="243" text-anchor="middle">6</text><polyline points="62,194.85714285714286 135,189.59132 208,182.4706417142857 354,154.07798 500,23.7974017142857" fill="none" stroke="var(--site-data-positive,currentColor)" stroke-width="2.4"/><circle cx="62" cy="194.85714285714286" r="3.2" fill="var(--site-data-positive,currentColor)" data-value="1"><title>Write norm / anchor-only norm: 0, 1</title></circle><circle cx="135" cy="189.59132" r="3.2" fill="var(--site-data-positive,currentColor)" data-value="1.18069"><title>Write norm / anchor-only norm: 1, 1.18069</title></circle><circle cx="208" cy="182.4706417142857" r="3.2" fill="var(--site-data-positive,currentColor)" data-value="1.425027"><title>Write norm / anchor-only norm: 2, 1.425027</title></circle><circle cx="354" cy="154.07798" r="3.2" fill="var(--site-data-positive,currentColor)" data-value="2.399285"><title>Write norm / anchor-only norm: 4, 2.399285</title></circle><circle cx="500" cy="23.7974017142857" r="3.2" fill="var(--site-data-positive,currentColor)" data-value="6.869697"><title>Write norm / anchor-only norm: 6, 6.869697</title></circle><text x="281" y="276" text-anchor="middle">Protected samples per old key</text><text transform="translate(13 122) rotate(-90)" text-anchor="middle">Norm ratio</text></g></svg>
</div><div class="cnd-legend"><span><span class="cnd-legend-key" style="border-top:solid 3px var(--site-data-positive,currentColor)" aria-hidden="true"></span>Write norm / anchor-only norm</span></div><figcaption><span class="figure-label">Figure VIII.2. AND-04 · Cost of exact protected writes</span><span class="figure-explanation">Seed means then cohort medians. At seven and eight samples per key no candidate write was feasible; omitted from the curve, not treated as zero.</span><span class="figure-source"><a href="https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/associative_neural_dynamics/AND04_report.md">Source record</a></span></figcaption></figure>

The soft covariance control constrains exact old/new anchors and minimizes a quadratic drift penalty. Let $U$ be an old-null orthonormal basis, $b=U^\top a$, $M=U^\top\mathbb E[\phi\phi^\top]U+\lambda I$; the constrained solution is
$$
\Delta W=
\frac{UM^{-1}br^\top}{b^\top M^{-1}b}.
\tag{VIII.3}
$$
At the fixed 0.1 regularization ratio to the mean covariance eigenvalue, all 128 candidates are feasible; median held-out RMS drift is 0.009890 versus 0.011700 anchor-only, with paired median ratio 0.837089 (descriptive interval 0.831720–0.843414), lower in all seeds. Write norm rises 1.609635×; there is no demonstrated substantial accuracy gain. This uses additional covariance information and is standard constrained regression, not an ALOPEX-specific consolidation mechanism.

## Study C — Objective drift and subsequent acquisition

We return to the VRA cohort. The first intervention tests immediate misalignment of the inherited consequence; the second discards optimizer state and compares subsequent learning. They address separate mechanisms and timescales.

### The objective-switch problem

A change of objective from A to B can make a historical consequence irrelevant or harmful:
$$
\begin{aligned}
e&=L_B(w_t)-L_A(w_{t-1}),\\
\Delta_B&=L_B(w_t)-L_B(w_{t-1}),\\
b&=L_B(w_{t-1})-L_A(w_{t-1}),\\
e&=\Delta_B+b.
\end{aligned}
\tag{VIII.4}
$$
The term $b$ is objective drift, not movement consequence. Even an additive offset can contaminate cross-objective differences. This is a restriction of the observation, not a universal impossibility for adaptive learning.

VRA-16A evaluated 384 state/swap conditions nested within 64 late network states, four arms and 128 shared draws per condition (196,608 candidates). Inherited expected first-order movement was uphill in 58.59% of conditions, fresh-sign movement in 1.30%. Re-evaluation of the previous movement on the new objective requires additional access; holding the old persistence magnitude is a diagnostic, not a fair deployable algorithm.

<div class="scientific-table-scroll" role="region" aria-label="VRA-16A finite objective work after a switch" tabindex="0" style="overflow-x:auto">
<table class="scientific-data-table" style="font-variant-numeric:tabular-nums">
<caption>Table VIII.3. VRA-16A finite objective work after a switch</caption>
<thead><tr><th scope="col">Condition</th><th scope="col" style="text-align:right">Median seed-mean loss change</th></tr></thead>
<tbody>
<tr><th scope="row">Inherited</th><td style="text-align:right;white-space:nowrap">+0.001432</td></tr>
<tr><th scope="row">Reset</th><td style="text-align:right;white-space:nowrap">−0.000629</td></tr>
<tr><th scope="row">Fresh sign</th><td style="text-align:right;white-space:nowrap">−0.009933</td></tr>
</tbody></table>
</div>

Paired inherited minus fresh median +0.01158, descriptive interval +0.00867 to +0.01763; positive in all 16 seeds. This is an initial misalignment effect, not a measured adaptation delay.

### Does learned organization help subsequent learning?

VRA-17A discarded optimizer state and ran fresh SGD for 600 steps from matched CE 0.1 checkpoints. Six pairwise value-label swaps, three acquisition rules and three interventions yield 864 continuations (not independent seeds). The metric is time-averaged new-task cross-entropy.

<div class="scientific-table-scroll" role="region" aria-label="VRA-17A median seed-level adaptation loss" tabindex="0" style="overflow-x:auto">
<table class="scientific-data-table" style="font-variant-numeric:tabular-nums">
<caption>Table VIII.4. VRA-17A median seed-level adaptation loss</caption>
<thead><tr><th scope="col">Condition</th><th scope="col" style="text-align:right">Intact-trained</th><th scope="col" style="text-align:right">Stochastic-gradient-trained</th><th scope="col" style="text-align:right">SGD-trained</th></tr></thead>
<tbody>
<tr><th scope="row">Retained readout</th><td style="text-align:right;white-space:nowrap">0.190766</td><td style="text-align:right;white-space:nowrap">0.197847</td><td style="text-align:right;white-space:nowrap">0.193185</td></tr>
<tr><th scope="row">Zeroed readout</th><td style="text-align:right;white-space:nowrap">0.189602</td><td style="text-align:right;white-space:nowrap">0.189919</td><td style="text-align:right;white-space:nowrap">0.193366</td></tr>
<tr><th scope="row">Zeroed readout, frozen features</th><td style="text-align:right;white-space:nowrap">0.209950</td><td style="text-align:right;white-space:nowrap">0.204100</td><td style="text-align:right;white-space:nowrap">0.214502</td></tr>
</tbody></table>
</div>

The retained-readout contrast with stochastic-gradient signs favored intact (paired median −0.015385; interval −0.031646 to −0.003441), but initial new-task loss also differed. Both zero-readout comparisons were inconclusive. For $z=Ah+b$, a class permutation $P$ is exactly implementable as $z'=PAh+Pb$. This tests reassignment, not new feature acquisition; six swaps are redundant when the readout starts at zero.

## Discussion

Together the studies separate exact retention, query alignment, neighborhood stability and new acquisition. They do not establish that synaptic mobility or consequence-driven adaptation improves any of them in real learned networks. Query-side rotation demonstrates that accessibility can change without changing a memory. Hard neighborhood protection restricts available write directions; the soft covariance control trades drift against movement norm. Neither is a demonstration of plasticity. The objective-switch result concerns stale observations, whereas the remapping result concerns learned initialization; conflating these would assign a cause that the interventions do not isolate.

## Limitations

The VRA sensitivity and remapping studies reuse the same acquisition cohort. Class swaps can be implemented by a readout permutation and therefore do not test acquisition of genuinely new features. Initial loss differs in a reported comparison, and zero-readout contrasts are inconclusive. AND alignment uses additional paired anchors, and the protection analysis applies to fixed homogeneous quadratic features and exact vector constraints, not arbitrary neural representations or class margins.

<span id="decision"></span>

## Conclusion

Close the bounded stability and remapping investigations. Nonvanishing synaptic movement is established by the fixed-amplitude rule; functional plasticity is not. These findings neither demonstrate equivalence nor rule out every other correlative mechanism. Close the bounded VRA stability/remapping and fixed-feature protection branches; a future plasticity claim needs a genuinely new task and an independently justified measure of feature persistence.

## References and reproducibility

[VRA14A](https://github.com/protimroy/alopex_2026/blob/research/manifold-credit-synthesis-2026-12-11/research/consequence_driven_variation/VRA14A_report.md) · [VRA15A](https://github.com/protimroy/alopex_2026/blob/research/manifold-credit-synthesis-2026-12-11/research/consequence_driven_variation/VRA15A_report.md) · [VRA16A](https://github.com/protimroy/alopex_2026/blob/research/manifold-credit-synthesis-2026-12-11/research/consequence_driven_variation/VRA16A_report.md) · [VRA17A](https://github.com/protimroy/alopex_2026/blob/research/manifold-credit-synthesis-2026-12-11/research/consequence_driven_variation/VRA17A_report.md) · [VRA_PHASE_III_SYNTHESIS](https://github.com/protimroy/alopex_2026/blob/research/manifold-credit-synthesis-2026-12-11/research/consequence_driven_variation/VRA_PHASE_III_SYNTHESIS.md).

Source records: <a href="https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/associative_neural_dynamics/AND01_report.md">AND01</a> · <a href="https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/associative_neural_dynamics/AND04_report.md">AND04</a>. Related constrained memory editing and continual learning: <a href="https://aclanthology.org/2024.findings-emnlp.903/">EMMET</a>, <a href="https://proceedings.mlr.press/v108/farajtabar20a.html">orthogonal gradient descent</a>.

<a href="/pro-log/alopex-evidence/">Evidence and technical appendix</a>.

## Continue reading

Previous: <a href="/pro-log/alopex-associative-interference/">VII — Associative Interference</a>.

Next: <a href="/pro-log/alopex-beyond/">IX — Beyond ALOPEX</a>.

<a href="/pro-log/alopex-thread/">Complete research thread</a> · <a href="/pro-log/alopex-evidence/">Evidence and technical appendix</a>.
