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

## The original question

Can a neural system learn by correlating its own changes with experienced consequences? ALOPEX began as a correlation-based approach to experimental measurement, and later became a neural learning family. This research follows the neural-learning line without treating all formulations as interchangeable. The original question was whether consequence measurements could supply useful credit without exact reverse derivatives; the later question is what such feedback actually regulates.

## Historical evidence

<div class="scientific-table-scroll" role="region" aria-label="Historical lineages" tabindex="0" style="overflow-x:auto">
<table class="scientific-data-table" style="font-variant-numeric:tabular-nums">
<caption>Historical lineages</caption>
<thead><tr><th scope="col">Work</th><th scope="col">Contribution</th><th scope="col">Evidence boundary</th></tr></thead>
<tbody>
<tr><th scope="row">Unnikrishnan &amp; Venugopal (1994)</th><td>Neural ALOPEX for feedforward and recurrent networks</td><td>Original neural formulation; not the same as every later variant</td></tr>
<tr><th scope="row">Bia (2001)</th><td>ALOPEX-B; derivative-free learning without annealing, as described in the abstract</td><td>Full original equations not verified</td></tr>
<tr><th scope="row">Haykin, Chen &amp; Becker (2004)</th><td>Stochastic correlative learning algorithms</td><td>Broader family; description of B differs from Bia's abstract</td></tr>
<tr><th scope="row">Roy, MSc thesis and recovered code</th><td>Mini-batch correlative neural training</td><td>Recovered translation includes a default gradient-seeded warmup; exact submitted notebook equivalence unresolved</td></tr>
</tbody></table>
</div>

