# VI — Formation of Neural Computation

Canonical URL: https://www.protimroy.com/pro-log/alopex-formation-of-computation/
Author/site attribution: Protim Roy
Published: 2026-12-14

Rendered public text (figures and interactive behavior may be omitted):

#   VI — Formation of Neural Computation 

Nonlinear feature formation, co-evolution and controls for generic stochastic motion.

Contents

## Abstract

 Can scalar consequence feedback form task-relevant nonlinear computation, and does evolving neural feature geometry explain an advantage that fixed learning geometry cannot reproduce? In the recovered-rule experiments, intact feedback learns XOR and a small multi-key mapping whereas disrupted-score controls fail; stochastic-gradient controls exhibit comparable turnover. In an independent 16-seed gated-quadratic associative-memory cohort, joint adaptation preserves more old-query accessibility than readout-only learning, but an initial-linearized Adam control retains 79.79% of the paired median gain and direct quadratic Adam matches that gain. Finite nonlinear interactions affect individual outputs and competence speed, yet are not necessary for most aggregate improvement in this restricted function class. These results support a bounded acquisition finding, not a special representational mechanism for correlative learning.

## Introduction

 The central test is whether an intact scalar-feedback process constructs a task-relevant mapping, not whether it beats gradient-based learning. VRA-08A, 10A and 11A used a 17-parameter 2–4–1 tanh MLP on the full XOR table; VRA-12A extended this to a 52-parameter 3–6–4 MLP with eight bipolar keys and four values. The latter keys share labels in antipodal pairs. All inputs are observed during learning, so these are acquisition tests, not generalization or capacity benchmarks.

 The independent AND experiments examine a different issue: whether the formation or reorganization of associative computation requires moving features rather than an ordinary fixed function-space parameterization. The motivation is the MLP-as-associative-memory perspective (https://hazyresearch.stanford.edu/blog/2026-07-22-mlps-are-hebbians); its application to pretrained networks remains a hypothesis. The first family tests consequence alignment, the second tests a conventional explanation for a feature-learning result. They are not evidence from a common intervention.

## Study A — Consequence alignment and nonlinear acquisition

 The experimental logic is to disrupt the association between experienced movement and its consequence while retaining aspects of the movement distribution. Derivative-informed controls distinguish generic stochastic feature dynamics from history-conditioned feedback.

### Controls

 For the XOR experiments, compare intact feedback with independent signs, blockwise permutations or rotations of archived normalized scores, gradient-sign-biased movement, and full-batch SGD. Offline score schedules preserve blockwise marginals but not the full joint temporal law; gradient-biased controls have additional derivative information. Neither is a deployable equal-cost comparator.

 Table VI.1. Acquisition at cross-entropy ≤ 0.1 (seed counts) 

 | Cohort | Intact | Rotated / permuted | IID | SGD

 | VRA-08A XOR (24) | 24/24 | 0/24 | 0/24 | 24/24

 | VRA-10A XOR (24) | 24/24 | 0/24 | 0/24 | 24/24

 | VRA-11A XOR (24) | 24/24 | 0/24 | 0/24 | 24/24

 | VRA-12A multi-key (16) | 16/16 | 0/16 | 0/16 | 16/16

 In VRA-12A intact and rotated controls had the same median mean absolute persistence (0.446363) and similar lag-one movement cosine (0.062949 vs 0.063747), yet only intact feedback learned. Thus the alignment of feedback with experienced movement matters beyond aggregate persistence.

### Feature and readout co-evolution

 On XOR, write the parity coefficient of the logit as \(c=a^\top k\), where \(k\) contains hidden-feature parity coefficients and \(a\) is the readout. The finite midpoint identity is

 Equation (VI.1)

 \[ \Delta c=\bar a^\top\Delta k+\bar k^\top\Delta a. \]

 It is exact but coordinate dependent, descriptive rather than causal allocation. At matched BCE 0.1 in VRA-10A, median net feature contributions were 2.037 intact vs 1.936 SGD; readout contributions 2.703 vs 2.698. Intact cumulative feature path/net ratio was 3.954 versus 1 for SGD. From identical early states after 300 additional steps, median BCE was 0.126 intact, 0.247 head-only, 0.332 hidden-only, 0.618 disrupted-feedback, 0.499 frozen. Changing both blocks was useful in these forks, not universally necessary or unique to ALOPEX.

### Is feature turnover special?

 Table VI.2. Matched-loss feature turnover (median per seed) 

 | Cohort | Measure | Intact | Stochastic gradient signs | SGD

 | VRA-11A XOR | Hidden sign flips per 100 updates | 13.75 | 9.34 | 0.96

 | VRA-12A multi-key | Hidden sign flips per 100 updates | 24.98 | 25.50 | 2.83

 | VRA-12A multi-key | Feature path/net ratio | 6.30 | 1.23 | 1.00

 Intact feedback traversed a more nonmonotonic formation path than SGD, but turnover per update was comparable to the stochastic-gradient control on the multi-key task. VRA-08A found both intact and SGD networks ended with 92 of 96 hidden units exhibiting a 3:1 sign pattern; neither contained a single-unit XOR sign pattern. Shared motifs are consistent with task and architecture, not an exclusive feature type. Comparing at matched loss does not match path length or training time.

### How long did feature formation take?

 The VRA-12A (https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/consequence_driven_variation/VRA12A_report.md) task assigns the same class to opposite corners of a three-dimensional cube. A linear function of the inputs changes sign under inversion, whereas pairwise products retain their sign. This symmetry motivates tracking the fraction of hidden activity in the pair-product terms. The statistic is defined on the eight observed inputs. It tells us which functions appear in the representation, while the readout determines whether the classifier uses them.

 Eight pilot seeds tested coordinate amplitudes 0.02, 0.05 and 0.10. Every pilot reached the loss threshold at each amplitude. We fixed the smallest amplitude before the 16 main seeds. In each seed, five arms started from shared weights and ran for 6,000 steps. The rotation control shifted the recorded scores halfway around each 100-step block. It preserved the distribution of scores inside the block while breaking their timing relative to the learner’s own movements.

 Table VI.3. First crossing of mean cross-entropy 0.1 on eight keys. Medians over 16 seeds. 

 | Acquisition rule | Updates | Pair-product energy fraction | Hidden sign changes | Changes per 100 updates

 | Intact feedback | 1,300.5 | 0.2488 | 332.5 | 24.98

 | Stochastic gradient signs | 178 | 0.2669 | 49 | 25.50

 | Full-batch SGD | 455.5 | 0.2627 | 14 | 2.83

 The intact runs accumulated nearly seven times as many hidden sign changes as the stochastic gradient runs. They also took much longer to reach the same loss. Counting changes per 100 updates reverses the ordering slightly. Each column summarizes the seed-level statistic separately. Dividing two displayed medians need not recover the median rate. The independent-sign and rotated arms never reached the threshold, so their matched-loss rates are undefined.

## Study B — Learned associations and conventional controls

 The second family trains with backpropagation-compatible Adam only. Its question is not whether ALOPEX trains the network, but whether the apparent role of joint feature/readout adaptation survives a change of parameterization. AND-06 reuses the AND-05 cohort and defines a diagnostic threshold (retain at least 75% of the paired median gain and a median gap within one percentage point); it is not an equivalence test.

### AND-05 and AND-06 — Feature learning versus learning geometry

 The Associative Neural Dynamics (AND) track asks how stored knowledge becomes accessible. It is independent of the recovered ALOPEX rule. AND-05 trained a gated quadratic MLP with input/value dimension 16, width 128, and 6,144 parameters. The 32 original random unit keys and values were followed by eight new associations; all 40 exact keys are replayed. Sixteen seeds, shared checkpoints, Adam 0.01 with fresh optimizer state at adaptation, maximum 1,500 steps. Stop when the old and new mean squared vector errors are each at most 0.0009. Query labels are never used for training. The primary evaluation uses 32 fixed tangent queries per old key at angular displacement 0.75 rad and an old-only cosine decoder.

 If \(F_0,F_1\) denote the initial and final feature matrices and \(B_0,B_1\) the readouts, the exact midpoint identity is

 Equation (VI.2)

 \[ \begin{aligned} \Delta Y={}&(F_1-F_0)(B_1+B_0)/2\\ &+(F_1+F_0)(B_1-B_0)/2. \end{aligned} \]

 For joint adaptation, the seed-median RMS components are 0.039344 (feature) and 0.092946 (readout), with positive doubled cross moment 0.001390 in the median and positive in all seeds. This is an uncentered inner-product statistic, not Pearson correlation or cancellation. Mixed endpoints are descriptive and basis-dependent. Feature-only adaptation changes accessibility without changing the readout.

 Table VI.4. AND-05 — Matched competence at primary angle 

 | Arm | Accuracy (%) | RMS drift | Steps

 | Frozen | 59.18 | 0 | 0

 | Readout | 48.93 | 0.130733 | 52.5

 | Features | 51.76 | 0.101772 | 92.5

 | Joint | 52.88 | 0.107499 | 48

 All trained arms reached criterion in all seeds and retained exact-key classification; their vector errors were not identical. Joint minus readout accuracy has a paired median gain of 4.5898 percentage points (descriptive 95% seed bootstrap interval 3.4180 to 4.7852; all 16 positive). Joint minus features is 1.0742 points (interval −0.1953 to 2.4414). All trained arms lose accessibility versus frozen. Parameter counts and steps differ.

### AND-06 — Conventional controls

 Each output of the gated model is a homogeneous quadratic in the input.

 Equation (VI.3)

 \[ \begin{aligned} f(x)&=((xA)\odot(xG))B/\sqrt{128},\\ f_l(x)&=x^\top H_lx. \end{aligned} \]

 A symmetric lift with diagonal features \(x_i^2\) and off-diagonal features \(\sqrt{2}x_ix_j\) has 136 coordinates; Euclidean coefficient norm corresponds to symmetric-matrix Frobenius norm. The initial-linearized model \(f_0(x)+J_0(x)\Delta\theta\) fixes the Jacobian and uses Adam on the displacement. The direct quadratic model trains the lifted coefficients with Adam. These are not equivalent optimizer geometries. All sixteen AND-05 checkpoints were exactly reconstructed and reused; no independent cohort. At first competence, both controls fit all seeds. At the joint step budget, only 5/16 linearized and 0/16 lifted runs fit; do not describe the primary comparison as compute-matched.

### What the width constraint implies

 The direct lift has \(136\times16=2{,}176\) free coefficients. For fixed \(A,G\), each hidden unit supplies the symmetric form \((a_k g_k^\top+g_k a_k^\top)/2\). All 16 outputs use the same dictionary of 128 such forms. Its span has dimension at most 128, so a fixed dictionary excludes some quadratics that the direct lift admits.

 Joint training changes the dictionary. The fact that 128 is less than 136 does not prove that some particular set of 16 target forms is impossible for every learned dictionary. The control (https://github.com/protimroy/alopex_2026/blob/173a98e262485944a932dc203865e42ffa654242/research/associative_neural_dynamics/AND06/README.md) tests how much of the observed retrieval gain a direct parameterization can reproduce. Neither strict containment of the jointly trained family nor equality of the two families follows from this experiment.

Frozen59.18%

Readout only48.93%

Joint nonlinear52.88%

Initial-linearized Adam52.29%

Lifted quadratic Adam53.08%

Figure VI.1. AND-06 · Old-query accessibility at first competenceMedian accuracy at 0.75 rad; frozen is an untrained reference, not a competent acquisition arm. Same 16 seeds as AND-05.Source record (https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/associative_neural_dynamics/AND06/README.md)

 Table VI.5. AND-06 — Full primary-angle comparison 

 | Arm | Accuracy (%) | Hits/16 | Steps | RMS drift | Relative joint residual

 | Frozen | 59.18 | 0 | 0 | 0.00000 | 1.00000

 | Readout only | 48.93 | 16 | 52.5 | 0.13073 | 0.46011

 | Joint nonlinear | 52.88 | 16 | 48 | 0.10750 | 0.00000

 | Initial-linearized Adam | 52.29 | 16 | 49.5 | 0.10671 | 0.18244

 | Linearized, joint steps | 52.29 | 5 | 48 | 0.10718 | 0.18118

 | Lifted quadratic Adam | 53.08 | 16 | 52.5 | 0.09592 | 0.81716

 | Lifted, joint steps | 52.93 | 0 | 48 | 0.09787 | 0.82274

 | Min-change quadratic oracle | 55.71 | 16 | — | 0.07964 | 0.67334

 | Fixed-feature (readout-only) oracle | 50.24 | 16 | — | 0.12073 | 0.50952

 | Initial-Jacobian oracle | 51.66 | 16 | — | 0.11181 | 0.43596

 | Actual-update Taylor | 51.61 | 0 | — | 0.11461 | 0.19035

 The paired median improvement over readout-only is 4.5898 pp joint, 3.6621 pp linearized, and 4.5898 pp direct quadratic. Linearized Adam retains 79.79% of the original paired median gain; its paired median gap from joint is −0.4395 pp (interval −0.7812 to −0.0488). The direct lifted gap is +0.5371 pp (interval −1.0742 to +1.5625). The specified diagnostic threshold passes, not an equivalence test. The relative output discrepancy is 18.24% for linearization and 81.72% for the direct lift; comparable accuracy does not imply comparable individual outputs.

### How much of the gain needed moving features?

 For each seed we subtracted readout-only accuracy from joint accuracy and from initial-linearized accuracy. We then took the median of each set of paired changes. Dividing 3.6621 by 4.5898 gives the 79.79% retained gain. Subtracting the unpaired medians in Table VI.5 would answer a different question. The diagnostic required at least 75% retained gain and a paired median gap within one percentage point of joint training. Both thresholds were met. Paired comparisons (https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/associative_neural_dynamics/AND06/paired.csv)

 The linearized fit optimized a new parameter displacement with a frozen Jacobian. The Taylor control instead inserted the displacement that the nonlinear learner actually took. A step chosen for the nonlinear model can depend on interactions absent from its linearization. This explains how the optimized linearization could reach competence in all 16 seeds while the Taylor evaluation of the original step missed it in all 16.

 Key distinction. Re-optimizing a displacement in the frozen Jacobian model (16/16 competence hits) is different from evaluating the nonlinear learner's actual displacement in that Taylor model (0/16). The former can select a displacement suited to the linear model; the latter omits interactions that the nonlinear path used.

### Endpoint-matched minimum-change references

 Let \(D=Y_{\mathrm{joint}}-Y_0\) at all 40 exact anchors and \(L\) be their lifted feature matrix. The minimum coefficient-norm update is \(\Delta C=L^+D\). Analogous fixed-feature (readout-only) and full initial-Jacobian minimum-norm solutions match the same endpoint. For the vectorized tangent system, \(\Delta\theta=J_0^+\operatorname{vec}(D)\) (consistent row-major ordering). These are endpoint oracles, not independent trained predictors. The four predictors match all 40 anchor outputs to within approximately 3e-15 yet differ in off-anchor accuracy from 50.24% to 55.71%. The decisive variable is the extension of the fitted mapping away from the anchors, not the anchor residual.

Joint nonlinear52.88%

Min-change quadratic oracle55.71%

Fixed-feature (readout-only) oracle50.24%

Initial-Jacobian oracle51.66%

Figure VI.2. AND-06 · Equal anchor outputs, unequal accessibilityAll four outputs agree at the 40 exact anchors to less than 3e−15 maximum error. The lifted oracle uses the actual joint endpoints; not a deployable competitor.Source record (https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/associative_neural_dynamics/AND06/README.md)

 The lifted oracle preserves accessibility better in 14/16 seeds; its paired median gain over joint is 2.9297 pp. The Taylor expansion evaluated at the actual nonlinear parameter displacement fails competence in all 16 seeds, although it captures much of the output displacement. Therefore finite nonlinear interactions affect the details, but evolving the feature factorization is not necessary for most of the aggregate accuracy improvement in this restricted function class.

## Discussion

 The VRA acquisition tests establish that correctly coupled consequence feedback matters in the tested sign process. They do not establish a distinctive learned feature type. The AND study then asks whether measured accessibility requires a changing feature map; the fixed-Jacobian and explicit-lift controls show that ordinary learning geometry is sufficient for much of the measured gain. Endpoint-matched oracles further demonstrate that matching stored-key outputs leaves the behavior at nearby queries underdetermined. These are complementary observations about formation and access, not causal evidence linking ALOPEX to the AND gain.

## Limitations

 The nonlinear mappings form under intact consequence feedback, and disrupted controls fail in these settings. This establishes mechanism-specific feedback alignment relative to those controls, not a universal property of stochastic dynamics. No observed feature motif establishes better storage, generalization, or future adaptability. The AND models use random synthetic keys and homogeneous quadratic outputs with different parameter constraints. The linearized comparison is competence-matched rather than compute-matched; all trained models lose median accessibility relative to frozen, and the endpoint oracles use additional information. Same-seed CI reproduction is not independent replication.

## Conclusion

 Intact consequence feedback acquired the tested nonlinear mappings. In the separate Adam-trained associative model, initial linearization recovered most of the advantage of joint training over readout adaptation. The remaining difference is specific to this task and optimization protocol. Chapter VII asks what a successful average can hide about individual associations. Chapter VIII tests a finite intervention in a learned tanh representation.

## References and reproducibility

 VRA08A (https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/consequence_driven_variation/VRA08A_report.md) · VRA10A (https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/consequence_driven_variation/VRA10A_report.md) · VRA11A (https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/consequence_driven_variation/VRA11A_report.md) · VRA12A (https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/consequence_driven_variation/VRA12A_report.md) · VRA_PHASE_II_SYNTHESIS (https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/consequence_driven_variation/VRA_PHASE_II_SYNTHESIS.md).

 Source records: AND05 (https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/associative_neural_dynamics/AND05_report.md) · AND06 (https://github.com/protimroy/alopex_2026/blob/173a98e262485944a932dc203865e42ffa654242/research/associative_neural_dynamics/AND06/README.md). Executable and 528 verified seed-arm-angle records (https://github.com/protimroy/alopex_2026/tree/635caedd580fdf4d406359fb8dd63f567757dd59/research/associative_neural_dynamics/AND06).

 Related controls: Jacot et al. (2018), neural tangent kernel (https://papers.nips.cc/paper/2018/hash/5a4be1fa34e62bb8a6ec6b91d2462f5a-Abstract.html); Lee et al. (2019), linearized networks (https://proceedings.neurips.cc/paper/2019/hash/0d1a9651497a38d8b1c3871c84528bd4-Abstract.html); Chizat et al. (2019), lazy training (https://proceedings.neurips.cc/paper/2019/hash/ae614c557843b1df326cb29c57225459-Abstract.html). Evidence and technical appendix (https://www.protimroy.com/pro-log/alopex-evidence/).

## Continue reading

 Previous: V — Consequence-Driven Dynamics (https://www.protimroy.com/pro-log/alopex-consequence-driven-dynamics/).

 Next: VII — Associative Interference (https://www.protimroy.com/pro-log/alopex-associative-interference/).

 Complete research thread (https://www.protimroy.com/pro-log/alopex-thread/) · Evidence and technical appendix (https://www.protimroy.com/pro-log/alopex-evidence/).

 Protim Roy (https://www.protimroy.com/) © 2026 · Built with Goku (https://github.com/sea-grass/goku)
