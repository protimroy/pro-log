# ALOPEX — Evidence and Technical Appendix

Canonical URL: https://www.protimroy.com/pro-log/alopex-evidence/
Author/site attribution: Protim Roy
Published: 2026-12-14

Rendered public text (figures and interactive behavior may be omitted):

#   ALOPEX — Evidence and Technical Appendix 

Shared notation, experiment registry, historical sources, and reproducibility boundaries.

Contents

 ALOPEX research thread (https://www.protimroy.com/pro-log/alopex-thread/)

## Final archival audit

 Verdict: PASS — source and archival integrity (December 15, 2026). The subsequent local re-audit supplied by the author examined research commit 5a2780d (https://github.com/protimroy/alopex_2026/commit/5a2780df1ff2398fec5a274b68dd6e0835d37ccc), the final two commit diffs, notebook JSON and Python syntax, the equation summary and the reference PDF blob hash. It reported no remaining defects among the four tracked follow-up items. The results below are the reported local verification, not a new independent reproduction by the site.

 Final audit disposition and verification scope. 

 | Item | Disposition | Evidence boundary

 | Equation notation | PASS | Eq. 3b and balanced display delimiters in summary and repaired notebook; no duplicate Eq. 4.

 | Bia provenance and scoring | PASS | Reference PDF blob hash 60a0d12237d51d509e09ed47a8c6d158052c8696; current-error scoring and reset distinguished from lagged convention. Full historical algorithm fidelity not established.

 | ALOPEX-U scale | PASS | Illustrative raw norm/cap ratio ≈446; scaled by gap_alpha=0.5, ≈223 before clipping. Not a measured non-null outcome.

 | CNN v70 repair | PASS | Manifest records source, parent, protocol predecessor/revision, spatial modes, paired RNG and single-forward AdamW.

 | Notebook integrity | PASS | Both repaired notebooks passed Python AST checks; no stale outputs; original historical files untouched.

 | Repaired training outcomes | Not tested | No new training, matched timing or full empirical reproduction; selected earlier replay checks remain separately scoped below.

 The archival audit is closed. This does not reopen the tested differentiable optimizer campaign or establish a new algorithm. The separate scientific question about whether experienced consequences provide incremental information beyond gradient and associative-memory statistics remains open.

## How to read the evidence

 Each chapter distinguishes exact mathematical identities, intervention-supported findings, descriptive observations, negative or inconclusive results, and open hypotheses. The chapters synthesize distinct historical cohorts. The audit below identifies the specific calculations and seeded runs that were replayed. Paired seed bootstrap intervals are descriptive and unadjusted, and nested events, draws, swaps and replays are not independent seeds.

## Reproducing the reported comparisons

 The replay guide (https://github.com/protimroy/alopex_2026/blob/173a98e262485944a932dc203865e42ffa654242/research/README.md) gives the environment and exact commands. The verification script (https://github.com/protimroy/alopex_2026/blob/173a98e262485944a932dc203865e42ffa654242/research/replay_reports.py) regenerates the selected tables from seeds and checks their SHA-256 digests. The published scope is as follows.

-  Chapter IV. The RC1 source (https://github.com/protimroy/alopex_2026/blob/173a98e262485944a932dc203865e42ffa654242/research/neural_manifold/nma_v1/nma/learner.py) passed 24 fixed-step hash comparisons. The original benchmark endpoints (https://github.com/protimroy/alopex_2026/blob/173a98e262485944a932dc203865e42ffa654242/research/neural_manifold/nma_v1/results/all_runs.csv) support reanalysis of all 180 runs. The timed matrix was not repeated.
-  Chapters II, V and VIII. The design calculation, the GCL-05 simulation (https://github.com/protimroy/alopex_2026/blob/173a98e262485944a932dc203865e42ffa654242/research/general_correlative_learning/GCL05/verify.py), GCL-06 simulation (https://github.com/protimroy/alopex_2026/blob/173a98e262485944a932dc203865e42ffa654242/research/general_correlative_learning/GCL06/run.py) and AND-04 constrained writes (https://github.com/protimroy/alopex_2026/blob/173a98e262485944a932dc203865e42ffa654242/research/associative_neural_dynamics/AND04/run.py) can be regenerated. The two temporal seed tables and the AND-04 summary matched their archived hashes.
-  Chapters VII and VIII. Reconstruction from the VRA-12A seeds (https://github.com/protimroy/alopex_2026/blob/173a98e262485944a932dc203865e42ffa654242/research/consequence_driven_variation/replay/reconstruct.py) recovered the three first-passage weight arrays exactly. The VRA-13A and VRA-16A seed summaries and all 864 VRA-17A continuations matched their recorded files.
-  Chapters VIII and IX. The rotation protocol (https://github.com/protimroy/alopex_2026/blob/173a98e262485944a932dc203865e42ffa654242/research/feature_rotation/protocol.md), script (https://github.com/protimroy/alopex_2026/blob/173a98e262485944a932dc203865e42ffa654242/research/feature_rotation/run.py) and paired results (https://github.com/protimroy/alopex_2026/blob/173a98e262485944a932dc203865e42ffa654242/research/feature_rotation/paired.csv) support the numerical checks below. The proposed future-reuse study has no results.

 The replays test deterministic recovery on one setup. They do not increase the number of independent seeds.

## Shared notation

 Table A.1. Notation 

 | Symbol | Meaning

 | w | Parameter vector

 | d | Parameter dimension

 | x, y | Preceding and next sign vectors

 | δ | Fixed coordinate amplitude

 | e | Preceding same-objective loss difference

 | D | Positive adaptive normalization scale

 | p, m | Keep probability and signed persistence

 | J | Observable Jacobian

 | CE / BCE | Multiclass / binary cross-entropy

 | IID | Independent identically distributed draws

## Experiment registry

 Table A.2. Consequence-driven variation campaign 

 | Identifier | Question | Chapter

 | VRA-01 (https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/consequence_driven_variation/VRA01_report.md) | Simplified global orientation | V

 | VRA-02A (https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/consequence_driven_variation/VRA02A_report.md) | Sensitivity estimation; separate perturbation diagnostic | V

 | VRA-03A (https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/consequence_driven_variation/VRA03A_report.md) | Hybrid loss/replay | V

 | VRA-04 (https://github.com/protimroy/alopex_2026/blob/173a98e262485944a932dc203865e42ffa654242/research/consequence_driven_variation/VRA04_report.md) | Conditional binary kernel and gradient-work ambiguity | I, V

 | VRA-05 (https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/consequence_driven_variation/VRA05_report.md) | Representation drift screen | V

 | VRA-06A (https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/consequence_driven_variation/VRA06A_report.md) | Drift/innovation decomposition and same-state screen | V

 | VRA-07A (https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/consequence_driven_variation/VRA07A_report.md) | Underdetermined implicit-bias screen | V

 | VRA-08A (https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/consequence_driven_variation/VRA08A_report.md) | Pure XOR feature formation | VI

 | VRA-09A (https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/consequence_driven_variation/VRA09A_report.md) | Post-mastery movement and normalization | V

 | VRA-10A (https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/consequence_driven_variation/VRA10A_report.md) | Feature/readout co-evolution | VI

 | VRA-11A (https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/consequence_driven_variation/VRA11A_report.md) | Feedback specificity | VI

 | VRA-12A (https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/consequence_driven_variation/VRA12A_report.md) | Multiple associative mappings | VI, VII

 | VRA-13A (https://github.com/protimroy/alopex_2026/blob/173a98e262485944a932dc203865e42ffa654242/research/consequence_driven_variation/VRA13A_report.md) | Association conflict | VII

 | VRA-14A (https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/consequence_driven_variation/VRA14A_report.md) | Intrinsic functional sensitivity | VIII

 | VRA-15A (https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/consequence_driven_variation/VRA15A_report.md) | Movement-conditioned sensitivity | VIII

 | VRA-16A (https://github.com/protimroy/alopex_2026/blob/173a98e262485944a932dc203865e42ffa654242/research/consequence_driven_variation/VRA16A_report.md) | Objective-switch diagnostic | VIII

 | VRA-17A (https://github.com/protimroy/alopex_2026/blob/173a98e262485944a932dc203865e42ffa654242/research/consequence_driven_variation/VRA17A_report.md) | Common-optimizer remapping | VIII

 Earlier ALOPEX and activation-space evidence is preserved at Chapter II (https://www.protimroy.com/pro-log/alopex-partial-negative-result/) and Chapter III (https://www.protimroy.com/pro-log/activation-space-alopex/); the frozen NMA v1 specification and separate Transformer diagnostic remain in Chapter IV (https://www.protimroy.com/pro-log/neural-manifold-alopex-v1/). The imported historical article includes its own extended mathematical appendix and evidence snapshot. Different cohorts must not be combined into one performance leaderboard.

### Supplemental evidence registry — independent investigations

 Table A.3. GCL and AND coverage through December 15, 2026 

 | Record | Question | Location | Evidence maturity

 | GCL-01 | Conditional equivalence and smoothed gradient | I | Analytical identities

 | GCL-02 | Aggregate observation rank | III | Exact fixed-state check

 | GCL-03 | Unobserved transverse curvature | Appendix / II | Counterexample

 | GCL-04 | Bayesian information and design | Appendix / II | Deterministic design

 | GCL-05 | Baseline temporal filtering | V | Theory and simulation

 | GCL-06 | Delayed rewards and innovation | V | Theory and simulation

 | GCL-07 | Distributed temporal contributions | V | Seeded system identification

 | AND-01 | Query-side alignment | VIII | Synthetic intervention

 | AND-02 | Gram interference | VII | Synthetic memory comparison

 | AND-03 | Exact retention versus access | VII | Sequential exact writes

 | AND-04 | Neighborhood protection | VIII | Constrained writes

 | AND-05 | Feature/readout learning | VI | Paired neural experiment

 | AND-06 | Linearized and quadratic controls | VI | Same-cohort mechanism audit

 Pinned report index: GCL01 (https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/general_correlative_learning/GCL01_theory.md) · GCL02 (https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/general_correlative_learning/GCL02_theory.md) · GCL03 (https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/general_correlative_learning/GCL03_theory.md) · GCL04 (https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/general_correlative_learning/GCL04_theory.md) · GCL05 (https://github.com/protimroy/alopex_2026/blob/173a98e262485944a932dc203865e42ffa654242/research/general_correlative_learning/GCL05_theory.md) · GCL06 (https://github.com/protimroy/alopex_2026/blob/173a98e262485944a932dc203865e42ffa654242/research/general_correlative_learning/GCL06_theory.md) · GCL07 (https://github.com/protimroy/alopex_2026/blob/173a98e262485944a932dc203865e42ffa654242/research/general_correlative_learning/GCL07_theory.md) · AND01 (https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/associative_neural_dynamics/AND01_report.md) · AND02 (https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/associative_neural_dynamics/AND02_report.md) · AND03 (https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/associative_neural_dynamics/AND03_report.md) · AND04 (https://github.com/protimroy/alopex_2026/blob/173a98e262485944a932dc203865e42ffa654242/research/associative_neural_dynamics/AND04_report.md) · AND05 (https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/associative_neural_dynamics/AND05_report.md) · AND06 (https://github.com/protimroy/alopex_2026/blob/173a98e262485944a932dc203865e42ffa654242/research/associative_neural_dynamics/AND06/README.md). The executable result packages for GCL-07 (https://github.com/protimroy/alopex_2026/tree/635caedd580fdf4d406359fb8dd63f567757dd59/research/general_correlative_learning/GCL07) and AND-06 (https://github.com/protimroy/alopex_2026/tree/635caedd580fdf4d406359fb8dd63f567757dd59/research/associative_neural_dynamics/AND06) have same-seed reproduction records and exact local/CI CSV hash matches. The replay guide identifies the additional releases. Remaining records summarize historical archives. The working archive stays private.

## Supplemental scaling audit

 The historical Chapter II reader is retained intact. The later verifier-gated and directional-credit investigations below supplement its original evidence snapshot.

 For a fixed nonzero gradient \(g\in\mathbb R^d\) and a vector of independent, equiprobable signs \(s\), the directional cosine \(c=g^\top s/(\|g\|\sqrt d)\) has mean zero and second moment \(1/d\). Thus its RMS magnitude is \(1/\sqrt d\), approximately 0.886% at \(d=12{,}730\). This is an isotropic random-direction reference, not a bound on adaptive, structured or gradient-conditioned directions. A better directional cosine alone is not a sufficient condition for a better finite step: for quadratic objectives the first-order work and directional curvature both enter the exact loss change (see Chapter V (https://www.protimroy.com/pro-log/alopex-consequence-driven-dynamics/)). A scalar consequence does not identify the separate coordinate derivatives.

 Table A.4. ALOPEX-U frozen Phase B null gate (December 2, 2026) 

 | Criterion | Observed | Decision

 | Fresh U probe events | 75 across five seeds | Pass

 | Accepted corrections | 0/75 | Pass

 | Frozen example-based compute proxy | 480 PE per run | Pass

 | Median relative loss degradation ≤1% | 51.421687% | Fail; archive

 The known-gradient arm executed 240 base steps, versus 120 base steps in the probe/verification arm. All five reported equal-step losses matched exactly, and the U coefficients and applied corrections were zero. This supports the fixed overhead explanation, not a general impossibility result about recovering hidden gradients. PE is the protocol's example-based proxy, not a wall-time or FLOP equivalence. The archived stop record transcribes the workstation audit; raw Parquet files and execution logs were not independently inspected. No later regimes or v0.1 release were authorized by that gate.

 Frozen stop decision and paired endpoints (https://github.com/protimroy/alopex_2026/blob/c76e64026d22565538d7930144b77e394d675ee6/alopex-u/docs/STOP_DECISION_2026-12-02.md) · Predeclared directional-estimation predictions and scope (https://github.com/protimroy/alopex_2026/blob/c76e64026d22565538d7930144b77e394d675ee6/alopex-u/docs/triage_diagnostic_predictions_2026-12-01.md).

### Supplemental scaling evidence — GCL-03 and GCL-04

 At a current point, a gradient is insufficient to predict arbitrary finite work. For a smooth loss the exact integral remainder is

 Equation (A.1)

 \[ \begin{aligned} \Delta L={}&g^\top s\\ &+\int_0^1(1-t)s^\top H(w+ts)s\,dt. \end{aligned} \]

 For quadratic loss, a symmetric finite difference identifies \(s^\top Hs\); a gradient secant identifies \(Hs\). An unrestricted symmetric Hessian in dimension \(d\) has \(d(d+1)/2\) independent entries. In GCL-03, two quadratics with identical gradient \((1,0,0)\) at the origin and Hessians \(\operatorname{diag}(1,1,1)\) and \(\operatorname{diag}(1,9,1)\) agree exactly on losses and gradients at 11 points along the first axis; a step \(0.2e_2\) changes loss by 0.02 versus 0.18. Six independent symmetric directional measurements recover the six Hessian coordinates in dimension three to \(2.22\times10^{-16}\). Historical observations limited to an old span cannot identify arbitrary transverse curvature.

 GCL-04 studies a fixed unknown Gaussian vector \(g\) with prior covariance \(P_0\), exogenous linear measurements \(y=Xg+\epsilon\) and known positive-definite Gaussian noise covariance \(R\). The posterior covariance and mutual information satisfy

 Equation (A.2)

 \[ \begin{aligned} P^{-1}&=P_0^{-1}+X^\top R^{-1}X,\\ M&=P_0^{1/2}X^\top R^{-1}XP_0^{1/2},\\ I(g;y)&=\tfrac12\log\det(I+M). \end{aligned} \]

 For a new independent measurement of variance \(\sigma^2\) along direction \(x\), the incremental information is \(\tfrac12\log(1+x^\top Px/\sigma^2)\). Correlated noise requires conditional innovations or the full covariance. Under an isotropic prior, fixed total design energy and independent isotropic noise, equally spread information eigenvalues maximize log determinant when feasible. Target-specific utility may differ.

 Table A.5. GCL-04 — Eight dimensions, 64 unit directions 

 | Design | Rank | IID information (nats) | AR(1) information (nats)

 | Repeated axis | 1 | 2.087194 | 0.835341

 | Balanced cycling | 8 | 8.788898 | 15.064680

 | Near-collinear | 8 | 2.317093 | 2.639661

Repeated axis0.835 nats

Balanced cycling15.065 nats

Near-collinear2.640 nats

Figure A.1. GCL-04 · Information under correlated noiseExact Gaussian-design information with AR(1) observation noise correlation 0.9. Balanced cycling exploits low-noise contrasts; rank alone does not determine precision.Source record (https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/general_correlative_learning/GCL04_theory.md)

 The near-collinear design has full rank but small minimum information eigenvalue (0.009977 in the IID case). Correlation is not uniformly detrimental: design and noise geometry interact. These deterministic Bayesian calculations do not model measured Bia noise or establish learning sample complexity. They supplement the historical scaling record without modifying its imported source.

 Source records: GCL03 (https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/general_correlative_learning/GCL03_theory.md) · GCL04 (https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/general_correlative_learning/GCL04_theory.md).

## Feature persistence record

 Chapter VIII (https://www.protimroy.com/pro-log/alopex-stability-adaptability/#feature-rotation-study) reports the one-shot retention test. Chapter IX (https://www.protimroy.com/pro-log/alopex-beyond/) uses its comparisons to motivate a proposed study of future reuse. This experiment used fresh task seeds 50620–50643 and an Adam-trained tanh model. It is independent of the VRA acquisition cohort and the AND-05/06 quadratic networks.

### Replication details

 Each seed generated independent standard Gaussian vectors normalized to unit length for the keys and targets. A 16–64–16 bias-free network used initial Gaussian weight standard deviations 1 and 0.05. We optimized the mean squared vector error for 600 full-batch steps with Adam at learning rate 0.015, moment decays 0.9 and 0.999, and numerical offset 10⁻⁸. The original execution used Python 3.12.16 and NumPy 2.3.5.

 Each seed spawned four NumPy random streams in order for training, selection cues, test cues and rotations. To generate a cue, draw a Gaussian direction, remove its component along the key, normalize, and combine it with the key using sine and cosine at 0.55 radians. The same construction rotates each incoming feature vector after normalizing it, then restores its length. Both rotation angles use the same direction. The primary angle was 0.80 radians and the local check used 0.10.

 For each seed and each control, subtract the directly chosen candidate’s test error from the control’s test error. Divide by the mean absolute deviation of the 64 candidate errors from the unchanged network for the scaled endpoint. Compute both medians across 24 seeds. The bootstrap drew 10,000 samples of 24 seeds with replacement and took the 2.5th and 97.5th percentiles of the paired medians. These intervals describe this cohort and are unadjusted for multiple comparisons.

 Table A.6. One-shot rotation study at 0.80 radians. Lower/equal/higher counts refer to held-out MSE, not margin; same 24 paired seeds. 

 | Reference | Lower error | Equal error | Higher error | Median margin gain

 | Uniform selection | 24 | 0 | 0 | +0.013309

 | First order | 23 | 1 | 0 | +0.013045

 | Second order | 8 | 15 | 1 | +0.000000

 | Ablation | 15 | 7 | 2 | +0.000083

 | No change | 4 | 0 | 20 | −0.002615

 Margin is a separate endpoint. At 0.80 rad the archived paired CSV gives margin win/tie/loss counts: uniform mean 24/0/0, first order 22/1/1, second order 7/15/2, ablation 12/7/5, no change 3/0/21. These counts were checked directly against the public paired summary and are not the MSE counts in Table A.6.

### Numerical checks and availability

 The archived run contains 288 rows from 24 seeds, two angles and six conditions. The maximum discrepancy in the direct network prediction check was below 10⁻¹⁵. The scalar loss identity agreed within 6.1 × 10⁻¹⁵, and the derivative check by finite differences agreed within 1.44 × 10⁻⁷. A second execution in the same environment produced byte-identical result tables and manifest. This establishes deterministic replay on that setup. Independent replication remains open.

 The public replay produces the aggregate tables and per-seed outcomes from the specified seeds. The public source is pinned at 173a98e (https://github.com/protimroy/alopex_2026/tree/173a98e262485944a932dc203865e42ffa654242/research/feature_rotation). The working archive is private. Its recorded revision is 37f4a8489fcba2d64d668cce9734a6292df87b5c. The SHA-256 digest of the paired summary is 394ae2fa2d8cfee2e55d54991a370a1bace899af0299a813364e12fead57dadf. These identifiers document which run the tables describe.

## Source records and reproducibility

-  VRA_PHASE_I_SYNTHESIS (https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/consequence_driven_variation/VRA_PHASE_I_SYNTHESIS.md) · VRA_PHASE_II_SYNTHESIS (https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/consequence_driven_variation/VRA_PHASE_II_SYNTHESIS.md) · VRA_PHASE_III_SYNTHESIS (https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/consequence_driven_variation/VRA_PHASE_III_SYNTHESIS.md).
-  Full consequence-driven variation report directory (https://github.com/protimroy/alopex_2026/tree/635caedd580fdf4d406359fb8dd63f567757dd59/research/consequence_driven_variation/).
-  Research repository (https://github.com/protimroy/alopex_2026) and published historical reader (https://www.protimroy.com/pro-log/alopex-partial-negative-result/).
-  MSc thesis (https://hdl.handle.net/10214/27818), Bia 2001, full-text reference PDF (https://github.com/protimroy/alopex_2026/blob/5a2780df1ff2398fec5a274b68dd6e0835d37ccc/reference/alopex-b.pdf), Haykin et al. 2004 (https://doi.org/10.1109/TSP.2004.831067), OUA (https://pmc.ncbi.nlm.nih.gov/articles/PMC11675197/).

 The subsequent local full-text audit identifies Bia (2001), PDF p. 4 Eq. (19), as the positive-decay EMA, p. 8 Eqs. (24)/(26) as lagged scoring, and inconsistent printed signs in Eqs. (18)/(20)/(22). The attribution is to that source audit, rather than a new independent PDF rendering. The sign-repaired notebook incorporates the current absolute error before scoring and retains a small-denominator reset, unlike the recovered lagged-score convention. Full historical algorithm fidelity is not established. Raw experimental archives and independent environment reproduction are not all publicly available. Do not equate the public reports with a complete reproducibility package. Frozen MLP RC1 and later NMA variants are separate mechanisms. This registry is a navigation and provenance aid, not a claim of complete historical coverage.

### December branch provenance

-  NMA / VRA / GCL / AND — 173a98e (https://github.com/protimroy/alopex_2026/tree/173a98e262485944a932dc203865e42ffa654242): independent studies and feature rotation replay.
-  S00 — c2a873d (https://github.com/protimroy/alopex_2026/tree/c2a873ddd3f4fb2f35cff1cff1fd9a48102cbd8d): fixed-radius binary conditional results.
-  Backprop-B — acb66fb (https://github.com/protimroy/alopex_2026/tree/acb66fbf478fd531c3d38a2f26ab2429256b5150): tested temporal mechanism closed.
-  TCES — 3a79067 (https://github.com/protimroy/alopex_2026/tree/3a7906762503bf80934b909561430014c96b2f47): draft with unit-test evidence only, no empirical optimizer claim.

 These are pinned source references, not merged source or a full replay.

## Editorial provenance

 December 14, 2026: nine-chapter consolidation. Preserve existing historical reader and article routes. New prose synthesizes recorded results and does not alter underlying experiments.

 December 15, 2026: Final archival audit and editorial revision integrated corrections into report bodies, kept the source review here, and separated historical proposals from scientific findings. The earlier synthesis integrated the independent GCL and AND records by scientific question and audited report abstracts, conclusions, numbered derivations and figure captions.

 December 15, 2026. Expanded all nine reports with control designs and interpretation. Added the completed tanh feature-rotation study to Chapters VIII and IX. The historical reader and the original experiments retain their original scope.

 Protim Roy (https://www.protimroy.com/) © 2026 · Built with Goku (https://github.com/sea-grass/goku)
