---
slug: /alopex-foundations
title: "I — Foundations of Correlative Learning"
description: "Historical lineages, exact update conventions, and the distinction between correlative feedback and credit."
date: 2026-12-14
canonical_url: "https://www.protimroy.com/pro-log/alopex-foundations/"
allow_html: true
options_toc: true
template: article.html
---

<nav class="research-thread-nav" aria-label="ALOPEX research series">
<a href="/pro-log/alopex-thread/">ALOPEX research thread</a> · <a href="/pro-log/alopex-evidence/">Evidence and technical appendix</a>
<span class="research-thread-meta">Chapter I of IX · December 14, 2026</span>
</nav>

<aside class="research-audit-erratum" aria-label="December 15 research audit"><p><strong>Technical erratum — December 15, 2026.</strong> The historical reference notebook has a sign error: its exponential-average coefficient is lambda minus one rather than one minus lambda. Those XOR results are not a faithful test of the corrected EMA. The V8 minibatch notebook also uses exact gradient directions during epoch zero; its MNIST results are warm-started, not purely derivative-free. The local source re-audit identifies Bia (2001), PDF p. 4, Eq. (19), as the positive-decay EMA and reports inconsistent signs in Eqs. (18)/(20); the page was not independently rendered in this follow-up. The sign-repaired notebook incorporates the current absolute error before scoring and retains a small-denominator reset, unlike the recovered lagged-score convention. Full historical algorithm fidelity is not established. <a href="https://github.com/protimroy/alopex_2026/blob/5a2780df1ff2398fec5a274b68dd6e0835d37ccc/docs/AUDIT_ERRATA_2026-12-15.md">Source-level audit and evidence index</a>. <strong>Final archival review: PASS.</strong> A subsequent local re-audit of research commit <a href="https://github.com/protimroy/alopex_2026/commit/5a2780df1ff2398fec5a274b68dd6e0835d37ccc">5a2780d</a> reported all four residual corrections resolved, both repaired notebooks passing Python AST checks with no stale outputs, and historical files unchanged. This closes the documentation and source-integrity audit, not empirical validation of the repairs. <a href="/pro-log/alopex-evidence/#final-archival-audit">Verification scope</a>.</p></aside>



## Abstract

Correlative learning links observed consequences to exploratory changes. This chapter asks what those observations identify and what they regulate. We distinguish classical logistic ALOPEX, the recovered Bia-inspired transition, local eligibility rules and Ornstein–Uhlenbeck (OU) adaptation. Under matched scales and independent coordinate draws, two logistic sign formulations share a conditional transition kernel; under stationary Gaussian exploration a reward–displacement correlation instead yields a covariance-weighted smoothed gradient. Neither equivalence identifies Bia's historical recurrence or demonstrates an advantage over backpropagation. The resulting distinction between measurement, exploration and adaptation provides the mathematical basis for the subsequent reports.

<span id="the-original-question"></span>

## Introduction

Can a neural system learn by correlating its own changes with experienced consequences? ALOPEX began as a correlation-based approach to experimental measurement, and later became a neural learning family. This research follows the neural-learning line without treating all formulations as interchangeable. The original question was whether consequence measurements could supply useful credit without exact reverse derivatives; the later question is what such feedback actually regulates.

## Historical evidence

<div class="scientific-table-scroll" role="region" aria-label="Historical lineages" tabindex="0" style="overflow-x:auto">
<table class="scientific-data-table" style="font-variant-numeric:tabular-nums">
<caption>Table I.1. Historical lineages</caption>
<thead><tr><th scope="col">Work</th><th scope="col">Contribution</th><th scope="col">Evidence boundary</th></tr></thead>
<tbody>
<tr><th scope="row">Unnikrishnan &amp; Venugopal (1994)</th><td>Neural ALOPEX for feedforward and recurrent networks</td><td>Original neural formulation; not the same as every later variant</td></tr>
<tr><th scope="row">Bia (2001)</th><td>ALOPEX-B; derivative-free learning without annealing, as described in the abstract</td><td>Local re-audit identifies Eq. (19) smoothing; full algorithm fidelity unestablished</td></tr>
<tr><th scope="row">Haykin, Chen &amp; Becker (2004)</th><td>Stochastic correlative learning algorithms</td><td>Broader family; description of B differs from Bia's abstract</td></tr>
<tr><th scope="row">Roy, MSc thesis and recovered code</th><td>Mini-batch correlative neural training</td><td>Recovered translation includes a default gradient-seeded warmup; exact submitted notebook equivalence unresolved</td></tr>
</tbody></table>
</div>

