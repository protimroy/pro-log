# Conditional squared-step allocation

Canonical URL: https://www.protimroy.com/pro-log/alopex-consequence-driven-dynamics/
Author/site attribution: Protim Roy
Published: 2026-12-14

Rendered public text (figures and interactive behavior may be omitted):

#   V — Consequence-Driven Dynamics 

Conditional stochastic dynamics, normalization, fixed-step diffusion and the limits of finite consequence feedback.

Contents

## The change in research objective

 The scaling and credit investigations do not justify using ALOPEX as a general replacement for backpropagation. This chapter instead treats the recovered rule as an experimental stochastic dynamical system. Which aspects of parameter variation does the consequence signal control?

## Conditional law

 Let \(v=\delta y\) with preceding sign vector \(x\), and define \(p\) and \(m\) as in Chapter I. If \(h\) is the Hamming distance between \(x\) and \(y\), the probability of a particular next vector is \[ P(y\mid\mathcal H)=p^{d-h}(1-p)^h. \] Here \(\mathcal H\) denotes the full history. The conditional moments follow from independent sign draws: \[ \begin{aligned} \mathbb E[v\mid\mathcal H]&=\delta m x,\\ \operatorname{Cov}(v\mid\mathcal H)&=\delta^2(1-m^2)I. \end{aligned} \] \[ \begin{aligned} &\|\mathbb E[v\mid\mathcal H]\|^2\\ &+\operatorname{tr}\operatorname{Cov}(v\mid\mathcal H) =d\delta^2. \end{aligned} \] The last identity partitions squared step magnitude, not physical energy. Improvement encourages persistence; deterioration reversal; neutral feedback maximizes innovation. A common scalar creates a rank-one term in the uncentered second moment, not separately identified coordinate credit. Conditional independence need not imply independence across time.

Figure 1. Theoretical squared-step partition.Directed fraction is m² and innovation fraction is 1 − m². The sign of m reverses the mean without changing these fractions.

 The kernel is exactly a history-conditioned binary mutation process. Matching its mean and covariance with Gaussian noise does not reproduce its full law. A constant nonzero step norm precludes convergence of the parameter iterates to a finite point; bounded trajectories, distributional convergence and stable functions are separate possibilities. An exactly flat objective yields independent signs and expected squared displacement \(td\delta^2\) after \(t\) steps. Relative normalization preserves the probability law under positive objective rescaling only when its state and floor are scaled consistently.

## Finite work and curvature

 For a quadratic loss with gradient \(g\) and Hessian \(H\) at the current state, \[ \begin{aligned} A&=\operatorname{tr}H,\\ B&=x^\top Hx-A,\\ \mathbb E[\Delta L\mid\mathcal H]&=\delta m g^\top x\\ &+\frac{\delta^2}{2}(A+m^2 B). \end{aligned} \] The prior scalar change does not generally specify the optimal persistence. Endpoint trapezoidal work is exact for quadratics, not for arbitrary smooth objectives. As a counterexample, the one-dimensional path \(L_a(t)=a(3t^2-2t^3)\) on \([0,1]\) has zero derivative at both endpoints but net change \(a\). Similar one-step probabilities do not guarantee identical trajectories: with common uniforms and two fixed probabilities \(p,q\), the expected number of differing sign decisions is \(d|p-q|\).

