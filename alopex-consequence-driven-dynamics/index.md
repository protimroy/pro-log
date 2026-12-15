# V — Consequence-Driven Dynamics

Canonical URL: https://www.protimroy.com/pro-log/alopex-consequence-driven-dynamics/
Author/site attribution: Protim Roy
Published: 2026-12-14

Rendered public text (figures and interactive behavior may be omitted):

#   V — Consequence-Driven Dynamics 

Conditional stochastic dynamics, normalization, fixed-step diffusion and the limits of finite consequence feedback.

Contents

## Abstract

 The recovered fixed-amplitude ALOPEX rule is a history-conditioned binary transition process: the scalar consequence controls the partition between directional persistence and stochastic innovation while squared movement remains fixed. Exact conditional moments and quadratic finite-work identities delimit what the previous consequence can tell the learner. In independent stationary Gaussian exploration models, a running reward baseline attenuates and can rotate the expected correlation; delayed outcomes are correlated with states that did not directly cause them. These findings separate motion, observation history and adaptation, but do not establish a useful new optimizer or transfer the Gaussian result to ALOPEX.

## Introduction

 The scaling and credit investigations do not justify using ALOPEX as a general replacement for backpropagation. This chapter instead treats the recovered rule as an experimental stochastic dynamical system. Which aspects of parameter variation does the consequence signal control?

 We examine two distinct mechanisms. The VRA studies characterize the recovered binary rule itself; GCL-05 and GCL-06 isolate temporal filtering under stationary Gaussian exploration. They share a conceptual question about how history shapes correlation, not a common stochastic process.

## Mathematical framework

 For the recovered rule, condition on the full pre-step history, including the preceding direction and normalization state. Conditional independence is only a statement about the next coordinate draws. The first two subsections derive exact moments and finite work before interpreting neural trajectories.

### Conditional law

 Let \(v=\delta y\) with preceding sign vector \(x\), and define \(p\) and \(m\) as in Chapter I. If \(h\) is the Hamming distance between \(x\) and \(y\), the probability of a particular next vector is

 Equation (V.1)

 \[ P(y\mid\mathcal H)=p^{d-h}(1-p)^h. \]

 Here \(\mathcal H\) denotes the full history. The conditional moments follow from independent sign draws:

 Equation (V.2)

 \[ \begin{aligned} \mathbb E[v\mid\mathcal H]&=\delta m x,\\ \operatorname{Cov}(v\mid\mathcal H)&=\delta^2(1-m^2)I. \end{aligned} \]

 Equation (V.3)

 \[ \begin{aligned} &\|\mathbb E[v\mid\mathcal H]\|^2\\ &+\operatorname{tr}\operatorname{Cov}(v\mid\mathcal H) =d\delta^2. \end{aligned} \]

 The last identity partitions squared step magnitude, not physical energy. Improvement encourages persistence; deterioration reversal; neutral feedback maximizes innovation. A common scalar creates a rank-one term in the uncentered second moment, not separately identified coordinate credit. Conditional independence need not imply independence across time.

Figure V.1. Theoretical squared-step partition.Directed fraction is m² and innovation fraction is 1 − m². The sign of m reverses the mean without changing these fractions.

 The kernel is exactly a history-conditioned binary mutation process. Matching its mean and covariance with Gaussian noise does not reproduce its full law. A constant nonzero step norm precludes convergence of the parameter iterates to a finite point; bounded trajectories, distributional convergence and stable functions are separate possibilities. An exactly flat objective yields independent signs and expected squared displacement \(td\delta^2\) after \(t\) steps. Relative normalization preserves the probability law under positive objective rescaling only when its state and floor are scaled consistently.

