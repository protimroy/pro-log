# IX — Beyond ALOPEX

Canonical URL: https://www.protimroy.com/pro-log/alopex-beyond/
Author/site attribution: Protim Roy
Published: 2026-12-14

Rendered public text (figures and interactive behavior may be omitted):

#   IX — Beyond ALOPEX 

Scientific synthesis, remaining questions and separation of future research programs.

Contents

## Abstract

 Can consequences measured during learning guide a decision that a conventional learner would otherwise get wrong? The historical studies show that feedback coupled to a network’s own movements can support acquisition. Later controls explain much of the observed behavior through ordinary credit transport, stochastic dynamics and memory geometry. In a 24-seed test on learned tanh features, measuring the full consequence of a rotation improved the choice over a uniform baseline in every seed. The median gain over a second-order prediction was zero. The remaining question concerns the predictive value of a history of consequences when the task changes.

## Introduction

 The earlier investigations sought useful alternative credit assignment. The later VRA work examined how consequence-driven stochastic variation forms, organizes and modifies computation. This change is substantive: learning dynamics are not evaluated solely by their optimization speed, and a mechanistic result does not require an optimizer leaderboard.

## Established results and negative evidence

 Table IX.1. Evidence ledger 

 | Status | Claim | Boundary

 | Exact deduction | History-conditioned binary transition law and squared-step partition | Recovered rule; not exclusive mathematical novelty

 | Bounded intervention | Feedback alignment enables learning relative to disrupted controls | Small fully observed tanh tasks

 | Empirical observation | Nonmonotonic feature/readout development; global feedback compounds local harm | Not causal evidence of improved memory

 | Negative / inconclusive | Special robustness, direction-conditioned stability, remapping advantage | Not a universal null or equivalence

 | Open | Novel feature acquisition, accessibility, useful correlative regulation | Requires specific predictions and prior-art controls

 The research mission is a mechanistic understanding of how consequence-driven correlative learning influences the formation, organization and evolution of neural computation. The General Correlative Learning studies (GCL-01–07) and Associative Neural Dynamics studies (AND-01–06) tested specific explanations for these findings. These results do not establish a complementary advantage for ALOPEX. They clarify the hypotheses that must survive conventional alternatives.

 Two design results connect the measurement and scaling arguments. In GCL-03 and GCL-04 (https://www.protimroy.com/pro-log/alopex-evidence/#supplemental-scaling-evidence-gcl-03-and-gcl-04), a trajectory failed to identify curvature outside its observed directions, and two full-rank probe designs conveyed different amounts of information under the same noise model. Both results limit what a history of successful updates can tell us about an untried direction.

 Table IX.2. What the nine chapters establish 

 | Chapter and finding | Conventional explanation | Scientific implication

 | I — History-conditioned signs | Rank-one conditional observation; fresh isotropic perturbation identity has different assumptions | Correlation is not automatically unbiased gradient credit.

 | II — Scaling and null probe economics | Observation rank, persistent state and actuator cost are separate; half the U budget purchased unused corrections | No competitive differentiable optimizer established in the tested regime.

 | III — Activation-space credit | Per-example signals avoid aggregate cancellation but still require adequate directional coverage and input-conditioned Jacobians | A more exact sensor need not recover missing credit.

 | IV — Manifold credit | Activity compression and derivative transport are different operations; local-VJP oracle tests missing token credit | Small payload did not yield the measured speedup.

 | V — Consequence-driven dynamics | Fixed step size partitions coherent motion and innovation; reward baselines filter lagged correlations | Motion does not establish plasticity; regression resolves the stationary delayed model.

 | VI — Formation | Initial-linearized Adam and lifted regression recover much of the paired joint gain; endpoint-matched solutions differ away from anchors | Nonlinear feature movement is not necessary for most of the measured gain.

 | VII — Associative interference | Projection geometry can retain exact key outputs while changing neighboring queries | Storage is not the same as accessibility.

 | VIII — Stability and adaptability | Masked logit changes, inherited-state work and second-order feature-selection controls separate the mechanisms | Neither stability nor reduced damage demonstrates improved future acquisition.

 | IX — Information existence | Finite nonquadratic remainders and restricted historical access can distinguish otherwise identical local derivatives | Incremental predictive information under matched memory, measurement and compute is an open hypothesis.

### Three boundaries across the nine chapters

 1. The observation and dimensional boundary (I–IV). A history-conditioned rank-one direction law does not provide isotropic credit (I); the four-axis measurement/credit/state/actuator taxonomy and the 51.42% null probe penalty distinguish identifiability from economics (II). Example-level activation measurements avoid cancellation but do not restore missing directional rank, and input-conditioned Jacobians vary with depth (III). Compact activity representations did not produce a matched compute advantage in the tested transport comparisons (IV). Random-probe variance scaling is distribution- and estimator-dependent; the fixed-radius curvature identity is conditional, not an impossibility theorem for all scalar-feedback methods.

 2. The geometry boundary (V–VIII). Persistence reallocates fixed squared movement between coherent displacement and innovation (V). Nonlinear acquisition and off-anchor extension must be compared against re-optimized linearized and lifted models (VI). Exact-key storage and neighborhood accessibility separate through projection geometry (VII); logit sensitivity, finite work and constrained writes reveal limits on inferring plasticity from motion (VIII). Figure IX.1 shows the effect of strengthening the comparator: direct scoring beats random selection reliably but seldom improves on second order and rarely improves on leaving the model alone.

 3. The open information-existence question (IX). A finite displacement in a smooth nonquadratic loss can reveal higher-order terms not determined by the local gradient and Hessian. If a third-derivative bound holds, the second-order Taylor error is at most the bound times the displacement norm cubed divided by six. Two candidates can reverse order when the signed difference of their Taylor remainders exceeds the predicted score gap in the opposite direction. Accurate finite evaluation then recovers the actual ranking on the measured data; noise, generalization to held-out data and measurement cost can still eliminate the benefit. Under no-replay continual learning and representation drift, a recorded consequence may contain historical information absent from a current gradient or Jacobian because past examples are inaccessible. Neither case establishes an advantage over equally budgeted derivative histories, covariance or Jacobian sketches. Test that incremental information before designing an actuator.

## What changes when the comparator gets stronger?

 The same selection rule can look effective or unnecessary depending on the alternative available to the learner. In the feature experiment, direct scoring uses the old targets to evaluate all 64 proposed changes. A uniformly random choice ignores those targets. First-order prediction uses local slopes. Second-order prediction also uses the curvature along the proposed change. The no-change reference asks whether any intervention is warranted if old recall is the only objective.

Uniform selection24 / 24

First order23 / 24

Second order8 / 24

Ablation15 / 24

No change4 / 24

Figure IX.1. Comparator collapse — strict held-out error winsStrict wins over each reference at 0.80 radians. Ties count separately from losses in Table VIII.6. The same 24 networks appear in every row. The uniform reference is the mean across all possible choices.Source record (https://www.protimroy.com/pro-log/alopex-evidence/#feature-persistence-record)

 Two comparisons constrain the interpretation. Against second order, 15 of the 24 decisions were identical. Among the nine disagreements, the measured consequence gave lower error eight times. A median of zero is compatible with useful information in some cases. The subset is identifiable only after computing both scores, so it offers no demonstrated way to decide in advance when measuring all candidates is worthwhile.

 Against leaving the network alone, direct scoring won just four times. Choosing a less damaging change and improving on the original model are different objectives. The experiment supplies no acquisition benefit to offset that damage. Full design and paired outcomes (https://www.protimroy.com/pro-log/alopex-stability-adaptability/#feature-rotation-study)

## Discussion

 The strongest remaining questions concern the regulation of productive variation and knowledge accessibility. There is no demonstrated complementary advantage for the recovered rule in ordinary end-to-end differentiable stationary learning. A restricted information regime may provide an independent role for observed consequences, but derivative-free optimization, reward-modulated perturbation and stochastic approximation already occupy that space.

 Ornstein–Uhlenbeck adaptation separates an exploratory parameter from an evolving mean; under a frozen mean and stationary Gaussian perturbation, its expected reward-displacement update has a smoothed-gradient interpretation under suitable assumptions. It is not automatically a mechanism for functional consolidation. See OUA (https://pmc.ncbi.nlm.nih.gov/articles/PMC11675197/) and Correlative Learning (https://doi.org/10.1002/9780470171455). The local full-text audit of Bia (2001) (https://github.com/protimroy/alopex_2026/blob/5a2780df1ff2398fec5a274b68dd6e0835d37ccc/reference/alopex-b.pdf) identifies positive-decay smoothing in Eq. (19) and lagged absolute error in Eqs. (24)/(26); faithful empirical reproduction remains distinct from reading those equations.

 The negative findings are compatible with many possible learning algorithms; they are evidence against particular tested mechanisms rather than a universal impossibility theorem. The central distinction is whether a consequence-driven rule supplies new observations under a real access constraint, or merely reorganizes information already available to a conventional learner. A claimed improvement in learning capacity needs a new-task test at comparable competence and cost, not continued parameter motion.

## Separate research threads

 Associative Neural Dynamics studies the acquisition, organization, accessibility and reorganization of associations, motivated by the MLP-as-associative-memory perspective. General Correlative Learning is a separate question-driven theoretical inquiry into observation, eligibility and learning dynamics. Neither is evidence validating ALOPEX, and neither is constrained to extend the recovered rule.

 A distinct scientific question now concerns what information the learner can retain when old observations become inaccessible.

## Research question and falsification requirements

### Proposed study of future feature reuse

 Does a feature’s history of responses to perturbations predict when preserving it will accelerate learning of a later task? Utility-based perturbed gradient descent (https://arxiv.org/abs/2404.00781) already uses estimates of feature or weight importance to regulate change. A new test needs to isolate the information added by a history of measured consequences beyond the corresponding history of local derivatives.

 Consider a sequence in which the next task draws four of sixteen feature groups uniformly and independently of the past. Any ranking based only on past observations then has an expected hit fraction of one quarter among the groups it protects. That follows by symmetry for each selected group. Even an exact history of past consequences cannot predict the independent draw. This is a useful negative control for information leakage.

 In the main condition, tasks would reuse a recurring subset of features. We would vary how much of the input representation recurs separately from how similar the output mappings are. The distinction matters because the same useful representation can be paired with incompatible labels. Lee, Goldt and Saxe (2021) (https://proceedings.mlr.press/v139/lee21e.html) and Hiratani (2024) (https://papers.nips.cc/paper_files/paper/2024/hash/05cdc7feee41e3572a9a3f4acb773891-Abstract-Conference.html) study these interactions in teacher–student models.

### What would change the conclusion?

 The selection rule would commit to a protected subset before seeing the final task. Comparators would use accumulated second-order utility, shuffled historical feedback and the last available score, each with the same number of protected features. The last-score comparison isolates the value of history. An oracle with access to future feature identities would test whether protecting the right subset can help at all.

 The primary comparison would measure examples required to reach a fixed new-task target at comparable old-task retention. We would also count the evaluations used to gather the history. If the oracle fails, the benchmark has little power to evaluate protection. If the oracle helps and the measured history ties the derivative history, the case for paying for those measurements weakens. This study remains a proposal.

## Limitations and reproducibility

 The public replay guide (https://github.com/protimroy/alopex_2026/blob/173a98e262485944a932dc203865e42ffa654242/research/README.md) covers the frozen learner and selected experiments. The feature-rotation code (https://github.com/protimroy/alopex_2026/blob/173a98e262485944a932dc203865e42ffa654242/research/feature_rotation/run.py) regenerates the paired summary (https://github.com/protimroy/alopex_2026/blob/173a98e262485944a932dc203865e42ffa654242/research/feature_rotation/paired.csv) used in Figure IX.1. Its digest matched on replay. Same-seed checks establish reproducibility on the tested setup. Other historical cohorts rely on archived reports, and independent replication remains open. The technical appendix (https://www.protimroy.com/pro-log/alopex-evidence/) identifies the evidence by investigation and makes these limits explicit. VRA_PHASE_I_SYNTHESIS (https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/consequence_driven_variation/VRA_PHASE_I_SYNTHESIS.md) · VRA_PHASE_II_SYNTHESIS (https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/consequence_driven_variation/VRA_PHASE_II_SYNTHESIS.md) · VRA_PHASE_III_SYNTHESIS (https://github.com/protimroy/alopex_2026/blob/635caedd580fdf4d406359fb8dd63f567757dd59/research/consequence_driven_variation/VRA_PHASE_III_SYNTHESIS.md).

## Conclusion

 The recovered rule couples a scalar outcome to the persistence of the next movement. We saw that coupling support nonlinear acquisition and compound local harm on the same task. The independent memory studies show how access can change even when stored outputs are preserved. For the tested tanh intervention, direct scoring fell short of its prespecified criteria against second order. A claim about improved future learning still requires evidence from learning a new task.

## Continue reading

 Previous: VIII — Stability and Adaptability (https://www.protimroy.com/pro-log/alopex-stability-adaptability/).

 Complete research thread (https://www.protimroy.com/pro-log/alopex-thread/) · Evidence and technical appendix (https://www.protimroy.com/pro-log/alopex-evidence/).

 Protim Roy (https://www.protimroy.com/) © 2026 · Built with Goku (https://github.com/sea-grass/goku)
