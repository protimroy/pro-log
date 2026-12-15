---
slug: /activation-space-alopex
title: "Activation-Space ALOPEX"
description: What happens when correlative learning measures consequences inside a neural network?
canonical_url: "https://www.protimroy.com/pro-log/activation-space-alopex/"
allow_html: true
options_toc: true
template: article.html
---



<nav class="research-thread-nav" aria-label="ALOPEX research series">
  <a href="/pro-log/alopex-thread/">ALOPEX research thread</a> · <a href="/pro-log/alopex-partial-negative-result/">Broader findings</a>
  <span class="research-thread-meta">Chapter III of IX · Original article updated November 22, 2026</span>
</nav>

<aside class="research-audit-erratum" aria-label="December 15 research audit"><p><strong>Technical erratum — December 15, 2026.</strong> The FS-2T / Forward-CS comparison does not isolate coverage: C/S normalizes a smoothed signal by its own smoothed square, with clipping at 0.08. At the first nonzero observation the unclipped ratio approaches 10 (nu=0.99, negligible epsilon), and for constant signal it approaches 1. The basis transport is explicitly heuristic. CNN v70 restricts spatial credit to the channel-DC mode; its ladder is configuration-specific, with timing and pairing concerns. The separate unexecuted repair uses one AdamW forward and paired initialization/data streams; its manifest records its identity, parent, spatial modes and repair flags. The v59 normalize/restore branch is algebraically redundant away from degenerate scales; its suffix indexing and test coverage require further review. Unsupported historical MSE ratios are withdrawn. HFD-JP resident timing uses 16/128 measurement examples, FP16 tangent operands, and must not be paired with canonical FP32 quality as a single experiment. <a href="https://github.com/protimroy/alopex_2026/blob/5a2780df1ff2398fec5a274b68dd6e0835d37ccc/docs/AUDIT_ERRATA_2026-12-15.md">Source-level audit and evidence index</a>. <strong>Final archival review: PASS.</strong> A subsequent local re-audit of research commit <a href="https://github.com/protimroy/alopex_2026/commit/5a2780df1ff2398fec5a274b68dd6e0835d37ccc">5a2780d</a> reported all four residual corrections resolved, both repaired notebooks passing Python AST checks with no stale outputs, and historical files unchanged. This closes the documentation and source-integrity audit, not empirical validation of the repairs. <a href="/pro-log/alopex-evidence/#final-archival-audit">Verification scope</a>.</p></aside>



## Abstract

Hidden activation interventions reduce the dimension at which consequences are measured and preserve example-specific evidence, but do not eliminate the problem of credit identification. The recorded sensor replacement pilot yielded mixed changes (+0.04 and −1.94 percentage points); later learned-credit controls exposed input-dependent hidden Jacobians and substantial compute cost. Independent fixed-state and delayed-consequence identification experiments explain why exact local measurements and persistent eligibility cannot substitute for sufficient observation rank. Conventional lagged regression identifies the tested stationary delayed coefficients but becomes ill-conditioned under highly persistent exploration. The evidence supports a distinction between sensor accuracy, directional coverage, credit transport and actuator cost.

<span id="the-question"></span>

## Introduction

ALOPEX is a family of methods that uses perturbations and their observed consequences to guide learning. In a neural network, the difficult question is not only whether a change improved the loss. It is how to assign that outcome to the parts of the network that caused it.

Activation-Space ALOPEX changes where that question is asked. Instead of perturbing a large vector of weights, it intervenes at a hidden representation, measures the downstream consequence, and uses the input to that layer to construct local parameter evidence. The method retains correlative memory, but it does not eliminate the need for task-relevant measurements or prove that the resulting credit is complete.

The following comparisons test changes in the information available to the learner; they do not claim that ALOPEX replaces backpropagation. They include a single-seed MNIST reproduction, a short sensor-control pilot, and a separate learned-credit hybrid. Their architectures, budgets, and methods differ.

### From Global Consequence To Local Credit

The original ALOPEX work used correlations between perturbations and responses to identify visual receptive fields. Later work adapted correlative learning to feedforward and recurrent neural networks. The recovered mini-batch ALOPEX translation is a narrower historical starting point: its default includes gradient-seeded warmup, so it is not strictly gradient-free throughout. The written thesis is available, but equivalence between the recovered translation and the exact submitted notebook is unresolved.

The subsequent recovered branches changed how consequences were attributed:

