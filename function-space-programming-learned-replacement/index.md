# Random versus disagreement-driven acquisition

Canonical URL: https://www.protimroy.com/pro-log/function-space-programming-learned-replacement/
Author/site attribution: Protim Roy

Rendered public text (figures and interactive behavior may be omitted):

#   Beyond Weight Editing: Discovering and Verifying Neural Computation 

An exploratory study of LLM-guided circuit synthesis, compositional search, and the limits of mathematical verification.

Contents

Function Space Programming (https://www.protimroy.com/pro-log/function-space-programming-thread/) · Part VI Research report · December 2, 2026 · Exploratory resultsPrevious: A partial negative result (https://www.protimroy.com/pro-log/function-space-programming-conclusion/)

 Can an LLM identify a computational mechanism that a neural network would otherwise acquire through backpropagation, express it as an executable function, and replace the learned computation?

 Our previous investigation (https://www.protimroy.com/pro-log/pro-log/function-space-programming-conclusion/) did not establish an LLM-specific training advantage. This report reopens the question at the level of learned computation, rather than treating the earlier negative results as resolved. Across neuron edits, sparse circuit synthesis, and nested programs, the evidence distinguishes three different problems: finding a function, recovering a mechanism, and verifying that a replacement is suitable.

 Two algebraically equivalent mechanisms were found in four synthetic compositional tasks. A third task admitted useful approximations; a fourth produced catastrophic extrapolation. Generic verification reduced the latter risk by abstaining, but also rejected correct mechanisms. These are exploratory observations, not evidence of general-purpose neural circuit discovery or end-to-end training savings.

## From weight edits to circuits

 In B-181, a frozen MNIST MLP was modified one neuron at a time. The three-seed Phase I mean test cross-entropy was 0.101300 for the original model, 0.100768 for authored functions, 0.101008 for random weight edits, and 0.100142 for random functions. Authored functions lost to random functions on all three seeds.

 Phase II constrained proposals to a two-operation residual grammar, comparing correct, shuffled and absent neuron diagnostics. All 288 proposals were structurally valid. On a second development partition (not a fresh confirmatory test), the mean cross-entropy was:

 | Method | Mean cross-entropy

 | Baseline | 0.113934

 | Correct diagnostics | 0.113522

 | Shuffled diagnostics | 0.117934

 | Blind editor | 0.113823

 | Random functions | 0.113239

 | Gradient-ranked | 0.112854

 | Exhaustive pair search | 0.114052

 Correct diagnostics beat shuffled diagnostics on three of three seeds, blind proposals on two of three, and gradient ranking on none. The data suggest that diagnostics may matter, but do not establish a specific advantage for LLM editing.

 Phase I and II implementation (https://github.com/protimroy/function_space_programming/tree/research/b-181-learned-function-replacement) · Phase II raw results (https://github.com/protimroy/function_space_programming/blob/research/b-181-learned-function-replacement/runs/b181-structure-v3-20261201T065900Z/results.json)

## CF01–CF02: When conventional search wins

 CF01 hid a sparse four-term generating expression in a trained two-branch network. Candidate synthesis was blinded to the generating expression, but the architecture and finite dictionary were supplied. Four tasks, three information conditions and four proposals per condition yielded 48 valid LLM proposals; none recovered the exact support.

 | Method | Mean extrapolation MSE (CF01)

 | Continued AdamW | 4.112838

 | Random search | 15.322676

 | LLM, input-output only | 7.213961

 | LLM, correct traces | 18.994479

 | Circuit-informed symbolic | 0.798356

 | Exhaustive symbolic | 1.96e-12

 The exhaustive solver recovered all four structures from 2,025 possibilities. The trace-informed symbolic solver recovered two. Raw activation traces were not an effective interface for the local editor.

 CF02 supplied numerical tools that ranked candidate structures, with identical tool outputs available to a deterministic replay controller. On four fresh tasks, tool-assisted Qwen3.5-9B achieved mean extrapolation MSE 0.721477 versus 11.224356 for continued AdamW. Yet deterministic replay and fixed tool orchestration both recovered all four mechanisms, at mean MSE 2.19e-12. The LLM recovered two and never invoked the available trace-fitting tool. In the failed cases, the conditional-analysis outputs ranked the correct component pairs first, but the IO editor omitted their combination.

 The conclusion is negative: in this enumerable setting, the tools are sufficient and the LLM is not the best controller.

 CF01 results (https://github.com/protimroy/function_space_programming/blob/research/cf01-blind-circuit-synthesis/runs/cf01-blind-20261201T081420Z/results.json) · CF02 results (https://github.com/protimroy/function_space_programming/blob/research/cf02-tool-assisted-circuit-optimization/runs/cf02-tools-20261201T083502Z/cf02-results.json)

## CF03: Compositional synthesis

 We replaced the additive dictionary with nested expression trees (up to 25 tokens and depth five). The network has two branches, F = A(x,y,z) + B(x,z). Branch A is odd in y by construction; B is frozen during replacement. Every candidate program p becomes the antisymmetrized function:

h(x,y,z) = [p(x,y,z) − p(x,−y,z)] / 2
A_replacement(x,y,z) = c · h(x,y,z)

 The scalar c is fitted by least squares to 64 labeled examples after subtracting the frozen B output. A separate 64-example development set selects a candidate. The trace condition supplies 16 learned ablation effects, the shuffled condition permutes those effects, and the IO condition omits them. None of these conditions exposes the planted program or full model weights. The hidden evaluator uses independent in-domain samples and points outside the training cube [−1,1]³ but within [−2,2]³.

 Random, beam, evolutionary, local and frontier search each receive 32 attempted candidate slots per task and information condition. Invalid and duplicate proposals consume slots. The recorded frontier editor is gpt-6.2-astra; the local editor is qwen3.5:9b. There are four tasks, not four independent replications of each task.

 | Method | Mean in-domain MSE | Mean extrapolation MSE

 | Original network | 0.003263 | 10.128372

 | Continued AdamW (A only) | 0.000996 | 9.994427

 | Oracle structure | 0.000292 | 0.081215

 | Random search | 0.573594 | 14.279797

 | Beam, correct traces | 0.588003 | 11.778783

 | Evolution, correct traces | 0.609366 | 15.316551

 | Local LLM, correct traces | 1.018150 | 16.151705

 | Frontier LLM, IO only | 0.002146 | 469.492647

 | Frontier LLM, correct traces | 0.004674 | 444.131242

 | Frontier LLM, shuffled traces | 0.002544 | 401.655553

 The frontier editor produced 205 valid slots out of 384; the local model produced 68. Frontier IO search achieved about 267-fold lower mean in-domain error than random search, but its aggregate extrapolation error was substantially worse than continued AdamW. Candidate budgets are not compute budgets: frontier contexts took roughly 69–223 seconds while the initial conventional searches took less than 0.1 seconds.

### Case-by-case evidence

 | Task | Continued AdamW OOD | Frontier IO OOD | Frontier traces OOD

 | 00 | 2.704667 | 1.369657 | 1.747737

 | 01 | 0.756595 | 0.017207 | 0.017207

 | 02 | 8.093552 | 0.866439 | 0.092155

 | 03 | 28.422893 | 1875.717283 | 1774.667870

 Case 01 recovered the expression abs(y + z*cos(x)), algebraically equivalent to the hidden program. All three frontier conditions recovered it. Its circuit-only extrapolation MSE was 1.24e-6; full-network error equaled the oracle-structure reference (0.017207). The remaining error includes the frozen branch and coefficient fitting.

 Case 03 illustrates the opposite outcome. The true odd component is proportional to cos(0.5 + xx + zz)sin(yz). The selected frontier candidates replaced bounded oscillations with polynomial-like interactions that fit development data but grew excessively under extrapolation. The failure is not an outlier to remove: it is evidence against selecting by fit alone.

 CF03 implementation (https://github.com/protimroy/function_space_programming/tree/research/cf03-compositional-circuits) · Full results (https://github.com/protimroy/function_space_programming/blob/research/cf03-compositional-circuits/runs/cf03-20261201T084828Z/cf03-results-local-frontier.json)

## CF04: Verification is not correctness

 CF04 revisits the same candidate banks retrospectively. It compares development-only selection, complexity-penalized selection, property screening and screening with abstention. Screening uses normalized development error, sampled output amplitude and Jacobian norms, and a conservative interval estimate over the wider cube. It does not query hidden test labels. The numerical interval implementation is not a formally certified outward-rounded enclosure; sampled derivatives are not global guarantees.

 | Method | Mean extrapolation MSE | Replacements

 | Original network | 10.128372 | —

 | Continued AdamW | 9.994427 | —

 | Frontier IO, unverified | 469.492647 | 4/4

 | Frontier IO, screening + abstention | 11.730505 | 2/4

 | Frontier traces, unverified | 444.131242 | 4/4

 | Frontier traces, screening + abstention | 9.886075 | 1/4

 | Frontier shuffled, screening + abstention | 9.886075 | 1/4

 The screen abstained on the catastrophic task in every frontier condition. But it also rejected the useful Case 00 candidates and the correct Case 02 mechanism. IO screening accepted an incorrect bounded replacement in Case 02 (OOD MSE 16.843695 versus 9.465975 for the original model). Screening without abstention retained catastrophic candidates when none passed.

### A second equivalent mechanism

 Complexity-penalized selection exposed another function already present in the candidate banks: abs(x+y)*abs(x+z). The hidden Case 02 odd component is the negative of this candidate's odd component before scalar fitting. The fitted scalar absorbs the sign. All three frontier banks yield an equivalent mechanism under complexity selection.

 Full-network extrapolation MSE equals the oracle reference, 0.0869673, versus 8.093552 for continued AdamW. Yet the normalized amplitude (25.813) exceeds the screening threshold (8), and the interval estimate exceeds its threshold (16). A legitimate growing function is rejected.

 Thus there are two equivalent mechanisms among the four tasks, including one identified retrospectively; this is not a prospective 50% recovery-rate estimate.

### Larger conventional search budgets

 We swept 32, 128, 512 and 1,024 attempted slots with one search seed per task. At 1,024 slots:

 | Method | In-domain MSE | Extrapolation MSE

 | Random | 0.337400 | 11.875 (rounded)

 | Beam, traces | 0.496640 | 15.933 (rounded)

 | Evolution, traces | 0.137087 | 9.613202

 | Genetic programming, traces | 0.111289 | 15.476368

 | Frontier IO, 32 slots | 0.002146 | 469.492647

 The best observed conventional in-domain result is about 51.8 times worse than frontier IO despite 32 times more attempted slots. Conversely, the best observed conventional extrapolation result beats screened frontier synthesis. These are post hoc comparisons across budgets, not independently selected performance claims. The controls are limited implementations, not a comprehensive survey of symbolic regression; equal slots do not establish equal compute.

 CF04 protocol and implementation (https://github.com/protimroy/function_space_programming/tree/research/cf04-verified-synthesis) · Full retrospective results (https://github.com/protimroy/function_space_programming/blob/research/cf04-verified-synthesis/runs/cf04-20261202T094616Z/cf04-results.json)

## Related work and research direction

 Learn Locally, Recurse Globally: Neural Circuit Synthesis Beyond Training Depth (https://openreview.net/forum?id=3Q6vM6CNIM) motivates a separation between local neural synthesis and symbolic composition/verification. Its Boolean specification regime is different from partially observed real-valued circuits; exact truth-table verification does not transfer automatically.

 Don't Learn What You Can Compute: Arithmetic Residual Blocks for Exact Arithmetic in Transformers (https://github.com/EricGilerson/MathLLM) illustrates a complementary direction: embedding a specified computation within a neural architecture. FSP must distinguish the benefit of an explicit computational primitive from the benefit of an LLM discovering it. Hand-authored, symbolic and learned baselines are essential.

 These references motivate future experiments, not a novelty claim or a direct comparison of benchmark scores. The current literature assessment is preliminary.

## CF04c: Active mechanism verification

 The retrospective experiment tested whether candidate disagreement is a more informative acquisition policy than random observations. The candidate banks and fitted coefficients were frozen, with no new language-model generation. A total logical budget of 8, 16 or 32 observations was split equally between candidate ranking and an independent acceptance gate. The acquisition pool contained 512 unlabeled points from the extrapolation shell.

 Two evidence sources were kept separate: the true task target minus the frozen B branch, and the original learned A branch. The first supplies privileged task supervision; the second tests fidelity to learned computation.

CF04c · Evidence acquisition

More informative probes, same deployment outcome

Mean extrapolation MSE · four reused tasks · lower is better

RandomDisagreement-drivenBoth, gated

The active IO arm reached the random 32-observation ranking result at eight allocated observations. After gating, neither policy gained coverage.

Only half the indicated budget is used for ranking; the other half is reserved for the acceptance gate. Both gated policies accept one of four tasks.Source: committed experiment results (https://github.com/protimroy/function_space_programming/blob/research/cf04c-active-verification/runs/cf04c-20261202T103105Z/cf04c-results.json)

 | Method | Mean OOD MSE | Coverage

 | Original network | 10.128372 | —

 | Continued AdamW | 9.994427 | —

 | Frontier IO, random ranking (8) | 36.259066 | 100%

 | Frontier IO, active ranking (8) | 14.707029 | 100%

 | Frontier IO, either ranking (32) | 14.707029 | 100%

 | Frontier, task gate (all budgets) | 9.886075 | 25%

 | Frontier, learned-reference gate | 10.128372 | 0%

 | Evolution, trace bank (1,024), task random ranking (32) | 4.030921 | 100%

 | Evolution, trace bank (1,024), task active ranking (32) | 4.360940 | 100%

 The apparent IO ranking-efficiency advantage did not generalize across all evidence conditions. At 32 allocated observations, random ranking on the frontier trace bank yielded 118.720532 versus 135.649316 for active ranking; the shuffled bank yielded 15.049024 for either policy. All 18 frontier task-gated configurations retained Case 01 only; all 18 learned-reference gated configurations abstained on all four tasks. The best conventional ranking result improved upon the original network in all four cases and had 59.67% lower mean extrapolation MSE than continued AdamW, but this configuration was selected retrospectively, and candidate counts are not compute-matched.

### Why absolute verification fails

 In Case 02, the equivalent mechanism selected from the shuffled frontier bank achieved normalized squared error 0.0591566 on the same 16 independent gate points where the incumbent achieved 1.234765. This is a 95.21% reduction, yet the fixed 0.05 acceptance threshold rejected it. Branch B remains frozen, so exact recovery of A does not guarantee zero network error. In contrast, the selected Case 03 candidate had normalized gate MSE 95.190471 against incumbent 26.777237 and was correctly rejected.

 Learned-circuit verification also favors fidelity to existing errors. On Case 01, all learned-reference frontier rankings at budget 32 selected abs(y+zcos(sin(x))) with full-network extrapolation MSE 1.833972, rather than the task-informed equivalent mechanism abs(y+zcos(x)) at 0.017207. The incumbent scored 0.986395. This separates the computational mechanism the network learned from the mechanism that solves the task.

 Lessons: boundedness is not correctness; discovery and verification are distinct; active probing has not established a selective-deployment advantage; and conventional search with task evidence is a competitive alternative. The four reused tasks, single probe seed, privileged task labels, and post hoc comparisons prevent confirmatory claims.

 CF04c raw results (https://github.com/protimroy/function_space_programming/blob/research/cf04c-active-verification/runs/cf04c-20261202T103105Z/cf04c-results.json)

## Next experiment: CF04d, prospective incumbent-relative verification

 The next test freezes the decision rule before generating 12 fresh same-family hidden tasks. The frontier editor receives 32 attempted IO candidate slots per task; random, beam, evolutionary and genetic-programming search receive 32 and 1,024 slots with two search seeds. Candidate coefficients are frozen before verification.

 Each full verification arm receives 16 discovery observations and 48 independent task-gate observations (32 extrapolation, 16 in-domain). Discovery compares random and disagreement-driven probes, with task and learned-circuit labels treated as separate evidence sources. Gate-only and rank-only controls report their lower logical costs. All deployment decisions in the new paired gate use true task evidence; learned-only acquisition is not represented as proof of task correctness.

 Let d_i = loss(incumbent, y_i) - loss(replacement, y_i). The incumbent-relative gate requires at least 10% mean extrapolation improvement, positive empirical 10th percentile of 2,000 paired bootstrap means, a candidate 95th-percentile squared error no more than 1.25 times the incumbent's, and an in-domain MSE increase no greater than 0.01 times the development residual mean square. These are frozen empirical rules, not formal safety or confidence guarantees.

 The primary arm is frontier IO with task-random acquisition and relative gating. The exploratory progression criterion is mean held-out extrapolation MSE no more than 90% of both original and continued AdamW, at least 50% replacement coverage, and zero catastrophic accepts (greater than ten times the incumbent error). Report per-case outcomes, median and worst-case error, query costs, and conventional controls regardless of the result. Active versus random is a secondary contrast. The 12-task sample is not justified by a formal power calculation and the grammar and circuit boundaries remain known.

 CF04d implementation and protocol (https://github.com/protimroy/function_space_programming/tree/research/cf04d-relative-verification). The fresh-task experiment has now completed; see the results below.

 CF04d closes this verification series. Recursive local synthesis (CF05) and capacity reallocation remain subsequent investigations; if verification fails, preserve that negative result rather than continuing to tune thresholds on the old cases.

## CF04d: Prospective verification results

 The frozen primary arm passed the progression criteria on twelve fresh hidden tasks: mean extrapolation MSE 1.628137 versus 12.065881 for the original network and 10.596513 for continued AdamW. Seven of twelve replacements were accepted, all seven improved upon the incumbent, and no harmful or catastrophic replacement was accepted. The aggregate improvement was 86.51% versus the original and 84.63% versus continued AdamW. The primary arm used 32 attempted frontier candidate slots and 64 additional task observations per case.

CF04d · Prospective validation

Selective function replacement cuts extrapolation error

Mean held-out MSE · 12 fresh synthetic tasks · linear scale, zero baseline

Learned and conventional baselines

Original network12.066

Continued AdamW10.597

Conventional · best gated11.440

Conventional · best ungated4.363

Frontier synthesis · relative gate

Random · primary1.628

Gate only1.262

Active probing1.173

Reference

Oracle structure0.242

84.63% lower mean OOD error than continued AdamW in the preregistered primary arm. Seven of twelve replacements accepted.

The primary comparison was frozen before evaluation. Other frontier and best conventional results are secondary. Candidate slots do not measure equal compute.Source: committed experiment results (https://github.com/protimroy/function_space_programming/blob/research/cf04d-relative-verification/runs/cf04d-20261202T105615Z/cf04d-results.json)

 | Method | ID MSE | OOD MSE | Accepted | Harmful

 | Original network | 0.004599 | 12.065881 | — | —

 | Continued AdamW | 0.001269 | 10.596513 | — | —

 | Frontier, development only | 0.039438 | 2.493608 | 12/12 | 3

 | Frontier, property screen | 0.020894 | 12.231419 | 4/12 | 3

 | Frontier, absolute gate (random) | 0.004564 | 11.891977 | 1/12 | 0

 | Frontier, relative gate only | 0.003365 | 1.262238 | 7/12 | 0

 | Frontier, relative + random (primary) | 0.003458 | 1.628137 | 7/12 | 0

 | Frontier, relative + active | 0.003969 | 1.173186 | 8/12 | 0

 | Best observed conventional, relative | 0.004648 | 11.439746 | 1/12 | 0

 | Best observed conventional, ungated | 0.229213 | 4.363288 | 12/12 | 4

 | Oracle structure | 0.000511 | 0.241752 | — | —

 The primary mean in-domain MSE remains 2.72 times that of continued AdamW. Case 03 accounts for 48.08% of the aggregate primary improvement over the original; excluding that case as a sensitivity check (not as a primary endpoint) still gives a 79.38% reduction versus continued AdamW. The result therefore does not rely entirely on a single high-error task.

### The value of the gate versus acquisition

 Task-active acquisition with the relative gate improved mean extrapolation MSE to 1.173186 with eight accepted replacements, no harmful accepts and 64 task observations. It improved five paired cases versus the primary random arm, worsened one and tied six. But the simpler gate-only control reached 1.262238 with seven accepted replacements and 48 task observations. It improved five cases versus the primary and worsened none. Active acquisition is only 7.06% better than gate-only on mean error, at 16 additional task observations. The relative deployment decision is the strongest supported mechanism; a general advantage for active probing is not established.

 The original absolute gate with random acquisition retained one replacement. The generic property screen retained four, three of which harmed the incumbent. Learned-reference acquisition remained weaker than task acquisition, even though its deployment decision used additional true task labels.

 The best observed conventional relative-gate result was 11.439746 (one accepted replacement), with a 1,024-slot evolutionary bank. The best observed ungated conventional bank reached 4.363288 but had four harmful replacements and mean in-domain MSE 0.229213. These are secondary comparisons against limited search implementations, not a compute-matched claim. The frontier primary used fewer attempted candidate slots.

 Two primary accepted candidates (cases 00 and 10) matched oracle-structure full and circuit MSE to numerical precision; the active arm matched four and gate-only five. Private generating expressions were not included in the pushed report, so these are numerical matches rather than independently established symbolic equivalences.

### Decision and lessons

 PASS for the frozen progression criteria. The result supports selective LLM-guided function replacement on this restricted synthetic family when additional task supervision is available. It does not demonstrate training-cost savings, universal verification, task-oracle-free replacement, or automatic discovery of circuit boundaries. The twelve-task sample is exploratory, with one generation and one probe seed per case; the grammar and boundaries were specified in advance. Zero observed harmful accepts is not a guarantee of zero risk. The recorded report was audited rather than independently reproduced.

 CF04 is closed. CF05 will investigate recursive compositional synthesis, comparing monolithic and decomposed discovery with matched candidate, observation and token budgets, measured costs, and an explicit gate-only control. Verification thresholds should remain frozen rather than be retuned on these outcomes.

 CF04d frozen protocol (https://github.com/protimroy/function_space_programming/tree/research/cf04d-relative-verification) · Raw results (https://github.com/protimroy/function_space_programming/blob/research/cf04d-relative-verification/runs/cf04d-20261202T105615Z/cf04d-results.json)

## CF05a: Hierarchical refinement versus monolithic synthesis

 Twelve fresh same-family tasks were evaluated using the CF04d incumbent-relative gate without changing its thresholds. All three arms shared eight initial frontier-generated candidates. Monolithic synthesis then proposed 24 unrestricted expressions; hierarchical synthesis proposed 24 replacements to addressed subtrees; the seeded random control applied the same structural scheduler with random subtree proposals. All received the same 48 independent task observations for the deployment gate.

 Primary hypothesis: failed. The hierarchical arm did not achieve the frozen 10% OOD improvement over monolithic synthesis. Coverage, catastrophic acceptance and in-domain noninferiority criteria passed. All three arms had mean verified OOD MSE 2.390142, ID MSE 0.001364, five accepted replacements and no harmful accepts. Continued AdamW achieved OOD MSE 5.334621; the original network achieved 5.785765. The best observed conventional verified bank (GP, 1024 attempted slots, seed 0) achieved 3.041555 with three accepted replacements. This repeats the selective replacement result on fresh tasks, but not the hierarchical advantage.

 | Arm | Ungated OOD | Gated OOD | Accepted | Valid slots | Logical calls | Reported tokens | API seconds

 | Monolithic | 2.159840 | 2.390142 | 5/12 | 231/384 | 48 | 162747 | 1910.85

 | Hierarchical | 3.132657 | 2.390142 | 5/12 | 288/384 | 48 | 155836 | 1613.10

 | LLM-seeded random subtree | 3.195549 | 2.390142 | 5/12 | 297/384 | 12 | 36324 | 483.95

CF05a · Generation expenditure

Same verified result, much less inference

Provider-reported input and output tokens · 12 cases · linear scale, zero baseline

Monolithic162,747

Hierarchical155,836

LLM-seeded random subtree36,324

77.68% fewer tokens for the seeded random arm. All three arms achieve the same verified OOD MSE (2.390142) and coverage (5/12).

The common initial call is charged to each logical arm. Provider-reported tokens are not measurements of total training compute, cost or energy.Source: committed experiment results (https://github.com/protimroy/function_space_programming/blob/research/cf05-hierarchical-synthesis/runs/cf05a-20261202T120247Z/cf05-results.json)

CF05a / EXECUTABLE MECHANISMS

One function, many possible explanations.

Inspect the actual hidden target and the monolithic editor's selected expression. Sweep one input while holding the other two fixed.

Hidden targetSynthesized candidate

Slice MSE · |swept input| ≤ 10.0003769

Slice MSE · |swept input| > 10.01159

Raw target: (((cos(x) × z))² × (y × x))

Raw candidate: ((y × (z)²) × (sin((x + x)) × cos((sin(x) × 1))))

Scaled odd projection: 9.165081 / 4.676912 (target / candidate); h(x,y,z) = [p(x,y,z) − p(x,−y,z)] / 2.

Case 04 · Gate rejected

The candidate substitutes a different polynomial–trigonometric interaction for the true x–z dependence. It improves the recorded mean OOD error but fails the independent relative gate. A gate rejection is not proof of an incorrect function.

Recorded full-network held-out OOD MSE: incumbent 10.911369; candidate 6.976758; oracle structure 0.372025.

Live numerical evaluation of recorded expressions, not a replay of the original test set. The chart compares scaled odd components of branch A only. Slice MSE averages 201 points in the central interval and 200 outside it; the two fixed inputs stay in the training cube. Full-network MSE includes frozen branch B and is read from the committed report. No model inference is performed.Source: CF05a results (https://github.com/protimroy/function_space_programming/blob/research/cf05-hierarchical-synthesis/runs/cf05a-20261202T120247Z/cf05-results.json) · Candidate banks (https://github.com/protimroy/function_space_programming/tree/research/cf05-hierarchical-synthesis/runs/cf05a-20261202T120247Z)

 The hierarchical arm generated more valid proposals than the monolithic arm, yet its ungated OOD error was 45.04% higher. The LLM-seeded random subtree control matched verified performance with 75% fewer logical calls and approximately 77.68% fewer reported tokens. All five accepted computations were represented in the shared initial eight-proposal bank; the hierarchical variants in cases 00 and 02 are algebraically equivalent after accounting for the odd projection and scalar fit. Cases 00, 02 and 08 matched oracle-structure error to numerical precision. The other seven tasks fell back to the incumbent. A seed-only gate replay was not run, so the initial bank alone cannot yet be claimed to achieve identical selective deployment.

 The lesson is that constrained global-score subtree refinement is not independently verified recursive synthesis. The next diagnostic should distinguish candidate-bank quality, ranking and acceptance using existing artifacts before purchasing more inference. A future CF05b should test identifiable local computational evidence with equal evidence access for flat and decomposed editors, plus deterministic composition controls, on fresh tasks. No further threshold tuning is justified by this result.

 CF05a frozen protocol and raw results (https://github.com/protimroy/function_space_programming/tree/research/cf05-hierarchical-synthesis/runs/cf05a-20261202T120247Z)

## What the evidence establishes

 The finite sparse experiments found no LLM-specific advantage. The nested-program experiments demonstrate that a frontier editor can propose algebraically equivalent mechanisms within a specified grammar and can achieve strong in-domain candidate efficiency on four tasks. They do not establish benefit from causal traces, reliable extrapolation, compute savings, automatic circuit localization or replacement of general-purpose pretraining.

 CF04d provides prospective evidence that an incumbent-relative gate can preserve useful replacements under additional task supervision. Competitive total cost and transfer beyond this synthetic family remain unresolved.

 Research repository (https://github.com/protimroy/function_space_programming) · Research thread (https://www.protimroy.com/pro-log/pro-log/function-space-programming-thread/)

 Evidence note: the report was assembled from committed workstation artifacts and their recorded evaluation outputs, not independent reruns. CF04a–c are retrospective; CF04d uses twelve fresh tasks. The CF04c chart is derived from the committed result JSON.

 Protim Roy (https://www.protimroy.com/) © 2026 · Built with Goku (https://github.com/sea-grass/goku)
