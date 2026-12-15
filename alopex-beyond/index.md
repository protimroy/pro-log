# IX — Beyond ALOPEX

Canonical URL: https://www.protimroy.com/pro-log/alopex-beyond/
Author/site attribution: Protim Roy
Published: 2026-12-14

Rendered public text (figures and interactive behavior may be omitted):

#   IX — Beyond ALOPEX 

Scientific synthesis, remaining questions and separation of future research programs.

Contents



**Technical erratum — December 15, 2026.** The audit supports keeping the tested differentiable-optimizer campaign closed, not a universal theorem that reverse mode or AdamW dominates every learning problem. Bounded black-box control, a genuinely opaque residual objective and constrained hardware are possible regimes, not established opportunities. April's proposed frozen pretrained / opaque-harness program is not validated by the subsequent from-scratch benchmarks. Any separate pilot must be preregistered and evaluation-matched against strong controls. The independent correlative-learning question about historical information beyond gradient and activation statistics remains open; no new experiment is authorized. [Source-level audit and evidence index](https://github.com/protimroy/alopex_2026/blob/472fc8d16b57fe358dcd4a83643de6d26be57ecd/docs/AUDIT_ERRATA_2026-12-15.md).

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

 Table IX.2. Evidence and decision ledger 

 | Finding | Conventional explanation | Disposition

 | Scalar feedback hides labeled contributions | Linear inverse problems and known observation design | Do not reopen generic aggregate-credit estimation

 | Persistent exploration smears lag attribution | Autocovariance, prewhitening, lagged regression | Close stationary temporal branch

 | Exact memory retention can coexist with retrieval loss | Projection geometry and query alignment | Close fixed synthetic memory branch

 | Joint adaptation loses less accessibility than readout alone | Initial-linearized Adam and explicit quadratic regression explain most of aggregate gain | Close synthetic quadratic branch

 | Synaptic movement persists without established plasticity | Fixed step size and conventional stochastic dynamics | VRA campaign remains closed

## What changes when the comparator gets stronger?

 The same selection rule can look effective or unnecessary depending on the alternative available to the learner. In the feature experiment, direct scoring uses the old targets to evaluate all 64 proposed changes. A uniformly random choice ignores those targets. First-order prediction uses local slopes. Second-order prediction also uses the curvature along the proposed change. The no-change reference asks whether any intervention is warranted if old recall is the only objective.

Uniform selection24 / 24

First order23 / 24

Second order8 / 24

Ablation15 / 24

No change4 / 24

Figure IX.1. How often did direct scoring reduce held-out error?Strict wins over each reference at 0.80 radians. Ties count separately from losses in Table VIII.6. The same 24 networks appear in every row. The uniform reference is the mean across all possible choices.Source record (https://www.protimroy.com/pro-log/alopex-evidence/#feature-persistence-record)

 Two comparisons constrain the interpretation. Against second order, 15 of the 24 decisions were identical. Among the nine disagreements, the measured consequence gave lower error eight times. A median of zero is compatible with useful information in some cases. The subset is identifiable only after computing both scores, so it offers no demonstrated way to decide in advance when measuring all candidates is worthwhile.

 Against leaving the network alone, direct scoring won just four times. Choosing a less damaging change and improving on the original model are different objectives. The experiment supplies no acquisition benefit to offset that damage. Full design and paired outcomes (https://www.protimroy.com/pro-log/alopex-stability-adaptability/#feature-rotation-study)

## Discussion

 The strongest remaining questions concern the regulation of productive variation and knowledge accessibility. There is no demonstrated complementary advantage for the recovered rule in ordinary end-to-end differentiable stationary learning. A restricted information regime may provide an independent role for observed consequences, but derivative-free optimization, reward-modulated perturbation and stochastic approximation already occupy that space.

 Ornstein–Uhlenbeck adaptation separates an exploratory parameter from an evolving mean; under a frozen mean and stationary Gaussian perturbation, its expected reward-displacement update has a smoothed-gradient interpretation under suitable assumptions. It is not automatically a mechanism for functional consolidation. See OUA (https://pmc.ncbi.nlm.nih.gov/articles/PMC11675197/) and Correlative Learning (https://doi.org/10.1002/9780470171455). Historical verification of Bia remains a live research task.

 The negative findings are compatible with many possible learning algorithms; they are evidence against particular tested mechanisms rather than a universal impossibility theorem. The central distinction is whether a consequence-driven rule supplies new observations under a real access constraint, or merely reorganizes information already available to a conventional learner. A claimed improvement in learning capacity needs a new-task test at comparable competence and cost, not continued parameter motion.

## Separate research threads

 Associative Neural Dynamics studies the acquisition, organization, accessibility and reorganization of associations, motivated by the MLP-as-associative-memory perspective. General Correlative Learning is a separate question-driven theoretical inquiry into observation, eligibility and learning dynamics. Neither is evidence validating ALOPEX, and neither is constrained to extend the recovered rule.

 The VRA characterization campaign is closed, not the research subject. Further ALOPEX investigations should begin from a distinct scientific question, a clearly specified information regime, and appropriate conventional controls, rather than automatically modifying the optimizer.

## Research question and falsification requirements

### Proposed study of future feature reuse

 Does a feature’s history of responses to perturbations predict when preserving it will accelerate learning of a later task? Utility-based perturbed gradient descent (https://arxiv.org/abs/2404.00781) already uses estimates of feature or weight importance to regulate change. A new test needs to isolate the information added by a history of measured consequences beyond the corresponding history of local derivatives.

 Consider a sequence in which the next task draws four of sixteen feature groups uniformly and independently of the past. Any ranking based only on past observations then has an expected hit fraction of one quarter among the groups it protects. That follows by symmetry for each selected group. Even an exact history of past consequences cannot predict the independent draw. This is a useful negative control for information leakage.

 In the main condition, tasks would reuse a recurring subset of features. We would vary how much of the input representation recurs separately from how similar the output mappings are. The distinction matters because the same useful representation can be paired with incompatible labels. Lee, Goldt and Saxe (https://proceedings.mlr.press/v139/lee21e.html) and Hiratani (https://papers.nips.cc/paper_files/paper/2024/hash/05cdc7feee41e3572a9a3f4acb773891-Abstract-Conference.html) study these interactions in teacher–student models.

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
