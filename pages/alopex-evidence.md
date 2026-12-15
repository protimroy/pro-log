---
slug: /alopex-evidence
title: "ALOPEX — Evidence and Technical Appendix"
description: "Shared notation, experiment registry, historical sources, and reproducibility boundaries."
date: 2026-12-14
canonical_url: "https://www.protimroy.com/pro-log/alopex-evidence/"
allow_html: true
options_toc: true
template: article.html
---

<a href="/pro-log/alopex-thread/">ALOPEX research thread</a>

<aside class="research-audit-erratum" aria-label="December 15 research audit"><p><strong>Technical erratum — December 15, 2026.</strong> Audit reconciliation: the T-maze CSV contradicts the frozen-GRU incapacity explanation (best per seed 99.80%, 99.61%, 99.32%; final gate still failed; SPSA 25,600 vs 204,800 episodes). Historical q-SNR is not a validated estimator SNR. FS-2T clip saturation and heuristic moment transport confound sensor comparisons; v70 uses DC-only spatial modes, v59 has a redundant normalization branch, early BIA has an EMA sign error and V8 has an exact-gradient warm start. HFD-JP resident timing uses 16/128 examples and mixed precision; quality and timing cohorts are separate. U null overhead is exactly 240/480 PE; non-null normalization risk is untested. For the illustrative first-observation correction, the raw norm/cap ratio is about 446; with gap_alpha=0.5 it is about 223 before clipping. Unsupported MSE ratios are withdrawn. See the linked source-level dispositions for verification limits and December branch provenance. No raw result or preregistered gate has been changed. <a href="https://github.com/protimroy/alopex_2026/blob/5a2780df1ff2398fec5a274b68dd6e0835d37ccc/docs/AUDIT_ERRATA_2026-12-15.md">Source-level audit and evidence index</a>. <strong>Final archival review: PASS.</strong> A subsequent local re-audit of research commit <a href="https://github.com/protimroy/alopex_2026/commit/5a2780df1ff2398fec5a274b68dd6e0835d37ccc">5a2780d</a> reported all four residual corrections resolved, both repaired notebooks passing Python AST checks with no stale outputs, and historical files unchanged. This closes the documentation and source-integrity audit, not empirical validation of the repairs. <a href="/pro-log/alopex-evidence/#final-archival-audit">Verification scope</a>.</p></aside>

## Final archival audit

