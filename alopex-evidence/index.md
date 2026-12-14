# ALOPEX — Evidence and Technical Appendix

Canonical URL: https://www.protimroy.com/pro-log/alopex-evidence/
Author/site attribution: Protim Roy
Published: 2026-12-14

Rendered public text (figures and interactive behavior may be omitted):

#   ALOPEX — Evidence and Technical Appendix 

Shared notation, experiment registry, historical sources, and reproducibility boundaries.

Contents

 ALOPEX research thread (https://www.protimroy.com/pro-log/alopex-thread/)

## How to read the evidence

 Each chapter distinguishes exact mathematical identities, intervention-supported findings, descriptive observations, negative or inconclusive results, and open hypotheses. The reports are the source of cohort statistics; the publication does not re-run training. Paired seed bootstrap intervals are descriptive and unadjusted, and nested events, draws, swaps and replays are not independent seeds.

## Shared notation

 Notation 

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

 Consequence-driven variation campaign 

 | Identifier | Question | Chapter

 | VRA-01 (https://github.com/protimroy/alopex_2026/blob/research/manifold-credit-synthesis-2026-12-11/research/consequence_driven_variation/VRA01_report.md) | Simplified global orientation | V

 | VRA-02A (https://github.com/protimroy/alopex_2026/blob/research/manifold-credit-synthesis-2026-12-11/research/consequence_driven_variation/VRA02A_report.md) | Sensitivity estimation; separate perturbation diagnostic | V

 | VRA-03A (https://github.com/protimroy/alopex_2026/blob/research/manifold-credit-synthesis-2026-12-11/research/consequence_driven_variation/VRA03A_report.md) | Hybrid loss/replay | V

 | VRA-04 (https://github.com/protimroy/alopex_2026/blob/research/manifold-credit-synthesis-2026-12-11/research/consequence_driven_variation/VRA04_report.md) | Conditional binary kernel and gradient-work ambiguity | I, V

 | VRA-05 (https://github.com/protimroy/alopex_2026/blob/research/manifold-credit-synthesis-2026-12-11/research/consequence_driven_variation/VRA05_report.md) | Representation drift screen | V

 | VRA-06A (https://github.com/protimroy/alopex_2026/blob/research/manifold-credit-synthesis-2026-12-11/research/consequence_driven_variation/VRA06A_report.md) | Drift/innovation decomposition and same-state screen | V

 | VRA-07A (https://github.com/protimroy/alopex_2026/blob/research/manifold-credit-synthesis-2026-12-11/research/consequence_driven_variation/VRA07A_report.md) | Underdetermined implicit-bias screen | V

 | VRA-08A (https://github.com/protimroy/alopex_2026/blob/research/manifold-credit-synthesis-2026-12-11/research/consequence_driven_variation/VRA08A_report.md) | Pure XOR feature formation | VI

 | VRA-09A (https://github.com/protimroy/alopex_2026/blob/research/manifold-credit-synthesis-2026-12-11/research/consequence_driven_variation/VRA09A_report.md) | Post-mastery movement and normalization | V

 | VRA-10A (https://github.com/protimroy/alopex_2026/blob/research/manifold-credit-synthesis-2026-12-11/research/consequence_driven_variation/VRA10A_report.md) | Feature/readout co-evolution | VI

 | VRA-11A (https://github.com/protimroy/alopex_2026/blob/research/manifold-credit-synthesis-2026-12-11/research/consequence_driven_variation/VRA11A_report.md) | Feedback specificity | VI

 | VRA-12A (https://github.com/protimroy/alopex_2026/blob/research/manifold-credit-synthesis-2026-12-11/research/consequence_driven_variation/VRA12A_report.md) | Multiple associative mappings | VI, VII

 | VRA-13A (https://github.com/protimroy/alopex_2026/blob/research/manifold-credit-synthesis-2026-12-11/research/consequence_driven_variation/VRA13A_report.md) | Association conflict | VII

 | VRA-14A (https://github.com/protimroy/alopex_2026/blob/research/manifold-credit-synthesis-2026-12-11/research/consequence_driven_variation/VRA14A_report.md) | Intrinsic functional sensitivity | VIII

 | VRA-15A (https://github.com/protimroy/alopex_2026/blob/research/manifold-credit-synthesis-2026-12-11/research/consequence_driven_variation/VRA15A_report.md) | Movement-conditioned sensitivity | VIII

 | VRA-16A (https://github.com/protimroy/alopex_2026/blob/research/manifold-credit-synthesis-2026-12-11/research/consequence_driven_variation/VRA16A_report.md) | Objective-switch diagnostic | VIII

 | VRA-17A (https://github.com/protimroy/alopex_2026/blob/research/manifold-credit-synthesis-2026-12-11/research/consequence_driven_variation/VRA17A_report.md) | Common-optimizer remapping | VIII

 Earlier ALOPEX and activation-space evidence is preserved at Chapter II (https://www.protimroy.com/pro-log/alopex-partial-negative-result/) and Chapter III (https://www.protimroy.com/pro-log/activation-space-alopex/); the frozen NMA v1 specification and separate Transformer diagnostic remain in Chapter IV (https://www.protimroy.com/pro-log/neural-manifold-alopex-v1/). The imported historical article includes its own extended mathematical appendix and evidence snapshot. Different cohorts must not be combined into one performance leaderboard.

## Supplemental scaling audit

 The historical Chapter II reader is retained intact. The later verifier-gated and directional-credit investigations below supplement its original evidence snapshot.

 For a fixed nonzero gradient \(g\in\mathbb R^d\) and a vector of independent, equiprobable signs \(s\), the directional cosine \(c=g^\top s/(\|g\|\sqrt d)\) has mean zero and second moment \(1/d\). Thus its RMS magnitude is \(1/\sqrt d\), approximately 0.886% at \(d=12{,}730\). This is an isotropic random-direction reference, not a bound on adaptive, structured or gradient-conditioned directions. A better directional cosine alone is not a sufficient condition for a better finite step: for quadratic objectives the first-order work and directional curvature both enter the exact loss change (see Chapter V (https://www.protimroy.com/pro-log/alopex-consequence-driven-dynamics/)). A scalar consequence does not identify the separate coordinate derivatives.

 ALOPEX-U frozen Phase B null gate (December 2, 2026) 

 | Criterion | Observed | Decision

 | Fresh U probe events | 75 across five seeds | Pass

 | Accepted corrections | 0/75 | Pass

 | Frozen example-based compute proxy | 480 PE per run | Pass

 | Median relative loss degradation ≤1% | 51.421687% | Fail; archive

 The known-gradient arm executed 240 base steps, versus 120 base steps in the probe/verification arm. All five reported equal-step losses matched exactly, and the U coefficients and applied corrections were zero. This supports the fixed overhead explanation, not a general impossibility result about recovering hidden gradients. PE is the protocol's example-based proxy, not a wall-time or FLOP equivalence. The archived stop record transcribes the workstation audit; raw Parquet files and execution logs were not independently inspected. No later regimes or v0.1 release were authorized by that gate.

 Frozen stop decision and paired endpoints (https://github.com/protimroy/alopex_2026/blob/c76e64026d22565538d7930144b77e394d675ee6/alopex-u/docs/STOP_DECISION_2026-12-02.md) · Predeclared directional-estimation predictions and scope (https://github.com/protimroy/alopex_2026/blob/c76e64026d22565538d7930144b77e394d675ee6/alopex-u/docs/triage_diagnostic_predictions_2026-12-01.md).

## Source records and reproducibility

-  VRA_PHASE_I_SYNTHESIS (https://github.com/protimroy/alopex_2026/blob/research/manifold-credit-synthesis-2026-12-11/research/consequence_driven_variation/VRA_PHASE_I_SYNTHESIS.md) · VRA_PHASE_II_SYNTHESIS (https://github.com/protimroy/alopex_2026/blob/research/manifold-credit-synthesis-2026-12-11/research/consequence_driven_variation/VRA_PHASE_II_SYNTHESIS.md) · VRA_PHASE_III_SYNTHESIS (https://github.com/protimroy/alopex_2026/blob/research/manifold-credit-synthesis-2026-12-11/research/consequence_driven_variation/VRA_PHASE_III_SYNTHESIS.md).
-  Full consequence-driven variation report directory (https://github.com/protimroy/alopex_2026/tree/research/manifold-credit-synthesis-2026-12-11/research/consequence_driven_variation/).
-  Research repository (https://github.com/protimroy/alopex_2026) and historical reader source (https://github.com/protimroy/alopex_article).
-  MSc thesis (https://hdl.handle.net/10214/27818), Bia 2001 abstract (https://pubmed.ncbi.nlm.nih.gov/11852435/), Haykin et al. 2004 (https://doi.org/10.1109/TSP.2004.831067), OUA (https://pmc.ncbi.nlm.nih.gov/articles/PMC11675197/).

 The historical Bia full recurrence has not been verified. Raw experimental archives and independent environment reproduction are not all publicly available. Do not equate the public reports with a complete reproducibility package. Frozen MLP RC1 and later NMA variants are separate mechanisms. This registry is a navigation and provenance aid, not a claim of complete historical coverage.

## Editorial provenance

 December 14, 2026: nine-chapter consolidation. Preserve existing historical reader and article routes. New prose synthesizes recorded results and does not alter underlying experiments.

 Protim Roy (https://www.protimroy.com/) © 2026 · Built with Goku (https://github.com/sea-grass/goku)