Sources: [Unnikrishnan & Venugopal, 1994](https://dblp.uni-trier.de/rec/journals/neco/UnnikrishnanV94.html), [Bia, 2001](https://pubmed.ncbi.nlm.nih.gov/11852435/), [Haykin et al., 2004](https://doi.org/10.1109/TSP.2004.831067), [thesis](https://hdl.handle.net/10214/27818). See the full historical account and mathematical appendix in <a href="/pro-log/alopex-partial-negative-result/">Chapter II</a>.

## Mathematical framework

We use loss minimization for ALOPEX and reward maximization for OU adaptation. These are opposite objective conventions, not different evidence about optimization. The comparisons below are conditional identities under specified observation laws, rather than a comparison of complete training algorithms.

### What is being correlated?

Use loss minimization, a fixed coordinate displacement magnitude $\delta\gt 0$, a preceding direction $x_i\in\{-1,1\}$, and a measured same-objective difference $e=L(w_t)-L(w_{t-1})$. One conventional logistic form uses $C_i=\delta x_i e$ and $P(y_i=-1)=\sigma(C_i/T)$, where $T\gt 0$ is a scale. The recovered rule studied in Chapters V–VIII instead expresses the transition as independent keep-or-flip decisions:

<span class="cnd-equation-number" id="eq-i-1">Equation (I.1)</span>

$$
\begin{aligned}p&=\sigma(-e/D),\\m&=2p-1\\&=-\tanh(e/(2D)).\end{aligned}
$$

Here $D\gt 0$ is a lagged adaptive normalization state. The next direction $y_i$ equals $x_i$ with probability $p$. Conditional on the same history, the two logistic kernels coincide when $T=\delta D$ and their coordinate draws are independent. Equality of one-step kernels is not proof of historical identity; the scale recurrence and initial state matter.

### Which loss enters the scale?

Index the stored difference by the move that ends at $w_t$. The recovered XOR and association runs initialize the sign coordinates independently and uniformly, with $D_0=10^{-3}$ and $e_0=0$. At the first draw each sign is kept with probability one half. For $t\geq 1$, write $e_t=L(w_t)-L(w_{t-1})$. The [stored-state update](https://github.com/protimroy/alopex_2026/blob/173a98e262485944a932dc203865e42ffa654242/research/consequence_driven_variation/replay/reference.py) is

<span class="cnd-equation-number" id="eq-i-1a">Equation (I.1a)</span>

$$
\begin{aligned}
s_t&=\operatorname{clip}\!\left(\frac{-e_t}{\max(D_t,10^{-12})},-50,50\right),\\
p_t&=\sigma(s_t),\\
D_{t+1}&=\tfrac12 D_t+\tfrac12 |e_t|.
\end{aligned}
$$

The scale used to score a move depends only on earlier differences. The floor applies at division. The stored scale itself may fall below it. For example, the first measured change is scored against $D_1=0.0005$, before its own magnitude enters $D_2$. The conditional mean uses $m_t=\tanh(s_t/2)$ with the clipped score. We reserve **recovered Bia-inspired rule** for this fixed-amplitude keep/flip mechanism. The historical notebook has a different denominator and reset behavior. Historical fidelity remains unresolved.

### Credit is not the same as motion

Backpropagation computes derivatives of a differentiable objective. Consequence feedback measures finite work along an actual path. With a smooth loss,

<span class="cnd-equation-number" id="eq-i-2">Equation (I.2)</span>

$$
L(w+s)-L(w)=\int_0^1\nabla L(w+ts)^\top s\,dt.
$$

A scalar work observation need not identify a high-dimensional gradient or assign individual association credit. Conversely a derivative at one endpoint need not identify all finite consequences. These differences motivate the experimental program rather than establishing superiority of either approach.

### GCL-01 — A comparative learning mechanism

An independent General Correlative Learning (GCL) investigation separates the observation, eligibility, exploratory state and persistent state. Correlative learning is already a broad established family; the taxonomy is not a novelty claim. A three-factor description is not an equivalence theorem. Full historical Bia algorithm fidelity remains unestablished, so the recovered binary rule in this chapter must not be silently identified with the historical algorithm.

<div class="scientific-table-scroll" role="region" aria-label="Mechanism and information access" tabindex="0" style="overflow-x:auto">
<table class="scientific-data-table" style="font-variant-numeric:tabular-nums">
<caption>Table I.2. Mechanism and information access</caption>
<thead><tr><th scope="col">Mechanism</th><th scope="col">Local quantity</th><th scope="col">Consequence / update target</th></tr></thead>
<tbody>
<tr><th scope="row">Plain Hebbian memory</th><td>Key and value activity</td><td>Outer-product storage; no scalar reward required</td></tr>
<tr><th scope="row">Recovered ALOPEX</th><td>Previous synaptic sign</td><td>Normalized loss difference controls next sign persistence</td></tr>
<tr><th scope="row">Node perturbation</th><td>Presynaptic activity × independently sampled neuronal perturbation</td><td>Reward modulates eligibility; specific assumptions matter</td></tr>
<tr><th scope="row">OU adaptation</th><td>Deviation from persistent mean</td><td>Reward relative to baseline shifts persistent mean</td></tr>
</tbody></table>
</div>

In the memoryless Ornstein–Uhlenbeck (OU) model, the instantaneous reward is $r=R(\theta)$ and $\bar r$ is its running baseline. The exploratory state $\theta$ and the persistent mean $\mu$ obey

<span class="cnd-equation-number" id="eq-i-3">Equation (I.3)</span>

$$
\begin{aligned}
d\theta&=\lambda(\mu-\theta)dt+\Sigma dW,\\
d\mu&=\eta(r-\bar r)(\theta-\mu)dt,\\
d\bar r&=\kappa(r-\bar r)dt.
\end{aligned}
$$

For frozen $\mu$, stationary Gaussian deviation $\epsilon=\theta-\mu$ and scalar rate $\lambda\gt 0$, the covariance is $C=\Sigma\Sigma^\top/(2\lambda)$. Gaussian integration by parts, with a constant baseline independent of the deviation, gives

<span class="cnd-equation-number" id="eq-i-4">Equation (I.4)</span>

$$
\begin{aligned}
\widetilde R(\mu)&=\mathbb E[R(\mu+\epsilon)],\\
\mathbb E[(r-\bar r)\epsilon]&=C\nabla_\mu\widetilde R(\mu).
\end{aligned}
$$

Adequate smoothness and integrability are assumed. The result identifies a covariance-weighted smoothed reward gradient; it does not prove a non-gradient mechanism for consolidation. Under a flat reward and a matching baseline, the mean is fixed and the OU deviation has bounded stationary variance, unlike the fixed-amplitude neutral random walk in Chapter V. In the full adaptive process the moving mean and baseline can depend on exploration. The independence assumption is removed for a frozen mean in GCL-05 (Chapter V).

A separate exact check uses independent symmetric signs $s$ and a quadratic loss $L$:

<span class="cnd-equation-number" id="eq-i-5">Equation (I.5)</span>

$$
\frac{\mathbb E[(L(w+\delta s)-L(w))s]}{\delta}
=\nabla L(w).
$$

The linear term survives because $\mathbb E[ss^\top]=I$; cubic sign moments vanish, eliminating the quadratic contribution to the correlation. Selected historical directions need not satisfy these assumptions. This is an established perturbation identity, not a claim of unbiased credit for ALOPEX's history-conditioned transition.

## What a single observation can tell us

Suppose two weights both moved upward. In an additive model, a loss decrease of one unit is consistent with the first weight helping by two units while the second cost one. Exchanging their roles gives the same total. The recovered rule assigns the same probability of keeping each sign in both cases. Even a perfectly measured decrease leaves the identity of the helpful coordinate unresolved.

### A two-coordinate check

Take the linear loss $L(w)=2w_1+w_2$ and start at the origin. With a unit step, the table enumerates all possible sign pairs. Its last two columns multiply the loss change by each sign, as in Equation (I.5). This is a worked example with an exact gradient of $(2,1)$.

<div class="scientific-table-scroll" role="region" aria-label="Table I.3. Exact enumeration under independent, equally likely signs" tabindex="0" style="overflow-x:auto">
<table class="scientific-data-table" style="font-variant-numeric:tabular-nums">
<caption>Table I.3. Exact enumeration under independent, equally likely signs</caption>
<thead><tr><th scope="col">First sign</th><th scope="col" style="text-align:right">Second sign</th><th scope="col" style="text-align:right">Loss change</th><th scope="col" style="text-align:right">First product</th><th scope="col" style="text-align:right">Second product</th></tr></thead>
<tbody>
<tr><th scope="row">+1</th><td style="text-align:right;white-space:nowrap">+1</td><td style="text-align:right;white-space:nowrap">+3</td><td style="text-align:right;white-space:nowrap">+3</td><td style="text-align:right;white-space:nowrap">+3</td></tr>
<tr><th scope="row">+1</th><td style="text-align:right;white-space:nowrap">−1</td><td style="text-align:right;white-space:nowrap">+1</td><td style="text-align:right;white-space:nowrap">+1</td><td style="text-align:right;white-space:nowrap">−1</td></tr>
<tr><th scope="row">−1</th><td style="text-align:right;white-space:nowrap">+1</td><td style="text-align:right;white-space:nowrap">−1</td><td style="text-align:right;white-space:nowrap">+1</td><td style="text-align:right;white-space:nowrap">−1</td></tr>
<tr><th scope="row">−1</th><td style="text-align:right;white-space:nowrap">−1</td><td style="text-align:right;white-space:nowrap">−3</td><td style="text-align:right;white-space:nowrap">+3</td><td style="text-align:right;white-space:nowrap">+3</td></tr>
<tr><th scope="row">Mean</th><td style="text-align:right;white-space:nowrap">—</td><td style="text-align:right;white-space:nowrap">0</td><td style="text-align:right;white-space:nowrap">2</td><td style="text-align:right;white-space:nowrap">1</td></tr>
</tbody></table>
</div>

Averaging all four rows recovers the gradient. Sampling only the first and last rows with equal probability keeps both coordinates individually balanced, yet the same calculation gives $(3,3)$. Both signs always move together. The probe covariance has rank one and loses the direction in which the two coordinates move oppositely.

This example isolates the role of the sampling law. For independent resampling, the four outcomes each carry probability one quarter. Conditional on a previous direction in the keep-or-flip process, their probabilities depend on the last loss change. A proof that averages over the first law cannot certify the second. The relevant empirical questions become which directions the learner visits, and how its feedback changes the next visit.

### Checks on the derivation

GCL-01 checked the logistic transitions on 100 random histories with matched scales. It separately enumerated binary perturbations for a quadratic loss and used Gaussian quadrature for a quadratic reward. These checks can catch a sign error or an inconsistent normalization. They have no training set, accuracy endpoint or independent model replicates. Chapter III returns to the information lost when individual examples share one loss signal.

## Discussion

The exact sign-kernel equivalence shows that renaming the actuator does not by itself create a new source of credit. In contrast, OU adaptation explicitly separates the exploratory state from the persistent mean. Its stationary identity explains why a correlation can behave like a gradient estimator without using reverse derivatives. The distinction between the exploratory and persistent states is mechanistic; it is not evidence that the stored computation is better consolidated. Chapter V relaxes baseline independence, while Chapter III investigates which latent contributions can be distinguished from the available measurements.

<span id="scope-of-the-evidence"></span>

## Limitations

The research includes historical reconstructions, synthetic experiments, offline controls, and same-state counterfactuals. None is interchangeable with a modern language-model training result. The two main lines — approximate credit (Chapters III–IV) and stochastic dynamics (V–VIII) — deliberately ask different questions. Historical temperature and denominator schedules, moving-mean dynamics and the effects of correlated observations fall outside the exact identities above. The original Bia full equations have not been verified.

## Conclusion

Correlative feedback is a broad mechanism family, not a single algorithm. In the recovered fixed-amplitude rule it controls directional persistence and innovation; under a different stationary law it may encode a smoothed gradient. We therefore assess each observation operator, eligibility rule and actuator separately.

## References and reproducibility

Sources: [Unnikrishnan & Venugopal, 1994](https://dblp.uni-trier.de/rec/journals/neco/UnnikrishnanV94.html), [Bia, 2001](https://pubmed.ncbi.nlm.nih.gov/11852435/), [Haykin et al., 2004](https://doi.org/10.1109/TSP.2004.831067), [thesis](https://hdl.handle.net/10214/27818). See the full historical account and mathematical appendix in <a href="/pro-log/alopex-partial-negative-result/">Chapter II</a>.

Source records: <a href="https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/general_correlative_learning/GCL01_theory.md">GCL01</a>. Primary context: <a href="https://doi.org/10.1002/9780470171455">Correlative Learning (2007)</a>, <a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC11675197/">OU adaptation</a>, <a href="https://elifesciences.org/articles/20899">reward-modulated recurrent learning</a>.

[Phase I record](https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/consequence_driven_variation/VRA_PHASE_I_SYNTHESIS.md) · <a href="/pro-log/alopex-evidence/">Evidence and technical appendix</a>.

## Continue reading

Next: <a href="/pro-log/alopex-partial-negative-result/">II — ALOPEX: A Partial Negative Result</a>.

<a href="/pro-log/alopex-thread/">Complete research thread</a> · <a href="/pro-log/alopex-evidence/">Evidence and technical appendix</a>.