## Early screens and post-mastery dynamics

 Bounded VRA screens 

 | Record | Observation | Interpretation

 | VRA-01 (https://github.com/protimroy/alopex_2026/blob/research/manifold-credit-synthesis-2026-12-11/research/consequence_driven_variation/VRA01_report.md) | 0/576 orientation disagreements with trapezoidal work at each radius; 3 seeds | Simplified global reversal, not coordinatewise keep/flip

 | VRA-02A (https://github.com/protimroy/alopex_2026/blob/research/manifold-credit-synthesis-2026-12-11/research/consequence_driven_variation/VRA02A_report.md) | Historical finite drift 0.000315 vs current JVP 0.000317; 0/5 joint adaptation utility passes | Old associations incompletely fitted; primary incremental-information gate failed

 | VRA-03A (https://github.com/protimroy/alopex_2026/blob/research/manifold-credit-synthesis-2026-12-11/research/consequence_driven_variation/VRA03A_report.md) | Mean endpoint CE 0.206138 intact hybrid, 0.206975 BP, 0.208573 replay | 1.17% gain vs replay missed 2% gate; pure arm near chance

 | VRA-04 (https://github.com/protimroy/alopex_2026/blob/research/manifold-credit-synthesis-2026-12-11/research/consequence_driven_variation/VRA04_report.md) | Exact binary kernel and quadratic moment identity; endpoint-gradient counterexample | Theoretical equivalence, not a historical reproduction

 | VRA-05 (https://github.com/protimroy/alopex_2026/blob/research/manifold-credit-synthesis-2026-12-11/research/consequence_driven_variation/VRA05_report.md) | Mean final layer-2 1−CKA to BP: 0.000854 intact, 0.000883 yoke | Ten paired seeds; coarse organization gate failed, not equivalence

 | VRA-06A (https://github.com/protimroy/alopex_2026/blob/research/manifold-credit-synthesis-2026-12-11/research/consequence_driven_variation/VRA06A_report.md) | Same-state first-order contrast negative in 5/10 seeds; primary required ≥8/10 | Descriptive across-state drift accounted for 75.4% of mean signed-work difference; not causal mediation; post-hoc extension cannot rescue primary gate

 | VRA-07A (https://github.com/protimroy/alopex_2026/blob/research/manifold-credit-synthesis-2026-12-11/research/consequence_driven_variation/VRA07A_report.md) | Corrected sparse-diagonal analytic test MSE 0.562723 intact vs 0.548971 BP | No useful truth recovery; null diffusion lower than IID in direct sparse setting

 | VRA-09A (https://github.com/protimroy/alopex_2026/blob/research/manifold-credit-synthesis-2026-12-11/research/consequence_driven_variation/VRA09A_report.md) | 24/24 intact margin growth greater than fixed-denominator control | Adaptive normalization sustains relative feedback; not evidence of plasticity

 VRA-09A cloned 24 mastered XOR states into six continuation arms, 1,500 additional steps, with the same coordinate amplitude 0.02 where applicable. Median margin reached 23.54 (intact), 11.63 (fixed denominator), 4.02 (IID), 69.73 (gradient signs), 22.94 (head-only intact) and 9.08 (frozen). Median absolute persistence was 0.444 intact and 0.124 fixed-denominator. The head-only arm shows substantial margin growth without hidden changes; gradient signs show historical consequence feedback is not necessary for margin growth. Different active coordinates and paths limit causal attribution. Binary cross-entropy continues to reward margins beyond perfect classification, and tanh saturation can suppress feature changes.

## Conclusion

 The recovered mechanism regulates directional coherence and stochastic innovation, not a separate memory-consolidation objective. Continuing to move does not establish useful exploration. VRA Phase I (https://github.com/protimroy/alopex_2026/blob/research/manifold-credit-synthesis-2026-12-11/research/consequence_driven_variation/VRA_PHASE_I_SYNTHESIS.md) · VRA09A (https://github.com/protimroy/alopex_2026/blob/research/manifold-credit-synthesis-2026-12-11/research/consequence_driven_variation/VRA09A_report.md).

## Continue reading

 Previous: IV — Neural Manifold ALOPEX (https://www.protimroy.com/pro-log/neural-manifold-alopex-v1/).

 Next: VI — Formation of Neural Computation (https://www.protimroy.com/pro-log/alopex-formation-of-computation/).

 Complete research thread (https://www.protimroy.com/pro-log/alopex-thread/) · Evidence and technical appendix (https://www.protimroy.com/pro-log/alopex-evidence/).

 Protim Roy (https://www.protimroy.com/) © 2026 · Built with Goku (https://github.com/sea-grass/goku)
