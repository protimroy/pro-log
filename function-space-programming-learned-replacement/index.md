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

### Interactive computational graph: two squares, one product

CF05a / COMPUTATIONAL ANATOMY

Two squares, one product.

Follow the algebra of a recovered mechanism, from the hidden teacher's expression to the compact program proposed by the frontier editor.

Original expression

p = (1½ − yz)² − (x − yz)²

The hidden teacher contains two squares. Follow the shared product u = yz into both branches. This is the recorded generating expression, not the trained MLP graph.

Scaled target A-1.127038

Scaled candidate A-1.127124

Absolute difference8.62e-5

Complete algebra and recorded coefficients

Let u = yz and a = 1½. The raw teacher is p = (a − u)² − (x − u)² = a² − x² + 2u(x − a). Odd projection yields h = 2u(x − a). The candidate q = u(a − x) = −h/2. The teacher scale is 0.7513584149713024; the exact matching candidate coefficient is -1.5027168299426048, while the recorded fitted coefficient is -1.5028317888095781. The small difference in scaled output is therefore expected.

Recorded full-network OOD MSE: incumbent 3.064531454; candidate and oracle structure 0.007770925 (equal to numerical precision). The oracle structure reference also fits its coefficient; it is not the exact scaled teacher.

An analytical derivation of the recorded Case 08 expressions, not a replay of the LLM's private reasoning or an extracted neural activation graph. Node values are computed in the browser. The graph groups the shared product and shows intermediate algebraic forms; no new neural inference is performed.Source: CF05a report (https://github.com/protimroy/function_space_programming/blob/research/cf05-hierarchical-synthesis/runs/cf05a-20261202T120247Z/cf05-results.json) · Recorded candidate and coefficient (https://github.com/protimroy/function_space_programming/blob/research/cf05-hierarchical-synthesis/runs/cf05a-20261202T120247Z/case-08/cf05-monolithic.json)

 The hierarchical arm generated more valid proposals than the monolithic arm, yet its ungated OOD error was 45.04% higher. The LLM-seeded random subtree control matched verified performance with 75% fewer logical calls and approximately 77.68% fewer reported tokens. All five accepted computations were represented in the shared initial eight-proposal bank; the hierarchical variants in cases 00 and 02 are algebraically equivalent after accounting for the odd projection and scalar fit. Cases 00, 02 and 08 matched oracle-structure error to numerical precision. The other seven tasks fell back to the incumbent. The initial-bank replay was not part of CF05a; the subsequent CF05a-R audit below establishes identical selective deployment.

 The lesson is that constrained global-score subtree refinement is not independently verified recursive synthesis. The next diagnostic should distinguish candidate-bank quality, ranking and acceptance using existing artifacts before purchasing more inference. The subsequent audit determines whether a fresh evidence-allocation experiment is justified. No further threshold tuning is justified by this result.

 CF05a frozen protocol and raw results (https://github.com/protimroy/function_space_programming/tree/research/cf05-hierarchical-synthesis/runs/cf05a-20261202T120247Z)

## CF05a-R: The missing computation was not always missing

 CF05a-R replays the original twelve tasks with the candidate banks, scalar coefficients, gate inputs and held-out evaluations frozen. The first eight proposals alone reproduce the deployed mean OOD MSE of 2.390142 and ID MSE of 0.001364, with five accepted replacements and no harmful accepts. Every later prefix of the monolithic, hierarchical and seeded random banks produces the same deployed result. The eight-proposal strategy uses 36,324 reported tokens instead of 162,747 for monolithic refinement, a 77.68% reduction in generation tokens, not total training cost.

CF05a-R · ATTRIBUTION

Better functions were already in the bank.

Mean OOD MSE across 12 reused tasks. Each horizontal segment represents an additive loss gap, not a new measured deployment.

■ Oracle floor■ Gate exclusion■ Selection regret

Initial eight proposals2.390 deployed

Oracle 1.213 · Gate-constrained oracle 1.508

Monolithic · 322.390 deployed

Oracle 1.067 · Gate-constrained oracle 1.503

Hierarchical · 322.390 deployed

Oracle 1.021 · Gate-constrained oracle 1.066

74.94% of the seed-bank regret is attributable to selection. Case 04 accounts for 94.63% of that selection regret.

The oracle floor includes abstention. Gate exclusion and selection regrets sum to the difference between actual deployment and the test-informed floor. Neither oracle can be used as a prospective selection policy. OOD alone is not a matched-quality comparison.Source: frozen-bank audit (https://github.com/protimroy/function_space_programming/blob/research/cf05a-selection-audit/runs/cf05a-r-20261203T231929Z/cf05a-r-results.json)

 | Bank | Deployed | Gate oracle | Bank oracle | Selection regret | Gate exclusion

 | Initial eight proposals | 2.390142 | 1.508376 | 1.213486 | 0.881766 | 0.294891

 | Monolithic · 32 | 2.390142 | 1.502525 | 1.067402 | 0.887618 | 0.435123

 | Hierarchical · 32 | 2.390142 | 1.066275 | 1.021096 | 1.323867 | 0.045180

 Ten of twelve initial banks contain at least one test-improving function; seven contain a beneficial candidate that passes the existing gate, but only five actually deploy. In Case 04, the selected candidate has held-out MSE 7.061637 and fails the gate, while another initial proposal has MSE 0.897988 and passes. The incumbent scores 10.911369. Hierarchical refinement also produces a useful missed candidate in Case 11. The bottleneck is not exclusively generation: the ranking policy can discard good available computations.

 These are retrospective test-informed bounds. The audit did not evaluate the larger conventional banks, and gate exclusion is not necessarily an error because OOD-only oracle choices ignore other quality constraints. The results are concentrated in a small number of reused cases; they do not establish a general selection advantage.

 Audit results (https://github.com/protimroy/function_space_programming/blob/research/cf05a-selection-audit/runs/cf05a-r-20261203T231929Z/cf05a-r-results.json)

### CF05b: Spend evidence on selection or acceptance?

 CF05b is the final same-family synthetic selection experiment: twelve fresh tasks, one batch of eight attempted proposals, fixed coefficients, and at most 48 additional task observations per arm. Gate-only uses 32 OOD and 16 ID observations for acceptance. Random and disagreement-based selection use 16 disjoint OOD ranking observations, followed by 16 OOD and 16 ID acceptance observations. The existing gate thresholds remain fixed; smaller acceptance samples intentionally test allocation of a fixed supervision budget rather than pure ranking in isolation. Random-probe is the frozen primary comparison: require at least 10% lower mean OOD MSE, no more than 10% higher ID MSE, coverage at least equal to the baseline and 50%, and zero catastrophic accepts. Active selection is secondary. After this experiment, prioritize training efficiency on a small Transformer with computable and associative tasks, with learned, hand-authored, conventional and LLM-synthesized controls at matched quality.

 CF05b implementation (https://github.com/protimroy/function_space_programming/tree/research/cf05b-evidence-selection)

### CF05b results: End of the synthetic selection series

 The final prospective selector experiment failed its frozen primary criteria. Random-probe selection was 2.71% worse than gate-only on mean OOD error, 5.08% worse on ID error, and accepted five of twelve replacements rather than the required six. No harmful or catastrophic accepted replacement was observed. The secondary disagreement-probe arm improved mean OOD error by 3.19% relative to gate-only, improving two paired cases and tying ten, but also missed the coverage requirement. There is no post hoc promotion of this arm.

CF05b · FIXED SUPERVISION BUDGET

Better ranking does not guarantee better deployment.

Mean held-out extrapolation MSE · 12 fresh tasks · lower is better

Original network10.838

Continued AdamW10.232

Gate only7.363

Random probes · primary7.563

Disagreement probes7.129

The primary random-probe arm is 2.71% worse than gate-only after acceptance. All three policies improve extrapolation relative to continued AdamW, but in-domain error remains higher.

Each selector uses 48 additional task observations; the probe arms trade 16 OOD gate labels for ranking labels. All share the same one-shot candidate bank. Disagreement probing is secondary.Source: committed CF05b results (https://github.com/protimroy/function_space_programming/blob/research/cf05b-evidence-selection/runs/cf05b-20261204T001730Z/cf05b-results.json)

 | Method | ID MSE | Deployed OOD | Ungated OOD | Accepted

 | Original network | 0.005595 | 10.837712 | — | —

 | Continued AdamW | 0.001753 | 10.232128 | — | —

 | Gate only | 0.005677 | 7.363187 | 30.394152 | 4/12

 | Random probes · primary | 0.005965 | 7.562817 | 18.980343 | 5/12

 | Disagreement probes | 0.005539 | 7.128668 | 33.040779 | 5/12

 All three FSP configurations improve extrapolation relative to continued AdamW by 26.09–30.33%, but their mean in-domain MSE is 3.16–3.40 times higher. This is not matched predictive quality. The generation stage used 12 successful calls, 75 valid candidates out of 96 attempts, 37,018 reported tokens and 454.81 cumulative API seconds.

 Random probing reduced ungated mean OOD error from 30.394152 to 18.980343, yet did not improve deployed performance. The disagreement arm's ungated mean was 33.040779, including a rejected Case 10 proposal with MSE 308.042819 against incumbent 14.423152. The existing gate is useful in all three arms; additional ranking evidence has not established a consistent deployed advantage under a fixed budget.

 CF05b closes the synthetic selection investigation. Gate-only is the simplest default, not a proven universally superior selector. The study uses twelve same-family tasks, known circuit boundaries, privileged task labels and one generation/probe seed per task. The smaller gate sample is intentional but prevents isolating ranking effects from acceptance effects. No independent reproduction or power calculation was performed. The next research phase, CF06, must evaluate training efficiency on a Transformer with computable and associative subtasks, beginning with a hand-authored oracle control to establish attainable benefit, followed by conventional and LLM-synthesized functions. Compare at matched quality, including synthesis and verification expenditure. No training-cost savings have yet been demonstrated.

 CF05b raw results (https://github.com/protimroy/function_space_programming/blob/research/cf05b-evidence-selection/runs/cf05b-20261204T001730Z/cf05b-results.json)

## CF06a: Computing instead of learning computation

 The next phase asks whether explicit computation can reduce a Transformer's learning burden. Each input contains a mode, context, two operands and a query. Lookup predicts a random context-specific permutation of the first operand; arithmetic predicts that same permutation of the modular sum. The injected function supplies only an index, never the answer or association table. All four arms use the same two-layer causal Transformer with 69,760 trainable parameters, paired initialization and training data. Raw-index and subtraction controls isolate the role of the correct computation from an extra feature channel.

CF06a · ORACLE COMPUTATION

The arithmetic bottleneck disappears.

Training steps at first joint development target crossing, or the censored training limit.

Standard>3,000 (censored)

Raw index>3,000 (censored)

Wrong function>3,000 (censored)

Correct function200

The correct-function arm crosses at step 200 in all five seeds; none of the fifteen control runs crosses by step 3,000. This is a censored step-budget separation, not a measured finite speedup at matched quality.Source: CF06a full run (https://github.com/protimroy/function_space_programming/blob/research/cf06a-training-efficiency/runs/cf06a-20261204T041526Z/cf06a-results.json)

 | Arm | ID lookup | ID arithmetic | OOD lookup | OOD arithmetic | Target crossings

 | Standard | 99.48% | 2.71% | 99.67% | 0.81% | 0/5

 | Raw index | 99.17% | 6.35% | 98.90% | 1.25% | 0/5

 | Wrong function | 98.85% | 7.29% | 99.34% | 1.54% | 0/5

 | Correct function | 100.00% | 100.00% | 100.00% | 100.00% | 5/5

 All five correct-function runs reach the joint development criterion at 200 steps and achieve 100% accuracy on all four held-out strata (7,360 correct predictions across the five tasks). None of the fifteen controls reaches the target by 3,000 steps, including the ID-only joint target. Controls learn the lookup associations but fail to generalize arithmetic composition.

 Per run, the exact arm consumes 25,600 training examples, 128,000 input tokens and an estimated 53.35 GFLOPs including development evaluation. Standard consumes 384,000 examples, 1.92 million tokens and 791.51 GFLOPs without reaching the target. Median setup/train/development wall time is 1.517 versus 19.990 seconds on an RTX 3080 using PyTorch 2.14.1+cu130. Median sampled board energy is approximately 93 versus 1,450 joules, but the exact runs have only two power samples each. These are observed expenditures at different achieved quality, not matched-quality savings. The dense proxy excludes several non-matrix operations and human design cost; board energy is not whole-system energy.

 The formal efficiency gate fails because no paired control reaches target, so no finite matched-quality speedup is measured. The result demonstrates an attainable benefit of manually supplied computation on this task, not LLM discovery, natural-language pretraining, or a general inability of Transformers to learn modular arithmetic. The audit uses committed workstation artifacts, not independent replication.

 CF06a results (https://github.com/protimroy/function_space_programming/blob/research/cf06a-training-efficiency/runs/cf06a-20261204T041526Z/cf06a-results.json)

### CF06b: Blinded discovery versus deterministic synthesis

 CF06b tests discovery rather than hand specification. Eight fresh hidden functions come from a finite 10,416-program modular grammar. A common set of 17 lookup anchors fixes the latent index convention, and 24 task-label observations support ranking. The selected candidate must pass all 32 independent verification observations before injection; otherwise fall back to the standard model. Random and LLM methods receive eight attempted proposals; deterministic enumeration searches the entire grammar. Compare verified held-out successes and measured discovery, verification and training time. This deliberately strong conventional control can falsify an LLM-specific advantage. The protocol requires at least seven successful verified LLM deployments, no fewer than enumeration, oracle-noninferior held-out quality and at least 20% lower median paired total observed wall time. No outcomes yet.

 CF06b frozen protocol (https://github.com/protimroy/function_space_programming/blob/research/cf06b-latent-synthesis/experiments/CF06B_PROTOCOL.md)

### CF06b results: Exact recovery without an economic advantage

 CF06b recovers the hidden computational mechanism from anchored task labels rather than receiving the generating expression. The oracle, enumeration and LLM arms recover all eight functions with exact agreement on all 289 operand pairs per case. Their selected canonical programs and downstream predictive metrics agree in every case, with joint development crossing at 200 steps in every successful run. The random arm rejects all eight banks and falls back to the standard Transformer, which never reaches the joint target by 3,000 steps.

CF06b · SYNTHESIS COST

Identical functions. Unequal discovery costs.

Median observed discovery + verification + training/development wall time, in seconds. Only successful arms are compared here.

Oracle1.906 s

Enumeration1.883 s

LLM17.564 s

8.51× median paired LLM/enumeration wall-time ratio. Both recover all eight functions exactly.

The oracle excludes human design cost. The median paired ratio differs from the ratio of marginal medians. Provider-side computation and energy are unknown.Source: CF06b full run (https://github.com/protimroy/function_space_programming/blob/research/cf06b-latent-synthesis/runs/cf06b-20261204T045238Z/cf06b-results.json)

 | Arm | Successful tasks | ID arithmetic | OOD arithmetic | Median total s

 | Standard | 0/8 | 39.32% | 24.36% | 23.693 *

 | Random | 0/8 | 39.32% | 24.36% | 24.290 *

 | Oracle | 8/8 | 100.00% | 99.84% | 1.906

 | Enumeration | 8/8 | 100.00% | 99.84% | 1.883

 | LLM | 8/8 | 100.00% | 99.84% | 17.564

 The primary decision is FAIL on economic advantage. The three quality and coverage requirements pass, but the median paired LLM/enumeration elapsed-time ratio is 8.511, not at most 0.8. The LLM's first proposal fits all 24 observations in every case; its selected program is correct throughout the full domain. Across eight successful API calls, 34 of 64 attempted slots are valid distinct canonical programs, with 7,230 reported tokens and 115.824 cumulative API seconds. Median discovery time is 15.639 seconds for the LLM versus 0.01896 seconds for enumeration; the median paired discovery ratio is 789.675. API retry failures are not included in recorded successful-call costs.

 The structural explanation is that lookup anchors invert the latent permutation and expose equations linear in the eight coefficients over the finite field GF(17). Even exhaustive enumeration is cheap. Modular elimination with constrained nullspace or support search is a stronger potential conventional solver; min(a,b)+max(a,b)=a+b creates a known basis dependency. This solver was not tested in CF06b. There is no reason to optimize frontier inference further for this grammar.

 The result supports automatically synthesized functional injection, not an LLM-specific advantage. The known grammar and intermediate interface, structured lookup anchors, eight cases and single generation per case restrict the claim. Standard and random rows marked * are censored at the training cap, not matched-quality timing comparisons. Provider FLOPs and energy are unavailable, and the results have not been independently reproduced. Next: CF06c should establish an attainable learned baseline under equal intermediate supervision, then measure matched-quality resource costs. Future LLM discovery must address unknown functional structure rather than known-basis coefficient recovery.

 CF06b results (https://github.com/protimroy/function_space_programming/blob/research/cf06b-latent-synthesis/runs/cf06b-20261204T045238Z/cf06b-results.json)

## CF06c: When should neural computation be compiled?

 CF06a and CF06b establish a controlled capability benefit from explicit computation, not a general-purpose pretraining shortcut. In CF06a, the standard baseline is right-censored; in CF06b, exact LLM discovery costs 8.51 times as much as enumeration in median paired elapsed time at equal achieved quality. The revised objective is a semantic compiler for neural computation: identify a computational contract, recover executable semantics, verify it, and substitute only where reliability or measured resource economics justify doing so. General pretraining savings are deferred indefinitely.

 CF06c explicitly tests known-interface factored injection, not automated interface discovery. The latter remains the untested CF07a hypothesis. Related work includes learned arithmetic units (NAU/NMU), symbolic distillation, RASP/Tracr and neural decompilation; recovering programs from neural computation is not by itself a novelty claim. Strong conventional synthesis, supervised learned modules and structured arithmetic controls are necessary.

 The preregistered design uses two hidden modular families: a polynomial core and a conditional affine rule, five paired cases per family, fixed five-digit base-4 operands and 512 unique intermediate labels for each supervised/synthesis method. Training magnitudes are 0–31; near OOD uses one operand 32–255 and the other 0–31; far OOD uses both operands 256–1,023. These are bounded magnitude extrapolation tests, not a claim of unbounded algorithmic generalization. Separate oracle encoder/decoder interventions diagnose interface failures. Unique evidence is matched; repeated optimization and candidate evaluation expenditure is counted. The oracle is a ceiling, not an eligible cost comparator.

 | Gate | Requirement | Research consequence

 | A · Training | Median fully charged matched-ID wall ratio ≤ 0.80 at K=1, ≥4/5 eligible pairs; held-out noninferiority. | Localized training economics only.

 | B · Reliability | In ≥4/5 cases, ≥95% FSP computational exact accuracy in both OOD strata, strongest primary learned control <70%, exact primitive and lookup/ID quality. | Consider reliability-driven prototype.

 | C · Inference | ≥1.20× quality-matched throughput; no >10% single-request p95 latency regression. Preselected hardware pilot per family. | Consider compilation-driven prototype.

 | Interface | Correct primitive but end-to-end failure; ≥10 percentage points recovery under an oracle-interface intervention in ≥2 cases, as specified in the protocol. | Diagnose before advancement.

 Decision rules apply per family. Interface flags take precedence, followed by C, B and A; a positive A alone does not unlock the pixel-world demo. No eligible matched comparator or missing required measurements means inconclusive, not automatic failure. Reuse models account for amortizing learned module development as well as executable discovery. Hardware timings are interleaved with eager/compiled separation, graph-break diagnostics and supported energy counters. See the protocol for exact conditions and exceptions.

 The immediate task is CF06c-U: implement and validate the data, interfaces, synthesis, training accounting and gate logic; run smoke and hardware preflight, then commit a source-hashed executable manifest before any confirmatory run. The local budget is 120 GPU-active minutes with no frontier inference. The protocol is preregistered at the design level only; no executable freeze, confirmatory outcomes or application gate passes are claimed.

 CF06c protocol (https://github.com/protimroy/function_space_programming/blob/research/cf06c-falsification/experiments/CF06C_PROTOCOL.md)

### Applications beyond the sandbox

RESEARCH ROADMAP · PREREGISTERED

Evidence unlocks applications, not the other way around.

Decision precedence by computational family. No outcomes yet.

CF06c-U
Implementation, tests, smoke and executable freeze

CF06c A / B / C
Training · reliability · hardware economics

Interface diagnostic first
Clear → apply C, B, A precedence; flagged or unknown → investigate

B or C pass
Eligible for separate CF06d preregistration

A only
Localized training research

All fail
Stop tested regime

Incomplete evidence stays inconclusive. CF07a is an independent gate for unfactored circuit recovery.

Conditional eligibility is not demonstrated application performance. No demo construction before the CF06c decision.Frozen scientific design (https://github.com/protimroy/function_space_programming/blob/research/cf06c-falsification/experiments/CF06C_PROTOCOL.md)

 | Application | Eligibility gate | Position

 | 1 · Pixel world model | Relevant discrete-family B or C PASS; clear interface diagnostics. | Preferred CF06d candidate: synchronous multi-state cellular automaton before falling sand.

 | 2 · Piecewise ballistics | Relevant reliability or kernel evidence; separate physics and symbolic baselines. | Alternative CF06d candidate.

 | 3 · Vision-to-control | Full-loop latency and robustness evidence; separate MPC and stability protocol. | Deferred applied direction.

 | 4 · Surgical game-model patch | CF07a independently demonstrates recoverable contracts in ordinarily trained unfactored activations. | Flagship CF07b–c aspiration.

 The proposed visual demonstration is a noisy-pixel world model with a learned perception interface and an independently synthesized, verified local discrete transition function. Train on small one-step patches; test larger grids and long autonomous latent rollouts. Start with deterministic synchronous cellular automata, because falling sand introduces movement conflicts, conservation constraints and update-order semantics. Compare against a learned dynamics module with equal trace access, exact-rule oracle, deterministic synthesis, finite transition tables and a native vectorized simulator with the same perception interface.

 The three-way application test is comparative evidence under fair information and execution conditions: hidden computation under noisy perception, high-frequency or parallel in-activation execution, and discrete or long-horizon reliability against strong learned controls. It is not a claim that weight programming or external tools are impossible. Frame rates, memory savings and hundreds of stable rollout steps remain proposed targets. An exact transition does not repair an incorrect initial latent state. All four applications remain gated; no demo has been built.

 Application backlog and eligibility criteria (https://github.com/protimroy/function_space_programming/blob/research/cf06c-falsification/docs/FSP_APPLICATIONS.md)

## What the evidence establishes

 The finite sparse experiments found no LLM-specific advantage. The nested-program experiments demonstrate that a frontier editor can propose algebraically equivalent mechanisms within a specified grammar and can achieve strong in-domain candidate efficiency on four tasks. They do not establish benefit from causal traces, reliable extrapolation, compute savings, automatic circuit localization or replacement of general-purpose pretraining.

 CF04d provides prospective evidence that an incumbent-relative gate can preserve useful replacements under additional task supervision. Competitive total cost and transfer beyond this synthetic family remain unresolved.

 CF06a and CF06b add evidence for known-interface explicit computation and exact synthesis in a restricted grammar. They do not establish a finite speedup at matched quality against the censored standard Transformer, an LLM-specific economic advantage over enumeration, or discovery of unfactored activation contracts. CF06c is a design-level preregistration; application development is conditional on audited gate crossings.

 Research repository (https://github.com/protimroy/function_space_programming) · Research thread (https://www.protimroy.com/pro-log/pro-log/function-space-programming-thread/)

 Evidence note: the report was assembled from committed workstation artifacts and their recorded evaluation outputs, not independent reruns. CF04a–c are retrospective; CF04d uses twelve fresh tasks. The CF04c chart is derived from the committed result JSON.

 Protim Roy (https://www.protimroy.com/) © 2026 · Built with Goku (https://github.com/sea-grass/goku)
