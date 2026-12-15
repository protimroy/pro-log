# VI — Formation of Neural Computation

Canonical URL: https://www.protimroy.com/pro-log/alopex-formation-of-computation/
Author/site attribution: Protim Roy
Published: 2026-12-14

Rendered public text (figures and interactive behavior may be omitted):

#   VI — Formation of Neural Computation 

Nonlinear feature formation, co-evolution and controls for generic stochastic motion.

Contents

## Can consequence feedback form nonlinear computation?

 The central test is whether an intact scalar-feedback process constructs a task-relevant mapping, not whether it beats gradient-based learning. VRA-08A, 10A and 11A used a 17-parameter 2–4–1 tanh MLP on the full XOR table; VRA-12A extended this to a 52-parameter 3–6–4 MLP with eight bipolar keys and four values. The latter keys share labels in antipodal pairs. All inputs are observed during learning, so these are acquisition tests, not generalization or capacity benchmarks.

## Controls

 For the XOR experiments, compare intact feedback with independent signs, blockwise permutations or rotations of archived normalized scores, gradient-sign-biased movement, and full-batch SGD. Offline score schedules preserve blockwise marginals but not the full joint temporal law; gradient-biased controls have additional derivative information. Neither is a deployable equal-cost comparator.

 Acquisition at cross-entropy ≤ 0.1 (seed counts) 

 | Cohort | Intact | Rotated / permuted | IID | SGD

 | VRA-08A XOR (24) | 24/24 | 0/24 | 0/24 | 24/24

 | VRA-11A XOR (24) | 24/24 | 0/24 | 0/24 | 24/24

 | VRA-12A multi-key (16) | 16/16 | 0/16 | 0/16 | 16/16

 In VRA-12A intact and rotated controls had the same median mean absolute persistence (0.446363) and similar lag-one movement cosine (0.062949 vs 0.063747), yet only intact feedback learned. Thus the alignment of feedback with experienced movement matters beyond aggregate persistence.

## Feature and readout co-evolution

 On XOR, write the parity coefficient of the logit as \(c=a^\top k\), where \(k\) contains hidden-feature parity coefficients and \(a\) is the readout. The finite midpoint identity is \[ \Delta c=\bar a^\top\Delta k+\bar k^\top\Delta a. \] It is exact but coordinate dependent, descriptive rather than causal allocation. At matched BCE 0.1 in VRA-10A, median net feature contributions were 2.037 intact vs 1.936 SGD; readout contributions 2.703 vs 2.698. Intact cumulative feature path/net ratio was 3.954 versus 1 for SGD. From identical early states after 300 additional steps, median BCE was 0.126 intact, 0.247 head-only, 0.332 hidden-only, 0.618 disrupted-feedback, 0.499 frozen. Changing both blocks was useful in these forks, not universally necessary or unique to ALOPEX.

## Is feature turnover special?

 Matched-loss feature turnover (median per seed) 

 | Cohort | Measure | Intact | Stochastic gradient signs | SGD

 | VRA-11A XOR | Hidden sign flips per 100 updates | 13.75 | 9.34 | 0.96

 | VRA-12A multi-key | Hidden sign flips per 100 updates | 24.98 | 25.50 | 2.83

 | VRA-12A multi-key | Feature path/net ratio | 6.30 | 1.23 | 1.00

 Intact feedback traversed a more nonmonotonic formation path than SGD, but turnover per update was comparable to the stochastic-gradient control on the multi-key task. VRA-08A found both intact and SGD networks ended with 92 of 96 hidden units exhibiting a 3:1 sign pattern; neither contained a single-unit XOR sign pattern. Shared motifs are consistent with task and architecture, not an exclusive feature type. Comparing at matched loss does not match path length or training time.