<div class="scientific-table-scroll" role="region" aria-label="Recovered credit branches" tabindex="0" style="overflow-x:auto">
<table class="scientific-data-table" style="font-variant-numeric:tabular-nums">
<caption>Table III.1. Recovered credit branches</caption>
<thead><tr><th scope="col">Branch</th><th scope="col">Intervention or measurement</th><th scope="col">What it addressed</th><th scope="col">What remained</th></tr></thead>
<tbody>
<tr><th scope="row">Historical-Credit</th><td>Credit a previous move using a later loss change</td><td>Avoid explicit paired probes</td><td>A global, potentially stale signal</td></tr>
<tr><th scope="row">Same-Batch Replay</th><td>Re-evaluate the same examples after the move</td><td>Improve loss pairing</td><td>Several moving layers can still share one consequence</td></tr>
<tr><th scope="row">Block-Replay</th><td>Restrict a replayed intervention to one block</td><td>Make spatial attribution less ambiguous</td><td>Local credit is still incomplete</td></tr>
<tr><th scope="row">Activation-Space</th><td>Perturb hidden preactivations and reconstruct local evidence</td><td>Change the measurement space</td><td>Finite probes still cover only sampled directions</td></tr>
</tbody></table>
</div>

The archive does not support a complete account of every version between Block-Replay and the recovered Activation-Space branch. Missing versions should not be read as failed experiments.

## Mathematical framework and methods

The sensor-level hypothesis is that differentiating the measurement across examples and moving it to a narrower representation improves the information available for a local update. A separate question is whether the resulting operator is complete and economical. We therefore retain the complete-method controls rather than pool dissimilar models.

### Measuring In Activation Space

Consider a hidden preactivation $a$, an example loss $E$, a direction $u$, and a probe radius $\sigma$. A paired measurement compares the loss after opposite interventions:


<span class="cnd-equation-number" id="eq-iii-1">Equation (III.1)</span>

$$
c=\frac{E(a-\sigma u)-E(a+\sigma u)}{2\sigma}.
$$


The frozen v43 MNIST sensor used all $K=d=1{,}024$ rows of an unnormalized Hadamard matrix per update. It randomly permuted rows and columns and multiplied each example’s probe by an independent scalar sign. That sign exchanges the two evaluations and leaves $cu$ unchanged. Each direction has norm $\sqrt d$. With a uniformly chosen row, $\mathbb E[uu^\top]=I$. Across the complete basis the sample second moment equals the identity exactly.

For smooth loss and fixed direction, $c=-u^\top\nabla E(a)+O(\sigma^2\|u\|^3)$ when the third derivative is bounded. Averaging $cu$ therefore recovers the favorable gradient to first order. Unit-length rows would instead give a factor $1/d$. Full coverage removes the missing-direction error while finite radius still matters. A single intervention moves a distance $\sigma\sqrt d$.

The sensor retains each example’s consequence before combining it with the cached layer inputs. It sets $\sigma=\max(10^{-4},s\,q)$, where $q$ starts at the first batch preactivation RMS and then follows an exponential average with retention 0.98. The relative scale $s$ follows a cosine schedule from 0.03 to 0.005 over 25 epochs. The eight-epoch comparison covers only the start of this schedule.

The recovered hybrid-head variant uses a supervised local output signal. Thus, even when the hidden sensor uses function evaluations, a description of the complete method must also specify what happens at the output and how evidence drives updates.

### The Family Branches

**Activation-Space ALOPEX** uses antithetic hidden interventions, per-example consequences, local reconstruction, and persistent correlative state. Its recovered rule is distinct from the later two-timescale branch.

**Activation-JVP ALOPEX** replaces finite hidden-space consequences with exact directional derivatives while retaining a C/S-style state and clipped update. A recovered digits source establishes a mechanism and update ordering; it is not a fresh rerun or complete recovery of the historical program.

**Two-Timescale Activation-Space ALOPEX** uses function evaluations for its sensor, persistent low-rank C/S state, and a separate full transient path for current credit. Basis refresh and state transport are part of the method; the elementwise slower-state transport is a heuristic, not exact covariance transport.

**Matched-JVP Control** changes the repaired branch's sensor while retaining its C/S comparison target and actuator. This is the short pilot reported below, not a full-horizon final comparison.