### Finite work and curvature

 For a quadratic loss with gradient \(g\) and Hessian \(H\) at the current state,

 Equation (V.4)

 \[ \begin{aligned} A&=\operatorname{tr}H,\\ B&=x^\top Hx-A,\\ \mathbb E[\Delta L\mid\mathcal H]&=\delta m g^\top x\\ &+\frac{\delta^2}{2}(A+m^2 B). \end{aligned} \]

 Subtracting the loss change at the conditional mean displacement yields

 Equation (V.4a)

 \[ \mathbb E[\Delta L\mid\mathcal H]-\Delta L(\delta m x) =\frac{\delta^2}{2}(1-m^2)\operatorname{tr}(H). \]

 This quadratic Jensen gap is nonnegative when the Hessian trace is nonnegative (in particular, for PSD curvature), not for every nonconvex quadratic.

 For sign vectors \(x_i^2=1\), so the diagonal cancels in \(B=\sum_{i\ne j}H_{ij}x_i x_j\). On a diagonal quadratic the entire second-order penalty is \(\delta^2\operatorname{tr}(H)/2\) for every persistence value. At a fixed state and step size, changing persistence can still change first-order work. On a nonseparable quadratic, off-diagonal terms can change the penalty as well.

 The prior scalar change does not generally specify the optimal persistence. Endpoint trapezoidal work is exact for quadratics, not for arbitrary smooth objectives. As a counterexample, the one-dimensional path \(L_a(t)=a(3t^2-2t^3)\) on \([0,1]\) has zero derivative at both endpoints but net change \(a\). Similar one-step probabilities do not guarantee identical trajectories: with common uniforms and two fixed probabilities \(p,q\), the expected number of differing sign decisions is \(d|p-q|\).

## Experimental evidence

 We first assess the recovered rule using the recorded XOR continuation and earlier direction/work screens. We then compare the independent Gaussian models with exact predictions. The purpose of the latter is to distinguish the consequence filter from the exploratory transition law.

### Early screens and post-mastery dynamics

 Table V.1. Bounded VRA screens 

 | Question and record | Observation | Interpretation

 | VRA-01 (https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/consequence_driven_variation/VRA01_report.md)
Does finite work reverse the direction predicted by endpoint gradients? | 0/576 orientation disagreements with trapezoidal work at each radius; 3 seeds | Simplified global reversal, not coordinatewise keep/flip

 | VRA-02A (https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/consequence_driven_variation/VRA02A_report.md)
Does past drift add useful information beyond current sensitivity? | Historical finite drift 0.000315 vs current JVP 0.000317; 0/5 joint adaptation utility passes | Old associations incompletely fitted; primary incremental-information gate failed

 | VRA-03A (https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/consequence_driven_variation/VRA03A_report.md)
