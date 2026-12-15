# VIII — Stability and Adaptability

Canonical URL: https://www.protimroy.com/pro-log/alopex-stability-adaptability/
Author/site attribution: Protim Roy
Published: 2026-12-14

Rendered public text (figures and interactive behavior may be omitted):

#   VIII — Stability and Adaptability 

Functional sensitivity, stale feedback and learned-state remapping: why movement is not plasticity.

Contents

## Abstract

 Continued parameter movement is not evidence of functional stability or capacity for future learning. Same-state sensitivity tests on the recovered ALOPEX acquisition cohort do not establish special robustness or selection of insensitive directions. After an objective switch, inherited consequence feedback can be strongly misaligned; fresh SGD remapping tests do not isolate superior feature plasticity. Independent alignment and constrained-write studies further separate unchanged stored memory from accessible queries, and quantify the acquisition cost of exact neighborhood protection. The combined evidence rejects treating mobility, retention and adaptability as interchangeable, while leaving selective feature persistence an open question.

## Introduction

 Continued parameter movement, preservation of computation, and capacity for new learning are not equivalent. VRA-14A–17A reuse the 16-seed VRA-12A cohort rather than provide four independent acquisition replications. The first two studies distinguish intrinsic geometry from direction-conditioned variation; the latter two distinguish inherited optimizer state from learned-network adaptation.

 Stability concerns changes in an observable under perturbation; retention concerns a previously learned mapping; accessibility concerns queries to that mapping; plasticity concerns the capacity to acquire new computation under a defined learning budget. The experiments below distinguish these endpoints rather than infer any of them from nonzero synaptic movement.

## Study A — Sensitivity and functional stability

 The conditional second-moment decomposition tests the contribution of direction selection separately from the local Jacobian. The interventions in VRA-14A and VRA-15A reuse previously acquired states.

### Intrinsic and direction-conditioned sensitivity

 For a differentiable observable with Jacobian \(J\), the linearized conditional squared output change is

 Equation (VIII.1)

 \[ \begin{aligned} \mathbb E[\|Jv\|^2\mid\mathcal H] &=\delta^2(1-m^2)\|J\|_F^2\\ &+\delta^2m^2\|Jx\|^2. \end{aligned} \]

 For a fixed state and magnitude of \(m\), reversing its sign changes first-order objective work but not this squared sensitivity. The equation is exact for the linearized observable, not arbitrary finite nonlinear steps.

 Table VIII.1. Matched competence and late-state diagnostics 

 | Study | Measure | Intact | Reference | Boundary

 | VRA-14A | Matched CE 0.1 absolute centered-logit Jacobian sensitivity | 0.1562 | 0.1381 SGD | Paired ratio interval includes 1

 | VRA-14A | Matched CE 0.1 relative angular sensitivity ratio to SGD | 1.480 | 1.000 | 95% descriptive interval 1.110–1.627; parameterization dependent

 | VRA-15A | Late conditional angular sensitivity relative to IID | 1.0121 | 1.0000 IID | Paired difference interval −0.0205 to +0.0196

 | VRA-15A | Late conditional angular sensitivity relative to IID | 1.0121 | 0.9930 rotated | Paired difference interval −0.0039 to +0.0152

 Neither intrinsic reduced sensitivity nor systematic selection of insensitive directions was demonstrated. Saturation may reduce changes to probabilities while larger readout weights amplify changes to logits. Small changes along a trajectory do not imply arbitrary perturbation robustness.

## Study B — Retention and query neighborhoods

 The separate AND-01 and AND-04 constructed-memory studies do not use the recovered sign learner. They test how accessibility changes without erasure and how exact protection changes the space of possible new writes.

### AND-01 and AND-04 — Accessibility protection is not plasticity

 AND-01 isolates a query-side mechanism: 64 exact stored pairs with fixed gated Hebbian readout, 16 independent seeds, a shared imposed rotation and tangent noise. An orthogonal Procrustes alignment is fitted using 96 separate paired anchors (additional information, no fact labels). The memory weights never change. At rotation 1 rad and noise 0.25, median raw accuracy falls to 40.625%, and correctly aligned independent anchors recover 100%; shuffled anchors give 1.5625%, exact inverse rotation gives 100%. All 1,024 exact-key retrievals remain correct. This is an expected synthetic alignment calibration, not a pretrained dark-memory replication.

Raw rotated queries40.63%

Fitted alignment100.00%

Shuffled anchors1.56%

Exact inverse100.00%