**Learned Credit-Map Hybrid** uses sparse directional measurements to train a map from output residuals to hidden credit and applies the reconstructed parameter evidence with AdamW. It changes both persistent representation and actuator, so its complete-method results cannot isolate the effect of a better sensor. It is ALOPEX-inspired, not a purely derivative-free ALOPEX implementation.

### GCL-02 and GCL-07 — Identifiability is not credit strength

The independent GCL theory studies formalize the information bottleneck without assuming a particular network or ALOPEX estimator. Let $G$ stack the gradients of $n$ individual associations in $d$ coordinates, $a$ be known aggregation weights, and $x$ a probe direction. At a fixed state the first-order scalar measurement is

<span class="cnd-equation-number" id="eq-iii-2">Equation (III.2)</span>

$$
e/\delta=a^\top Gx.
$$

For fixed $a$, replacing $G$ by $G+Z$ with $a^\top Z=0$ leaves every such observation unchanged. Even exact finite aggregate evaluations cannot distinguish two differently labeled decompositions of the same loss function. Known component labels or component loss access can remove the ambiguity. Varying both exposures and directions yields design rows $a_t^\top\otimes x_t^\top$ acting on $\operatorname{vec}(G^\top)$. Recovery of unrestricted fixed $G$ requires joint rank $nd$, not merely many observations. In a four-association, eight-coordinate Hadamard construction, fixed aggregation has rank 8 and nullity 24; full crossed exposure and direction design has rank 32. This is an exact linear inverse-problem diagnostic (GCL-02).

### A rank test for example-level feedback

A hidden-layer intervention can reveal more than a batch loss even when both use the same probe. Consider two examples whose directional loss changes are +1 and −1. Their mean is zero. If the incoming activations are 1 and 3, multiplying each change by its own activation before averaging yields −1. Averaging first would erase that signal. This scalar example represents one entry of the outer product used to reconstruct a weight update.

GCL-02 held four association gradients fixed, each with eight coordinates. The target therefore had 32 unknown entries. The experiment varied which examples contributed to each measurement and which direction was probed. Eight Hadamard directions spanned the coordinate space in both designs.

<div class="scientific-table-scroll" role="region" aria-label="Table III.2. Exact identification of four labeled gradients in eight dimensions" tabindex="0" style="overflow-x:auto">
<table class="scientific-data-table" style="font-variant-numeric:tabular-nums">
<caption>Table III.2. Exact identification of four labeled gradients in eight dimensions</caption>
<thead><tr><th scope="col">Exposure design</th><th scope="col" style="text-align:right">Unknowns</th><th scope="col" style="text-align:right">Rank</th><th scope="col" style="text-align:right">Unresolved dimensions</th></tr></thead>
<tbody>
<tr><th scope="row">One fixed average</th><td style="text-align:right;white-space:nowrap">32</td><td style="text-align:right;white-space:nowrap">8</td><td style="text-align:right;white-space:nowrap">24</td></tr>
<tr><th scope="row">Full-rank pair exposures crossed with directions</th><td style="text-align:right;white-space:nowrap">32</td><td style="text-align:right;white-space:nowrap">32</td><td style="text-align:right;white-space:nowrap">0</td></tr>
</tbody></table>
</div>

The second design crossed independent exposure patterns with all eight directions. It supplied more measurements as well as different measurements. The comparison establishes identifiability at a fixed state. Its cost cannot be inferred from the rank increase alone. If the network changes between probes, combining the rows also requires a model of how the gradients change.

A separate check enumerated all 256 sign vectors in eight dimensions. It recovered the aggregate covariance identity even in the setting where individual gradients remained ambiguous. The two tests can succeed simultaneously because they ask for different outputs.

## Results

The evidence consists of distinct frozen neural-network cohorts and a stationary system-identification diagnostic. The latter is not an activation-space neural learning experiment; it isolates the observation geometry that the neural comparisons cannot identify on their own.

### Experiments, Kept Separate

:::interactive alopex-family-evidence.js Recorded experiment outcomes
These are different cohorts, not a combined leaderboard. Percentages are accuracy.
:::

The MNIST table is a **single-seed, eight-epoch** frozen reproduction on a shared-initialization 784-to-1024-to-10 model. Its best test accuracies are descriptive, not an uncertainty estimate. In this run the hybrid-head variant took about 206 seconds versus about 30 seconds for AdamW; equal epochs are not equal compute.

The 390-step pilot used two seeds and held-out training validation. Replacing the repaired derivative-free sensor with matched per-example JVPs changed the two outcomes by **+0.04 and -1.94 percentage points**. The mixed result does not show that exact derivatives are generally unhelpful; it says this substitution did not consistently improve the tested learner in this short pilot.