Sources: [Unnikrishnan & Venugopal, 1994](https://dblp.uni-trier.de/rec/journals/neco/UnnikrishnanV94.html), [Bia, 2001](https://pubmed.ncbi.nlm.nih.gov/11852435/), [Haykin et al., 2004](https://doi.org/10.1109/TSP.2004.831067), [thesis](https://hdl.handle.net/10214/27818). See the full historical account and mathematical appendix in <a href="/pro-log/alopex-partial-negative-result/">Chapter II</a>.

## What is being correlated?

Use loss minimization, a fixed coordinate displacement magnitude $\delta>0$, a preceding direction $x_i\in\{-1,1\}$, and a measured same-objective difference $e=L(w_t)-L(w_{t-1})$. One conventional logistic form uses $C_i=\delta x_i e$ and $P(y_i=-1)=\sigma(C_i/T)$, where $T>0$ is a scale. The recovered rule studied in Chapters V–VIII instead expresses the transition as independent keep-or-flip decisions:
$$
\begin{aligned}p&=\sigma(-e/D),\\m&=2p-1\\&=-\tanh(e/(2D)).\end{aligned}
$$
Here $D>0$ is a lagged adaptive normalization state. The next direction $y_i$ equals $x_i$ with probability $p$. Conditional on the same history, the two logistic kernels coincide when $T=\delta D$ and their coordinate draws are independent. Equality of one-step kernels is not proof of historical identity; the scale recurrence and initial state matter.

In the recovered VRA implementation the denominator is a positive lagged exponential average with coefficient 0.5, floor $10^{-12}$, and normalized score clipping at $\pm 50$. The ideal formulas below assume the score is not clipped, or use the clipped score in place of $e/D$. This is not a verified reconstruction of Bia's original recurrence. The archived notebook has a different denominator expression and reset behavior. We retain the label **recovered Bia-inspired rule** throughout.

## Credit is not the same as motion

Backpropagation computes derivatives of a differentiable objective. Consequence feedback measures finite work along an actual path. With a smooth loss,
$$
L(w+s)-L(w)=\int_0^1\nabla L(w+ts)^\top s\,dt.
$$
A scalar work observation need not identify a high-dimensional gradient or assign individual association credit. Conversely a derivative at one endpoint need not identify all finite consequences. These differences motivate the experimental program rather than establishing superiority of either approach.

## Scope of the evidence

The research includes historical reconstructions, synthetic experiments, offline controls, and same-state counterfactuals. None is interchangeable with a modern language-model training result. The two main lines — approximate credit (Chapters III–IV) and stochastic dynamics (V–VIII) — deliberately ask different questions. [Phase I record](https://github.com/protimroy/alopex_2026/blob/research/manifold-credit-synthesis-2026-12-11/research/consequence_driven_variation/VRA_PHASE_I_SYNTHESIS.md).

## GCL-01 — A comparative learning mechanism

*Technical update · December 15, 2026. Independent follow-up study; no new ALOPEX training.*

An independent General Correlative Learning (GCL) investigation separates the observation, eligibility, exploratory state and persistent state. Correlative learning is already a broad established family; the taxonomy is not a novelty claim. A three-factor description is not an equivalence theorem. The original Bia recurrence remains unverified, so the recovered binary rule in this chapter must not be silently identified with the historical algorithm.

<div class="scientific-table-scroll" role="region" aria-label="Mechanism and information access" tabindex="0" style="overflow-x:auto">
<table class="scientific-data-table" style="font-variant-numeric:tabular-nums">
<caption>Mechanism and information access</caption>
<thead><tr><th scope="col">Mechanism</th><th scope="col">Local quantity</th><th scope="col">Consequence / update target</th></tr></thead>
<tbody>
<tr><th scope="row">Plain Hebbian memory</th><td>Key and value activity</td><td>Outer-product storage; no scalar reward required</td></tr>
<tr><th scope="row">Recovered ALOPEX</th><td>Previous synaptic sign</td><td>Normalized loss difference controls next sign persistence</td></tr>
<tr><th scope="row">Node perturbation</th><td>Presynaptic activity × independently sampled neuronal perturbation</td><td>Reward modulates eligibility; specific assumptions matter</td></tr>
<tr><th scope="row">OU adaptation</th><td>Deviation from persistent mean</td><td>Reward relative to baseline shifts persistent mean</td></tr>
</tbody></table>
</div>

In Ornstein–Uhlenbeck (OU) adaptation, the exploratory state $\theta$ and the persistent mean $\mu$ obey
$
\begin{aligned}
d\theta&=\lambda(\mu-\theta)dt+\Sigma dW,\\
d\mu&=\eta(r-\bar r)(\theta-\mu)dt,\\
d\bar r&=\kappa(r-\bar r)dt.
\end{aligned}
$
For frozen $\mu$, stationary Gaussian deviation $\epsilon=\theta-\mu$ and scalar rate $\lambda>0$, the covariance is $C=\Sigma\Sigma^\top/(2\lambda)$. Gaussian integration by parts, with a constant baseline independent of the deviation, gives
$
\begin{aligned}
\widetilde R(\mu)&=\mathbb E[R(\mu+\epsilon)],\\
\mathbb E[(r-\bar r)\epsilon]&=C\nabla_\mu\widetilde R(\mu).
\end{aligned}
$
Adequate smoothness and integrability are assumed. The result identifies a covariance-weighted smoothed reward gradient; it does not prove a non-gradient mechanism for consolidation. Under a flat reward and a matching baseline, the mean is fixed and the OU deviation has bounded stationary variance, unlike the fixed-amplitude neutral random walk in Chapter V. In the full adaptive process the moving mean and baseline can depend on exploration. The independence assumption is removed for a frozen mean in GCL-05 (Chapter V).

A separate exact check uses independent symmetric signs $s$ and a quadratic loss $L$:
$
\frac{\mathbb E[(L(w+\delta s)-L(w))s]}{\delta}
=\nabla L(w).
$
The linear term survives because $\mathbb E[ss^\top]=I$; cubic sign moments vanish, eliminating the quadratic contribution to the correlation. Selected historical directions need not satisfy these assumptions. This is an established perturbation identity, not a claim of unbiased credit for ALOPEX's history-conditioned transition.

Source records: <a href="https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/general_correlative_learning/GCL01_theory.md">GCL01</a>. Primary context: <a href="https://doi.org/10.1002/9780470171455">Correlative Learning (2007)</a>, <a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC11675197/">OU adaptation</a>, <a href="https://elifesciences.org/articles/20899">reward-modulated recurrent learning</a>.

## Continue reading

Next: <a href="/pro-log/alopex-partial-negative-result/">II — ALOPEX: A Partial Negative Result</a>.

<a href="/pro-log/alopex-thread/">Complete research thread</a> · <a href="/pro-log/alopex-evidence/">Evidence and technical appendix</a>.