Figure VIII.1. AND-01 · Retrieval with the same stored memory16 seed medians, 1-rad rotation with 0.25 angular noise. Readout hashes unchanged; fitted anchors supply extra information.Source record (https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/associative_neural_dynamics/AND01_report.md)

### AND-04 — The cost of exact neighborhood protection

 With old feature rows \(F\) and protection-query rows \(Q\), exact protection restricts new writes to the null space of the stacked matrix. If \(P\) is the orthogonal projector onto that null space, \(a\) is the new feature column and \(r\) is the residual new value, the minimum-norm exact write has Frobenius norm

 Equation (VIII.2)

 \[ \|\Delta W\|_F=\|r\|/\|Pa\|. \]

 Nested constraints cannot increase \(\|Pa\|\). When \(Pa=0\) and \(r\ne0\), exact acquisition is infeasible. In a homogeneous quadratic function class, exact vector protection on an open spherical cap implies the polynomial difference is zero everywhere (extend to an open cone by homogeneity). This is not a classification-margin impossibility.

 AND-04 used 16 fresh seeds, 64 old keys, eight candidate new keys per seed, 512 fixed features and independent protection/held-out tangent queries at 0.75 rad. Candidate writes fork from the same original memory, not sequentially. There are 128 candidate writes per arm.

 Table VIII.2. AND-04 — Hard protection 

 | Queries/key | Remaining dimensions | Feasible/128 | Write norm ratio | Held-out RMS drift

 | 0 | 448 | 128 | 1.000 | 0.011700

 | 1 | 384 | 128 | 1.181 | 0.012553

 | 2 | 320 | 128 | 1.425 | 0.013612

 | 4 | 192 | 128 | 2.399 | 0.017347

 | 6 | 64 | 128 | 6.870 | 0.028402

 | 7 | 0 | 0 | — | —

 | 8 | 0 | 0 | — | —

Write norm / anchor-only norm

Figure VIII.2. AND-04 · Cost of exact protected writesSeed means then cohort medians. At seven and eight samples per key no candidate write was feasible; omitted from the curve, not treated as zero.Source record (https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/associative_neural_dynamics/AND04_report.md)

 The soft covariance control constrains exact old/new anchors and minimizes a quadratic drift penalty. Let \(U\) be an old-null orthonormal basis, \(b=U^\top a\), \(M=U^\top\mathbb E[\phi\phi^\top]U+\lambda I\); the constrained solution is

 Equation (VIII.3)

 \[ \Delta W= \frac{UM^{-1}br^\top}{b^\top M^{-1}b}. \]

 At the fixed 0.1 regularization ratio to the mean covariance eigenvalue, all 128 candidates are feasible; median held-out RMS drift is 0.009890 versus 0.011700 anchor-only, with paired median ratio 0.837089 (descriptive interval 0.831720–0.843414), lower in all seeds. Write norm rises 1.609635×; there is no demonstrated substantial accuracy gain. This uses additional covariance information and is standard constrained regression, not an ALOPEX-specific consolidation mechanism.

## Study C — Objective drift and subsequent acquisition

 We return to the VRA cohort. The first intervention tests immediate misalignment of the inherited consequence; the second discards optimizer state and compares subsequent learning. They address separate mechanisms and timescales.

### The objective-switch problem

 A change of objective from A to B can make a historical consequence irrelevant or harmful:

 Equation (VIII.4)

 \[ \begin{aligned} e&=L_B(w_t)-L_A(w_{t-1}),\\ \Delta_B&=L_B(w_t)-L_B(w_{t-1}),\\ b&=L_B(w_{t-1})-L_A(w_{t-1}),\\ e&=\Delta_B+b. \end{aligned} \]

 The term \(b\) is objective drift, not movement consequence. Even an additive offset can contaminate cross-objective differences. This is a restriction of the observation, not a universal impossibility for adaptive learning.

 VRA-16A evaluated 384 state/swap conditions nested within 64 late network states, four arms and 128 shared draws per condition (196,608 candidates). Inherited expected first-order movement was uphill in 58.59% of conditions, fresh-sign movement in 1.30%. Re-evaluation of the previous movement on the new objective requires additional access; holding the old persistence magnitude is a diagnostic, not a fair deployable algorithm.

 Table VIII.3. VRA-16A finite objective work after a switch 

 | Condition | Median seed-mean loss change

 | Inherited | +0.001432

 | Reset | −0.000629

 | Fresh sign | −0.009933

 Paired inherited minus fresh median +0.01158, descriptive interval +0.00867 to +0.01763; positive in all 16 seeds. This is an initial misalignment effect, not a measured adaptation delay.