The learned-credit CIFAR-10 cohort is a different method and experiment. Its three paired seeds, 50-epoch horizon, and residual-MLP architecture must not be pooled with either result above. Its practical five-point engineering criterion is not an equivalence test.

### Exactness Is Not Coverage

An exact directional derivative answers how the loss changes along one chosen direction. A finite difference approximates the same kind of directional measurement, with error that depends on the probe radius and local function. Neither reveals components outside the measured span.

For a gradient $g$ and the orthogonal projector $P_S$ onto the sampled direction span $S$,

<span class="cnd-equation-number" id="eq-iii-3">Equation (III.3)</span>

$$
g=P_Sg+(I-P_S)g.
$$

An exact measurement of the first term does not determine the second without additional assumptions.

Cleaner coefficients can improve what is measured without recovering what is missing. In the separate 64-hidden parameter-JVP sweep, recorded final accuracy increased from 50.56% at one direction to 85.97% at 64 directions while elapsed time rose from about 34 to 539 seconds. That is one run under one protocol, not a universal monotonicity result or a direct comparison with the 1024-hidden activation-space run. An older finite-difference versus JVP frozen control failed its measurement contract and should not be used as a causal comparison.

### What The Results Do And Do Not Show

The experiments show a useful way to restructure the credit problem: intervene in a representation, retain example-level consequences, and reconstruct local parameter evidence. They also show that improving a sensor is not the same as acquiring enough directional coverage.

In the recorded learned-credit residual-MLP scaling family, the depth-32 cohort exceeded the project's five-percentage-point gap criterion. An off-policy layerwise oracle diagnostic at width 512, depth 32 (epoch 20, two calibration seeds) clarifies why: hidden-credit cosine alignment falls monotonically from 0.998 immediately below the linear head (stage 31; 99.4% of the oracle single-layer loss drop) to 0.675 at the earliest stage (stage 0; 37.9% of the oracle loss drop), and even a noise-free fresh mean Jacobian (0.721) or oracle ridge-fitted shared matrix (0.732) cannot recover input-conditioned Jacobian variation across 31 nonlinear blocks. A corrected resident-step benchmark measured 5.203 ms for the hybrid and 2.104 ms for AdamW in one session; that is not end-to-end training throughput. In a separate five-seed CIFAR-10 convolutional probe extension, extending training from 390 to 1,170 steps raised validation accuracy from 39.14% to 42.26% while AdamW rose from 51.95% to 58.06%, widening the gap from 12.80 to 15.79 percentage points. A separate 113.3-million-parameter two-timescale result demonstrates execution, not competitive convergence. No recorded autoregressive small-language-model training result establishes transfer to that setting.

The convolutional gaps use the archived means before rounding. At 390 steps the difference was $51.948-39.144=12.804$ percentage points. At 1,170 steps it was $58.056-42.264=15.792$. Subtracting the two-decimal labels instead shifts each displayed gap by 0.01 point.

### Temporal credit under persistent exploration

GCL-07 uses a stationary scalar AR(1) process $x_t=\rho x_{t-1}+\eta_t$, $|\rho|\lt 1$, with unit marginal variance. The lag vector $X_t=(x_t,\ldots,x_{t-16})^\top$ has covariance $\Gamma_{ij}=\rho^{|i-j|}$. Rewards obey

<span class="cnd-equation-number" id="eq-iii-4">Equation (III.4)</span>

$$
\begin{aligned}
r_t&=h^\top X_t+\xi_t,\\
c&=\mathbb E[X_t r_t]=\Gamma h.
\end{aligned}
$$

The population inverse $h=\Gamma^{-1}c$ is valid when the covariance is invertible. Conditional on the full exogenous design matrix $X$ and independent Gaussian noise of variance $\sigma^2$, least squares has covariance $\sigma^2(X^\top X)^{-1}$. At $\rho=1$ with constant random state only the sum of coefficients is observable. Conditioning worsens before identifiability is lost.

The deliberately conflicting impulse response was

<span class="cnd-equation-number" id="eq-iii-5">Equation (III.5)</span>

$$
\begin{aligned}
r_t={}&x_{t-3}-0.8x_{t-8}\\
&+0.5x_{t-12}-0.7x_{t-13}+\xi_t.
\end{aligned}
$$

