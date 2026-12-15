---
slug: /neural-manifold-alopex-v1
title: "Neural Manifold ALOPEX"
description: "A frozen correlative learner, its MLP benchmarks, and the credit-transport failure exposed by a tiny Transformer."
date: 2026-12-12
canonical_url: "https://www.protimroy.com/pro-log/neural-manifold-alopex-v1/"
allow_html: true
options_toc: true
template: article.html
---

<nav class="research-thread-nav" aria-label="ALOPEX research series">
  <a href="/pro-log/alopex-thread/">ALOPEX research thread</a> · <a href="/pro-log/activation-space-alopex/">Activation-space credit</a> · <a href="/pro-log/alopex-partial-negative-result/">Historical negative results</a>
  <span class="research-thread-meta">Chapter IV of IX · Frozen v1.0 RC1, December 12, 2026</span>
</nav>

<aside class="research-audit-erratum" aria-label="December 15 research audit"><p><strong>Technical erratum — December 15, 2026.</strong> The observed rank growth and CPU/Transformer timing failures apply to the registered widths, tasks and transport implementations. NMA uses exact output error and local activation derivatives; it is not classical scalar ALOPEX. Zero of 30 fresh-projection configurations reached the specified 1.2× speedup, not proof that no forward method can ever win. Byte-count reductions are not measured physical bandwidth or energy advantages. <a href="https://github.com/protimroy/alopex_2026/blob/5a2780df1ff2398fec5a274b68dd6e0835d37ccc/docs/AUDIT_ERRATA_2026-12-15.md">Source-level audit and evidence index</a>. <strong>Final archival review: PASS.</strong> A subsequent local re-audit of research commit <a href="https://github.com/protimroy/alopex_2026/commit/5a2780df1ff2398fec5a274b68dd6e0835d37ccc">5a2780d</a> reported all four residual corrections resolved, both repaired notebooks passing Python AST checks with no stale outputs, and historical files unchanged. This closes the documentation and source-integrity audit, not empirical validation of the repairs. <a href="/pro-log/alopex-evidence/#final-archival-audit">Verification scope</a>.</p></aside>



## Abstract

Neural Manifold ALOPEX (NMA) uses supervised vector feedback, passive compact regression and a stochastic signed actuator to approximate hidden-layer credit. The frozen MLP reference is reproducible in the archived environment; its initial 180-run study improves over an adapted scalar-feedback control but not over the strongest backpropagation comparator in most groups. In a tiny Transformer, query-only transport omits task-relevant off-query credit. Later shared-state compression studies show that capturing activity variance is not equivalent to capturing credit, and that estimation and lifting can cost more than exact factored transport. The evidence supports a frozen reference and a negative compression/transport gate, not a production optimizer.

<span id="the-question"></span>

## Introduction

Can correlative learning become a useful learning mechanism if the credit-assignment problem is reformulated in activation space rather than in the full space of synaptic weights?

Classical ALOPEX associates perturbations with their measured objective consequences. A single global objective change is a poor source of differentiated credit for a large network. The earlier activation-space work addressed where measurements are made. Neural Manifold ALOPEX (NMA) asks whether ordinary forward observations, vector supervision and a compact representation of hidden credit can support learning without exact hidden-layer gradients or dedicated perturbation probes.

The objective is not to replace backpropagation universally. This is a research reference, not a production optimizer or a claim of priority over other manifold-learning approaches.

<div class="scientific-metrics">
  <div class="scientific-metric"><span class="scientific-metric-label">Initial benchmark</span><span class="scientific-metric-value">180 runs</span></div>
  <div class="scientific-metric"><span class="scientific-metric-label">Frozen weight-hash replays</span><span class="scientific-metric-value">24/24</span></div>
  <div class="scientific-metric"><span class="scientific-metric-label">MLP reference rank fraction</span><span class="scientific-metric-value">50%</span></div>
</div>

## From global feedback to compact vector credit

Let the hidden preactivation be $Z_l=H_{l-1}W_l$, with row-wise minibatch conventions and bias included in the augmented incoming activation matrix. The frozen reference uses tanh hidden units. For each hidden layer choose an orthonormal feature basis $U_l\in\mathbb R^{d_l\times k_l}$; the reference takes half of the layer width (integer floor, at least one).

