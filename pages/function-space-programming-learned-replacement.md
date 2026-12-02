---
slug: /function-space-programming-learned-replacement
title: "Beyond Weight Editing: Discovering and Verifying Neural Computation"
description: "An exploratory study of LLM-guided circuit synthesis, compositional search, and the limits of mathematical verification."
canonical_url: "https://www.protimroy.com/pro-log/function-space-programming-learned-replacement/"
allow_html: true
options_toc: true
template: article.html
---

<style>
  .article-content .content .fsp-table-scroll {
    max-width: 100%;
    overflow-x: auto;
    margin: 1.25rem 0 1.5rem;
  }
  .article-content .content .fsp-table-scroll:focus-visible {
    outline: 2px solid var(--article-link);
    outline-offset: 2px;
  }
  .article-content .content table.fsp-data-table {
    display: table;
    width: 100%;
    max-width: none;
    border-collapse: collapse;
    margin: 0;
    color: var(--article-fg);
    background: transparent;
    font-size: .94rem;
    line-height: 1.45;
  }
  .article-content .content .fsp-data-table th,
  .article-content .content .fsp-data-table td {
    border: 0;
    border-bottom: 1px solid var(--article-line);
    padding: .55rem .65rem;
    vertical-align: top;
    color: var(--article-fg);
    text-align: left;
  }
  .article-content .content .fsp-data-table th {
    font-weight: 600;
    background: var(--article-panel);
    border-bottom: 2px solid var(--article-line);
  }
  .article-content .content .fsp-data-table .fsp-number {
    text-align: right;
    white-space: nowrap;
    font-variant-numeric: tabular-nums;
  }
  @media (max-width: 600px) {
    .article-content .content .fsp-data-table th,
    .article-content .content .fsp-data-table td { padding: .45rem .5rem; }
  }
</style>

<div class="research-thread-nav"><a href="/pro-log/function-space-programming-thread/">Function Space Programming</a> · Part VI <span class="research-thread-meta">Research report · December 2, 2026 · Exploratory results</span><a href="/pro-log/function-space-programming-conclusion/">Previous: A partial negative result</a></div>

Can an LLM identify a computational mechanism that a neural network would otherwise acquire through backpropagation, express it as an executable function, and replace the learned computation?

Our [previous investigation](/pro-log/function-space-programming-conclusion/) did not establish an LLM-specific training advantage. This report reopens the question at the level of learned computation, rather than treating the earlier negative results as resolved. Across neuron edits, sparse circuit synthesis, and nested programs, the evidence distinguishes three different problems: finding a function, recovering a mechanism, and verifying that a replacement is suitable.

**Two algebraically equivalent mechanisms were found in four synthetic compositional tasks. A third task admitted useful approximations; a fourth produced catastrophic extrapolation. Generic verification reduced the latter risk by abstaining, but also rejected correct mechanisms.** These are exploratory observations, not evidence of general-purpose neural circuit discovery or end-to-end training savings.

## From weight edits to circuits

In B-181, a frozen MNIST MLP was modified one neuron at a time. The three-seed Phase I mean test cross-entropy was 0.101300 for the original model, 0.100768 for authored functions, 0.101008 for random weight edits, and 0.100142 for random functions. Authored functions lost to random functions on all three seeds.

Phase II constrained proposals to a two-operation residual grammar, comparing correct, shuffled and absent neuron diagnostics. All 288 proposals were structurally valid. On a second development partition (not a fresh confirmatory test), the mean cross-entropy was:

<div class="fsp-table-scroll" role="region" aria-label="Method, Mean cross-entropy" tabindex="0">
<table class="fsp-data-table">
<thead><tr><th scope="col">Method</th><th scope="col" class="fsp-number">Mean cross-entropy</th></tr></thead>
<tbody>
<tr><td>Baseline</td><td class="fsp-number">0.113934</td></tr>
<tr><td>Correct diagnostics</td><td class="fsp-number">0.113522</td></tr>
<tr><td>Shuffled diagnostics</td><td class="fsp-number">0.117934</td></tr>
<tr><td>Blind editor</td><td class="fsp-number">0.113823</td></tr>
<tr><td>Random functions</td><td class="fsp-number">0.113239</td></tr>
<tr><td>Gradient-ranked</td><td class="fsp-number">0.112854</td></tr>
<tr><td>Exhaustive pair search</td><td class="fsp-number">0.114052</td></tr>
</tbody>
</table>
</div>