Sixteen paired seeds, four persistence levels, two nested budgets (4,096 and 32,768 observations), seven estimators, independent noise SD 0.5. The true lag horizon and persistence are supplied to relevant controls. There are 896 records, not 896 independent seeds.

<div class="scientific-table-scroll" role="region" aria-label="GCL-07 — Median relative coefficient error (%) at N = 32,768" tabindex="0" style="overflow-x:auto">
<table class="scientific-data-table" style="font-variant-numeric:tabular-nums">
<caption>Table III.3. GCL-07 — Median relative coefficient error (%) at N = 32,768</caption>
<thead><tr><th scope="col">Estimator</th><th scope="col" style="text-align:right">0</th><th scope="col" style="text-align:right">0.9</th><th scope="col" style="text-align:right">0.99</th><th scope="col" style="text-align:right">0.999</th></tr></thead>
<tbody>
<tr><th scope="row">Raw correlation</th><td style="text-align:right;white-space:nowrap">2.39</td><td style="text-align:right;white-space:nowrap">99.11</td><td style="text-align:right;white-space:nowrap">96.21</td><td style="text-align:right;white-space:nowrap">99.54</td></tr>
<tr><th scope="row">Population covariance inverse</th><td style="text-align:right;white-space:nowrap">2.39</td><td style="text-align:right;white-space:nowrap">2.99</td><td style="text-align:right;white-space:nowrap">6.49</td><td style="text-align:right;white-space:nowrap">19.49</td></tr>
<tr><th scope="row">Lagged OLS</th><td style="text-align:right;white-space:nowrap">0.67</td><td style="text-align:right;white-space:nowrap">1.89</td><td style="text-align:right;white-space:nowrap">6.11</td><td style="text-align:right;white-space:nowrap">19.34</td></tr>
<tr><th scope="row">Innovation deconvolution</th><td style="text-align:right;white-space:nowrap">2.39</td><td style="text-align:right;white-space:nowrap">2.96</td><td style="text-align:right;white-space:nowrap">6.28</td><td style="text-align:right;white-space:nowrap">18.88</td></tr>
<tr><th scope="row">Prewhitening</th><td style="text-align:right;white-space:nowrap">2.39</td><td style="text-align:right;white-space:nowrap">2.90</td><td style="text-align:right;white-space:nowrap">6.70</td><td style="text-align:right;white-space:nowrap">19.52</td></tr>
<tr><th scope="row">Reward-only baseline</th><td style="text-align:right;white-space:nowrap">13.12</td><td style="text-align:right;white-space:nowrap">16.40</td><td style="text-align:right;white-space:nowrap">22.68</td><td style="text-align:right;white-space:nowrap">31.90</td></tr>
<tr><th scope="row">Matched baseline filtering</th><td style="text-align:right;white-space:nowrap">0.69</td><td style="text-align:right;white-space:nowrap">1.89</td><td style="text-align:right;white-space:nowrap">6.11</td><td style="text-align:right;white-space:nowrap">19.35</td></tr>
</tbody></table>
</div>

<figure class="scientific-figure cnd-figure" data-cnd-figure="gcl07-persistent" aria-label="GCL-07 · Reconstruction at persistence 0.999">
<div class="cnd-bars" role="list" aria-label="GCL-07 · Reconstruction at persistence 0.999; zero baseline, maximum 100 %">
<div class="cnd-bar-row" role="listitem" data-value="99.54250849288728"><div class="cnd-bar-label"><span>Raw correlation</span><strong>99.54%</strong></div><div class="cnd-bar-track" aria-hidden="true"><div class="cnd-bar-fill" style="width:99.54250849288728%"></div></div></div>
<div class="cnd-bar-row" role="listitem" data-value="19.339405604048903"><div class="cnd-bar-label"><span>Lagged OLS</span><strong>19.34%</strong></div><div class="cnd-bar-track" aria-hidden="true"><div class="cnd-bar-fill" style="width:19.339405604048903%"></div></div></div>
<div class="cnd-bar-row" role="listitem" data-value="18.8802085982896"><div class="cnd-bar-label"><span>Innovation deconvolution</span><strong>18.88%</strong></div><div class="cnd-bar-track" aria-hidden="true"><div class="cnd-bar-fill" style="width:18.8802085982896%"></div></div></div>
<div class="cnd-bar-row" role="listitem" data-value="31.895577775054118"><div class="cnd-bar-label"><span>Reward-only baseline</span><strong>31.90%</strong></div><div class="cnd-bar-track" aria-hidden="true"><div class="cnd-bar-fill" style="width:31.895577775054118%"></div></div></div>
<div class="cnd-bar-row" role="listitem" data-value="19.350336840043486"><div class="cnd-bar-label"><span>Matched baseline</span><strong>19.35%</strong></div><div class="cnd-bar-track" aria-hidden="true"><div class="cnd-bar-fill" style="width:19.350336840043486%"></div></div></div>
</div><figcaption><span class="figure-label">Figure III.1. GCL-07 · Reconstruction at persistence 0.999</span><span class="figure-explanation">Relative coefficient L2 error; lower is better. Seed medians, 32,768 observations per seed. No equal-compute or superiority claim.</span><span class="figure-source"><a href="https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/general_correlative_learning/GCL07_theory.md">Source record</a></span></figcaption></figure>

