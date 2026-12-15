---
slug: /alopex-beyond
title: "IX — Beyond ALOPEX"
description: "Scientific synthesis, remaining questions and separation of future research programs."
date: 2026-12-14
canonical_url: "https://www.protimroy.com/pro-log/alopex-beyond/"
allow_html: true
options_toc: true
template: article.html
---

<nav class="research-thread-nav" aria-label="ALOPEX research series">
<a href="/pro-log/alopex-thread/">ALOPEX research thread</a> · <a href="/pro-log/alopex-evidence/">Evidence and technical appendix</a>
<span class="research-thread-meta">Chapter IX of IX · December 14, 2026</span>
</nav>

<aside class="research-audit-erratum" aria-label="December 15 research audit"><p><strong>Technical erratum — December 15, 2026.</strong> The audit supports keeping the tested differentiable-optimizer campaign closed, not a universal theorem that reverse mode or AdamW dominates every learning problem. Bounded black-box control, a genuinely opaque residual objective and constrained hardware are possible regimes, not established opportunities. April's proposed frozen pretrained / opaque-harness program is not validated by the subsequent from-scratch benchmarks. Any separate pilot must be preregistered and evaluation-matched against strong controls. The independent correlative-learning question about historical information beyond gradient and activation statistics remains open; no new experiment is authorized. <a href="https://github.com/protimroy/alopex_2026/blob/5a2780df1ff2398fec5a274b68dd6e0835d37ccc/docs/AUDIT_ERRATA_2026-12-15.md">Source-level audit and evidence index</a>. <strong>Final archival review: PASS.</strong> A subsequent local re-audit of research commit <a href="https://github.com/protimroy/alopex_2026/commit/5a2780df1ff2398fec5a274b68dd6e0835d37ccc">5a2780d</a> reported all four residual corrections resolved, both repaired notebooks passing Python AST checks with no stale outputs, and historical files unchanged. This closes the documentation and source-integrity audit, not empirical validation of the repairs. <a href="/pro-log/alopex-evidence/#final-archival-audit">Verification scope</a>.</p></aside>



## Abstract

Can consequences measured during learning guide a decision that a conventional learner would otherwise get wrong? The historical studies show that feedback coupled to a network’s own movements can support acquisition. Later controls explain much of the observed behavior through ordinary credit transport, stochastic dynamics and memory geometry. In a 24-seed test on learned tanh features, measuring the full consequence of a rotation improved the choice over a uniform baseline in every seed. The median gain over a second-order prediction was zero. The remaining question concerns the predictive value of a history of consequences when the task changes.

<span id="what-changed-in-the-research-question"></span>

## Introduction

The earlier investigations sought useful alternative credit assignment. The later VRA work examined how consequence-driven stochastic variation forms, organizes and modifies computation. This change is substantive: learning dynamics are not evaluated solely by their optimization speed, and a mechanistic result does not require an optimizer leaderboard.

<span id="december-15-synthesis-what-the-independent-controls-resolved"></span>

## Established results and negative evidence

<div class="scientific-table-scroll" role="region" aria-label="Evidence ledger" tabindex="0" style="overflow-x:auto">
<table class="scientific-data-table" style="font-variant-numeric:tabular-nums">
<caption>Table IX.1. Evidence ledger</caption>
<thead><tr><th scope="col">Status</th><th scope="col">Claim</th><th scope="col">Boundary</th></tr></thead>
<tbody>
<tr><th scope="row">Exact deduction</th><td>History-conditioned binary transition law and squared-step partition</td><td>Recovered rule; not exclusive mathematical novelty</td></tr>
<tr><th scope="row">Bounded intervention</th><td>Feedback alignment enables learning relative to disrupted controls</td><td>Small fully observed tanh tasks</td></tr>
<tr><th scope="row">Empirical observation</th><td>Nonmonotonic feature/readout development; global feedback compounds local harm</td><td>Not causal evidence of improved memory</td></tr>
<tr><th scope="row">Negative / inconclusive</th><td>Special robustness, direction-conditioned stability, remapping advantage</td><td>Not a universal null or equivalence</td></tr>
<tr><th scope="row">Open</th><td>Novel feature acquisition, accessibility, useful correlative regulation</td><td>Requires specific predictions and prior-art controls</td></tr>
</tbody></table>
</div>

The research mission is a mechanistic understanding of how consequence-driven correlative learning influences the formation, organization and evolution of neural computation. The General Correlative Learning studies (GCL-01–07) and Associative Neural Dynamics studies (AND-01–06) tested specific explanations for these findings. These results do not establish a complementary advantage for ALOPEX. They clarify the hypotheses that must survive conventional alternatives.

Two design results connect the measurement and scaling arguments. In <a href="/pro-log/alopex-evidence/#supplemental-scaling-evidence-gcl-03-and-gcl-04">GCL-03 and GCL-04</a>, a trajectory failed to identify curvature outside its observed directions, and two full-rank probe designs conveyed different amounts of information under the same noise model. Both results limit what a history of successful updates can tell us about an untried direction.

