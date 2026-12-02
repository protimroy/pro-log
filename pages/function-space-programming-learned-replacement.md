---
slug: /function-space-programming-learned-replacement
title: "Beyond Weight Editing: Discovering and Verifying Neural Computation"
description: "An exploratory study of LLM-guided circuit synthesis, compositional search, and the limits of mathematical verification."
canonical_url: "https://www.protimroy.com/pro-log/function-space-programming-learned-replacement/"
allow_html: true
options_toc: true
template: article.html
---

<div class="research-thread-nav"><a href="/pro-log/function-space-programming-thread/">Function Space Programming</a> · Part VI <span class="research-thread-meta">Research report · December 2, 2026 · Exploratory results</span><a href="/pro-log/function-space-programming-conclusion/">Previous: A partial negative result</a></div>

Can an LLM identify a computational mechanism that a neural network would otherwise acquire through backpropagation, express it as an executable function, and replace the learned computation?

Our [previous investigation](/pro-log/function-space-programming-conclusion/) did not establish an LLM-specific training advantage. This report reopens the question at the level of learned computation, rather than treating the earlier negative results as resolved. Across neuron edits, sparse circuit synthesis, and nested programs, the evidence distinguishes three different problems: finding a function, recovering a mechanism, and verifying that a replacement is suitable.

**Two algebraically equivalent mechanisms were found in four synthetic compositional tasks. A third task admitted useful approximations; a fourth produced catastrophic extrapolation. Generic verification reduced the latter risk by abstaining, but also rejected correct mechanisms.** These are exploratory observations, not evidence of general-purpose neural circuit discovery or end-to-end training savings.

## From weight edits to circuits

In B-181, a frozen MNIST MLP was modified one neuron at a time. The three-seed Phase I mean test cross-entropy was 0.101300 for the original model, 0.100768 for authored functions, 0.101008 for random weight edits, and 0.100142 for random functions. Authored functions lost to random functions on all three seeds.

Phase II constrained proposals to a two-operation residual grammar, comparing correct, shuffled and absent neuron diagnostics. All 288 proposals were structurally valid. On a second development partition (not a fresh confirmatory test), the mean cross-entropy was:

| Method | Mean cross-entropy |
| --- | ---: |
| Baseline | 0.113934 |
| Correct diagnostics | 0.113522 |
| Shuffled diagnostics | 0.117934 |
| Blind editor | 0.113823 |
| Random functions | 0.113239 |
| Gradient-ranked | 0.112854 |
| Exhaustive pair search | 0.114052 |

Correct diagnostics beat shuffled diagnostics on three of three seeds, blind proposals on two of three, and gradient ranking on none. The data suggest that diagnostics may matter, but do not establish a specific advantage for LLM editing.