### Does learned organization help subsequent learning?

 VRA-17A discarded optimizer state and ran fresh SGD for 600 steps from matched CE 0.1 checkpoints. Six pairwise value-label swaps, three acquisition rules and three interventions yield 864 continuations (not independent seeds). The metric is time-averaged new-task cross-entropy.

 Table VIII.4. VRA-17A median seed-level adaptation loss 

 | Condition | Intact-trained | Stochastic-gradient-trained | SGD-trained

 | Retained readout | 0.190766 | 0.197847 | 0.193185

 | Zeroed readout | 0.189602 | 0.189919 | 0.193366

 | Zeroed readout, frozen features | 0.209950 | 0.204100 | 0.214502

 The retained-readout contrast with stochastic-gradient signs favored intact (paired median −0.015385; interval −0.031646 to −0.003441), but initial new-task loss also differed. Both zero-readout comparisons were inconclusive. For \(z=Ah+b\), a class permutation \(P\) is exactly implementable as \(z'=PAh+Pb\). This tests reassignment, not new feature acquisition; six swaps are redundant when the readout starts at zero.

## Discussion

 Together the studies separate exact retention, query alignment, neighborhood stability and new acquisition. They do not establish that synaptic mobility or consequence-driven adaptation improves any of them in real learned networks. Query-side rotation demonstrates that accessibility can change without changing a memory. Hard neighborhood protection restricts available write directions; the soft covariance control trades drift against movement norm. Neither is a demonstration of plasticity. The objective-switch result concerns stale observations, whereas the remapping result concerns learned initialization; conflating these would assign a cause that the interventions do not isolate.

## Limitations

 The VRA sensitivity and remapping studies reuse the same acquisition cohort. Class swaps can be implemented by a readout permutation and therefore do not test acquisition of genuinely new features. Initial loss differs in a reported comparison, and zero-readout contrasts are inconclusive. AND alignment uses additional paired anchors, and the protection analysis applies to fixed homogeneous quadratic features and exact vector constraints, not arbitrary neural representations or class margins.

## Conclusion

 Close the bounded stability and remapping investigations. Nonvanishing synaptic movement is established by the fixed-amplitude rule; functional plasticity is not. These findings neither demonstrate equivalence nor rule out every other correlative mechanism. Close the bounded VRA stability/remapping and fixed-feature protection branches; a future plasticity claim needs a genuinely new task and an independently justified measure of feature persistence.

## References and reproducibility

 VRA14A (https://github.com/protimroy/alopex_2026/blob/research/manifold-credit-synthesis-2026-12-11/research/consequence_driven_variation/VRA14A_report.md) · VRA15A (https://github.com/protimroy/alopex_2026/blob/research/manifold-credit-synthesis-2026-12-11/research/consequence_driven_variation/VRA15A_report.md) · VRA16A (https://github.com/protimroy/alopex_2026/blob/research/manifold-credit-synthesis-2026-12-11/research/consequence_driven_variation/VRA16A_report.md) · VRA17A (https://github.com/protimroy/alopex_2026/blob/research/manifold-credit-synthesis-2026-12-11/research/consequence_driven_variation/VRA17A_report.md) · VRA_PHASE_III_SYNTHESIS (https://github.com/protimroy/alopex_2026/blob/research/manifold-credit-synthesis-2026-12-11/research/consequence_driven_variation/VRA_PHASE_III_SYNTHESIS.md).

 Source records: AND01 (https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/associative_neural_dynamics/AND01_report.md) · AND04 (https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/associative_neural_dynamics/AND04_report.md). Related constrained memory editing and continual learning: EMMET (https://aclanthology.org/2024.findings-emnlp.903/), orthogonal gradient descent (https://proceedings.mlr.press/v108/farajtabar20a.html).

 Evidence and technical appendix (https://www.protimroy.com/pro-log/alopex-evidence/).

## Continue reading

 Previous: VII — Associative Interference (https://www.protimroy.com/pro-log/alopex-associative-interference/).

 Next: IX — Beyond ALOPEX (https://www.protimroy.com/pro-log/alopex-beyond/).

 Complete research thread (https://www.protimroy.com/pro-log/alopex-thread/) · Evidence and technical appendix (https://www.protimroy.com/pro-log/alopex-evidence/).

 Protim Roy (https://www.protimroy.com/) © 2026 · Built with Goku (https://github.com/sea-grass/goku)