<div class="scientific-table-scroll" role="region" aria-label="Evidence and decision ledger" tabindex="0" style="overflow-x:auto">
<table class="scientific-data-table" style="font-variant-numeric:tabular-nums">
<caption>Table IX.2. Evidence and decision ledger</caption>
<thead><tr><th scope="col">Finding</th><th scope="col">Conventional explanation</th><th scope="col">Disposition</th></tr></thead>
<tbody>
<tr><th scope="row">Scalar feedback hides labeled contributions</th><td>Linear inverse problems and known observation design</td><td>Do not reopen generic aggregate-credit estimation</td></tr>
<tr><th scope="row">Persistent exploration smears lag attribution</th><td>Autocovariance, prewhitening, lagged regression</td><td>Close stationary temporal branch</td></tr>
<tr><th scope="row">Exact memory retention can coexist with retrieval loss</th><td>Projection geometry and query alignment</td><td>Close fixed synthetic memory branch</td></tr>
<tr><th scope="row">Joint adaptation loses less accessibility than readout alone</th><td>Initial-linearized Adam and explicit quadratic regression explain most of aggregate gain</td><td>Close synthetic quadratic branch</td></tr>
<tr><th scope="row">Synaptic movement persists without established plasticity</th><td>Fixed step size and conventional stochastic dynamics</td><td>VRA campaign remains closed</td></tr>
</tbody></table>
</div>

<span id="what-is-worth-pursuing"></span>

## What changes when the comparator gets stronger?

The same selection rule can look effective or unnecessary depending on the alternative available to the learner. In the feature experiment, direct scoring uses the old targets to evaluate all 64 proposed changes. A uniformly random choice ignores those targets. First-order prediction uses local slopes. Second-order prediction also uses the curvature along the proposed change. The no-change reference asks whether any intervention is warranted if old recall is the only objective.

<figure class="scientific-figure cnd-figure" data-cnd-figure="feature-selection-wins" aria-label="How often did direct scoring reduce held-out error?">
<div class="cnd-bars" role="list" aria-label="How often did direct scoring reduce held-out error?, scale from zero to 24 / 24">
<div class="cnd-bar-row" role="listitem" data-value="24"><div class="cnd-bar-label"><span>Uniform selection</span><strong>24 / 24</strong></div><div class="cnd-bar-track" aria-hidden="true"><div class="cnd-bar-fill" style="width:100.00000000%"></div></div></div>
<div class="cnd-bar-row" role="listitem" data-value="23"><div class="cnd-bar-label"><span>First order</span><strong>23 / 24</strong></div><div class="cnd-bar-track" aria-hidden="true"><div class="cnd-bar-fill" style="width:95.83333333%"></div></div></div>
<div class="cnd-bar-row" role="listitem" data-value="8"><div class="cnd-bar-label"><span>Second order</span><strong>8 / 24</strong></div><div class="cnd-bar-track" aria-hidden="true"><div class="cnd-bar-fill" style="width:33.33333333%"></div></div></div>
<div class="cnd-bar-row" role="listitem" data-value="15"><div class="cnd-bar-label"><span>Ablation</span><strong>15 / 24</strong></div><div class="cnd-bar-track" aria-hidden="true"><div class="cnd-bar-fill" style="width:62.50000000%"></div></div></div>
<div class="cnd-bar-row" role="listitem" data-value="4"><div class="cnd-bar-label"><span>No change</span><strong>4 / 24</strong></div><div class="cnd-bar-track" aria-hidden="true"><div class="cnd-bar-fill" style="width:16.66666667%"></div></div></div>
</div><figcaption><span class="figure-label">Figure IX.1. How often did direct scoring reduce held-out error?</span><span class="figure-explanation">Strict wins over each reference at 0.80 radians. Ties count separately from losses in Table VIII.6. The same 24 networks appear in every row. The uniform reference is the mean across all possible choices.</span><span class="figure-source"><a href="/pro-log/alopex-evidence/#feature-persistence-record">Source record</a></span></figcaption></figure>

Two comparisons constrain the interpretation. Against second order, 15 of the 24 decisions were identical. Among the nine disagreements, the measured consequence gave lower error eight times. A median of zero is compatible with useful information in some cases. The subset is identifiable only after computing both scores, so it offers no demonstrated way to decide in advance when measuring all candidates is worthwhile.

Against leaving the network alone, direct scoring won just four times. Choosing a less damaging change and improving on the original model are different objectives. The experiment supplies no acquisition benefit to offset that damage. <a href="/pro-log/alopex-stability-adaptability/#feature-rotation-study">Full design and paired outcomes</a>

## Discussion

The strongest remaining questions concern the regulation of productive variation and knowledge accessibility. There is no demonstrated complementary advantage for the recovered rule in ordinary end-to-end differentiable stationary learning. A restricted information regime may provide an independent role for observed consequences, but derivative-free optimization, reward-modulated perturbation and stochastic approximation already occupy that space.