[Phase I and II implementation](https://github.com/protimroy/function_space_programming/tree/research/b-181-learned-function-replacement) · [Phase II raw results](https://github.com/protimroy/function_space_programming/blob/research/b-181-learned-function-replacement/runs/b181-structure-v3-20261201T065900Z/results.json)

## CF01–CF02: When conventional search wins

CF01 hid a sparse four-term generating expression in a trained two-branch network. Candidate synthesis was blinded to the generating expression, but the architecture and finite dictionary were supplied. Four tasks, three information conditions and four proposals per condition yielded 48 valid LLM proposals; none recovered the exact support.

| Method | Mean extrapolation MSE (CF01) |
| --- | ---: |
| Continued AdamW | 4.112838 |
| Random search | 15.322676 |
| LLM, input-output only | 7.213961 |
| LLM, correct traces | 18.994479 |
| Circuit-informed symbolic | 0.798356 |
| Exhaustive symbolic | 1.96e-12 |

The exhaustive solver recovered all four structures from 2,025 possibilities. The trace-informed symbolic solver recovered two. Raw activation traces were not an effective interface for the local editor.

CF02 supplied numerical tools that ranked candidate structures, with identical tool outputs available to a deterministic replay controller. On four fresh tasks, tool-assisted Qwen3.5-9B achieved mean extrapolation MSE 0.721477 versus 11.224356 for continued AdamW. Yet deterministic replay and fixed tool orchestration both recovered all four mechanisms, at mean MSE 2.19e-12. The LLM recovered two and never invoked the available trace-fitting tool. In the failed cases, the conditional-analysis outputs ranked the correct component pairs first, but the IO editor omitted their combination.

The conclusion is negative: in this enumerable setting, the tools are sufficient and the LLM is not the best controller.

[CF01 results](https://github.com/protimroy/function_space_programming/blob/research/cf01-blind-circuit-synthesis/runs/cf01-blind-20261201T081420Z/results.json) · [CF02 results](https://github.com/protimroy/function_space_programming/blob/research/cf02-tool-assisted-circuit-optimization/runs/cf02-tools-20261201T083502Z/cf02-results.json)

## CF03: Compositional synthesis

We replaced the additive dictionary with nested expression trees (up to 25 tokens and depth five). The network has two branches, F = A(x,y,z) + B(x,z). Branch A is odd in y by construction; B is frozen during replacement. Every candidate program p becomes the antisymmetrized function:

<pre>h(x,y,z) = [p(x,y,z) − p(x,−y,z)] / 2
A_replacement(x,y,z) = c · h(x,y,z)</pre>

The scalar c is fitted by least squares to 64 labeled examples after subtracting the frozen B output. A separate 64-example development set selects a candidate. The trace condition supplies 16 learned ablation effects, the shuffled condition permutes those effects, and the IO condition omits them. None of these conditions exposes the planted program or full model weights. The hidden evaluator uses independent in-domain samples and points outside the training cube [−1,1]³ but within [−2,2]³.

Random, beam, evolutionary, local and frontier search each receive 32 attempted candidate slots per task and information condition. Invalid and duplicate proposals consume slots. The recorded frontier editor is gpt-6.2-astra; the local editor is qwen3.5:9b. There are four tasks, not four independent replications of each task.

| Method | Mean in-domain MSE | Mean extrapolation MSE |
| --- | ---: | ---: |
| Original network | 0.003263 | 10.128372 |
| Continued AdamW (A only) | 0.000996 | 9.994427 |
| Oracle structure | 0.000292 | 0.081215 |
| Random search | 0.573594 | 14.279797 |
| Beam, correct traces | 0.588003 | 11.778783 |
| Evolution, correct traces | 0.609366 | 15.316551 |
| Local LLM, correct traces | 1.018150 | 16.151705 |
| Frontier LLM, IO only | 0.002146 | 469.492647 |
| Frontier LLM, correct traces | 0.004674 | 444.131242 |
| Frontier LLM, shuffled traces | 0.002544 | 401.655553 |

The frontier editor produced 205 valid slots out of 384; the local model produced 68. Frontier IO search achieved about 267-fold lower mean in-domain error than random search, but its aggregate extrapolation error was substantially worse than continued AdamW. Candidate budgets are not compute budgets: frontier contexts took roughly 69–223 seconds while the initial conventional searches took less than 0.1 seconds.

### Case-by-case evidence

| Task | Continued AdamW OOD | Frontier IO OOD | Frontier traces OOD |
| --- | ---: | ---: | ---: |
| 00 | 2.704667 | 1.369657 | 1.747737 |
| 01 | 0.756595 | 0.017207 | 0.017207 |
| 02 | 8.093552 | 0.866439 | 0.092155 |
| 03 | 28.422893 | 1875.717283 | 1774.667870 |

Case 01 recovered the expression <code>abs(y + z*cos(x))</code>, algebraically equivalent to the hidden program. All three frontier conditions recovered it. Its circuit-only extrapolation MSE was 1.24e-6; full-network error equaled the oracle-structure reference (0.017207). The remaining error includes the frozen branch and coefficient fitting.

Case 03 illustrates the opposite outcome. The true odd component is proportional to <code>cos(0.5 + x*x + z*z)*sin(y*z)</code>. The selected frontier candidates replaced bounded oscillations with polynomial-like interactions that fit development data but grew excessively under extrapolation. The failure is not an outlier to remove: it is evidence against selecting by fit alone.

[CF03 implementation](https://github.com/protimroy/function_space_programming/tree/research/cf03-compositional-circuits) · [Full results](https://github.com/protimroy/function_space_programming/blob/research/cf03-compositional-circuits/runs/cf03-20261201T084828Z/cf03-results-local-frontier.json)

## CF04: Verification is not correctness

CF04 revisits the same candidate banks retrospectively. It compares development-only selection, complexity-penalized selection, property screening and screening with abstention. Screening uses normalized development error, sampled output amplitude and Jacobian norms, and a conservative interval estimate over the wider cube. It does not query hidden test labels. The numerical interval implementation is not a formally certified outward-rounded enclosure; sampled derivatives are not global guarantees.

| Method | Mean extrapolation MSE | Replacements |
| --- | ---: | ---: |
| Original network | 10.128372 | — |
| Continued AdamW | 9.994427 | — |
| Frontier IO, unverified | 469.492647 | 4/4 |
| Frontier IO, screening + abstention | 11.730505 | 2/4 |
| Frontier traces, unverified | 444.131242 | 4/4 |
| Frontier traces, screening + abstention | 9.886075 | 1/4 |
| Frontier shuffled, screening + abstention | 9.886075 | 1/4 |

The screen abstained on the catastrophic task in every frontier condition. But it also rejected the useful Case 00 candidates and the correct Case 02 mechanism. IO screening accepted an incorrect bounded replacement in Case 02 (OOD MSE 16.843695 versus 9.465975 for the original model). Screening without abstention retained catastrophic candidates when none passed.

### A second equivalent mechanism

Complexity-penalized selection exposed another function already present in the candidate banks: <code>abs(x+y)*abs(x+z)</code>. The hidden Case 02 odd component is the negative of this candidate's odd component before scalar fitting. The fitted scalar absorbs the sign. All three frontier banks yield an equivalent mechanism under complexity selection.

Full-network extrapolation MSE equals the oracle reference, 0.0869673, versus 8.093552 for continued AdamW. Yet the normalized amplitude (25.813) exceeds the screening threshold (8), and the interval estimate exceeds its threshold (16). A legitimate growing function is rejected.

Thus there are two equivalent mechanisms among the four tasks, including one identified retrospectively; this is not a prospective 50% recovery-rate estimate.

### Larger conventional search budgets

We swept 32, 128, 512 and 1,024 attempted slots with one search seed per task. At 1,024 slots:

| Method | In-domain MSE | Extrapolation MSE |
| --- | ---: | ---: |
| Random | 0.337400 | 11.875 (rounded) |
| Beam, traces | 0.496640 | 15.933 (rounded) |
| Evolution, traces | 0.137087 | 9.613202 |
| Genetic programming, traces | 0.111289 | 15.476368 |
| Frontier IO, 32 slots | 0.002146 | 469.492647 |

The best observed conventional in-domain result is about 51.8 times worse than frontier IO despite 32 times more attempted slots. Conversely, the best observed conventional extrapolation result beats screened frontier synthesis. These are post hoc comparisons across budgets, not independently selected performance claims. The controls are limited implementations, not a comprehensive survey of symbolic regression; equal slots do not establish equal compute.

[CF04 protocol and implementation](https://github.com/protimroy/function_space_programming/tree/research/cf04-verified-synthesis) · [Full retrospective results](https://github.com/protimroy/function_space_programming/blob/research/cf04-verified-synthesis/runs/cf04-20261202T094616Z/cf04-results.json)

## Related work and research direction

[Learn Locally, Recurse Globally: Neural Circuit Synthesis Beyond Training Depth](https://openreview.net/forum?id=3Q6vM6CNIM) motivates a separation between local neural synthesis and symbolic composition/verification. Its Boolean specification regime is different from partially observed real-valued circuits; exact truth-table verification does not transfer automatically.

[Don't Learn What You Can Compute: Arithmetic Residual Blocks for Exact Arithmetic in Transformers](https://github.com/EricGilerson/MathLLM) illustrates a complementary direction: embedding a specified computation within a neural architecture. FSP must distinguish the benefit of an explicit computational primitive from the benefit of an LLM discovering it. Hand-authored, symbolic and learned baselines are essential.

These references motivate future experiments, not a novelty claim or a direct comparison of benchmark scores. The current literature assessment is preliminary.

## Next experiment: active mechanism verification

A property screen cannot tell whether a growing function is correct. We propose comparing plausible candidates at inputs where their predictions disagree. On a separately allocated probe budget, an available task oracle can distinguish candidate hypotheses. Queries to the trained network must be evaluated separately: they test fidelity to its learned computation, not correctness of the unknown task.

For fresh hidden tasks, freeze candidate banks, probe policies, selection rules and evaluation metrics before opening independent test data. Compare disagreement-selected probes with matched random probes, generic property screens, and abstention. Measure coverage, errors of accepted replacements, tail risk, search and oracle cost. Do not let test labels choose thresholds.

Only then should we test recursive local synthesis and capacity reallocation in small Transformers. The Noise and nanoGPT applications remain prospective.

## What the evidence establishes

The finite sparse experiments found no LLM-specific advantage. The nested-program experiments demonstrate that a frontier editor can propose algebraically equivalent mechanisms within a specified grammar and can achieve strong in-domain candidate efficiency on four tasks. They do not establish benefit from causal traces, reliable extrapolation, compute savings, automatic circuit localization or replacement of general-purpose pretraining.

The key unresolved question is whether the synthesis process can preserve the discoveries while reliably rejecting incorrect mechanisms at a competitive total cost.

[Research repository](https://github.com/protimroy/function_space_programming) · [Research thread](/pro-log/function-space-programming-thread/)

*Evidence note: the report was assembled from committed workstation artifacts and their recorded evaluation outputs, not independent reruns. CF04 is retrospective; the next experiment requires fresh tasks.*
