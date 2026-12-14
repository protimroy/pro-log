# VIII — Stability and Adaptability

Canonical URL: https://www.protimroy.com/pro-log/alopex-stability-adaptability/
Author/site attribution: Protim Roy
Published: 2026-12-14

Rendered public text (figures and interactive behavior may be omitted):

#   VIII — Stability and Adaptability 

Functional sensitivity, stale feedback and learned-state remapping: why movement is not plasticity.

Contents

## Three distinct questions

 Continued parameter movement, preservation of computation, and capacity for new learning are not equivalent. VRA-14A–17A reuse the 16-seed VRA-12A cohort rather than provide four independent acquisition replications. The first two studies distinguish intrinsic geometry from direction-conditioned variation; the latter two distinguish inherited optimizer state from learned-network adaptation.

## Intrinsic and direction-conditioned sensitivity

 For a differentiable observable with Jacobian \(J\), the linearized conditional squared output change is \[ \begin{aligned} \mathbb E[\|Jv\|^2\mid\mathcal H] &=\delta^2(1-m^2)\|J\|_F^2\\ &+\delta^2m^2\|Jx\|^2. \end{aligned} \] For a fixed state and magnitude of \(m\), reversing its sign changes first-order objective work but not this squared sensitivity. The equation is exact for the linearized observable, not arbitrary finite nonlinear steps.

 Matched competence and late-state diagnostics 

 | Study | Measure | Intact | Reference | Boundary

 | VRA-14A | Matched CE 0.1 absolute centered-logit Jacobian sensitivity | 0.1562 | 0.1381 SGD | Paired ratio interval includes 1

 | VRA-14A | Matched CE 0.1 relative angular sensitivity ratio to SGD | 1.480 | 1.000 | 95% descriptive interval 1.110–1.627; parameterization dependent

 | VRA-15A | Late conditional angular sensitivity relative to IID | 1.0121 | 1.0000 IID | Paired difference interval −0.0205 to +0.0196

 | VRA-15A | Late conditional angular sensitivity relative to IID | 1.0121 | 0.9930 rotated | Paired difference interval −0.0039 to +0.0152

 Neither intrinsic reduced sensitivity nor systematic selection of insensitive directions was demonstrated. Saturation may reduce changes to probabilities while larger readout weights amplify changes to logits. Small changes along a trajectory do not imply arbitrary perturbation robustness.

## The objective-switch problem

 A change of objective from A to B can make a historical consequence irrelevant or harmful: \[ \begin{aligned} e&=L_B(w_t)-L_A(w_{t-1}),\\ \Delta_B&=L_B(w_t)-L_B(w_{t-1}),\\ b&=L_B(w_{t-1})-L_A(w_{t-1}),\\ e&=\Delta_B+b. \end{aligned} \] The term \(b\) is objective drift, not movement consequence. Even an additive offset can contaminate cross-objective differences. This is a restriction of the observation, not a universal impossibility for adaptive learning.

 VRA-16A evaluated 384 state/swap conditions nested within 64 late network states, four arms and 128 shared draws per condition (196,608 candidates). Inherited expected first-order movement was uphill in 58.59% of conditions, fresh-sign movement in 1.30%. Re-evaluation of the previous movement on the new objective requires additional access; holding the old persistence magnitude is a diagnostic, not a fair deployable algorithm.

 VRA-16A finite objective work after a switch 

 | Condition | Median seed-mean loss change

 | Inherited | +0.001432

 | Reset | −0.000629

 | Fresh sign | −0.009933

 Paired inherited minus fresh median +0.01158, descriptive interval +0.00867 to +0.01763; positive in all 16 seeds. This is an initial misalignment effect, not a measured adaptation delay.

## Does learned organization help subsequent learning?

 VRA-17A discarded optimizer state and ran fresh SGD for 600 steps from matched CE 0.1 checkpoints. Six pairwise value-label swaps, three acquisition rules and three interventions yield 864 continuations (not independent seeds). The metric is time-averaged new-task cross-entropy.

 VRA-17A median seed-level adaptation loss 

 | Condition | Intact-trained | Stochastic-gradient-trained | SGD-trained

 | Retained readout | 0.190766 | 0.197847 | 0.193185

 | Zeroed readout | 0.189602 | 0.189919 | 0.193366

 | Zeroed readout, frozen features | 0.209950 | 0.204100 | 0.214502

 The retained-readout contrast with stochastic-gradient signs favored intact (paired median −0.015385; interval −0.031646 to −0.003441), but initial new-task loss also differed. Both zero-readout comparisons were inconclusive. For \(z=Ah+b\), a class permutation \(P\) is exactly implementable as \(z'=PAh+Pb\). This tests reassignment, not new feature acquisition; six swaps are redundant when the readout starts at zero.

## Decision

 Close the bounded stability and remapping investigations. Nonvanishing synaptic movement is established by the fixed-amplitude rule; functional plasticity is not. These findings neither demonstrate equivalence nor rule out every other correlative mechanism. VRA14A (https://github.com/protimroy/alopex_2026/blob/research/manifold-credit-synthesis-2026-12-11/research/consequence_driven_variation/VRA14A_report.md) · VRA15A (https://github.com/protimroy/alopex_2026/blob/research/manifold-credit-synthesis-2026-12-11/research/consequence_driven_variation/VRA15A_report.md) · VRA16A (https://github.com/protimroy/alopex_2026/blob/research/manifold-credit-synthesis-2026-12-11/research/consequence_driven_variation/VRA16A_report.md) · VRA17A (https://github.com/protimroy/alopex_2026/blob/research/manifold-credit-synthesis-2026-12-11/research/consequence_driven_variation/VRA17A_report.md) · VRA_PHASE_III_SYNTHESIS (https://github.com/protimroy/alopex_2026/blob/research/manifold-credit-synthesis-2026-12-11/research/consequence_driven_variation/VRA_PHASE_III_SYNTHESIS.md).

## Continue reading

 Previous: VII — Associative Interference (https://www.protimroy.com/pro-log/alopex-associative-interference/).

 Next: IX — Beyond ALOPEX (https://www.protimroy.com/pro-log/alopex-beyond/).

 Complete research thread (https://www.protimroy.com/pro-log/alopex-thread/) · Evidence and technical appendix (https://www.protimroy.com/pro-log/alopex-evidence/).

 Protim Roy (https://www.protimroy.com/) © 2026 · Built with Goku (https://github.com/sea-grass/goku)