For the four nonzero coefficients, OLS recovers all signs in all 16 seeds at each persistence level; raw correlation does not recover all four signs in any seed at positive persistence (large budget). Median OLS reconstruction error rises from 0.67% to 19.34%, while absolute population signal-prediction RMSE rises only from 0.01039 to 0.01109. The corresponding zero-sum signal SD also falls from 1.5427 to 0.1061; stable absolute error is not stable relative predictive quality.

Why does least squares improve on a known population inverse even at zero persistence? At $\rho=0$ the inverse is the identity, but the observed Gram matrix fluctuates. The raw estimate includes $(X^\top X/N-I)h$ in its error. Least squares removes this term by solving with the observed Gram matrix. Its remaining error depends on the noise and the conditioning of the sampled design.

Let $Q=1-\rho^2$ and define the tag $v_{t-j}=\eta_{t-j}/Q$ with variance $1/Q$. A unit-variance innovation $\eta_{t-j}/\sqrt Q$ would multiply the stated correlations by $\sqrt Q$. With the variance-divided tag the raw reward moment is $z_j=\sum_{k=0}^j\rho^{j-k}h_k$, so $h_j=z_j-\rho z_{j-1}$ (with $z_{-1}=0$). Tag variance grows as persistence approaches one. Filtering reward and regressors with the same linear baseline filter preserves the linear model, whereas filtering only reward changes the target. These are conventional identification controls, not a critique of all reward baselines.

If only $m$ fixed trace cross-moments are retained, with $e_t=WX_t$, then

<span class="cnd-equation-number" id="eq-iii-6">Equation (III.6)</span>

$$
\begin{aligned}
\mathbb E[e_t r_t]&=W\Gamma h,\\
\operatorname{rank}(W\Gamma)&\leq m.
\end{aligned}
$$

Four truncated exponential traces leave 13 unidentified dimensions among 17 coefficients; a constructed unit null vector changes the coefficient vector without changing the four retained moments (residual at most $1.43\times10^{-16}$). This does not constrain all adaptive eligibility systems or other statistics. GCL-07 closes the stationary temporal-identification branch. No new neural learner or ALOPEX advantage is established.

<span id="later-perspective-december-14-2026"></span>

### Why getting four signs right can still miss the important delays

At persistence 0.999, the 4,096-observation least-squares fit got the signs at all four known nonzero lags right in 16 of 16 seeds. When asked to locate those lags by taking the four largest absolute coefficients among all 17, the same fits succeeded in just 7 of 16. The first score gives the evaluator the positions. The second gives it only the count. A spurious coefficient can outrank a genuine coefficient whose sign is correct.

Extending the same trajectories to 32,768 observations raised exact support recovery to 16 of 16 and reduced median relative coefficient error from 60.64% to 19.34%. At the larger budget, innovation deconvolution had slightly lower median coefficient error (18.88%), yet its signal prediction RMSE was 0.03565 compared with 0.01109 for least squares. Highly correlated lag vectors can give similar predictions for quite different coefficients. The choice of endpoint changes which estimator looks stronger. [Seed summaries](https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/general_correlative_learning/GCL07/summary.csv)

## Discussion

Activation-space measurements reduce the dimension of a local probe relative to probing all synaptic coordinates, but they do not remove the information requirement. Structured Hadamard directions can improve coverage; exact directional derivatives do not determine a full gradient without a sufficient span or justified structure. Per-output feedback is more differentiated than a single aggregate signal, but hidden credit remains input- and depth-dependent. For differentiable end-to-end systems, exact backpropagation remains the reference; a useful complementary mechanism is not established by credit estimation alone. Subsequent NMA experiments are consolidated in <a href="/pro-log/neural-manifold-alopex-v1/">Chapter IV</a>. See <a href="/pro-log/alopex-consequence-driven-dynamics/">Chapter V</a> for the separate mechanistic question.

