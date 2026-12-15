# Expanded decoder: 16, 96.3867

Canonical URL: https://www.protimroy.com/pro-log/alopex-associative-interference/
Author/site attribution: Protim Roy
Published: 2026-12-14

Rendered public text (figures and interactive behavior may be omitted):

#   VII — Associative Interference 

Aggregate improvement, association-specific conflict and the limits of recovery claims.

Contents

## The scientific question

 Can a globally improving movement reinforce an individually harmful change? Let \(L=n^{-1}\sum_i\ell_i\) with per-association losses \(\ell_i\). The conditional first-order next work is \[ \mathbb E[\Delta\ell_i^{(1)}\mid\mathcal H]= \delta m\nabla\ell_i(w)^\top x. \] After a globally successful prior movement, \(m>0\). This reinforces its directional effects, including positive derivatives on some associations. Zero-sum changes across associations are invisible in the mean difference on that step. This is not a claim that every improving update harms a key, or that scalar feedback cannot learn the aggregate objective.

## Acquisition conflicts

 In VRA-12A, all intact, stochastic-gradient-sign and SGD runs reached CE 0.1 (16 paired seeds). At globally improving steps before matched competence, the median seed-level mean fraction of keys harmed was 44.35%, 34.62%, and 3.37%, respectively. The stochastic-gradient comparator also shows interference; the learning schedules and trajectory lengths differ.

## Same-state intervention

 VRA-13A replayed the 16 intact trajectories exactly and selected 12,539 preceding globally improving events with at least one harmed association. On 634 sampled shared states, 64 common random draws were evaluated for each of four arms (162,304 finite candidates). These are nested observations, not independent training runs.

 Median seed-level finite next-step loss changes 

 | Feedback | Aggregate | Previously harmed keys | Previously helped keys

 | Intact | −0.000699 | +0.009365 | −0.008374

 | Rotated score | +0.000837 | +0.003397 | −0.001902

 | IID | +0.001025 | +0.000958 | +0.001189

 | Stochastic gradient signs | −0.009787 | −0.007691 | −0.010979

 For intact feedback, a median 99.77% of previously harmed occurrences had positive conditional expected first-order next work; realized next harm occurred for a median 65.86% of such occurrences. The first statistic is not a probability of finite harm. Intact harmed-group work exceeded IID and rotated controls in all 16 seed comparisons, while its aggregate work was lower than IID. Gradient-directed movement uses additional derivative information.

## What about recovery?

 The fraction of previously harmed occurrences at or below their pre-harm loss at horizons 1, 10 and 50 was 17.67%, 40.57%, and 56.24% (median seed summaries). Eligible sets change with horizon; these are endpoints, not first-recovery times. Ordinary progress and regression to the mean are not separated. There is no evidence here for an explicit repair or memory coordination mechanism.