Does intact feedback improve a gradient hybrid beyond replay? | Mean endpoint CE 0.206138 intact hybrid, 0.206975 BP, 0.208573 replay | 1.17% gain vs replay missed 2% gate; pure arm near chance

 | VRA-04 (https://github.com/protimroy/alopex_2026/blob/173a98e262485944a932dc203865e42ffa654242/research/consequence_driven_variation/VRA04_report.md)
What moments follow from binary persistence? | Exact binary kernel and quadratic moment identity; endpoint-gradient counterexample | Theoretical equivalence, not a historical reproduction

 | VRA-05 (https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/consequence_driven_variation/VRA05_report.md)
Does feedback reorganize representations beyond a yoked control? | Mean final layer-2 1−CKA to BP: 0.000854 intact, 0.000883 yoke | Ten paired seeds; coarse organization gate failed, not equivalence

 | VRA-06A (https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/consequence_driven_variation/VRA06A_report.md)
Does alignment improve work at the same state? | Same-state first-order contrast negative in 5/10 seeds; primary required ≥8/10 | Descriptive across-state drift accounted for 75.4% of mean signed-work difference; not causal mediation; post-hoc extension cannot rescue primary gate

 | VRA-07A (https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/consequence_driven_variation/VRA07A_report.md)
Does the rule recover the target in an underdetermined problem? | Corrected sparse-diagonal analytic test MSE 0.562723 intact vs 0.548971 BP | No useful truth recovery; null diffusion lower than IID in direct sparse setting

 | VRA-09A (https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/consequence_driven_variation/VRA09A_report.md)
What keeps changing after classification is solved? | 24/24 intact margin growth greater than fixed-denominator control | Adaptive normalization sustains relative feedback; not evidence of plasticity

 VRA-09A cloned 24 mastered XOR states into six continuation arms, 1,500 additional steps, with the same coordinate amplitude 0.02 where applicable. Median margin reached 23.54 (intact), 11.63 (fixed denominator), 4.02 (IID), 69.73 (gradient signs), 22.94 (head-only intact) and 9.08 (frozen). Median absolute persistence was 0.444 intact and 0.124 fixed-denominator. The head-only arm shows substantial margin growth without hidden changes; gradient signs show historical consequence feedback is not necessary for margin growth. Different active coordinates and paths limit causal attribution. Binary cross-entropy continues to reward margins beyond perfect classification, and tanh saturation can suppress feature changes.

### What continued to change after XOR was solved?

 The test in VRA-09A (https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/consequence_driven_variation/VRA09A_report.md) starts after the last classification error has disappeared. All 24 networks met both the all-correct criterion and a binary cross-entropy threshold of 0.01. The experiment cloned each network together with its last signs, normalization state and feedback. The six continuations therefore share a starting point within each seed. Replaying the intact continuation reproduced the uninterrupted final weights exactly.

 Table V.2. XOR after 1,500 additional updates. Margins and net distances are seed medians. 

 | Continuation | Minimum signed margin | Distance from fork | Always correct

 | Frozen | 9.08 | 0 | 24/24

 | Independent signs | 4.02 | 3.11 | 16/24

 | Fixed denominator | 11.63 | 4.17 | 24/24

 | Adaptive denominator | 23.54 | 14.16 | 24/24

 | Readout only | 22.94 | 14.82 | 24/24

 | Gradient signs | 69.73 | 84.45 | 24/24

 The signed margin is positive when a logit lies on the correct side of the decision boundary. The minimum picks the weakest of the four examples. Cross-entropy keeps rewarding larger margins after accuracy reaches 100%, so a constant accuracy curve can hide substantial changes.

 Holding the denominator at its fork value lowered median mean absolute persistence from 0.444 to 0.124. The adaptive rule produced a larger final margin in all 24 pairs. Yet updating just the five readout parameters also raised the median margin to 22.94. Substantial growth was possible with every hidden feature fixed. The full and readout-only paths had different lengths, and the gradient-sign arm had derivative access. These comparisons isolate possible explanations for margin growth without ranking training efficiency.

### GCL-05 — Running reward baselines are temporal filters

 Consider a frozen mean and stationary Gaussian vector exploration \(\epsilon_t=A\epsilon_{t-1}+\eta_t\), with stable \(A\) and independent innovations. Its stationary covariance satisfies \(C=ACA^\top+Q\). Let \(r_t=R(\mu+\epsilon_t)\), \(g=\mathbb E[\nabla R(\mu+\epsilon)]\), and the strictly lagged baseline be

 Equation (V.5)

 \[ b_t=(1-\beta)\sum_{k\geq1}\beta^{k-1}r_{t-k}. \]

 Gaussian integration by parts gives \(\mathbb E[\epsilon_t r_{t-k}]=A^k Cg\). Summing the geometric series gives

 Equation (V.6)

 \[ \begin{aligned} T&=(I-A)(I-\beta A)^{-1},\\ \mathbb E[\epsilon_t(r_t-b_t)]&=TCg. \end{aligned} \]

 For \(A=\rho I\), the attenuation is \((1-\rho)/(1-\beta\rho)\). In the scalar continuous-time OU limit it is \(\lambda/(\lambda+\kappa)\), for exploration and baseline rates \(\lambda,\kappa\). This is a stationary diagnostic, not the full moving-mean learning drift.

 Sixteen fresh seeds, 200,000 retained time points each after a 2,000-point warmup, three independent Gaussian coordinates with stationary marginal \(\epsilon_t\sim\mathcal N(0,I_3)\). The persistence coefficients are 0, 0.9 and 0.99. Independent centered Gaussian innovations have coordinate variances \(1-\rho_i^2\). The simulation (https://github.com/protimroy/alopex_2026/blob/173a98e262485944a932dc203865e42ffa654242/research/general_correlative_learning/GCL05/verify.py) uses seeds 50600–50615. Reward \(R(\epsilon)=\sin(0.4+a^\top\epsilon)+0.1\|\epsilon\|^2\) with \(a=(0.6,0.6,0.6)\). Baseline retention \(\beta=0.9\). The raw theoretical correlation is 0.32204801 per coordinate.

 Table V.3. GCL-05 — Expected and measured centered correlation 

 | Persistence | Theory | Measured | Retained (%)

 | 0 | .322048 | .322211 | 100.00

 | 0.9 | .169499 | .170188 | 52.63

 | 0.99 | .029546 | .029343 | 9.17

Persistence 0100.00%

Persistence 0.952.63%

Persistence 0.999.17%

Figure V.2. GCL-05 · Baseline-filtered signal retentionExact scalar attenuation for beta = 0.9. Fixed marginal covariance; increasing persistence changes innovation variance.Source record (https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/general_correlative_learning/GCL05_theory.md)

 Each raw component is \(0.6\cos(0.4)\exp(-1.08/2)=0.32204801\) to eight decimals. The quadratic reward term contributes zero to the mean gradient by symmetry.

 All three centered measurements agree with prediction within 1.62 descriptive seed standard errors. Different coordinate rates rotate the theoretical update by 34.516 degrees despite identical marginal covariance and equal expected gradient components. The retained 3.2 million time points are dependent; the seed is the statistical unit.

### GCL-06 — Delayed consequences

 The delayed-reward experiment (https://github.com/protimroy/alopex_2026/blob/173a98e262485944a932dc203865e42ffa654242/research/general_correlative_learning/GCL06/run.py) used seeds 50700–50715, a stationary scalar process \(x_t=\rho x_{t-1}+\eta_t\) with \(x_t\sim\mathcal N(0,1)\) and independent innovations \(\eta_t\sim\mathcal N(0,Q)\), where \(Q=1-\rho^2\). Each seed retained 200,000 observations after discarding 2,000 at each persistence level. The reward and its expected derivative were

 Equation (V.6a)

 \[ \begin{aligned} R(x)&=\sin(0.4+0.6x)+0.1x^2,\\ g&=0.6\cos(0.4)e^{-0.18}\approx0.461601. \end{aligned} \]

 The strictly lagged reward baseline uses \(\beta=0.9\). Table V.4 uses state tags at \(\rho=0.9\).

 With scalar stationary exploration and fixed delay \(D=8\) (here \(D\) denotes delay, not the ALOPEX normalization state), let \(r_t=R(x_{t-D})\), \(g=\mathbb E[R'(x)]\). The uncentered lag correlation is \(g\rho^{|j-D|}\); define \(K(j,D)=\rho^{|j-D|}\). Then

 Equation (V.7)

 \[ \begin{gathered} w_k=(1-\beta)\beta^{k-1},\\ B_j=\sum_{k\geq1}w_k K(j,D+k),\\ S_j=K(j,D)-B_j,\\ \mathbb E[x_{t-j}(r_t-b_t)]=gS_j. \end{gathered} \]

 Here \(B_j\) is the contribution of the lagged baseline kernel, and the weights \(w_k\) sum to one. A state observed after the rewarded event can be correlated with that event without causing it. The alternative tag \(v_{t-j}=\eta_{t-j}/Q\) has variance \(1/Q\). With unit-variance scaling the moments would be smaller by the factor \(\sqrt Q\) for positive persistence. The variance-divided tags have zero expected raw correlation for \(j\lt D\), and \(g\rho^{j-D}\) otherwise. Older tags can correlate with prior rewards in the baseline, changing sign; this is relative-reward credit, not universal gradient error.

Raw theoryCentered theoryCentered measurement

Figure V.3. GCL-06 · Delayed reward and the baselineRecorded values at four sampled lags. Lines connect theoretical values; open circles denote measured centered correlations. Delay 8, persistence and baseline retention 0.9. Sixteen paired seeds.Source record (https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/general_correlative_learning/GCL06_theory.md)

 Table V.4. GCL-06 — State correlation at persistence 0.9 

 | Lag | Raw theory | Centered theory | Centered measured

 | 0 | 0.198704 | 0.104581 | 0.104955

 | 8 | 0.461601 | 0.242948 | 0.243229

 | 16 | 0.198704 | −0.072045 | −0.072069

 | 32 | 0.036820 | −0.078808 | −0.079140

 At persistence 0.99, the current state retains 92.27% of the correctly aligned raw correlation. Across 16 seeds, three persistence levels and 9.6 million retained dependent time points, all 60 raw and centered summary quantities were within 2.20 descriptive seed standard errors of theory. No neural training, moving mean or adaptability test was performed. These are Gaussian covariance and temporal-filtering results, not new ALOPEX dynamics. The stationary identification controls in Chapter III resolve the linear multi-delay extension.

### Temporal credit under persistent exploration

 GCL-07 uses a stationary scalar AR(1) process \(x_t=\rho x_{t-1}+\eta_t\), \(|\rho|\lt 1\), with unit marginal variance. The lag vector \(X_t=(x_t,\ldots,x_{t-16})^\top\) has covariance \(\Gamma_{ij}=\rho^{|i-j|}\). Rewards obey

 Equation (V.8)

 \[ \begin{aligned} r_t&=h^\top X_t+\xi_t,\\ c&=\mathbb E[X_t r_t]=\Gamma h. \end{aligned} \]

 The population inverse \(h=\Gamma^{-1}c\) is valid when the covariance is invertible. Conditional on the full exogenous design matrix \(X\) and independent Gaussian noise of variance \(\sigma^2\), least squares has covariance \(\sigma^2(X^\top X)^{-1}\). At \(\rho=1\) with constant random state only the sum of coefficients is observable. Conditioning worsens before identifiability is lost.

 The deliberately conflicting impulse response was

 Equation (V.9)

 \[ \begin{aligned} r_t={}&x_{t-3}-0.8x_{t-8}\\ &+0.5x_{t-12}-0.7x_{t-13}+\xi_t. \end{aligned} \]

 Sixteen paired seeds, four persistence levels, two nested budgets (4,096 and 32,768 observations), seven estimators, independent noise SD 0.5. The true lag horizon and persistence are supplied to relevant controls. There are 896 records, not 896 independent seeds.

 Table V.5. GCL-07 — Median relative coefficient error (%) at N = 32,768 

 | Estimator | 0 | 0.9 | 0.99 | 0.999

 | Raw correlation | 2.39 | 99.11 | 96.21 | 99.54

 | Population covariance inverse | 2.39 | 2.99 | 6.49 | 19.49

 | Lagged OLS | 0.67 | 1.89 | 6.11 | 19.34

 | Innovation deconvolution | 2.39 | 2.96 | 6.28 | 18.88

 | Prewhitening | 2.39 | 2.90 | 6.70 | 19.52

 | Reward-only baseline | 13.12 | 16.40 | 22.68 | 31.90

 | Matched baseline filtering | 0.69 | 1.89 | 6.11 | 19.35

Raw correlation99.54%

Lagged OLS19.34%

Innovation deconvolution18.88%

Reward-only baseline31.90%

Matched baseline19.35%

Figure V.4. GCL-07 · Reconstruction at persistence 0.999Relative coefficient L2 error; lower is better. Seed medians, 32,768 observations per seed. No equal-compute or superiority claim.Source record (https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/general_correlative_learning/GCL07_theory.md)

 For the four nonzero coefficients, OLS recovers all signs in all 16 seeds at each persistence level; raw correlation does not recover all four signs in any seed at positive persistence (large budget). Median OLS reconstruction error rises from 0.67% to 19.34%, while absolute population signal-prediction RMSE rises only from 0.01039 to 0.01109. The corresponding zero-sum signal SD also falls from 1.5427 to 0.1061; stable absolute error is not stable relative predictive quality.

 Why does least squares improve on a known population inverse even at zero persistence? At \(\rho=0\) the inverse is the identity, but the observed Gram matrix fluctuates. The raw estimate includes \((X^\top X/N-I)h\) in its error. Least squares removes this term by solving with the observed Gram matrix. Its remaining error depends on the noise and the conditioning of the sampled design.

 Let \(Q=1-\rho^2\) and define the tag \(v_{t-j}=\eta_{t-j}/Q\) with variance \(1/Q\). A unit-variance innovation \(\eta_{t-j}/\sqrt Q\) would multiply the stated correlations by \(\sqrt Q\). With the variance-divided tag the raw reward moment is \(z_j=\sum_{k=0}^j\rho^{j-k}h_k\), so \(h_j=z_j-\rho z_{j-1}\) (with \(z_{-1}=0\)). Tag variance grows as persistence approaches one. Filtering reward and regressors with the same linear baseline filter preserves the linear model, whereas filtering only reward changes the target. These are conventional identification controls, not a critique of all reward baselines.

 If only \(m\) fixed trace cross-moments are retained, with \(e_t=WX_t\), then

 Equation (V.10)

 \[ \begin{aligned} \mathbb E[e_t r_t]&=W\Gamma h,\\ \operatorname{rank}(W\Gamma)&\leq m. \end{aligned} \]

 Four truncated exponential traces leave 13 unidentified dimensions among 17 coefficients; a constructed unit null vector changes the coefficient vector without changing the four retained moments (residual at most \(1.43\times10^{-16}\)). This does not constrain all adaptive eligibility systems or other statistics. GCL-07 closes the stationary temporal-identification branch. No new neural learner or ALOPEX advantage is established.

### Why getting four signs right can still miss the important delays

 At persistence 0.999, the 4,096-observation least-squares fit got the signs at all four known nonzero lags right in 16 of 16 seeds. When asked to locate those lags by taking the four largest absolute coefficients among all 17, the same fits succeeded in just 7 of 16. The first score gives the evaluator the positions. The second gives it only the count. A spurious coefficient can outrank a genuine coefficient whose sign is correct.

 Extending the same trajectories to 32,768 observations raised exact support recovery to 16 of 16 and reduced median relative coefficient error from 60.64% to 19.34%. At the larger budget, innovation deconvolution had slightly lower median coefficient error (18.88%), yet its signal prediction RMSE was 0.03565 compared with 0.01109 for least squares. Highly correlated lag vectors can give similar predictions for quite different coefficients. The choice of endpoint changes which estimator looks stronger. Seed summaries (https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/general_correlative_learning/GCL07/summary.csv)

## Discussion

 The binary rule and the OU-inspired diagnostic illustrate different roles for history. Binary persistence changes the distribution of the next movement; a lagged reward baseline changes the observation paired with a movement. Both can change the expected update, but a correspondence between their first moments would not establish equivalence of trajectories. For GCL-06, persistent state correlations are not causal attribution; innovations supply a more specific observation only under the exogenous model and incur a variance cost. The stationary identification results above show that established regression methods resolve that simplified observation problem.

## Limitations

 The recovered Bia-inspired law has fixed step amplitude and a specific normalization recurrence. The local re-audit identifies the positive-decay EMA in Bia's Eq. (19); full historical algorithm fidelity remains unestablished, and the current-error notebook score differs from the recovered lagged score. The XOR continuation compares active-coordinate regimes with different trajectories. GCL-05/06/07 use stationary Gaussian exploration, a frozen mean, known reward construction and no neural training; time observations are dependent, and the reported seed standard-error comparisons are descriptive, not multiplicity-adjusted inference. No full moving-mean drift, nonstationary objective or plasticity benefit was measured.

## Conclusion

 The recovered mechanism regulates directional coherence and stochastic innovation, not a separate memory-consolidation objective. Continuing to move does not establish useful exploration. Temporal filtering establishes that a consequence signal is conditional on how it is measured, not an unambiguous label of useful historical variation. In the bounded stationary model, ordinary regression resolves the identifiable temporal coefficients; adaptation in learned networks remains a separate empirical question.

## References and reproducibility

 VRA Phase I (https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/consequence_driven_variation/VRA_PHASE_I_SYNTHESIS.md) · VRA09A (https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/consequence_driven_variation/VRA09A_report.md).

 Source records: GCL05 (https://github.com/protimroy/alopex_2026/blob/173a98e262485944a932dc203865e42ffa654242/research/general_correlative_learning/GCL05_theory.md) · GCL06 (https://github.com/protimroy/alopex_2026/blob/173a98e262485944a932dc203865e42ffa654242/research/general_correlative_learning/GCL06_theory.md).

 Evidence and technical appendix (https://www.protimroy.com/pro-log/alopex-evidence/).

## Continue reading

 Previous: IV — Neural Manifold ALOPEX (https://www.protimroy.com/pro-log/neural-manifold-alopex-v1/).

 Next: VI — Formation of Neural Computation (https://www.protimroy.com/pro-log/alopex-formation-of-computation/).

 Complete research thread (https://www.protimroy.com/pro-log/alopex-thread/) · Evidence and technical appendix (https://www.protimroy.com/pro-log/alopex-evidence/).

 Protim Roy (https://www.protimroy.com/) © 2026 · Built with Goku (https://github.com/sea-grass/goku)