The historical Hadamard implementation and its variants are documented in the <a href="https://github.com/protimroy/alopex_2026/blob/c76e64026d22565538d7930144b77e394d675ee6/current_experimentation/hfd_final_core.py">structured-direction implementation</a> and <a href="https://github.com/protimroy/alopex_2026/blob/c76e64026d22565538d7930144b77e394d675ee6/docs/alopex_master_log.md">research master log</a>. The latter records 98.41% MNIST accuracy for the v42 Adam-slot actuator and 97.28% for the v43 C/S actuator, with widespread clipping in the latter. These are recorded historical variant results, not a new matched-compute replication or an isolated causal estimate of the actuator effect. The relevant conclusion is to separate the measurement geometry from the actuator and its compute cost. The later <a href="/pro-log/alopex-evidence/#supplemental-scaling-audit">ALOPEX-U null gate</a> demonstrates why successful rejection of a zero residual still does not guarantee an economical training procedure.

The connection between the two experimental families is an information restriction, not shared architecture: exact directional coefficients constrain a projection, and delayed scalar outcomes mix historical effects through an input covariance. In both settings a stronger actuator cannot recover an unobserved component without further information. Conversely the population identifiability result is insufficient to guarantee a useful finite-budget learner.

## Limitations

The source's separate schema-v2 campaign remains staging. It cannot support new headline performance, causal, or multiseed conclusions until complete and its release checks pass. No experiment was rerun for this article. The identification experiment supplies the correct lag horizon and, where needed, persistence. It assumes fixed exogenous linear coefficients and independent noise. Its seed-based reconstruction results do not establish general hidden neural credit or improved training.

## Conclusion

Local interventions improve differentiation of the observations, not the fundamental rank requirement. Within the stationary delayed model, conventional methods suffice and the branch is closed. The remaining architectural question is how to preserve relevant token- and input-dependent credit economically; Chapter IV tests that question.

<span id="sources-and-further-reading"></span>

## References and reproducibility

- <a href="/pro-log/alopex-partial-negative-result/">ALOPEX: A Partial Negative Result</a> contains the wider research narrative, derivations, evidence boundaries, references, and reader-data download.
- <a href="/pro-log/assets/alopex/family-frozen-statistics-d86e9abd96be.json">Frozen MNIST and parameter-JVP statistics</a> are the source reader's frozen single-seed record, including the unexecuted large-model arm.
- [Harth and Tzanakou, 1974](https://doi.org/10.1016/0042-6989(74)90024-8), the original receptive-field ALOPEX record.
- [Unnikrishnan and Venugopal, 1994](https://doi.org/10.1162/neco.1994.6.3.469), ALOPEX for feedforward and recurrent networks.
- [Bia, 2001](https://doi.org/10.1142/S0129065701000928), ALOPEX-B.
- [Roy, 2023](https://hdl.handle.net/10214/27818), *Mini-Batch Alopex-b For Training Neural Networks*.

The pilot and learned-credit values are reader-replay summaries from `src/data/chapterCloseEvidence.js`, included in the wider article's evidence download. These are distinct records, not independent replications performed for this page.

Source records: <a href="https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/general_correlative_learning/GCL02_theory.md">GCL02</a> · <a href="https://github.com/protimroy/alopex_2026/blob/173a98e262485944a932dc203865e42ffa654242/research/general_correlative_learning/GCL07_theory.md">GCL07</a>. <a href="https://github.com/protimroy/alopex_2026/tree/635caedd580fdf4d406359fb8dd63f567757dd59/research/general_correlative_learning/GCL07">Executable and verified per-seed results</a>.

<a href="/pro-log/alopex-evidence/">Evidence and technical appendix</a>.

## Continue reading

Previous: <a href="/pro-log/alopex-partial-negative-result/">II — ALOPEX: A Partial Negative Result</a>.

Next: <a href="/pro-log/neural-manifold-alopex-v1/">IV — Neural Manifold ALOPEX</a>.

<a href="/pro-log/alopex-thread/">Complete research thread</a> · <a href="/pro-log/alopex-evidence/">Evidence and technical appendix</a>.