**Verdict: PASS — source and archival integrity (December 15, 2026).** The subsequent local re-audit supplied by the author examined research commit [5a2780d](https://github.com/protimroy/alopex_2026/commit/5a2780df1ff2398fec5a274b68dd6e0835d37ccc), the final two commit diffs, notebook JSON and Python syntax, the equation summary and the reference PDF blob hash. It reported no remaining defects among the four tracked follow-up items. The results below are the reported local verification, not a new independent reproduction by the site.

<div class="scientific-table-scroll" role="region" aria-label="Final archival audit" tabindex="0" style="overflow-x:auto">
<table class="scientific-data-table" style="font-variant-numeric:tabular-nums">
<caption>Final audit disposition and verification scope.</caption>
<thead><tr><th scope="col">Item</th><th scope="col">Disposition</th><th scope="col">Evidence boundary</th></tr></thead>
<tbody>
<tr><th scope="row">Equation notation</th><td>PASS</td><td>Eq. 3b and balanced display delimiters in summary and repaired notebook; no duplicate Eq. 4.</td></tr>
<tr><th scope="row">Bia provenance and scoring</th><td>PASS</td><td>Reference PDF blob hash 60a0d12237d51d509e09ed47a8c6d158052c8696; current-error scoring and reset distinguished from lagged convention. Full historical algorithm fidelity not established.</td></tr>
<tr><th scope="row">ALOPEX-U scale</th><td>PASS</td><td>Illustrative raw norm/cap ratio ≈446; scaled by gap_alpha=0.5, ≈223 before clipping. Not a measured non-null outcome.</td></tr>
<tr><th scope="row">CNN v70 repair</th><td>PASS</td><td>Manifest records source, parent, protocol predecessor/revision, spatial modes, paired RNG and single-forward AdamW.</td></tr>
<tr><th scope="row">Notebook integrity</th><td>PASS</td><td>Both repaired notebooks passed Python AST checks; no stale outputs; original historical files untouched.</td></tr>
<tr><th scope="row">Repaired training outcomes</th><td>Not tested</td><td>No new training, matched timing or full empirical reproduction; selected earlier replay checks remain separately scoped below.</td></tr>
</tbody></table></div>

The archival audit is closed. This does not reopen the tested differentiable optimizer campaign or establish a new algorithm. The separate scientific question about whether experienced consequences provide incremental information beyond gradient and associative-memory statistics remains open.

## How to read the evidence

Each chapter distinguishes exact mathematical identities, intervention-supported findings, descriptive observations, negative or inconclusive results, and open hypotheses. The chapters synthesize distinct historical cohorts. The audit below identifies the specific calculations and seeded runs that were replayed. Paired seed bootstrap intervals are descriptive and unadjusted, and nested events, draws, swaps and replays are not independent seeds.

## Reproducing the reported comparisons

The [replay guide](https://github.com/protimroy/alopex_2026/blob/173a98e262485944a932dc203865e42ffa654242/research/README.md) gives the environment and exact commands. The [verification script](https://github.com/protimroy/alopex_2026/blob/173a98e262485944a932dc203865e42ffa654242/research/replay_reports.py) regenerates the selected tables from seeds and checks their SHA-256 digests. The published scope is as follows.

- **Chapter IV.** The [RC1 source](https://github.com/protimroy/alopex_2026/blob/173a98e262485944a932dc203865e42ffa654242/research/neural_manifold/nma_v1/nma/learner.py) passed 24 fixed-step hash comparisons. The [original benchmark endpoints](https://github.com/protimroy/alopex_2026/blob/173a98e262485944a932dc203865e42ffa654242/research/neural_manifold/nma_v1/results/all_runs.csv) support reanalysis of all 180 runs. The timed matrix was not repeated.
- **Chapters II, V and VIII.** The design calculation, the [GCL-05 simulation](https://github.com/protimroy/alopex_2026/blob/173a98e262485944a932dc203865e42ffa654242/research/general_correlative_learning/GCL05/verify.py), [GCL-06 simulation](https://github.com/protimroy/alopex_2026/blob/173a98e262485944a932dc203865e42ffa654242/research/general_correlative_learning/GCL06/run.py) and [AND-04 constrained writes](https://github.com/protimroy/alopex_2026/blob/173a98e262485944a932dc203865e42ffa654242/research/associative_neural_dynamics/AND04/run.py) can be regenerated. The two temporal seed tables and the AND-04 summary matched their archived hashes.
- **Chapters VII and VIII.** [Reconstruction from the VRA-12A seeds](https://github.com/protimroy/alopex_2026/blob/173a98e262485944a932dc203865e42ffa654242/research/consequence_driven_variation/replay/reconstruct.py) recovered the three first-passage weight arrays exactly. The VRA-13A and VRA-16A seed summaries and all 864 VRA-17A continuations matched their recorded files.
- **Chapters VIII and IX.** The [rotation protocol](https://github.com/protimroy/alopex_2026/blob/173a98e262485944a932dc203865e42ffa654242/research/feature_rotation/protocol.md), [script](https://github.com/protimroy/alopex_2026/blob/173a98e262485944a932dc203865e42ffa654242/research/feature_rotation/run.py) and [paired results](https://github.com/protimroy/alopex_2026/blob/173a98e262485944a932dc203865e42ffa654242/research/feature_rotation/paired.csv) support the numerical checks below. The proposed future-reuse study has no results.

The replays test deterministic recovery on one setup. They do not increase the number of independent seeds.

## Shared notation

<div class="scientific-table-scroll" role="region" aria-label="Notation" tabindex="0" style="overflow-x:auto">
<table class="scientific-data-table" style="font-variant-numeric:tabular-nums">
<caption>Table A.1. Notation</caption>
<thead><tr><th scope="col">Symbol</th><th scope="col">Meaning</th></tr></thead>
<tbody>
<tr><th scope="row">w</th><td>Parameter vector</td></tr>
<tr><th scope="row">d</th><td>Parameter dimension</td></tr>
<tr><th scope="row">x, y</th><td>Preceding and next sign vectors</td></tr>
<tr><th scope="row">δ</th><td>Fixed coordinate amplitude</td></tr>
<tr><th scope="row">e</th><td>Preceding same-objective loss difference</td></tr>
<tr><th scope="row">D</th><td>Positive adaptive normalization scale</td></tr>
<tr><th scope="row">p, m</th><td>Keep probability and signed persistence</td></tr>
<tr><th scope="row">J</th><td>Observable Jacobian</td></tr>
<tr><th scope="row">CE / BCE</th><td>Multiclass / binary cross-entropy</td></tr>
<tr><th scope="row">IID</th><td>Independent identically distributed draws</td></tr>
</tbody></table>
</div>

## Experiment registry

<div class="scientific-table-scroll" role="region" aria-label="Consequence-driven variation campaign" tabindex="0" style="overflow-x:auto">
<table class="scientific-data-table" style="font-variant-numeric:tabular-nums">
<caption>Table A.2. Consequence-driven variation campaign</caption>
<thead><tr><th scope="col">Identifier</th><th scope="col">Question</th><th scope="col">Chapter</th></tr></thead>
<tbody>
<tr><th scope="row"><a href="https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/consequence_driven_variation/VRA01_report.md">VRA-01</a></th><td>Simplified global orientation</td><td>V</td></tr>
<tr><th scope="row"><a href="https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/consequence_driven_variation/VRA02A_report.md">VRA-02A</a></th><td>Sensitivity estimation; separate perturbation diagnostic</td><td>V</td></tr>
<tr><th scope="row"><a href="https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/consequence_driven_variation/VRA03A_report.md">VRA-03A</a></th><td>Hybrid loss/replay</td><td>V</td></tr>
<tr><th scope="row"><a href="https://github.com/protimroy/alopex_2026/blob/173a98e262485944a932dc203865e42ffa654242/research/consequence_driven_variation/VRA04_report.md">VRA-04</a></th><td>Conditional binary kernel and gradient-work ambiguity</td><td>I, V</td></tr>
<tr><th scope="row"><a href="https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/consequence_driven_variation/VRA05_report.md">VRA-05</a></th><td>Representation drift screen</td><td>V</td></tr>
<tr><th scope="row"><a href="https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/consequence_driven_variation/VRA06A_report.md">VRA-06A</a></th><td>Drift/innovation decomposition and same-state screen</td><td>V</td></tr>
<tr><th scope="row"><a href="https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/consequence_driven_variation/VRA07A_report.md">VRA-07A</a></th><td>Underdetermined implicit-bias screen</td><td>V</td></tr>
<tr><th scope="row"><a href="https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/consequence_driven_variation/VRA08A_report.md">VRA-08A</a></th><td>Pure XOR feature formation</td><td>VI</td></tr>
<tr><th scope="row"><a href="https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/consequence_driven_variation/VRA09A_report.md">VRA-09A</a></th><td>Post-mastery movement and normalization</td><td>V</td></tr>
<tr><th scope="row"><a href="https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/consequence_driven_variation/VRA10A_report.md">VRA-10A</a></th><td>Feature/readout co-evolution</td><td>VI</td></tr>
<tr><th scope="row"><a href="https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/consequence_driven_variation/VRA11A_report.md">VRA-11A</a></th><td>Feedback specificity</td><td>VI</td></tr>
<tr><th scope="row"><a href="https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/consequence_driven_variation/VRA12A_report.md">VRA-12A</a></th><td>Multiple associative mappings</td><td>VI, VII</td></tr>
<tr><th scope="row"><a href="https://github.com/protimroy/alopex_2026/blob/173a98e262485944a932dc203865e42ffa654242/research/consequence_driven_variation/VRA13A_report.md">VRA-13A</a></th><td>Association conflict</td><td>VII</td></tr>
<tr><th scope="row"><a href="https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/consequence_driven_variation/VRA14A_report.md">VRA-14A</a></th><td>Intrinsic functional sensitivity</td><td>VIII</td></tr>
<tr><th scope="row"><a href="https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/consequence_driven_variation/VRA15A_report.md">VRA-15A</a></th><td>Movement-conditioned sensitivity</td><td>VIII</td></tr>
<tr><th scope="row"><a href="https://github.com/protimroy/alopex_2026/blob/173a98e262485944a932dc203865e42ffa654242/research/consequence_driven_variation/VRA16A_report.md">VRA-16A</a></th><td>Objective-switch diagnostic</td><td>VIII</td></tr>
<tr><th scope="row"><a href="https://github.com/protimroy/alopex_2026/blob/173a98e262485944a932dc203865e42ffa654242/research/consequence_driven_variation/VRA17A_report.md">VRA-17A</a></th><td>Common-optimizer remapping</td><td>VIII</td></tr>
</tbody></table>
</div>

Earlier ALOPEX and activation-space evidence is preserved at <a href="/pro-log/alopex-partial-negative-result/">Chapter II</a> and <a href="/pro-log/activation-space-alopex/">Chapter III</a>; the frozen NMA v1 specification and separate Transformer diagnostic remain in <a href="/pro-log/neural-manifold-alopex-v1/">Chapter IV</a>. The imported historical article includes its own extended mathematical appendix and evidence snapshot. Different cohorts must not be combined into one performance leaderboard.

### Supplemental evidence registry — independent investigations

<div class="scientific-table-scroll" role="region" aria-label="GCL and AND coverage through December 15, 2026" tabindex="0" style="overflow-x:auto">
<table class="scientific-data-table" style="font-variant-numeric:tabular-nums">
<caption>Table A.3. GCL and AND coverage through December 15, 2026</caption>
<thead><tr><th scope="col">Record</th><th scope="col">Question</th><th scope="col">Location</th><th scope="col">Evidence maturity</th></tr></thead>
<tbody>
<tr><th scope="row">GCL-01</th><td>Conditional equivalence and smoothed gradient</td><td>I</td><td>Analytical identities</td></tr>
<tr><th scope="row">GCL-02</th><td>Aggregate observation rank</td><td>III</td><td>Exact fixed-state check</td></tr>
<tr><th scope="row">GCL-03</th><td>Unobserved transverse curvature</td><td>Appendix / II</td><td>Counterexample</td></tr>
<tr><th scope="row">GCL-04</th><td>Bayesian information and design</td><td>Appendix / II</td><td>Deterministic design</td></tr>
<tr><th scope="row">GCL-05</th><td>Baseline temporal filtering</td><td>V</td><td>Theory and simulation</td></tr>
<tr><th scope="row">GCL-06</th><td>Delayed rewards and innovation</td><td>V</td><td>Theory and simulation</td></tr>
<tr><th scope="row">GCL-07</th><td>Distributed temporal contributions</td><td>V</td><td>Seeded system identification</td></tr>
<tr><th scope="row">AND-01</th><td>Query-side alignment</td><td>VIII</td><td>Synthetic intervention</td></tr>
<tr><th scope="row">AND-02</th><td>Gram interference</td><td>VII</td><td>Synthetic memory comparison</td></tr>
<tr><th scope="row">AND-03</th><td>Exact retention versus access</td><td>VII</td><td>Sequential exact writes</td></tr>
<tr><th scope="row">AND-04</th><td>Neighborhood protection</td><td>VIII</td><td>Constrained writes</td></tr>
<tr><th scope="row">AND-05</th><td>Feature/readout learning</td><td>VI</td><td>Paired neural experiment</td></tr>
<tr><th scope="row">AND-06</th><td>Linearized and quadratic controls</td><td>VI</td><td>Same-cohort mechanism audit</td></tr>
</tbody></table>
</div>

Pinned report index: <a href="https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/general_correlative_learning/GCL01_theory.md">GCL01</a> · <a href="https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/general_correlative_learning/GCL02_theory.md">GCL02</a> · <a href="https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/general_correlative_learning/GCL03_theory.md">GCL03</a> · <a href="https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/general_correlative_learning/GCL04_theory.md">GCL04</a> · <a href="https://github.com/protimroy/alopex_2026/blob/173a98e262485944a932dc203865e42ffa654242/research/general_correlative_learning/GCL05_theory.md">GCL05</a> · <a href="https://github.com/protimroy/alopex_2026/blob/173a98e262485944a932dc203865e42ffa654242/research/general_correlative_learning/GCL06_theory.md">GCL06</a> · <a href="https://github.com/protimroy/alopex_2026/blob/173a98e262485944a932dc203865e42ffa654242/research/general_correlative_learning/GCL07_theory.md">GCL07</a> · <a href="https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/associative_neural_dynamics/AND01_report.md">AND01</a> · <a href="https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/associative_neural_dynamics/AND02_report.md">AND02</a> · <a href="https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/associative_neural_dynamics/AND03_report.md">AND03</a> · <a href="https://github.com/protimroy/alopex_2026/blob/173a98e262485944a932dc203865e42ffa654242/research/associative_neural_dynamics/AND04_report.md">AND04</a> · <a href="https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/associative_neural_dynamics/AND05_report.md">AND05</a> · <a href="https://github.com/protimroy/alopex_2026/blob/173a98e262485944a932dc203865e42ffa654242/research/associative_neural_dynamics/AND06/README.md">AND06</a>. The executable result packages for <a href="https://github.com/protimroy/alopex_2026/tree/635caedd580fdf4d406359fb8dd63f567757dd59/research/general_correlative_learning/GCL07">GCL-07</a> and <a href="https://github.com/protimroy/alopex_2026/tree/635caedd580fdf4d406359fb8dd63f567757dd59/research/associative_neural_dynamics/AND06">AND-06</a> have same-seed reproduction records and exact local/CI CSV hash matches. The replay guide identifies the additional releases. Remaining records summarize historical archives. The working archive stays private.

## Supplemental scaling audit

The historical Chapter II reader is retained intact. The later verifier-gated and directional-credit investigations below supplement its original evidence snapshot.

For a fixed nonzero gradient $g\in\mathbb R^d$ and a vector of independent, equiprobable signs $s$, the directional cosine $c=g^\top s/(\|g\|\sqrt d)$ has mean zero and second moment $1/d$. Thus its RMS magnitude is $1/\sqrt d$, approximately 0.886% at $d=12{,}730$. This is an isotropic random-direction reference, not a bound on adaptive, structured or gradient-conditioned directions. A better directional cosine alone is not a sufficient condition for a better finite step: for quadratic objectives the first-order work and directional curvature both enter the exact loss change (see <a href="/pro-log/alopex-consequence-driven-dynamics/">Chapter V</a>). A scalar consequence does not identify the separate coordinate derivatives.

<div class="scientific-table-scroll" role="region" aria-label="ALOPEX-U null gate" tabindex="0" style="overflow-x:auto">
<table class="scientific-data-table" style="font-variant-numeric:tabular-nums">
<caption>Table A.4. ALOPEX-U frozen Phase B null gate (December 2, 2026)</caption>
<thead><tr><th scope="col">Criterion</th><th scope="col">Observed</th><th scope="col">Decision</th></tr></thead>
<tbody>
<tr><th scope="row">Fresh U probe events</th><td>75 across five seeds</td><td>Pass</td></tr>
<tr><th scope="row">Accepted corrections</th><td>0/75</td><td>Pass</td></tr>
<tr><th scope="row">Frozen example-based compute proxy</th><td>480 PE per run</td><td>Pass</td></tr>
<tr><th scope="row">Median relative loss degradation ≤1%</th><td>51.421687%</td><td>Fail; archive</td></tr>
</tbody></table>
</div>

The known-gradient arm executed 240 base steps, versus 120 base steps in the probe/verification arm. All five reported equal-step losses matched exactly, and the U coefficients and applied corrections were zero. This supports the fixed overhead explanation, not a general impossibility result about recovering hidden gradients. PE is the protocol's example-based proxy, not a wall-time or FLOP equivalence. The archived stop record transcribes the workstation audit; raw Parquet files and execution logs were not independently inspected. No later regimes or v0.1 release were authorized by that gate.

<a href="https://github.com/protimroy/alopex_2026/blob/c76e64026d22565538d7930144b77e394d675ee6/alopex-u/docs/STOP_DECISION_2026-12-02.md">Frozen stop decision and paired endpoints</a> · <a href="https://github.com/protimroy/alopex_2026/blob/c76e64026d22565538d7930144b77e394d675ee6/alopex-u/docs/triage_diagnostic_predictions_2026-12-01.md">Predeclared directional-estimation predictions and scope</a>.

### Supplemental scaling evidence — GCL-03 and GCL-04

At a current point, a gradient is insufficient to predict arbitrary finite work. For a smooth loss the exact integral remainder is

<span class="cnd-equation-number" id="eq-a-1">Equation (A.1)</span>

$$
\begin{aligned}
\Delta L={}&g^\top s\\
&+\int_0^1(1-t)s^\top H(w+ts)s\,dt.
\end{aligned}
$$

For quadratic loss, a symmetric finite difference identifies $s^\top Hs$; a gradient secant identifies $Hs$. An unrestricted symmetric Hessian in dimension $d$ has $d(d+1)/2$ independent entries. In GCL-03, two quadratics with identical gradient $(1,0,0)$ at the origin and Hessians $\operatorname{diag}(1,1,1)$ and $\operatorname{diag}(1,9,1)$ agree exactly on losses and gradients at 11 points along the first axis; a step $0.2e_2$ changes loss by 0.02 versus 0.18. Six independent symmetric directional measurements recover the six Hessian coordinates in dimension three to $2.22\times10^{-16}$. Historical observations limited to an old span cannot identify arbitrary transverse curvature.

GCL-04 studies a fixed unknown Gaussian vector $g$ with prior covariance $P_0$, exogenous linear measurements $y=Xg+\epsilon$ and known positive-definite Gaussian noise covariance $R$. The posterior covariance and mutual information satisfy

<span class="cnd-equation-number" id="eq-a-2">Equation (A.2)</span>

$$
\begin{aligned}
P^{-1}&=P_0^{-1}+X^\top R^{-1}X,\\
M&=P_0^{1/2}X^\top R^{-1}XP_0^{1/2},\\
I(g;y)&=\tfrac12\log\det(I+M).
\end{aligned}
$$

For a new independent measurement of variance $\sigma^2$ along direction $x$, the incremental information is $\tfrac12\log(1+x^\top Px/\sigma^2)$. Correlated noise requires conditional innovations or the full covariance. Under an isotropic prior, fixed total design energy and independent isotropic noise, equally spread information eigenvalues maximize log determinant when feasible. Target-specific utility may differ.

<div class="scientific-table-scroll" role="region" aria-label="GCL-04 — Eight dimensions, 64 unit directions" tabindex="0" style="overflow-x:auto">
<table class="scientific-data-table" style="font-variant-numeric:tabular-nums">
<caption>Table A.5. GCL-04 — Eight dimensions, 64 unit directions</caption>
<thead><tr><th scope="col">Design</th><th scope="col" style="text-align:right">Rank</th><th scope="col" style="text-align:right">IID information (nats)</th><th scope="col" style="text-align:right">AR(1) information (nats)</th></tr></thead>
<tbody>
<tr><th scope="row">Repeated axis</th><td style="text-align:right;white-space:nowrap">1</td><td style="text-align:right;white-space:nowrap">2.087194</td><td style="text-align:right;white-space:nowrap">0.835341</td></tr>
<tr><th scope="row">Balanced cycling</th><td style="text-align:right;white-space:nowrap">8</td><td style="text-align:right;white-space:nowrap">8.788898</td><td style="text-align:right;white-space:nowrap">15.064680</td></tr>
<tr><th scope="row">Near-collinear</th><td style="text-align:right;white-space:nowrap">8</td><td style="text-align:right;white-space:nowrap">2.317093</td><td style="text-align:right;white-space:nowrap">2.639661</td></tr>
</tbody></table>
</div>

<figure class="scientific-figure cnd-figure" data-cnd-figure="gcl04-information" aria-label="GCL-04 · Information under correlated noise">
<div class="cnd-bars" role="list" aria-label="GCL-04 · Information under correlated noise; zero baseline, maximum 16  nats">
<div class="cnd-bar-row" role="listitem" data-value="0.835341"><div class="cnd-bar-label"><span>Repeated axis</span><strong>0.835 nats</strong></div><div class="cnd-bar-track" aria-hidden="true"><div class="cnd-bar-fill" style="width:5.22088125%"></div></div></div>
<div class="cnd-bar-row" role="listitem" data-value="15.06468"><div class="cnd-bar-label"><span>Balanced cycling</span><strong>15.065 nats</strong></div><div class="cnd-bar-track" aria-hidden="true"><div class="cnd-bar-fill" style="width:94.15424999999999%"></div></div></div>
<div class="cnd-bar-row" role="listitem" data-value="2.639661"><div class="cnd-bar-label"><span>Near-collinear</span><strong>2.640 nats</strong></div><div class="cnd-bar-track" aria-hidden="true"><div class="cnd-bar-fill" style="width:16.49788125%"></div></div></div>
</div><figcaption><span class="figure-label">Figure A.1. GCL-04 · Information under correlated noise</span><span class="figure-explanation">Exact Gaussian-design information with AR(1) observation noise correlation 0.9. Balanced cycling exploits low-noise contrasts; rank alone does not determine precision.</span><span class="figure-source"><a href="https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/general_correlative_learning/GCL04_theory.md">Source record</a></span></figcaption></figure>

The near-collinear design has full rank but small minimum information eigenvalue (0.009977 in the IID case). Correlation is not uniformly detrimental: design and noise geometry interact. These deterministic Bayesian calculations do not model measured Bia noise or establish learning sample complexity. They supplement the historical scaling record without modifying its imported source.

Source records: <a href="https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/general_correlative_learning/GCL03_theory.md">GCL03</a> · <a href="https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/general_correlative_learning/GCL04_theory.md">GCL04</a>.

## Feature persistence record

<a href="/pro-log/alopex-stability-adaptability/#feature-rotation-study">Chapter VIII</a> reports the one-shot retention test. <a href="/pro-log/alopex-beyond/">Chapter IX</a> uses its comparisons to motivate a proposed study of future reuse. This experiment used fresh task seeds 50620–50643 and an Adam-trained tanh model. It is independent of the VRA acquisition cohort and the AND-05/06 quadratic networks.

### Replication details

Each seed generated independent standard Gaussian vectors normalized to unit length for the keys and targets. A 16–64–16 bias-free network used initial Gaussian weight standard deviations 1 and 0.05. We optimized the mean squared vector error for 600 full-batch steps with Adam at learning rate 0.015, moment decays 0.9 and 0.999, and numerical offset 10⁻⁸. The original execution used Python 3.12.16 and NumPy 2.3.5.

Each seed spawned four NumPy random streams in order for training, selection cues, test cues and rotations. To generate a cue, draw a Gaussian direction, remove its component along the key, normalize, and combine it with the key using sine and cosine at 0.55 radians. The same construction rotates each incoming feature vector after normalizing it, then restores its length. Both rotation angles use the same direction. The primary angle was 0.80 radians and the local check used 0.10.

For each seed and each control, subtract the directly chosen candidate’s test error from the control’s test error. Divide by the mean absolute deviation of the 64 candidate errors from the unchanged network for the scaled endpoint. Compute both medians across 24 seeds. The bootstrap drew 10,000 samples of 24 seeds with replacement and took the 2.5th and 97.5th percentiles of the paired medians. These intervals describe this cohort and are unadjusted for multiple comparisons.

<div class="scientific-table-scroll" role="region" aria-label="Table A.6. One-shot rotation study at 0.80 radians. Lower/equal/higher counts refer to held-out MSE, not margin; same 24 paired seeds." tabindex="0" style="overflow-x:auto">
<table class="scientific-data-table" style="font-variant-numeric:tabular-nums">
<caption>Table A.6. One-shot rotation study at 0.80 radians. Lower/equal/higher counts refer to held-out MSE, not margin; same 24 paired seeds.</caption>
<thead><tr><th scope="col">Reference</th><th scope="col" style="text-align:right">Lower error</th><th scope="col" style="text-align:right">Equal error</th><th scope="col" style="text-align:right">Higher error</th><th scope="col" style="text-align:right">Median margin gain</th></tr></thead>
<tbody>
<tr><th scope="row">Uniform selection</th><td style="text-align:right;white-space:nowrap">24</td><td style="text-align:right;white-space:nowrap">0</td><td style="text-align:right;white-space:nowrap">0</td><td style="text-align:right;white-space:nowrap">+0.013309</td></tr>
<tr><th scope="row">First order</th><td style="text-align:right;white-space:nowrap">23</td><td style="text-align:right;white-space:nowrap">1</td><td style="text-align:right;white-space:nowrap">0</td><td style="text-align:right;white-space:nowrap">+0.013045</td></tr>
<tr><th scope="row">Second order</th><td style="text-align:right;white-space:nowrap">8</td><td style="text-align:right;white-space:nowrap">15</td><td style="text-align:right;white-space:nowrap">1</td><td style="text-align:right;white-space:nowrap">+0.000000</td></tr>
<tr><th scope="row">Ablation</th><td style="text-align:right;white-space:nowrap">15</td><td style="text-align:right;white-space:nowrap">7</td><td style="text-align:right;white-space:nowrap">2</td><td style="text-align:right;white-space:nowrap">+0.000083</td></tr>
<tr><th scope="row">No change</th><td style="text-align:right;white-space:nowrap">4</td><td style="text-align:right;white-space:nowrap">0</td><td style="text-align:right;white-space:nowrap">20</td><td style="text-align:right;white-space:nowrap">−0.002615</td></tr>
</tbody></table>
</div>

Margin is a separate endpoint. At 0.80 rad the archived paired CSV gives margin win/tie/loss counts: uniform mean 24/0/0, first order 22/1/1, second order 7/15/2, ablation 12/7/5, no change 3/0/21. These counts were checked directly against the public paired summary and are not the MSE counts in Table A.6.

### Numerical checks and availability

The archived run contains 288 rows from 24 seeds, two angles and six conditions. The maximum discrepancy in the direct network prediction check was below 10⁻¹⁵. The scalar loss identity agreed within 6.1 × 10⁻¹⁵, and the derivative check by finite differences agreed within 1.44 × 10⁻⁷. A second execution in the same environment produced byte-identical result tables and manifest. This establishes deterministic replay on that setup. Independent replication remains open.

The public replay produces the aggregate tables and per-seed outcomes from the specified seeds. The public source is pinned at [173a98e](https://github.com/protimroy/alopex_2026/tree/173a98e262485944a932dc203865e42ffa654242/research/feature_rotation). The working archive is private. Its recorded revision is <code>37f4a8489fcba2d64d668cce9734a6292df87b5c</code>. The SHA-256 digest of the paired summary is <code>394ae2fa2d8cfee2e55d54991a370a1bace899af0299a813364e12fead57dadf</code>. These identifiers document which run the tables describe.

## Source records and reproducibility

- [VRA_PHASE_I_SYNTHESIS](https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/consequence_driven_variation/VRA_PHASE_I_SYNTHESIS.md) · [VRA_PHASE_II_SYNTHESIS](https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/consequence_driven_variation/VRA_PHASE_II_SYNTHESIS.md) · [VRA_PHASE_III_SYNTHESIS](https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/consequence_driven_variation/VRA_PHASE_III_SYNTHESIS.md).
- [Full consequence-driven variation report directory](https://github.com/protimroy/alopex_2026/tree/635caedd580fdf4d406359fb8dd63f567757dd59/research/consequence_driven_variation/).
- [Research repository](https://github.com/protimroy/alopex_2026) and <a href="/pro-log/alopex-partial-negative-result/">published historical reader</a>.
- [MSc thesis](https://hdl.handle.net/10214/27818), [Bia 2001, full-text reference PDF](https://github.com/protimroy/alopex_2026/blob/5a2780df1ff2398fec5a274b68dd6e0835d37ccc/reference/alopex-b.pdf), [Haykin et al. 2004](https://doi.org/10.1109/TSP.2004.831067), [OUA](https://pmc.ncbi.nlm.nih.gov/articles/PMC11675197/).

The subsequent local full-text audit identifies Bia (2001), PDF p. 4 Eq. (19), as the positive-decay EMA, p. 8 Eqs. (24)/(26) as lagged scoring, and inconsistent printed signs in Eqs. (18)/(20)/(22). The attribution is to that source audit, rather than a new independent PDF rendering. The sign-repaired notebook incorporates the current absolute error before scoring and retains a small-denominator reset, unlike the recovered lagged-score convention. Full historical algorithm fidelity is not established. Raw experimental archives and independent environment reproduction are not all publicly available. Do not equate the public reports with a complete reproducibility package. Frozen MLP RC1 and later NMA variants are separate mechanisms. This registry is a navigation and provenance aid, not a claim of complete historical coverage.

### December branch provenance

- [NMA / VRA / GCL / AND — 173a98e](https://github.com/protimroy/alopex_2026/tree/173a98e262485944a932dc203865e42ffa654242): independent studies and feature rotation replay.
- [S00 — c2a873d](https://github.com/protimroy/alopex_2026/tree/c2a873ddd3f4fb2f35cff1cff1fd9a48102cbd8d): fixed-radius binary conditional results.
- [Backprop-B — acb66fb](https://github.com/protimroy/alopex_2026/tree/acb66fbf478fd531c3d38a2f26ab2429256b5150): tested temporal mechanism closed.
- [TCES — 3a79067](https://github.com/protimroy/alopex_2026/tree/3a7906762503bf80934b909561430014c96b2f47): draft with unit-test evidence only, no empirical optimizer claim.

These are pinned source references, not merged source or a full replay.

## Editorial provenance

December 14, 2026: nine-chapter consolidation. Preserve existing historical reader and article routes. New prose synthesizes recorded results and does not alter underlying experiments.

December 15, 2026: Final archival audit and editorial revision integrated corrections into report bodies, kept the source review here, and separated historical proposals from scientific findings. The earlier synthesis integrated the independent GCL and AND records by scientific question and audited report abstracts, conclusions, numbered derivations and figure captions.



December 15, 2026. Expanded all nine reports with control designs and interpretation. Added the completed tanh feature-rotation study to Chapters VIII and IX. The historical reader and the original experiments retain their original scope.
