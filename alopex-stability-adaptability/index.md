# VIII — Stability and Adaptability

Canonical URL: https://www.protimroy.com/pro-log/alopex-stability-adaptability/
Author/site attribution: Protim Roy
Published: 2026-12-14

Rendered public text (figures and interactive behavior may be omitted):

#   VIII — Stability and Adaptability 

Functional sensitivity, stale feedback and learned-state remapping: why movement is not plasticity.

Contents

## Abstract

 We tested how movement affects current predictions, old associations and subsequent learning. Inherited feedback was often misaligned immediately after a label switch. A common-optimizer remapping test gave inconclusive results after resetting the readout. In a separate tanh study, scoring every candidate rotation reduced old-query error relative to uniform selection in all 24 seeds. Against a second-order approximation, direct scoring won eight times, tied 15 times and lost once. The paired median benefit was zero. The experiments delimit what we can infer about adaptation from measures of immediate stability.

## Introduction

 Continued parameter movement, preservation of computation, and capacity for new learning are not equivalent. VRA-14A–17A reuse the 16-seed VRA-12A cohort rather than provide four independent acquisition replications. The first two studies distinguish intrinsic geometry from direction-conditioned variation; the latter two distinguish inherited optimizer state from learned-network adaptation.

 Stability concerns changes in an observable under perturbation; retention concerns a previously learned mapping; accessibility concerns queries to that mapping; plasticity concerns the capacity to acquire new computation under a defined learning budget. The experiments below distinguish these endpoints rather than infer any of them from nonzero synaptic movement.

 Study roadmap 

 | Study | Question

 | A — Sensitivity | Does selected variation change outputs beyond intrinsic local geometry?

 | B — Retention | Does exact memory protection preserve query access and writable capacity?

 | C — Objective drift | Does inherited state help or hinder new acquisition?

 | D — Feature rotation | Does measured finite consequence improve selection over local derivatives?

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

 AND-04 (https://github.com/protimroy/alopex_2026/blob/173a98e262485944a932dc203865e42ffa654242/research/associative_neural_dynamics/AND04/run.py) used 16 seeds (50400–50415), 64 old keys and eight candidate new keys per seed. Inputs and values have dimension \(d=32\). The homogeneous quadratic lift has \(32\times33/2=528\) coordinates, enough for 512 independent gated features. Chapter VI used a different, 16-dimensional task. Each old key had 16 protection queries and 32 independent evaluation queries at 0.75 radians. All 128 candidate writes per arm forked from their seed’s original memory.

 With \(k\) hard protection queries per old key, the stacked matrix has \(64(1+k)\) rows and 512 columns. The observed ranks leave \(\max(512-64(1+k),0)\) dimensions. This count uses the measured rank at relative tolerance \(10^{-10}\). Dependent constraints could leave more dimensions.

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

 The soft penalty estimates the mean squared output change. With \(\mu=\mathbb E[\phi]\), the uncentered second moment is \(\mathbb E[\phi\phi^\top]=\operatorname{Cov}(\phi)+\mu\mu^\top\). Centering would remove the penalty on the mean output shift. Even for a uniform unit input, a gated product has mean \(a_k^\top g_k/d\), generally nonzero for fixed gates. Here the implementation uses the 1,024 protection rows projected into the 448-dimensional old-key null space. It divides the resulting Gram matrix by 1,024 without subtracting a mean.

 The soft second-moment control constrains exact old/new anchors and minimizes a quadratic drift penalty. Let \(U\) be an old-null orthonormal basis, \(b=U^\top a\), \(M=U^\top\mathbb E[\phi\phi^\top]U+\lambda I\); the constrained solution is

 Equation (VIII.3)

 \[ \Delta W= \frac{UM^{-1}br^\top}{b^\top M^{-1}b}. \]

 At the fixed 0.1 regularization ratio to the mean eigenvalue of the projected second moment before regularization, all 128 candidates are feasible; median held-out RMS drift is 0.009890 versus 0.011700 anchor-only, with paired median ratio 0.837089 (descriptive interval 0.831720–0.843414), lower in all seeds. Write norm rises 1.609635×; there is no demonstrated substantial accuracy gain. This uses additional query second-moment information and is standard constrained regression, not an ALOPEX-specific consolidation mechanism.

## Study C — Objective drift and subsequent acquisition

 We return to the VRA cohort. The first intervention tests immediate misalignment of the inherited consequence; the second discards optimizer state and compares subsequent learning. They address separate mechanisms and timescales.

### The objective-switch problem

 A change of objective from A to B can make a historical consequence irrelevant or harmful:

 Equation (VIII.4)

 \[ \begin{aligned} e&=L_B(w_t)-L_A(w_{t-1}),\\ \Delta_B&=L_B(w_t)-L_B(w_{t-1}),\\ b&=L_B(w_{t-1})-L_A(w_{t-1}),\\ e&=\Delta_B+b. \end{aligned} \]

 The term \(b\) is objective drift, not movement consequence. Even an additive offset can contaminate cross-objective differences. This is a restriction of the observation, not a universal impossibility for adaptive learning.

 VRA-16A evaluated 384 state/swap conditions nested within 64 late network states, four arms and 128 shared draws per condition (196,608 candidates). Inherited expected first-order movement was uphill in 58.59% of conditions, fresh-sign movement in 1.30%. Re-evaluation of the previous movement on the new objective requires additional access; holding the old persistence magnitude is a diagnostic, not a fair deployable algorithm.

 Table VIII.3. VRA-16A work on the new objective, medians of 16 seed means 

 | Condition | First-order work | Finite loss change | Downhill draws

 | Inherited | +0.002331 | +0.001432 | 47.25%

 | Reset | 0 | −0.000629 | 50.93%

 | Fresh sign | −0.008970 | −0.009933 | 64.97%

 | Cross-objective | −0.001198 | −0.001709 | 54.17%

 Within each seed we averaged over four checkpoints and six swaps. Negative work lowers new-task loss. The fourth arm (https://github.com/protimroy/alopex_2026/blob/173a98e262485944a932dc203865e42ffa654242/research/consequence_driven_variation/replay/vra16.py) used \(L_B(w_t)-L_A(w_{t-1})\), comparing the new objective with a cached value of the old one. Its persistence fell below −0.999 in all 384 conditions, effectively reversing the previous move. Adding a constant to the new objective can change that decision without changing its gradient. The negative median in this arm therefore provides weak evidence about the quality of the movement itself.

 Paired inherited minus fresh median finite work difference +0.01158, descriptive interval +0.00867 to +0.01763; positive in all 16 seeds. This is an initial misalignment effect, not a measured adaptation delay.

### Does learned organization help subsequent learning?

 VRA-17A discarded optimizer state and ran fresh SGD for 600 steps from matched CE 0.1 checkpoints. Six pairwise value-label swaps, three acquisition rules and three interventions yield 864 continuations (not independent seeds). The metric is time-averaged new-task cross-entropy.

 Table VIII.4. VRA-17A median seed-level adaptation loss 

 | Condition | Intact-trained | Stochastic-gradient-trained | SGD-trained

 | Retained readout | 0.190766 | 0.197847 | 0.193185

 | Zeroed readout | 0.189602 | 0.189919 | 0.193366

 | Zeroed readout, frozen features | 0.209950 | 0.204100 | 0.214502

 The retained-readout contrast with stochastic-gradient signs favored intact (paired median −0.015385; interval −0.031646 to −0.003441), but initial new-task loss also differed. Both zero-readout comparisons were inconclusive. For \(z=Ah+b\), a class permutation \(P\) is exactly implementable as \(z'=PAh+Pb\). This experiment measures label reassignment. In both reset arms (https://github.com/protimroy/alopex_2026/blob/173a98e262485944a932dc203865e42ffa654242/research/consequence_driven_variation/replay/vra17.py) the 24 readout weights and four biases start at zero. Deterministic full-batch softmax SGD maps permuted labels to correspondingly permuted updates. The cross-entropy trajectory is therefore invariant across the six swaps. An asymmetric initial bias could break the symmetry. Tie-breaking in reported accuracy does not enter the loss gradient.

### Was the apparent head start already present at the switch?

 The retained-readout comparison in VRA-17A (https://github.com/protimroy/alopex_2026/blob/173a98e262485944a932dc203865e42ffa654242/research/consequence_driven_variation/VRA17A_report.md) began at different losses on the new labels. In 13 of 16 pairs the intact-trained network started lower than the stochastic-gradient-sign network. A time average includes that initial difference. We computed the area under each loss curve by the trapezoidal rule, divided by 600 updates, averaged the six swaps within each seed and then paired the seeds. This estimates the loss experienced over the adaptation period. It cannot by itself isolate the rate of learning.

 Table VIII.5. Intact minus stochastic-gradient-sign initialization. Negative values favor intact. 

 | Readout and hidden weights | Paired median CE difference | 95% bootstrap interval

 | Retained, all trainable | −0.015385 | [−0.031646, −0.003441]

 | Zeroed, all trainable | −0.000019 | [−0.007965, +0.020740]

 | Zeroed, hidden frozen | +0.009844 | [−0.004933, +0.020780]

 As a numerical check, the largest within-seed range of time-averaged cross-entropy across the six swaps was below \(2\times10^{-16}\) in both reset arms. Treating swaps as independent replicates would overstate precision. This symmetry argument does not apply to the retained head.

## Study D — Selecting a feature change in a tanh network

 The previous tests concerned a stale observation or a change of labels. We next asked a narrower question. Given a fixed set of possible changes to a learned feature, does measuring the consequence of every change protect recall better than estimating it from local derivatives? A nonlinear activation lets the finite response depart from its Taylor expansion. The reference is the directional second-order approximation with activation curvature included. Feature ablation provides a different comparison motivated by utility-based perturbed gradient descent (https://arxiv.org/abs/2404.00781).

### Design and held-out evaluation

 We trained 24 independently initialized tanh networks on separate sets of 32 random unit key–value pairs in 16 dimensions. Each network had 64 hidden units and a linear readout. After 600 full-batch Adam updates, the largest clean training error across seeds was 0.001201, below the required 0.002. Error here is the mean squared Euclidean distance between predicted and target vectors.

 For each unit we drew one random direction orthogonal to its incoming weight vector. Rotating the vector in that plane preserves its length. A candidate changes just that unit, holding the readout and every other unit fixed. The four scoring rules ranked the same 64 candidates using 16 independently perturbed selection cues per key. We then evaluated its choice on 128 fresh cues per key. Both sets lay 0.55 radians from the original keys. The split measures retrieval around familiar keys. The 4,096 evaluation cues per seed share a network and its stored values.

### What the second-order control knows

 For a single query let \(r\) be the current prediction minus the target, \(b_i\) the outgoing vector of unit \(i\), and \(d_i\) its finite change in activation. Expanding the squared error gives an exact identity.

 Equation (VIII.5)

 \[ \Delta L_i=2d_i r^\top b_i+d_i^2\lVert b_i\rVert^2. \]

 The exact rule uses the measured change in tanh output. The first-order rule retains only the linear response to the incoming weight displacement. The second-order rule also includes the squared linear response and the curvature of tanh multiplied by the residual. The two approximations are evaluated along the actual weight displacement. Ablation instead estimates the loss from removing the unit entirely. The uniform reference averages over all 64 candidates exactly.

 Table VIII.6. Direct scoring versus each control at 0.80 radians. Positive error reduction favors direct scoring. 

 | Control | Median error reduction | 95% bootstrap interval | Wins / ties / losses

 | Uniform selection | +0.040403 | [+0.038177, +0.042342] | 24 / 0 / 0

 | First order | +0.034730 | [+0.024846, +0.048555] | 23 / 1 / 0

 | Ablation | +0.001804 | [0, +0.004465] | 15 / 7 / 2

 | Second order | 0 | [0, +0.003333] | 8 / 15 / 1

 | No change | −0.004140 | [−0.007467, −0.001967] | 4 / 0 / 20

### Decision and uncertainty

 At the small control rotation of 0.10 radians, the exact and second-order rules chose the same feature on all 24 seeds. At 0.80 radians they agreed on 15. Exact scoring won eight of the nine disagreements, but conditioning on disagreements selects a subset after observing the choices. The primary analysis included all 24 seeds. The 95% intervals above are descriptive percentile intervals from 10,000 paired seed resamples.

 The protocol required lower test error on at least 18 seeds, a median reduction of at least 0.10 after scaling by each seed’s mean absolute candidate effect, and a median cosine-margin gain of at least 0.002. The margin measures the correct value’s cosine similarity minus that of the strongest competitor. We observed eight wins, zero median scaled improvement and zero median margin gain. None of the three criteria passed.

 The comparison with doing nothing matters. Even the directly selected rotation increased error on 20 seeds. A reason to accept a costly change would be faster learning of something new. This experiment presented no new task. It tested a single decision with exhaustive access to candidate consequences and old targets. Protocol, evidence and replay checks (https://www.protimroy.com/pro-log/alopex-evidence/#feature-persistence-record)

## Discussion

 Together the studies separate exact retention, query alignment, neighborhood stability and new acquisition. They do not establish that synaptic mobility or consequence-driven adaptation improves any of them in real learned networks. Query-side rotation demonstrates that accessibility can change without changing a memory. Hard neighborhood protection restricts available write directions; the soft second-moment control trades drift against movement norm. Neither is a demonstration of plasticity. The objective-switch result concerns stale observations, whereas the remapping result concerns learned initialization; conflating these would assign a cause that the interventions do not isolate.

## Limitations

 Study D uses exhaustive evaluations of individual features with access to old targets. It measures the quality of one selection, leaving the cost of an online controller and the effect of simultaneous changes unresolved. The VRA sensitivity and remapping studies reuse the same acquisition cohort. Class swaps can be implemented by a readout permutation and therefore do not test acquisition of genuinely new features. Initial loss differs in a reported comparison, and zero-readout contrasts are inconclusive. AND alignment uses additional paired anchors, and the protection analysis applies to fixed homogeneous quadratic features and exact vector constraints, not arbitrary neural representations or class margins.

## Conclusion

 A learner can keep moving, preserve a set of exact outputs and still lose accuracy on slightly altered cues. The one-shot tanh test also shows how strongly the answer depends on the comparator. Selecting a change helped relative to a random choice, but direct evaluation did not clear the threshold against second-order prediction. The question of future feature reuse requires a new task whose solution depends on that feature.

## References and reproducibility

 Feature rotation source and replay (https://github.com/protimroy/alopex_2026/tree/173a98e262485944a932dc203865e42ffa654242/research/feature_rotation) · Elsayed and Mahmood (2024), Utility-based perturbed gradient descent (https://arxiv.org/abs/2404.00781).

 VRA14A (https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/consequence_driven_variation/VRA14A_report.md) · VRA15A (https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/consequence_driven_variation/VRA15A_report.md) · VRA16A (https://github.com/protimroy/alopex_2026/blob/173a98e262485944a932dc203865e42ffa654242/research/consequence_driven_variation/VRA16A_report.md) · VRA17A (https://github.com/protimroy/alopex_2026/blob/173a98e262485944a932dc203865e42ffa654242/research/consequence_driven_variation/VRA17A_report.md) · VRA_PHASE_III_SYNTHESIS (https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/consequence_driven_variation/VRA_PHASE_III_SYNTHESIS.md).

 Source records: AND01 (https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/associative_neural_dynamics/AND01_report.md) · AND04 (https://github.com/protimroy/alopex_2026/blob/173a98e262485944a932dc203865e42ffa654242/research/associative_neural_dynamics/AND04_report.md). Related constrained memory editing and continual learning: EMMET (https://aclanthology.org/2024.findings-emnlp.903/), orthogonal gradient descent (https://proceedings.mlr.press/v108/farajtabar20a.html).

 Evidence and technical appendix (https://www.protimroy.com/pro-log/alopex-evidence/).

## Continue reading

 Previous: VII — Associative Interference (https://www.protimroy.com/pro-log/alopex-associative-interference/).

 Next: IX — Beyond ALOPEX (https://www.protimroy.com/pro-log/alopex-beyond/).

 Complete research thread (https://www.protimroy.com/pro-log/alopex-thread/) · Evidence and technical appendix (https://www.protimroy.com/pro-log/alopex-evidence/).

 Protim Roy (https://www.protimroy.com/) © 2026 · Built with Goku (https://github.com/sea-grass/goku)