Correct diagnostics beat shuffled diagnostics on three of three seeds, blind proposals on two of three, and gradient ranking on none. The data suggest that diagnostics may matter, but do not establish a specific advantage for LLM editing.

[Phase I and II implementation](https://github.com/protimroy/function_space_programming/tree/research/b-181-learned-function-replacement) · [Phase II raw results](https://github.com/protimroy/function_space_programming/blob/research/b-181-learned-function-replacement/runs/b181-structure-v3-20261201T065900Z/results.json)

## CF01–CF02: When conventional search wins

CF01 hid a sparse four-term generating expression in a trained two-branch network. Candidate synthesis was blinded to the generating expression, but the architecture and finite dictionary were supplied. Four tasks, three information conditions and four proposals per condition yielded 48 valid LLM proposals; none recovered the exact support.

<div class="fsp-table-scroll" role="region" aria-label="Method, Mean extrapolation MSE (CF01)" tabindex="0">
<table class="fsp-data-table">
<thead><tr><th scope="col">Method</th><th scope="col" class="fsp-number">Mean extrapolation MSE (CF01)</th></tr></thead>
<tbody>
<tr><td>Continued AdamW</td><td class="fsp-number">4.112838</td></tr>
<tr><td>Random search</td><td class="fsp-number">15.322676</td></tr>
<tr><td>LLM, input-output only</td><td class="fsp-number">7.213961</td></tr>
<tr><td>LLM, correct traces</td><td class="fsp-number">18.994479</td></tr>
<tr><td>Circuit-informed symbolic</td><td class="fsp-number">0.798356</td></tr>
<tr><td>Exhaustive symbolic</td><td class="fsp-number">1.96e-12</td></tr>
</tbody>
</table>
</div>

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

<div class="fsp-table-scroll" role="region" aria-label="Method, Mean in-domain MSE, Mean extrapolation MSE" tabindex="0">
<table class="fsp-data-table">
<thead><tr><th scope="col">Method</th><th scope="col" class="fsp-number">Mean in-domain MSE</th><th scope="col" class="fsp-number">Mean extrapolation MSE</th></tr></thead>
<tbody>
<tr><td>Original network</td><td class="fsp-number">0.003263</td><td class="fsp-number">10.128372</td></tr>
<tr><td>Continued AdamW (A only)</td><td class="fsp-number">0.000996</td><td class="fsp-number">9.994427</td></tr>
<tr><td>Oracle structure</td><td class="fsp-number">0.000292</td><td class="fsp-number">0.081215</td></tr>
<tr><td>Random search</td><td class="fsp-number">0.573594</td><td class="fsp-number">14.279797</td></tr>
<tr><td>Beam, correct traces</td><td class="fsp-number">0.588003</td><td class="fsp-number">11.778783</td></tr>
<tr><td>Evolution, correct traces</td><td class="fsp-number">0.609366</td><td class="fsp-number">15.316551</td></tr>
<tr><td>Local LLM, correct traces</td><td class="fsp-number">1.018150</td><td class="fsp-number">16.151705</td></tr>
<tr><td>Frontier LLM, IO only</td><td class="fsp-number">0.002146</td><td class="fsp-number">469.492647</td></tr>
<tr><td>Frontier LLM, correct traces</td><td class="fsp-number">0.004674</td><td class="fsp-number">444.131242</td></tr>
<tr><td>Frontier LLM, shuffled traces</td><td class="fsp-number">0.002544</td><td class="fsp-number">401.655553</td></tr>
</tbody>
</table>
</div>

The frontier editor produced 205 valid slots out of 384; the local model produced 68. Frontier IO search achieved about 267-fold lower mean in-domain error than random search, but its aggregate extrapolation error was substantially worse than continued AdamW. Candidate budgets are not compute budgets: frontier contexts took roughly 69–223 seconds while the initial conventional searches took less than 0.1 seconds.

### Case-by-case evidence

<div class="fsp-table-scroll" role="region" aria-label="Task, Continued AdamW OOD, Frontier IO OOD, Frontier traces OOD" tabindex="0">
<table class="fsp-data-table">
<thead><tr><th scope="col">Task</th><th scope="col" class="fsp-number">Continued AdamW OOD</th><th scope="col" class="fsp-number">Frontier IO OOD</th><th scope="col" class="fsp-number">Frontier traces OOD</th></tr></thead>
<tbody>
<tr><td>00</td><td class="fsp-number">2.704667</td><td class="fsp-number">1.369657</td><td class="fsp-number">1.747737</td></tr>
<tr><td>01</td><td class="fsp-number">0.756595</td><td class="fsp-number">0.017207</td><td class="fsp-number">0.017207</td></tr>
<tr><td>02</td><td class="fsp-number">8.093552</td><td class="fsp-number">0.866439</td><td class="fsp-number">0.092155</td></tr>
<tr><td>03</td><td class="fsp-number">28.422893</td><td class="fsp-number">1875.717283</td><td class="fsp-number">1774.667870</td></tr>
</tbody>
</table>
</div>

Case 01 recovered the expression <code>abs(y + z*cos(x))</code>, algebraically equivalent to the hidden program. All three frontier conditions recovered it. Its circuit-only extrapolation MSE was 1.24e-6; full-network error equaled the oracle-structure reference (0.017207). The remaining error includes the frozen branch and coefficient fitting.

Case 03 illustrates the opposite outcome. The true odd component is proportional to <code>cos(0.5 + x*x + z*z)*sin(y*z)</code>. The selected frontier candidates replaced bounded oscillations with polynomial-like interactions that fit development data but grew excessively under extrapolation. The failure is not an outlier to remove: it is evidence against selecting by fit alone.

[CF03 implementation](https://github.com/protimroy/function_space_programming/tree/research/cf03-compositional-circuits) · [Full results](https://github.com/protimroy/function_space_programming/blob/research/cf03-compositional-circuits/runs/cf03-20261201T084828Z/cf03-results-local-frontier.json)

## CF04: Verification is not correctness

CF04 revisits the same candidate banks retrospectively. It compares development-only selection, complexity-penalized selection, property screening and screening with abstention. Screening uses normalized development error, sampled output amplitude and Jacobian norms, and a conservative interval estimate over the wider cube. It does not query hidden test labels. The numerical interval implementation is not a formally certified outward-rounded enclosure; sampled derivatives are not global guarantees.

<div class="fsp-table-scroll" role="region" aria-label="Method, Mean extrapolation MSE, Replacements" tabindex="0">
<table class="fsp-data-table">
<thead><tr><th scope="col">Method</th><th scope="col" class="fsp-number">Mean extrapolation MSE</th><th scope="col" class="fsp-number">Replacements</th></tr></thead>
<tbody>
<tr><td>Original network</td><td class="fsp-number">10.128372</td><td class="fsp-number">—</td></tr>
<tr><td>Continued AdamW</td><td class="fsp-number">9.994427</td><td class="fsp-number">—</td></tr>
<tr><td>Frontier IO, unverified</td><td class="fsp-number">469.492647</td><td class="fsp-number">4/4</td></tr>
<tr><td>Frontier IO, screening + abstention</td><td class="fsp-number">11.730505</td><td class="fsp-number">2/4</td></tr>
<tr><td>Frontier traces, unverified</td><td class="fsp-number">444.131242</td><td class="fsp-number">4/4</td></tr>
<tr><td>Frontier traces, screening + abstention</td><td class="fsp-number">9.886075</td><td class="fsp-number">1/4</td></tr>
<tr><td>Frontier shuffled, screening + abstention</td><td class="fsp-number">9.886075</td><td class="fsp-number">1/4</td></tr>
</tbody>
</table>
</div>

The screen abstained on the catastrophic task in every frontier condition. But it also rejected the useful Case 00 candidates and the correct Case 02 mechanism. IO screening accepted an incorrect bounded replacement in Case 02 (OOD MSE 16.843695 versus 9.465975 for the original model). Screening without abstention retained catastrophic candidates when none passed.

### A second equivalent mechanism

Complexity-penalized selection exposed another function already present in the candidate banks: <code>abs(x+y)*abs(x+z)</code>. The hidden Case 02 odd component is the negative of this candidate's odd component before scalar fitting. The fitted scalar absorbs the sign. All three frontier banks yield an equivalent mechanism under complexity selection.

Full-network extrapolation MSE equals the oracle reference, 0.0869673, versus 8.093552 for continued AdamW. Yet the normalized amplitude (25.813) exceeds the screening threshold (8), and the interval estimate exceeds its threshold (16). A legitimate growing function is rejected.

Thus there are two equivalent mechanisms among the four tasks, including one identified retrospectively; this is not a prospective 50% recovery-rate estimate.

### Larger conventional search budgets

We swept 32, 128, 512 and 1,024 attempted slots with one search seed per task. At 1,024 slots:

<div class="fsp-table-scroll" role="region" aria-label="Method, In-domain MSE, Extrapolation MSE" tabindex="0">
<table class="fsp-data-table">
<thead><tr><th scope="col">Method</th><th scope="col" class="fsp-number">In-domain MSE</th><th scope="col" class="fsp-number">Extrapolation MSE</th></tr></thead>
<tbody>
<tr><td>Random</td><td class="fsp-number">0.337400</td><td class="fsp-number">11.875 (rounded)</td></tr>
<tr><td>Beam, traces</td><td class="fsp-number">0.496640</td><td class="fsp-number">15.933 (rounded)</td></tr>
<tr><td>Evolution, traces</td><td class="fsp-number">0.137087</td><td class="fsp-number">9.613202</td></tr>
<tr><td>Genetic programming, traces</td><td class="fsp-number">0.111289</td><td class="fsp-number">15.476368</td></tr>
<tr><td>Frontier IO, 32 slots</td><td class="fsp-number">0.002146</td><td class="fsp-number">469.492647</td></tr>
</tbody>
</table>
</div>

The best observed conventional in-domain result is about 51.8 times worse than frontier IO despite 32 times more attempted slots. Conversely, the best observed conventional extrapolation result beats screened frontier synthesis. These are post hoc comparisons across budgets, not independently selected performance claims. The controls are limited implementations, not a comprehensive survey of symbolic regression; equal slots do not establish equal compute.

[CF04 protocol and implementation](https://github.com/protimroy/function_space_programming/tree/research/cf04-verified-synthesis) · [Full retrospective results](https://github.com/protimroy/function_space_programming/blob/research/cf04-verified-synthesis/runs/cf04-20261202T094616Z/cf04-results.json)

## Related work and research direction

[Learn Locally, Recurse Globally: Neural Circuit Synthesis Beyond Training Depth](https://openreview.net/forum?id=3Q6vM6CNIM) motivates a separation between local neural synthesis and symbolic composition/verification. Its Boolean specification regime is different from partially observed real-valued circuits; exact truth-table verification does not transfer automatically.

[Don't Learn What You Can Compute: Arithmetic Residual Blocks for Exact Arithmetic in Transformers](https://github.com/EricGilerson/MathLLM) illustrates a complementary direction: embedding a specified computation within a neural architecture. FSP must distinguish the benefit of an explicit computational primitive from the benefit of an LLM discovering it. Hand-authored, symbolic and learned baselines are essential.

These references motivate future experiments, not a novelty claim or a direct comparison of benchmark scores. The current literature assessment is preliminary.

## CF04c: Active mechanism verification

The retrospective experiment tested whether candidate disagreement is a more informative acquisition policy than random observations. The candidate banks and fitted coefficients were frozen, with no new language-model generation. A total logical budget of 8, 16 or 32 observations was split equally between candidate ranking and an independent acceptance gate. The acquisition pool contained 512 unlabeled points from the extrapolation shell.

Two evidence sources were kept separate: the true task target minus the frozen B branch, and the original learned A branch. The first supplies privileged task supervision; the second tests fidelity to learned computation.

<figure class="article-figure" style="margin:1.6rem 0">
<svg viewBox="0 0 660 340" role="img" aria-labelledby="cf04c-chart-title cf04c-chart-desc" style="display:block;width:100%;height:auto;color:inherit">
<title id="cf04c-chart-title">CF04c frontier IO ungated extrapolation error</title>
<desc id="cf04c-chart-desc">Random probes at budgets 8, 16 and 32: MSE 36.259066, 35.651095 and 14.707029. Active probes: 14.707029 at all three budgets. Both gated methods yield 9.886075.</desc>
<g stroke="currentColor" stroke-opacity=".15">
<path d="M70 50H625 M70 105H625 M70 160H625 M70 215H625 M70 270H625"/>
</g>
<g fill="currentColor" font-size="14" text-anchor="end">
<text x="59" y="55">40</text><text x="59" y="110">30</text><text x="59" y="165">20</text><text x="59" y="220">10</text><text x="59" y="275">0</text>
</g>
<g fill="currentColor" font-size="14" text-anchor="middle">
<text x="105" y="294">8</text><text x="347" y="294">16</text><text x="590" y="294">32</text>
<text x="347" y="321">Total logical observations (ranking + gate)</text>
</g>
<text x="70" y="22" fill="currentColor" font-size="15">Mean extrapolation MSE (lower is better)</text>
<path d="M105 70.575L347 73.919L590 189.111" fill="none" stroke="#d97706" stroke-width="3.5"/>
<g fill="#d97706"><circle cx="105" cy="70.575" r="5"/><circle cx="347" cy="73.919" r="5"/><circle cx="590" cy="189.111" r="6"/></g>
<path d="M105 189.111H590" stroke="#168d80" stroke-width="3" fill="none" stroke-dasharray="8 5"/>
<g fill="#168d80"><rect x="101" y="185.111" width="8" height="8"/><rect x="343" y="185.111" width="8" height="8"/><rect x="586" y="185.111" width="8" height="8"/></g>
<path d="M70 215.626H625" stroke="currentColor" opacity=".65" stroke-width="1.5" stroke-dasharray="3 5"/>
<g fill="currentColor" font-size="14"><text x="110" y="62">Random</text><text x="110" y="180">Disagreement-driven</text><text x="110" y="236">Gated: both methods, 25% coverage</text></g>
</svg>
<figcaption>CF04c, four reused synthetic tasks. Ungated arms use only the ranking half of the indicated budget; the other half is reserved for the matched acceptance gate. Active acquisition reaches the IO random 32-observation result at eight total allocated observations, but the deployed gated outcomes are identical. See the linked raw data.</figcaption>
</figure>

<div class="fsp-table-scroll" role="region" aria-label="CF04c ranking and deployment results" tabindex="0">
<table class="fsp-data-table">
<thead><tr><th scope="col">Method</th><th scope="col" class="fsp-number">Mean OOD MSE</th><th scope="col" class="fsp-number">Coverage</th></tr></thead>
<tbody>
<tr><td>Original network</td><td class="fsp-number">10.128372</td><td>—</td></tr>
<tr><td>Continued AdamW</td><td class="fsp-number">9.994427</td><td>—</td></tr>
<tr><td>Frontier IO, random ranking (8)</td><td class="fsp-number">36.259066</td><td class="fsp-number">100%</td></tr>
<tr><td>Frontier IO, active ranking (8)</td><td class="fsp-number">14.707029</td><td class="fsp-number">100%</td></tr>
<tr><td>Frontier IO, either ranking (32)</td><td class="fsp-number">14.707029</td><td class="fsp-number">100%</td></tr>
<tr><td>Frontier, task gate (all budgets)</td><td class="fsp-number">9.886075</td><td class="fsp-number">25%</td></tr>
<tr><td>Frontier, learned-reference gate</td><td class="fsp-number">10.128372</td><td class="fsp-number">0%</td></tr>
<tr><td>Evolution, trace bank (1,024), task random ranking (32)</td><td class="fsp-number">4.030921</td><td class="fsp-number">100%</td></tr>
<tr><td>Evolution, trace bank (1,024), task active ranking (32)</td><td class="fsp-number">4.360940</td><td class="fsp-number">100%</td></tr>
</tbody></table></div>

The apparent IO ranking-efficiency advantage did not generalize across all evidence conditions. At 32 allocated observations, random ranking on the frontier trace bank yielded 118.720532 versus 135.649316 for active ranking; the shuffled bank yielded 15.049024 for either policy. All 18 frontier task-gated configurations retained Case 01 only; all 18 learned-reference gated configurations abstained on all four tasks. The best conventional ranking result improved upon the original network in all four cases and had 59.67% lower mean extrapolation MSE than continued AdamW, but this configuration was selected retrospectively, and candidate counts are not compute-matched.

### Why absolute verification fails

In Case 02, the equivalent mechanism selected from the shuffled frontier bank achieved normalized squared error 0.0591566 on the same 16 independent gate points where the incumbent achieved 1.234765. This is a 95.21% reduction, yet the fixed 0.05 acceptance threshold rejected it. Branch B remains frozen, so exact recovery of A does not guarantee zero network error. In contrast, the selected Case 03 candidate had normalized gate MSE 95.190471 against incumbent 26.777237 and was correctly rejected.

Learned-circuit verification also favors fidelity to existing errors. On Case 01, all learned-reference frontier rankings at budget 32 selected <code>abs(y+z*cos(sin(x)))</code> with full-network extrapolation MSE 1.833972, rather than the task-informed equivalent mechanism <code>abs(y+z*cos(x))</code> at 0.017207. The incumbent scored 0.986395. This separates the computational mechanism the network learned from the mechanism that solves the task.

**Lessons:** boundedness is not correctness; discovery and verification are distinct; active probing has not established a selective-deployment advantage; and conventional search with task evidence is a competitive alternative. The four reused tasks, single probe seed, privileged task labels, and post hoc comparisons prevent confirmatory claims.

[CF04c raw results](https://github.com/protimroy/function_space_programming/blob/research/cf04c-active-verification/runs/cf04c-20261202T103105Z/cf04c-results.json)

## Next experiment: CF04d, prospective incumbent-relative verification

The next test freezes the decision rule before generating 12 fresh same-family hidden tasks. The frontier editor receives 32 attempted IO candidate slots per task; random, beam, evolutionary and genetic-programming search receive 32 and 1,024 slots with two search seeds. Candidate coefficients are frozen before verification.

Each full verification arm receives 16 discovery observations and 48 independent task-gate observations (32 extrapolation, 16 in-domain). Discovery compares random and disagreement-driven probes, with task and learned-circuit labels treated as separate evidence sources. Gate-only and rank-only controls report their lower logical costs. All deployment decisions in the new paired gate use true task evidence; learned-only acquisition is not represented as proof of task correctness.

Let <code>d_i = loss(incumbent, y_i) - loss(replacement, y_i)</code>. The incumbent-relative gate requires at least 10% mean extrapolation improvement, positive empirical 10th percentile of 2,000 paired bootstrap means, a candidate 95th-percentile squared error no more than 1.25 times the incumbent's, and an in-domain MSE increase no greater than 0.01 times the development residual mean square. These are frozen empirical rules, not formal safety or confidence guarantees.

The primary arm is frontier IO with task-random acquisition and relative gating. The exploratory progression criterion is mean held-out extrapolation MSE no more than 90% of both original and continued AdamW, at least 50% replacement coverage, and zero catastrophic accepts (greater than ten times the incumbent error). Report per-case outcomes, median and worst-case error, query costs, and conventional controls regardless of the result. Active versus random is a secondary contrast. The 12-task sample is not justified by a formal power calculation and the grammar and circuit boundaries remain known.

[CF04d implementation and protocol](https://github.com/protimroy/function_space_programming/tree/research/cf04d-relative-verification). No fresh outcomes yet; runtime validation pending.

CF04d closes this verification series. Recursive local synthesis (CF05) and capacity reallocation remain subsequent investigations; if verification fails, preserve that negative result rather than continuing to tune thresholds on the old cases.

## What the evidence establishes

The finite sparse experiments found no LLM-specific advantage. The nested-program experiments demonstrate that a frontier editor can propose algebraically equivalent mechanisms within a specified grammar and can achieve strong in-domain candidate efficiency on four tasks. They do not establish benefit from causal traces, reliable extrapolation, compute savings, automatic circuit localization or replacement of general-purpose pretraining.

The key unresolved question is whether the synthesis process can preserve the discoveries while reliably rejecting incorrect mechanisms at a competitive total cost.

[Research repository](https://github.com/protimroy/function_space_programming) · [Research thread](/pro-log/function-space-programming-thread/)

*Evidence note: the report was assembled from committed workstation artifacts and their recorded evaluation outputs, not independent reruns. CF04a–c are retrospective; CF04d requires fresh tasks. The CF04c chart is derived from the committed result JSON.*