The initial basis is estimated from training-only, label-dependent approximate preactivation credit derived from a direct logit regression. Subsequent early-layer refreshes use preactivation PCA on the ordinary minibatch; the final hidden basis remains credit-aware. Bases are refreshed every 200 updates. Compact feedback maps are ridge regressions from reduced post-activation representations (with an intercept) to the next reduced preactivation or output logits. Their sufficient statistics use exponential averaging with coefficient 0.5 and are transported between changing bases.

The output error is $E=\mathrm{softmax}(O)-Y$. With $Q_L=E$ at the output (and no output basis required), approximate hidden credit is propagated recursively:

<span class="cnd-equation-number" id="eq-iv-1">Equation (IV.1)</span>

$$
Q_l=\left[(Q_{l+1}F_l^\top U_l^\top)\odot \phi'(Z_l)\right]U_l.
$$

Here $F_l$ is the corresponding learned compact map. Reduced synaptic credit is $G_l=H_{l-1}^\top Q_l/B$. This recursion is approximate reverse credit transmission, not a purely forward computational schedule.

### What the passive regression identifies

Hold the weights and bases fixed. Center the post-activation matrix $H$ to account for the intercept and omit the bias row of the next weight matrix. Set $U=U_l$, $X=HU$ and $T=W_{l+1}U_{l+1}$. The centered target is $HT$. If $X$ has full column rank, the unregularized slope is

<span class="cnd-equation-number" id="eq-iv-1a">Equation (IV.1a)</span>

$$
\begin{aligned}
F_{\rm LS}&=(X^\top X)^{-1}X^\top HT\\
&=U^\top T+(X^\top X)^{-1}X^\top H(I-UU^\top)T.
\end{aligned}
$$

The second term captures the influence of omitted coordinates. It can persist with unlimited data when discarded activity is predictable from retained activity and contributes to the target. Uncorrelated blocks suffice to remove it. Cancellation through $T$ also suffices. PCA on preactivations offers no guarantee after the nonlinear tanh map. A good predictive fit can therefore give a poor estimate of the projected weight map. RC1 also uses ridge, running statistics and changing bases. The benchmark did not isolate how much error came from each source.

### A sign drawn from compact credit

The RC1 actuator samples a sign for each compact synaptic coordinate. For a credit coordinate $g$,

<span class="cnd-equation-number" id="eq-iv-2">Equation (IV.2)</span>

$$
a(g)=\eta_l\frac{|g|}{\mathrm{RMS}(G_l)+\epsilon},
\qquad p_-=\sigma\left(\frac{g}{D_l+\epsilon}\right).
$$

RC1 initializes $D_l$ to the first mean absolute compact credit and averages its previous value equally with the current mean on later steps. It draws a new sign with probability $p_-$ of a negative move. It stores no preceding sign. With $\epsilon=10^{-12}$ the conditional mean is

<span class="cnd-equation-number" id="eq-iv-2a">Equation (IV.2a)</span>

$$
\mathbb E[M_{l,ij}\mid G_l,D_l]=-a(g)\tanh\!\left(\frac{g}{2(D_l+\epsilon)}\right).
$$

Holding the scales fixed, the mean is proportional to $-g|g|$ near zero and approaches $-\eta_l g/(\mathrm{RMS}(G_l)+\epsilon)$ when the sign saturates. The amplitude varies with credit. Chapter I’s recovered transition retains the previous sign and uses a fixed amplitude. RC1 lifts the compact update as $\Delta W_l=M_l U_l^\top$. The output head uses local supervised SGD. The deterministic control rescales the conditional mean direction to the nominal stochastic movement norm.

<figure class="scientific-figure">
<svg viewBox="0 0 340 220" role="img" aria-labelledby="nma-flow-title nma-flow-desc" xmlns="http://www.w3.org/2000/svg" style="width:100%;height:auto;color:inherit">
<title id="nma-flow-title">NMA reference learning pipeline</title><desc id="nma-flow-desc">Ordinary forward activations and labels feed compact regression and recursive approximate credit. The RC1 actuator generates a compact matrix update that is lifted into parameter space.</desc>
<g fill="none" stroke="currentColor" stroke-opacity=".5"><path d="M170 43V60 M170 96V113 M170 149V166"/><path d="M166 55L170 60L174 55 M166 108L170 113L174 108 M166 161L170 166L174 161"/></g>
<g fill="currentColor" fill-opacity=".06" stroke="currentColor" stroke-opacity=".35"><rect x="24" y="7" width="292" height="36" rx="4"/><rect x="24" y="60" width="292" height="36" rx="4"/><rect x="24" y="113" width="292" height="36" rx="4"/><rect x="24" y="166" width="292" height="36" rx="4"/></g>
<g fill="currentColor" font-family="inherit" font-size="11.5" text-anchor="middle"><text x="170" y="29">Ordinary forward pass + vector supervision</text><text x="170" y="82">Compact regression + recursive credit</text><text x="170" y="135">Credit-scaled sign in k dimensions</text><text x="170" y="188">Lift compact movement into weight space</text></g>
</svg>
<figcaption><span class="figure-label">Figure IV.1. Frozen MLP learning path.</span><span class="figure-explanation">Conceptual schematic, not an experimental plot. Exact hidden gradients are excluded from the candidate; local output and activation derivatives are retained.</span></figcaption>
</figure>

## Experimental design and results

The reference is a tanh MLP with local supervised output updates. The comparator suite distinguishes the stochastic actuator from its deterministic counterpart, approximate credit from conventional gradient learning, and update-matched from CPU-budget-matched comparisons. Subsequent Transformer and v2 interventions are separate diagnostics; they do not modify RC1.

### What v1 demonstrates

The initial benchmark (BENCH-01) comprised 180 paired runs over Digits, synthetic multiclass classification and Breast Cancer Wisconsin tabular classification, two depths, three seeds, five arms, and equal-update and CPU-budget modes. Eighteen timing pilots are separate. NMA improved mean budget-matched test cross-entropy over the adapted scalar-feedback Bia control in all six dataset/depth groups; that control was not a faithful or tuned historical reproduction. The best backpropagation comparator remained better in five of six groups. The deterministic NMA variant improved over stochastic NMA in five groups. This is evidence of a functioning approximate-credit learner, not of a unique stochastic advantage.

On sustained CIFAR-10 training (BENCH-03B-S1), the model was a four-hidden-layer tanh MLP with widths 128/128/128/64. Three paired seeds, 4,000 updates and a separate 25.72 process-CPU-second budget were used. The official test set was evaluated. The rates were inherited from the short-horizon benchmark; NMA's hidden movement decayed while the SGD and DFA reference rates remained constant.

<div class="scientific-table-scroll" style="overflow-x:auto">
<table class="scientific-data-table" style="font-variant-numeric:tabular-nums">
<thead><tr><th scope="col">Learner</th><th scope="col">4,000-step test CE</th><th scope="col">4,000-step CPU s</th><th scope="col">Budget test CE</th><th scope="col">Budget accuracy</th></tr></thead>
<tbody>
<tr><th scope="row">NMA</th><td style="text-align:right">1.6081</td><td style="text-align:right">22.51</td><td style="text-align:right">1.6071</td><td style="text-align:right">44.80%</td></tr>
<tr><th scope="row">NMA deterministic</th><td style="text-align:right">1.6065</td><td style="text-align:right">19.75</td><td style="text-align:right">1.5985</td><td style="text-align:right">45.48%</td></tr>
<tr><th scope="row">DFA</th><td style="text-align:right">1.6337</td><td style="text-align:right">9.81</td><td style="text-align:right">1.7166</td><td style="text-align:right">44.87%</td></tr>
<tr><th scope="row">BP + SGD</th><td style="text-align:right">1.5777</td><td style="text-align:right">9.82</td><td style="text-align:right">1.7237</td><td style="text-align:right">46.23%</td></tr>
</tbody></table></div>

The ordering by cross-entropy reverses mainly because the reference losses rise. Across the [three paired seeds](https://github.com/protimroy/alopex_2026/blob/173a98e262485944a932dc203865e42ffa654242/research/neural_manifold/nma_v1/BENCH03B_S1_results.csv), SGD took 4,000 updates in the fixed-step run and averaged 11,063 in the budget run. Its mean test loss rose by 0.1461 while NMA’s fell by 0.0010. SGD accuracy rose from 45.84% to 46.23%. DFA also had higher loss under the longer budget.

Hard predictions can improve even as confident mistakes become more costly. SGD validation loss rose from 1.5922 to 1.7430. Overfitting, miscalibration and a learning rate poorly matched to the longer horizon are plausible. The two runs do not distinguish these causes. A comparison with validation-selected decay schedules and matched tuning budgets would be needed to attribute an efficiency advantage. The CPU timings also depend on process concurrency.

### Compression is not the same as useful credit

SCALE-P0 evaluated a compensated rank cap of 32, at 800 updates on CIFAR-10 validation data (two seeds). At width 256, reference NMA took 13.72 CPU seconds with CE 1.68930. The compensated cap took 5.36 seconds with CE 1.70618. SGD took 4.76 seconds with CE 1.64792. These are equal-update results, not equal-compute comparisons. The cap passed the short pilot gate, but sustained rank-cap performance remains unconfirmed.

<figure class="scientific-figure">
<div role="img" aria-label="At width 256, half-rank NMA took 13.72 CPU seconds, rank-capped NMA 5.36 seconds, and SGD 4.76 seconds. Validation cross-entropies were 1.68930, 1.70618 and 1.64792 respectively." style="display:grid;gap:.65rem">
<div><div style="display:flex;justify-content:space-between;gap:.5rem"><strong>Reference NMA</strong><span>13.72 s · CE 1.68930</span></div><div style="height:.7rem;border:1px solid currentColor;border-radius:2px"><div style="height:100%;width:98.00915714285715%;background:currentColor;opacity:0.3"></div></div></div>
<div><div style="display:flex;justify-content:space-between;gap:.5rem"><strong>Compensated cap 32</strong><span>5.36 s · CE 1.70618</span></div><div style="height:.7rem;border:1px solid currentColor;border-radius:2px"><div style="height:100%;width:38.28680000000001%;background:currentColor;opacity:0.72"></div></div></div>
<div><div style="display:flex;justify-content:space-between;gap:.5rem"><strong>BP + SGD</strong><span>4.76 s · CE 1.64792</span></div><div style="height:.7rem;border:1px solid currentColor;border-radius:2px"><div style="height:100%;width:34.01270714285714%;background:currentColor;opacity:0.3"></div></div></div>
<div style="display:flex;justify-content:space-between;font-size:.85em"><span>0 s</span><span>14 CPU s</span></div></div>
<figcaption><span class="figure-label">Figure IV.2. Short-horizon compression trade-off.</span><span class="figure-explanation">800 updates, width 256, two seeds. Cap compensation matches nominal Frobenius movement, not functional movement. The cap is an experimental configuration, not RC1.</span><span class="figure-source">Source: <a href="https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/neural_manifold/nma_v1/SCALE_P0_report.md">SCALE-P0</a>.</span></figcaption>
</figure>

A later shared-state diagnostic (SCALE-A4-D1) exposed a further limitation. The cached direct-logit basis increased early-layer credit coverage from 34.60% to 48.10% and expected signed-update cosine from 0.3939 to 0.5748. Yet the independent monitor's realized one-step loss decrease became smaller. The experiment involved a single refresh event, three existing seeds and cloned states. The nonlinear remainder includes higher-order and head interactions; it is not a pure Hessian measurement. Improved alignment alone is therefore insufficient evidence of improved sustained learning.

### A Transformer exposes the missing pathway

A separate hybrid port used a 16,640-trainable-parameter, two-block causal Transformer on synthetic associative recall. It retained exact within-block vector-Jacobian products and replaced cross-block credit with query-position-only passive manifold feedback. This is not a fully backpropagation-free Transformer. In ARCH-03-P0 the stochastic hybrid reached 54.10% accuracy; BP+Bia and BP+AdamW both reached 100%. Freezing the first block actually improved hybrid accuracy to 60.77%.

ARCH-03-D1 isolated the problem on three fresh paired seeds, 600 updates and an independent 2,048-example evaluation set. The same RC1 sign actuator and schedule were retained while exact oracle credit was selectively supplied to first-block boundary token positions.

<figure class="scientific-figure">
<div role="img" aria-label="Mean associative recall accuracy: passive NMA 49.77%, exact query only 56.43%, first block frozen 59.77%, exact query plus key positions 54.80%, exact query plus value positions 100%, full exact 100%." style="display:grid;gap:.65rem">
<div><div style="display:flex;justify-content:space-between;gap:.5rem"><span>Original passive hybrid</span><strong>49.77%</strong></div><div style="height:.7rem;border:1px solid currentColor;border-radius:2px"><div style="height:100%;width:49.77%;background:currentColor;opacity:0.35"></div></div></div>
<div><div style="display:flex;justify-content:space-between;gap:.5rem"><span>Exact query only</span><strong>56.43%</strong></div><div style="height:.7rem;border:1px solid currentColor;border-radius:2px"><div style="height:100%;width:56.43%;background:currentColor;opacity:0.35"></div></div></div>
<div><div style="display:flex;justify-content:space-between;gap:.5rem"><span>First block frozen</span><strong>59.77%</strong></div><div style="height:.7rem;border:1px solid currentColor;border-radius:2px"><div style="height:100%;width:59.77%;background:currentColor;opacity:0.35"></div></div></div>
<div><div style="display:flex;justify-content:space-between;gap:.5rem"><span>Exact query + key positions</span><strong>54.80%</strong></div><div style="height:.7rem;border:1px solid currentColor;border-radius:2px"><div style="height:100%;width:54.8%;background:currentColor;opacity:0.35"></div></div></div>
<div><div style="display:flex;justify-content:space-between;gap:.5rem"><span>Exact query + value positions</span><strong>100.00%</strong></div><div style="height:.7rem;border:1px solid currentColor;border-radius:2px"><div style="height:100%;width:100%;background:currentColor;opacity:0.8"></div></div></div>
<div><div style="display:flex;justify-content:space-between;gap:.5rem"><span>Full exact</span><strong>100.00%</strong></div><div style="height:.7rem;border:1px solid currentColor;border-radius:2px"><div style="height:100%;width:100%;background:currentColor;opacity:0.35"></div></div></div>
<div style="display:flex;justify-content:space-between;font-size:.85em"><span>0%</span><span>100% accuracy</span></div></div>
<figcaption><span class="figure-label">Figure IV.3. Token-credit support determines retrieval performance.</span><span class="figure-explanation">Three paired seeds. The value-position and key-position masks were post-hoc exact-credit oracles. Token positions are not the internal attention V and K derivative channels.</span><span class="figure-source">Source: <a href="https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/neural_manifold/nma_v1/ARCH03_D1_report.md">ARCH-03-D1</a> · <a href="https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/neural_manifold/nma_v1/ARCH03_D1_results.csv">raw results</a>.</span></figcaption>
</figure>

At initialization, 96.71% of first-block boundary credit energy was concentrated at the query token. By step 599 this had fallen to 46.81%. Exact credit at the correct value-token position alone grew from 0.41% to 26.31%.

For an attention-dependent block the exact input credit at token $j$ is

<span class="cnd-equation-number" id="eq-iv-3">Equation (IV.3)</span>

$$
\delta_j=\sum_i J_{ij}^\top\delta_i^{\mathrm{out}},
\qquad J_{ij}=\frac{\partial h_i^{\mathrm{out}}}{\partial h_j}.
$$

Compressing features need not eliminate token dependencies. A query-only estimator sets off-query credit to zero regardless of its importance. The oracle result establishes the importance of these missing pathways in this task, not that attention weights alone recover credit or that the same mask suffices on language modeling.

<span id="subsequent-investigations-december-14-2026"></span>

### Subsequent investigations — credit transport and compression

The preceding specification and cohorts are the frozen v1 record. The following diagnostics are separate from RC1 and do not change its algorithm. They test credit transport and compression rather than treating every intervention as a new NMA version.

<div class="scientific-table-scroll" role="region" aria-label="Subsequent NMA diagnostics" tabindex="0" style="overflow-x:auto">
<table class="scientific-data-table" style="font-variant-numeric:tabular-nums">
<caption>Table IV.1. Subsequent NMA diagnostics</caption>
<thead><tr><th scope="col">Investigation</th><th scope="col">Measured result</th><th scope="col">Decision / limitation</th></tr></thead>
<tbody>
<tr><th scope="row">SCALE-P1 (partial)</th><td>One paired CIFAR-10 width-128 run: CE 1.621324 → 1.627265; CPU 38.27 → 20.40 s</td><td>1.876× fixed-update speedup, 0.98 pp accuracy loss; aggregate gate not satisfied</td></tr>
<tr><th scope="row">V2-02</th><td>Rank-16 activity basis median credit energy 0.8151 vs oracle 0.9731; compact speedup 0.418 vs dense</td><td>Algebra verified, activity geometry and CPU gates failed</td></tr>
<tr><th scope="row">V2-03</th><td>0/30 measured fresh-projection cells reached 1.2× exact factored reference</td><td>Local compute mechanism closed; possible communication saving not measured end to end</td></tr>
<tr><th scope="row">V1/V2 bridge</th><td>3/3 compressed analytical-context runs reached 100% on reused seeds</td><td>Exact query / terminal credit; not a passive correlative learner or speed test</td></tr>
<tr><th scope="row">V2-04</th><td>Learned FFN feedback did not earn promotion</td><td>Identity plus exact attention remains mandatory reference</td></tr>
<tr><th scope="row">V2-05A</th><td>All 18 exact/identity runs reached 100% across depths 2, 4, 8</td><td>Depth-only screen did not establish necessity of FFN estimator; not equivalence</td></tr>
</tbody></table>
</div>

The cost of estimating, refreshing, transporting and lifting a compact credit representation must be counted against the strongest exact factored comparator. The tested compact operators do not establish a general training benefit. The later evidence concerns separate shared-state audits and small retrieval tasks, not language-model scaling.

### Technical comparison — Compressing activity versus credit

The independent GCL studies clarify why a low-dimensional observation basis is not automatically an economical credit representation. Activity variance, task-conditioned credit energy, and identification precision are distinct. The rank-16 V2-02 shared-state screen in the preceding table provides a direct comparison.

<figure class="scientific-figure cnd-figure" data-cnd-figure="nma-energy" aria-label="NMA V2-02 · Rank-16 credit energy captured">
<div class="cnd-bars" role="list" aria-label="NMA V2-02 · Rank-16 credit energy captured; zero baseline, maximum 100 %">
<div class="cnd-bar-row" role="listitem" data-value="81.51"><div class="cnd-bar-label"><span>Activity basis</span><strong>81.51%</strong></div><div class="cnd-bar-track" aria-hidden="true"><div class="cnd-bar-fill" style="width:81.51%"></div></div></div>
<div class="cnd-bar-row" role="listitem" data-value="97.31"><div class="cnd-bar-label"><span>Oracle basis</span><strong>97.31%</strong></div><div class="cnd-bar-track" aria-hidden="true"><div class="cnd-bar-fill" style="width:97.31%"></div></div></div>
</div><figcaption><span class="figure-label">Figure IV.4. NMA V2-02 · Rank-16 credit energy captured</span><span class="figure-explanation">Median measured credit energy in the respective rank-16 bases; oracle uses additional credit information. Compact speedup was 0.418× versus dense, not an efficiency gain.</span><span class="figure-source"><a href="https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/neural_manifold/nma_v2/V2_02_report.md">Source record</a></span></figcaption></figure>

At the tested dimensions, exact factored operators are a stronger reference than an unnecessarily dense implementation. V2-03 found zero of 30 fresh-projection cells reaching its 1.2× gate. Neither the GCL population inverse nor the quadratic AND controls introduce a new credit-transport mechanism. The frozen RC1 and the separate later diagnostic decisions are unchanged. See <a href="/pro-log/activation-space-alopex/">the temporal-identifiability comparison in Chapter III</a> and <a href="/pro-log/alopex-evidence/">the evidence appendix</a>.

### How the activity basis changed during training

The V2-02 comparison used a separate 64-example calibration batch and 64-example diagnostic batch at five checkpoints in each of three exact-credit runs. The diagnostic measured how much squared credit lay in a rank-16 subspace. Fitting a basis to hidden activity is available during ordinary forward computation. Fitting the oracle basis requires exact calibration credit. A random subspace measures how much coverage the rank alone provides.

<figure class="scientific-figure cnd-figure" data-cnd-figure="nma-checkpoints" aria-label="Activity-based credit coverage changed during exact training">
<div class="cnd-bars" role="list" aria-label="Activity-based credit coverage changed during exact training, scale from zero to 100%">
<div class="cnd-bar-row" role="listitem" data-value="49.4864"><div class="cnd-bar-label"><span>Step 0</span><strong>49.4864%</strong></div><div class="cnd-bar-track" aria-hidden="true"><div class="cnd-bar-fill" style="width:49.48640000%"></div></div></div>
<div class="cnd-bar-row" role="listitem" data-value="78.6128"><div class="cnd-bar-label"><span>Step 99</span><strong>78.6128%</strong></div><div class="cnd-bar-track" aria-hidden="true"><div class="cnd-bar-fill" style="width:78.61280000%"></div></div></div>
<div class="cnd-bar-row" role="listitem" data-value="81.5131"><div class="cnd-bar-label"><span>Step 199</span><strong>81.5131%</strong></div><div class="cnd-bar-track" aria-hidden="true"><div class="cnd-bar-fill" style="width:81.51310000%"></div></div></div>
<div class="cnd-bar-row" role="listitem" data-value="90.8715"><div class="cnd-bar-label"><span>Step 299</span><strong>90.8715%</strong></div><div class="cnd-bar-track" aria-hidden="true"><div class="cnd-bar-fill" style="width:90.87150000%"></div></div></div>
<div class="cnd-bar-row" role="listitem" data-value="93.2228"><div class="cnd-bar-label"><span>Step 599</span><strong>93.2228%</strong></div><div class="cnd-bar-track" aria-hidden="true"><div class="cnd-bar-fill" style="width:93.22280000%"></div></div></div>
</div><figcaption><span class="figure-label">Figure IV.5. Activity-based credit coverage changed during exact training</span><span class="figure-explanation">Median held-out credit energy across three seeds per checkpoint. The trajectories used exact credit throughout. A learner using the compact basis from initialization could follow a different path.</span><span class="figure-source"><a href="https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/neural_manifold/nma_v2/V2_02_report.md">Source record</a></span></figcaption></figure>

The last checkpoint alone would suggest adequate coverage. Across all 15 states the activity basis had a median of 81.51% and a minimum of 40.43%, below the required 90% and 80%. The oracle reached 97.31% and 94.11%. At this width the rank could accommodate substantial task information. Choosing the subspace from ordinary activity was the weak link, particularly early in training.

### Accounting for the work of compression

V2-03 used an exact per-head factorization as the reference. It avoided redundant dense work and achieved a median 4.713× kernel speedup over the tokenwise dense implementation. Of 30 measured configurations, four cleared the 1.2× threshold against that stronger reference with cached projections. With current weights projected afresh, lifting included and basis fitting amortized over 100 updates, zero cleared it. The largest planned shape, width 1,024 and length 512, timed out twice and is absent from that denominator.

One configuration illustrates the difference between arithmetic and communication. At width 1,024, length 32 and rank 16, the exact factored payload was 135,040 bytes. Compact transmission required 15,872 bytes plus about 655 bytes per update for amortized basis synchronization. Under the assumed receiver access, that saves a factor of 8.17 in payload while the fresh local calculation runs about 2.08 times slower. This byte count estimates traffic. The study measured neither network latency nor retained credit quality at that width.

## Discussion

The MLP and Transformer results indicate distinct failure modes. A compact basis can miss relevant directions within a token, while a query-only transport operator can miss entire token pathways. Increasing coverage can improve alignment without improving finite loss reduction. The proper comparator is the complete cost and functional output of the strongest exact factored operator, not an artificially dense reference. The deterministic control further weakens any attribution of MLP performance to stochasticity itself.

<span id="the-freeze-decision"></span>

## Limitations

The rank-capped configuration is unpromoted. The tiny Transformer is an archived hybrid diagnostic, not part of the frozen learner. GPU scaling, matched-tuning comparisons and sustained rank-cap validation remain open. No claim of backpropagation replacement, Noise eligibility, priority, or general efficiency is supported. In particular, recurring approximate feedback is not Noise-compliant.

For v2, the immediate scope is economical and structurally complete credit transport across tokens and layers. Spectral shaping, preconditioning and norm regulation are deferred until the credit mechanism warrants them. Continual learning and plasticity are independent scientific questions. This separation prevents a useful negative result from turning into an open-ended optimizer search.

NMA v1.0 RC1 is a frozen NumPy CPU reference of the nominal MECH37 MLP learner. Its deterministic control is retained. The archive was checked for integrity and its learner SHA-256 matched the recorded value:

<pre style="overflow-x:auto"><code>a8abb493f217902da3dc6ee8e7607719e7a20db4ef92db72288e0e86e07c8ef1</code></pre>

The [frozen learner](https://github.com/protimroy/alopex_2026/blob/173a98e262485944a932dc203865e42ffa654242/research/neural_manifold/nma_v1/nma/learner.py), [parity tests](https://github.com/protimroy/alopex_2026/blob/173a98e262485944a932dc203865e42ffa654242/research/neural_manifold/nma_v1/tests/test_parity.py) and [180 benchmark endpoints](https://github.com/protimroy/alopex_2026/blob/173a98e262485944a932dc203865e42ffa654242/research/neural_manifold/nma_v1/results/all_runs.csv) are available together. Run the [reproduction instructions](https://github.com/protimroy/alopex_2026/blob/173a98e262485944a932dc203865e42ffa654242/research/README.md) to verify the source digest and 24 fixed-step weight hashes. All 24 matched during this audit. Numerical libraries can affect bitwise equality. Timed runs can also stop at different update counts.

## Conclusion

We retained RC1 as a frozen reference. The measured coverage and timing results gave us no basis for scaling this implementation. The research question changes in <a href="/pro-log/alopex-consequence-driven-dynamics/">Chapter V</a> from credit engineering to consequence-driven dynamics. See the <a href="/pro-log/alopex-evidence/">evidence appendix</a>. The study does not establish a general efficiency or accuracy advantage for compact approximate credit. The shift to consequence-driven dynamics is a new scientific question, not a promotion of the NMA variant.

<span id="evidence-and-references"></span>

## References and reproducibility

- [Frozen reference documentation](https://github.com/protimroy/alopex_2026/blob/173a98e262485944a932dc203865e42ffa654242/research/neural_manifold/nma_v1/README.md) and [BENCH-01](https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/neural_manifold/nma_v1/BENCH01_report.md): initial benchmarks and parity.
- [BENCH-03B-S1](https://github.com/protimroy/alopex_2026/blob/173a98e262485944a932dc203865e42ffa654242/research/neural_manifold/nma_v1/BENCH03B_S1_report.md): sustained CIFAR-10.
- [SCALE-P0](https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/neural_manifold/nma_v1/SCALE_P0_report.md) and [SCALE-A4-D1](https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/neural_manifold/nma_v1/SCALE_A4_D1_report.md): compression and shared-state geometry.
- [ARCH-03-P0](https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/neural_manifold/nma_v1/ARCH03_P0_report.md) and [ARCH-03-D1](https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/neural_manifold/nma_v1/ARCH03_D1_report.md): separate Transformer hybrid and exact-credit controls.
- Kang et al., [Neural Manifold Noise Correlation](https://proceedings.mlr.press/v306/kang26n.html), ICML 2026: related activation-manifold credit identification via controlled noise. The passive regression approach here should not be confused with that perturbation-based mechanism.

The historical benchmark comparisons retain their original cohorts. The source audit reran the fixed-step parity tests without repeating the full CPU timing study or changing the learner.

Detailed public reports: [V2-02](https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/neural_manifold/nma_v2/V2_02_report.md), [V2-03](https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/neural_manifold/nma_v2/V2_03_report.md), [V1/V2 bridge](https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/neural_manifold/nma_v2/V1_V2_bridge_report.md), [V2-04](https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/neural_manifold/nma_v2/V2_04_report.md), [V2-05A](https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/neural_manifold/nma_v2/V2_05A_report.md). SCALE-P1 is a partial local archival record; a permanent public raw-data release remains outstanding.

<a href="/pro-log/alopex-evidence/">Evidence and technical appendix</a>.

## Continue reading

Previous: <a href="/pro-log/activation-space-alopex/">III — Activation-Space ALOPEX</a>.

Next: <a href="/pro-log/alopex-consequence-driven-dynamics/">V — Consequence-Driven Dynamics</a>.

<a href="/pro-log/alopex-thread/">Complete research thread</a> · <a href="/pro-log/alopex-evidence/">Evidence and technical appendix</a>.