## Evidence boundaries

 The nonlinear mappings form under intact consequence feedback, and disrupted controls fail in these settings. This establishes mechanism-specific feedback alignment relative to those controls, not a universal property of stochastic dynamics. No observed feature motif establishes better storage, generalization, or future adaptability. VRA08A (https://github.com/protimroy/alopex_2026/blob/research/manifold-credit-synthesis-2026-12-11/research/consequence_driven_variation/VRA08A_report.md) · VRA10A (https://github.com/protimroy/alopex_2026/blob/research/manifold-credit-synthesis-2026-12-11/research/consequence_driven_variation/VRA10A_report.md) · VRA11A (https://github.com/protimroy/alopex_2026/blob/research/manifold-credit-synthesis-2026-12-11/research/consequence_driven_variation/VRA11A_report.md) · VRA12A (https://github.com/protimroy/alopex_2026/blob/research/manifold-credit-synthesis-2026-12-11/research/consequence_driven_variation/VRA12A_report.md) · VRA_PHASE_II_SYNTHESIS (https://github.com/protimroy/alopex_2026/blob/research/manifold-credit-synthesis-2026-12-11/research/consequence_driven_variation/VRA_PHASE_II_SYNTHESIS.md).

## AND-05 and AND-06 — Feature learning versus learning geometry

 Technical update · December 15, 2026. Independent follow-up study; no new ALOPEX training.

 The Associative Neural Dynamics (AND) track asks how stored knowledge becomes accessible. It is independent of the recovered ALOPEX rule. AND-05 trained a gated quadratic MLP with input/value dimension 16, width 128, and 6,144 parameters. The 32 original random unit keys and values were followed by eight new associations; all 40 exact keys are replayed. Sixteen seeds, shared checkpoints, Adam 0.01 with fresh optimizer state at adaptation, maximum 1,500 steps. Stop when the old and new mean squared vector errors are each at most 0.0009. Query labels are never used for training. The primary evaluation uses 32 fixed tangent queries per old key at angular displacement 0.75 rad and an old-only cosine decoder.

 If \(F_0,F_1\) denote the initial and final feature matrices and \(B_0,B_1\) the readouts, the exact midpoint identity is \( \begin{aligned} \Delta Y={}&(F_1-F_0)(B_1+B_0)/2\\ &+(F_1+F_0)(B_1-B_0)/2. \end{aligned} \) For joint adaptation, the seed-median RMS components are 0.039344 (feature) and 0.092946 (readout), with positive doubled cross moment 0.001390 in the median and positive in all seeds. This is an uncentered inner-product statistic, not Pearson correlation or cancellation. Mixed endpoints are descriptive and basis-dependent. Feature-only adaptation changes accessibility without changing the readout.

 AND-05 — Matched competence at primary angle 

 | Arm | Accuracy (%) | RMS drift | Steps

 | Frozen | 59.18 | 0 | 0

 | Readout | 48.93 | 0.130733 | 52.5

 | Features | 51.76 | 0.101772 | 92.5

 | Joint | 52.88 | 0.107499 | 48

 All trained arms reached criterion in all seeds and retained exact-key classification; their vector errors were not identical. Joint minus readout accuracy has a paired median gain of 4.5898 percentage points (descriptive 95% seed bootstrap interval 3.4180 to 4.7852; all 16 positive). Joint minus features is 1.0742 points (interval −0.1953 to 2.4414). All trained arms lose accessibility versus frozen. Parameter counts and steps differ.

### AND-06 — Conventional controls

 The model has a homogeneous quadratic function class: \( \begin{aligned} f(x)&=((xA)\odot(xG))B/\sqrt{128},\\ f_l(x)&=x^\top H_lx. \end{aligned} \) A symmetric lift with diagonal features \(x_i^2\) and off-diagonal features \(\sqrt{2}x_ix_j\) has 136 coordinates; Euclidean coefficient norm corresponds to symmetric-matrix Frobenius norm. The initial-linearized model \(f_0(x)+J_0(x)\Delta\theta\) fixes the Jacobian and uses Adam on the displacement. The direct quadratic model trains the lifted coefficients with Adam. These are not equivalent optimizer geometries. All sixteen AND-05 checkpoints were exactly reconstructed and reused; no independent cohort. At first competence, both controls fit all seeds. At the joint step budget, only 5/16 linearized and 0/16 lifted runs fit; do not describe the primary comparison as compute-matched.

Frozen59.18%

Readout only48.93%

Joint nonlinear52.88%

Initial-linearized Adam52.29%

Lifted quadratic Adam53.08%

AND-06 · Old-query accessibility at first competenceMedian accuracy at 0.75 rad; frozen is an untrained reference, not a competent acquisition arm. Same 16 seeds as AND-05.Source record (https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/associative_neural_dynamics/AND06/README.md)

 AND-06 — Full primary-angle comparison 

 | Arm | Accuracy (%) | Hits/16 | Steps | RMS drift | Relative joint residual

 | Frozen | 59.18 | 0 | 0 | 0.00000 | 1.00000

 | Readout only | 48.93 | 16 | 52.5 | 0.13073 | 0.46011

 | Joint nonlinear | 52.88 | 16 | 48 | 0.10750 | 0.00000

 | Initial-linearized Adam | 52.29 | 16 | 49.5 | 0.10671 | 0.18244

 | Linearized, joint steps | 52.29 | 5 | 48 | 0.10718 | 0.18118

 | Lifted quadratic Adam | 53.08 | 16 | 52.5 | 0.09592 | 0.81716

 | Lifted, joint steps | 52.93 | 0 | 48 | 0.09787 | 0.82274

 | Min-change quadratic oracle | 55.71 | 16 | — | 0.07964 | 0.67334

 | Fixed-readout oracle | 50.24 | 16 | — | 0.12073 | 0.50952

 | Initial-Jacobian oracle | 51.66 | 16 | — | 0.11181 | 0.43596

 | Actual-update Taylor | 51.61 | 0 | — | 0.11461 | 0.19035

 The paired median improvement over readout-only is 4.5898 pp joint, 3.6621 pp linearized, and 4.5898 pp direct quadratic. Linearized Adam retains 79.79% of the original paired median gain; its paired median gap from joint is −0.4395 pp (interval −0.7812 to −0.0488). The direct lifted gap is +0.5371 pp (interval −1.0742 to +1.5625). The specified diagnostic threshold passes, not an equivalence test. The relative output discrepancy is 18.24% for linearization and 81.72% for the direct lift; comparable accuracy does not imply comparable individual outputs.

### Endpoint-matched minimum-change references

 Let \(D=Y_{\mathrm{joint}}-Y_0\) at all 40 exact anchors and \(L\) be their lifted feature matrix. The minimum coefficient-norm update is \(\Delta C=L^+D\). Analogous fixed-readout and full initial-Jacobian minimum-norm solutions match the same endpoint. For the vectorized tangent system, \(\Delta\theta=J_0^+\operatorname{vec}(D)\) (consistent row-major ordering). These are endpoint oracles, not independent trained predictors.

Joint nonlinear52.88%

Min-change quadratic oracle55.71%

Fixed-readout oracle50.24%

Initial-Jacobian oracle51.66%

AND-06 · Equal anchor outputs, unequal accessibilityAll four outputs agree at the 40 exact anchors to less than 3e−15 maximum error. The lifted oracle uses the actual joint endpoints; not a deployable competitor.Source record (https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/associative_neural_dynamics/AND06/README.md)

 The lifted oracle preserves accessibility better in 14/16 seeds; its paired median gain over joint is 2.9297 pp. The Taylor expansion evaluated at the actual nonlinear parameter displacement fails competence in all 16 seeds, although it captures much of the output displacement. Therefore finite nonlinear interactions affect the details, but evolving the feature factorization is not necessary for most of the aggregate accuracy improvement in this restricted function class.

 Decision: close the synthetic quadratic branch. No correlative intervention was used. A next hypothesis must be independently motivated in a genuinely nonquadratic or learned representation, not another sweep seeking a positive result.

 Source records: AND05 (https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/associative_neural_dynamics/AND05_report.md) · AND06 (https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/associative_neural_dynamics/AND06/README.md). Executable and 528 verified seed-arm-angle records (https://github.com/protimroy/alopex_2026/tree/635caedd580fdf4d406359fb8dd63f567757dd59/research/associative_neural_dynamics/AND06).

## Continue reading

 Previous: V — Consequence-Driven Dynamics (https://www.protimroy.com/pro-log/alopex-consequence-driven-dynamics/).

 Next: VII — Associative Interference (https://www.protimroy.com/pro-log/alopex-associative-interference/).

 Complete research thread (https://www.protimroy.com/pro-log/alopex-thread/) · Evidence and technical appendix (https://www.protimroy.com/pro-log/alopex-evidence/).

 Protim Roy (https://www.protimroy.com/) © 2026 · Built with Goku (https://github.com/sea-grass/goku)