## What information is missing?

 At fixed state, if \(G\) stacks association gradients, and \(a\) is a fixed aggregation vector, arbitrarily many directional measurements identify at most \(a^\top G\) in the linearized model. Adding any \(Z\) with \(a^\top Z=0\) leaves the observations unchanged. This is ordinary inverse-problem geometry, not a new identifiability theorem. Known component losses or structured exposures can change the information available. Gradient-conflict methods already study related interference (PCGrad (https://arxiv.org/abs/2001.06782)).

 The bounded empirical finding is that intact global feedback can compound local harm while improving the mean. It is not forgetting, capacity, or evidence of a beneficial interference mechanism. VRA12A (https://github.com/protimroy/alopex_2026/blob/research/manifold-credit-synthesis-2026-12-11/research/consequence_driven_variation/VRA12A_report.md) · VRA13A (https://github.com/protimroy/alopex_2026/blob/research/manifold-credit-synthesis-2026-12-11/research/consequence_driven_variation/VRA13A_report.md).

## AND-02 and AND-03 — Memory geometry and exact retention

 Technical update · December 15, 2026. Independent follow-up study; no new ALOPEX training.

 The independent AND experiments distinguish consequence-level interference from memory-side retrieval geometry. In AND-02, 64 random unit key/value pairs in dimension 32 use 512 frozen gated quadratic features. Let \(F\) contain feature rows, \(V\) value rows, \(S=FF^\top\), and \(c=\operatorname{tr}(S)/64\). For readout matrix \(W\) (features by values), compare \( \begin{aligned} W_H&=F^\top V/c,\\ W_R&=F^\top(S+0.1cI)^{-1}V,\\ W_L&=F^\top S^{-1}V. \end{aligned} \) All 1,024 exact keys are classified correctly by all three rules, but clean relative value residuals are 0.564857, 0.128107 and approximately \(2\times10^{-15}\). Exact classification is not exact vector storage. At full row rank, gradient descent from zero on \(\|FW-V\|_F^2/2\) gives \( FW_t=[I-(I-\eta S)^t]V \) for step size \(0<\eta<2/\lambda_{\max}(S)\). The first step is proportional to the Hebbian construction and the limit is minimum-norm regression. Gram inversion removes key cross-talk; ridge regularization shrinks low-eigenvalue modes. This is established spectral filtering.

HebbianRidgeLeast squares

AND-02 · Retrieval versus angular displacement16 fresh seeds; common query set and cosine decoder. Seed medians at recorded angles. Construction uses different access to the full association set.Source record (https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/associative_neural_dynamics/AND02_report.md)

 AND-02 — Primary angle 0.75 rad 

 | Readout | Accuracy (%) | Cosine margin | Clean relative residual

 | Hebbian | 93.92 | 0.237322 | 0.564857

 | Ridge | 98.66 | 0.320710 | 0.128107

 | Least squares | 98.46 | 0.315190 | ≈ 2e−15

 Paired gains relative to Hebbian are +4.7607 pp ridge and +4.3701 pp least squares, positive in all 16 seeds. The quadratic feature map aliases \(q\) and \(-q\) exactly; contradictory antipodal values cannot be distinguished by any readout. These are fixed constructed features, not an MLP generalization theorem.

### AND-03 — Exact anchor preservation does not preserve query neighborhoods

 Start with a minimum-norm memory on 64 keys and insert 16 independent associations. For existing feature rows \(F\), define \(P=I-F^+F\). Given new feature column \(a\) and residual \(r=v-W^\top a\), the exact protected write is \( \begin{aligned} u&=Pa,\\ \Delta W&=ur^\top/\|u\|^2. \end{aligned} \) If \(u\ne0\), old exact outputs are unchanged and the new target is achieved. For another query feature \(b\), the output change is \(r(b^\top u)/\|u\|^2\). Exact keys have zero overlap with \(u\), whereas imperfect queries need not. The recursive minimum-norm update equals batch minimum norm for independent feature rows; no novel algorithm is proposed.

Old-only decoderExpanded decoder

AND-03 · Accessibility during exact sequential writesSeed medians; 16 fresh seeds and fixed 0.75-rad queries per old key. The old-only decoder controls added distractors. Vertical scale is 0–100%; exact values below.Source record (https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/associative_neural_dynamics/AND03_report.md)

 AND-03 — Median query accuracy (%) 

 | New writes | Old-only | Expanded

 | 0 | 98.608 | 98.608

 | 1 | 98.486 | 98.462

 | 4 | 98.193 | 98.120

 | 8 | 97.852 | 97.583

 | 16 | 96.899 | 96.387

 All 256 new writes achieved exact targets and preserved prior anchor outputs (maximum prior error \(1.166\times10^{-15}\)). The paired median old-only decline after 16 writes is −1.6602 pp (descriptive interval −1.8555 to −1.5137 pp), negative in all seeds. Some queries improve; the 452 old keys with lower sampled accuracy, 59 higher and 513 unchanged show heterogeneity. The effect is off-anchor interference under exact storage, not erasure of stored values. It is explained by established projection geometry.

 Source records: AND02 (https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/associative_neural_dynamics/AND02_report.md) · AND03 (https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/associative_neural_dynamics/AND03_report.md).

## Continue reading

 Previous: VI — Formation of Neural Computation (https://www.protimroy.com/pro-log/alopex-formation-of-computation/).

 Next: VIII — Stability and Adaptability (https://www.protimroy.com/pro-log/alopex-stability-adaptability/).

 Complete research thread (https://www.protimroy.com/pro-log/alopex-thread/) · Evidence and technical appendix (https://www.protimroy.com/pro-log/alopex-evidence/).

 Protim Roy (https://www.protimroy.com/) © 2026 · Built with Goku (https://github.com/sea-grass/goku)