Ornstein–Uhlenbeck adaptation separates an exploratory parameter from an evolving mean; under a frozen mean and stationary Gaussian perturbation, its expected reward-displacement update has a smoothed-gradient interpretation under suitable assumptions. It is not automatically a mechanism for functional consolidation. See [OUA](https://pmc.ncbi.nlm.nih.gov/articles/PMC11675197/) and [Correlative Learning](https://doi.org/10.1002/9780470171455). Historical verification of Bia remains a live research task.

The negative findings are compatible with many possible learning algorithms; they are evidence against particular tested mechanisms rather than a universal impossibility theorem. The central distinction is whether a consequence-driven rule supplies new observations under a real access constraint, or merely reorganizes information already available to a conventional learner. A claimed improvement in learning capacity needs a new-task test at comparable competence and cost, not continued parameter motion.

## Separate research threads

Associative Neural Dynamics studies the acquisition, organization, accessibility and reorganization of associations, motivated by the MLP-as-associative-memory perspective. General Correlative Learning is a separate question-driven theoretical inquiry into observation, eligibility and learning dynamics. Neither is evidence validating ALOPEX, and neither is constrained to extend the recovered rule.

The VRA characterization campaign is closed, not the research subject. Further ALOPEX investigations should begin from a distinct scientific question, a clearly specified information regime, and appropriate conventional controls, rather than automatically modifying the optimizer.

## Research question and falsification requirements

### Proposed study of future feature reuse

Does a feature’s history of responses to perturbations predict when preserving it will accelerate learning of a later task? [Utility-based perturbed gradient descent](https://arxiv.org/abs/2404.00781) already uses estimates of feature or weight importance to regulate change. A new test needs to isolate the information added by a history of measured consequences beyond the corresponding history of local derivatives.

Consider a sequence in which the next task draws four of sixteen feature groups uniformly and independently of the past. Any ranking based only on past observations then has an expected hit fraction of one quarter among the groups it protects. That follows by symmetry for each selected group. Even an exact history of past consequences cannot predict the independent draw. This is a useful negative control for information leakage.

In the main condition, tasks would reuse a recurring subset of features. We would vary how much of the input representation recurs separately from how similar the output mappings are. The distinction matters because the same useful representation can be paired with incompatible labels. [Lee, Goldt and Saxe](https://proceedings.mlr.press/v139/lee21e.html) and [Hiratani](https://papers.nips.cc/paper_files/paper/2024/hash/05cdc7feee41e3572a9a3f4acb773891-Abstract-Conference.html) study these interactions in teacher–student models.

### What would change the conclusion?

The selection rule would commit to a protected subset before seeing the final task. Comparators would use accumulated second-order utility, shuffled historical feedback and the last available score, each with the same number of protected features. The last-score comparison isolates the value of history. An oracle with access to future feature identities would test whether protecting the right subset can help at all.

The primary comparison would measure examples required to reach a fixed new-task target at comparable old-task retention. We would also count the evaluations used to gather the history. If the oracle fails, the benchmark has little power to evaluate protection. If the oracle helps and the measured history ties the derivative history, the case for paying for those measurements weakens. This study remains a proposal.

## Limitations and reproducibility

The [public replay guide](https://github.com/protimroy/alopex_2026/blob/173a98e262485944a932dc203865e42ffa654242/research/README.md) covers the frozen learner and selected experiments. The [feature-rotation code](https://github.com/protimroy/alopex_2026/blob/173a98e262485944a932dc203865e42ffa654242/research/feature_rotation/run.py) regenerates the [paired summary](https://github.com/protimroy/alopex_2026/blob/173a98e262485944a932dc203865e42ffa654242/research/feature_rotation/paired.csv) used in Figure IX.1. Its digest matched on replay. Same-seed checks establish reproducibility on the tested setup. Other historical cohorts rely on archived reports, and independent replication remains open. The <a href="/pro-log/alopex-evidence/">technical appendix</a> identifies the evidence by investigation and makes these limits explicit. [VRA_PHASE_I_SYNTHESIS](https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/consequence_driven_variation/VRA_PHASE_I_SYNTHESIS.md) · [VRA_PHASE_II_SYNTHESIS](https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/consequence_driven_variation/VRA_PHASE_II_SYNTHESIS.md) · [VRA_PHASE_III_SYNTHESIS](https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/consequence_driven_variation/VRA_PHASE_III_SYNTHESIS.md).

## Conclusion

The recovered rule couples a scalar outcome to the persistence of the next movement. We saw that coupling support nonlinear acquisition and compound local harm on the same task. The independent memory studies show how access can change even when stored outputs are preserved. For the tested tanh intervention, direct scoring fell short of its prespecified criteria against second order. A claim about improved future learning still requires evidence from learning a new task.

## Continue reading

Previous: <a href="/pro-log/alopex-stability-adaptability/">VIII — Stability and Adaptability</a>.

<a href="/pro-log/alopex-thread/">Complete research thread</a> · <a href="/pro-log/alopex-evidence/">Evidence and technical appendix</a>.
