---
slug: /function-space-programming-learned-replacement
title: "Beyond Weight Editing: Discovering and Verifying Neural Computation"
description: "An exploratory study of LLM-guided circuit synthesis, compositional search, and the limits of mathematical verification."
canonical_url: "https://www.protimroy.com/pro-log/function-space-programming-learned-replacement/"
allow_html: true
options_toc: true
template: article.html
---

<style id="fsp-editorial-figures">
.site-reference #content .content .fsp-editorial{margin:2.15rem 0;padding:1rem 0 .8rem;border-block:1px solid var(--article-line);text-align:left;font-style:normal;color:var(--article-fg);--fig-accent:var(--site-data-positive);--fig-warm:var(--site-data-negative)}
.fsp-editorial .fig-kicker{font-size:.72rem;letter-spacing:.075em;font-weight:650;color:var(--article-muted);margin:0 0 .3rem}
.fsp-editorial .fig-head{font-size:clamp(1.1rem,2.3vw,1.45rem);font-weight:650;line-height:1.25;letter-spacing:-.025em;margin:0 0 .35rem}
.fsp-editorial .fig-dek{font-size:.84rem;color:var(--article-muted);line-height:1.45;margin:0 0 1.1rem}
.fsp-editorial .fig-legend{display:flex;flex-wrap:wrap;gap:.4rem 1.2rem;font-size:.78rem;margin:.5rem 0 .8rem}
.fsp-editorial .fig-legend span{display:inline-flex;gap:.45rem;align-items:center}
.fsp-editorial .fig-key{width:1.2rem;border-top:2px solid currentColor;display:inline-block}
.fsp-editorial .fig-key.active{color:var(--fig-accent);border-top-style:dashed}
.fsp-editorial .fig-key.gated{border-top-style:dotted;color:var(--article-muted)}
.fsp-editorial .fig-plot{display:block;width:100%;height:auto;max-width:38rem;margin:0 auto;overflow:visible;font-family:inherit}
.fsp-editorial .fig-plot text{fill:var(--article-muted);font-family:inherit;font-size:10px;font-variant-numeric:tabular-nums}
.fsp-editorial .fig-plot .fig-axis{stroke:var(--article-line);stroke-width:.7;fill:none}
.fsp-editorial .fig-plot .fig-random{stroke:var(--article-fg);fill:none;stroke-width:1.8}
.fsp-editorial .fig-plot .fig-active{stroke:var(--fig-accent);fill:none;stroke-width:2;stroke-dasharray:5 3}
.fsp-editorial .fig-plot .fig-gated{stroke:var(--article-muted);stroke-width:1.2;stroke-dasharray:1 4;stroke-linecap:round;fill:none}
.fsp-editorial .fig-plot .fig-active-point{fill:var(--fig-accent);stroke:var(--article-paper);stroke-width:.8}
.fsp-editorial .fig-plot .fig-random-point{fill:var(--article-fg);stroke:var(--article-paper);stroke-width:.8}
.fsp-editorial .fig-plot .fig-callout{fill:var(--fig-accent);font-weight:650}
.fsp-editorial .fig-group{font-size:.72rem;color:var(--article-muted);margin:.95rem 0 .35rem;font-weight:600;letter-spacing:.035em}
.fsp-editorial .fig-row{display:grid;grid-template-columns:minmax(8rem,1.2fr) minmax(0,2fr) minmax(3.4rem,auto);align-items:center;gap:.65rem;margin:.55rem 0;font-size:.83rem;line-height:1.3}
.fsp-editorial .fig-row.primary{font-weight:650}
.fsp-editorial .fig-track{height:.65rem;display:block;background:var(--article-panel);position:relative}
.fsp-editorial .fig-bar{display:block;height:100%;background:var(--article-muted);opacity:.65}
.fsp-editorial .fig-row.primary .fig-bar,.fsp-editorial .fig-row.accent .fig-bar{background:var(--fig-accent);opacity:1}
.fsp-editorial .fig-value{text-align:right;font-variant-numeric:tabular-nums;white-space:nowrap}
.fsp-editorial .fig-axis-label{display:flex;justify-content:space-between;color:var(--article-muted);font-size:.7rem;font-variant-numeric:tabular-nums}
.fsp-editorial .fig-note{margin:.9rem 0 .25rem;font-size:.86rem;line-height:1.45;padding-left:.75rem;border-left:2px solid var(--fig-accent)}
.fsp-editorial .fig-note strong{color:var(--fig-accent)}
.fsp-editorial .fig-stat{font-size:1.55rem;font-weight:650;letter-spacing:-.04em;line-height:1.15;color:var(--fig-accent);font-variant-numeric:tabular-nums}
.site-reference #content .content .fsp-editorial figcaption{margin-top:.85rem;text-align:left;line-height:1.5;font-style:normal}
@media(max-width:600px){.fsp-editorial .fig-row{grid-template-columns:minmax(0,1fr) auto;gap:.3rem .65rem;margin:.8rem 0}.fsp-editorial .fig-row .fig-track{grid-column:1 / -1;grid-row:2}.fsp-editorial .fig-row .fig-value{grid-column:2;grid-row:1}.fsp-editorial .fig-head{font-size:1.15rem}.fsp-editorial .fig-legend{gap:.35rem .9rem}}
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

<figure class="scientific-figure fsp-editorial" id="cf04c-editorial" aria-labelledby="cf04c-editorial-heading"><div class="fig-kicker">CF04c · Evidence acquisition</div><div class="fig-head" id="cf04c-editorial-heading">More informative probes, same deployment outcome</div><p class="fig-dek">Mean extrapolation MSE · four reused tasks · lower is better</p><div class="fig-legend"><span><i class="fig-key"></i>Random</span><span><i class="fig-key active"></i>Disagreement-driven</span><span><i class="fig-key gated"></i>Both, gated</span></div><svg class="fig-plot" viewBox="0 0 400 195" role="img" aria-labelledby="cf04c-chart-title cf04c-chart-desc"><title id="cf04c-chart-title">Random versus disagreement-driven acquisition</title><desc id="cf04c-chart-desc">At budgets 8, 16, 32, random MSE 36.259066, 35.651095, 14.707029; disagreement-driven 14.707029 at each; both gated 9.886075.</desc><path class="fig-axis" d="M42 162.00H375"/><text x="31" y="165" text-anchor="end">0</text><path class="fig-axis" d="M42 128.50H375"/><text x="31" y="131.5" text-anchor="end">10</text><path class="fig-axis" d="M42 95.00H375"/><text x="31" y="98" text-anchor="end">20</text><path class="fig-axis" d="M42 61.50H375"/><text x="31" y="64.5" text-anchor="end">30</text><path class="fig-axis" d="M42 28.00H375"/><text x="31" y="31" text-anchor="end">40</text><path class="fig-random" d="M42 40.53 L153 42.57 L375 112.73"/><path class="fig-active" d="M42 112.73 L153 112.73 L375 112.73"/><path class="fig-gated" d="M42 128.88H375"/><circle class="fig-random-point" cx="42" cy="40.53" r="3"/><circle class="fig-random-point" cx="153" cy="42.57" r="3"/><circle class="fig-random-point" cx="375" cy="112.73" r="3"/><rect class="fig-active-point" x="39" y="109.73" width="6" height="6"/><rect class="fig-active-point" x="150" y="109.73" width="6" height="6"/><rect class="fig-active-point" x="372" y="109.73" width="6" height="6"/><text x="42" y="177" text-anchor="middle">8</text><text x="153" y="177" text-anchor="middle">16</text><text x="375" y="177" text-anchor="middle">32</text><text x="208" y="192" text-anchor="middle">Total allocated observations</text><text class="fig-callout" x="48" y="105.73">14.71</text><text x="370" y="141.88" text-anchor="end">9.89 · gated</text></svg><div class="fig-note">The active IO arm reached the random 32-observation ranking result at eight allocated observations. <strong>After gating, neither policy gained coverage.</strong></div><figcaption><span class="figure-explanation">Only half the indicated budget is used for ranking; the other half is reserved for the acceptance gate. Both gated policies accept one of four tasks.</span><span class="figure-source"><a href="https://github.com/protimroy/function_space_programming/blob/research/cf04c-active-verification/runs/cf04c-20261202T103105Z/cf04c-results.json">Source: committed experiment results</a></span></figcaption></figure>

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

[CF04d implementation and protocol](https://github.com/protimroy/function_space_programming/tree/research/cf04d-relative-verification). The fresh-task experiment has now completed; see the results below.

CF04d closes this verification series. Recursive local synthesis (CF05) and capacity reallocation remain subsequent investigations; if verification fails, preserve that negative result rather than continuing to tune thresholds on the old cases.

## CF04d: Prospective verification results

The frozen primary arm passed the progression criteria on twelve fresh hidden tasks: mean extrapolation MSE 1.628137 versus 12.065881 for the original network and 10.596513 for continued AdamW. Seven of twelve replacements were accepted, all seven improved upon the incumbent, and no harmful or catastrophic replacement was accepted. The aggregate improvement was 86.51% versus the original and 84.63% versus continued AdamW. The primary arm used 32 attempted frontier candidate slots and 64 additional task observations per case.

<figure class="scientific-figure fsp-editorial" id="cf04d-editorial" aria-labelledby="cf04d-editorial-heading"><div class="fig-kicker">CF04d · Prospective validation</div><div class="fig-head" id="cf04d-editorial-heading">Selective function replacement cuts extrapolation error</div><p class="fig-dek">Mean held-out MSE · 12 fresh synthetic tasks · linear scale, zero baseline</p><div class="fig-group">Learned and conventional baselines</div><div class="fig-row "><span>Original network</span><span class="fig-track" aria-hidden="true"><i class="fig-bar" style="width:100.0000%"></i></span><span class="fig-value">12.066</span></div><div class="fig-row "><span>Continued AdamW</span><span class="fig-track" aria-hidden="true"><i class="fig-bar" style="width:87.8221%"></i></span><span class="fig-value">10.597</span></div><div class="fig-row "><span>Conventional · best gated</span><span class="fig-track" aria-hidden="true"><i class="fig-bar" style="width:94.8107%"></i></span><span class="fig-value">11.440</span></div><div class="fig-row "><span>Conventional · best ungated</span><span class="fig-track" aria-hidden="true"><i class="fig-bar" style="width:36.1622%"></i></span><span class="fig-value">4.363</span></div><div class="fig-group">Frontier synthesis · relative gate</div><div class="fig-row primary"><span>Random · primary</span><span class="fig-track" aria-hidden="true"><i class="fig-bar" style="width:13.4937%"></i></span><span class="fig-value">1.628</span></div><div class="fig-row accent"><span>Gate only</span><span class="fig-track" aria-hidden="true"><i class="fig-bar" style="width:10.4612%"></i></span><span class="fig-value">1.262</span></div><div class="fig-row accent"><span>Active probing</span><span class="fig-track" aria-hidden="true"><i class="fig-bar" style="width:9.7232%"></i></span><span class="fig-value">1.173</span></div><div class="fig-group">Reference</div><div class="fig-row "><span>Oracle structure</span><span class="fig-track" aria-hidden="true"><i class="fig-bar" style="width:2.0036%"></i></span><span class="fig-value">0.242</span></div><div class="fig-note"><span class="fig-stat">84.63%</span> lower mean OOD error than continued AdamW in the preregistered primary arm. Seven of twelve replacements accepted.</div><figcaption><span class="figure-explanation">The primary comparison was frozen before evaluation. Other frontier and best conventional results are secondary. Candidate slots do not measure equal compute.</span><span class="figure-source"><a href="https://github.com/protimroy/function_space_programming/blob/research/cf04d-relative-verification/runs/cf04d-20261202T105615Z/cf04d-results.json">Source: committed experiment results</a></span></figcaption></figure>

<div class="fsp-table-scroll" role="region" aria-label="CF04d prospective results" tabindex="0"><table class="fsp-data-table"><thead><tr><th scope="col">Method</th><th scope="col" class="fsp-number">ID MSE</th><th scope="col" class="fsp-number">OOD MSE</th><th scope="col" class="fsp-number">Accepted</th><th scope="col" class="fsp-number">Harmful</th></tr></thead><tbody>
<tr><td>Original network</td><td class="fsp-number">0.004599</td><td class="fsp-number">12.065881</td><td class="fsp-number">—</td><td class="fsp-number">—</td></tr>
<tr><td>Continued AdamW</td><td class="fsp-number">0.001269</td><td class="fsp-number">10.596513</td><td class="fsp-number">—</td><td class="fsp-number">—</td></tr>
<tr><td>Frontier, development only</td><td class="fsp-number">0.039438</td><td class="fsp-number">2.493608</td><td class="fsp-number">12/12</td><td class="fsp-number">3</td></tr>
<tr><td>Frontier, property screen</td><td class="fsp-number">0.020894</td><td class="fsp-number">12.231419</td><td class="fsp-number">4/12</td><td class="fsp-number">3</td></tr>
<tr><td>Frontier, absolute gate (random)</td><td class="fsp-number">0.004564</td><td class="fsp-number">11.891977</td><td class="fsp-number">1/12</td><td class="fsp-number">0</td></tr>
<tr><td>Frontier, relative gate only</td><td class="fsp-number">0.003365</td><td class="fsp-number">1.262238</td><td class="fsp-number">7/12</td><td class="fsp-number">0</td></tr>
<tr><td>Frontier, relative + random (primary)</td><td class="fsp-number">0.003458</td><td class="fsp-number">1.628137</td><td class="fsp-number">7/12</td><td class="fsp-number">0</td></tr>
<tr><td>Frontier, relative + active</td><td class="fsp-number">0.003969</td><td class="fsp-number">1.173186</td><td class="fsp-number">8/12</td><td class="fsp-number">0</td></tr>
<tr><td>Best observed conventional, relative</td><td class="fsp-number">0.004648</td><td class="fsp-number">11.439746</td><td class="fsp-number">1/12</td><td class="fsp-number">0</td></tr>
<tr><td>Best observed conventional, ungated</td><td class="fsp-number">0.229213</td><td class="fsp-number">4.363288</td><td class="fsp-number">12/12</td><td class="fsp-number">4</td></tr>
<tr><td>Oracle structure</td><td class="fsp-number">0.000511</td><td class="fsp-number">0.241752</td><td class="fsp-number">—</td><td class="fsp-number">—</td></tr>
</tbody></table></div>

The primary mean in-domain MSE remains 2.72 times that of continued AdamW. Case 03 accounts for 48.08% of the aggregate primary improvement over the original; excluding that case as a sensitivity check (not as a primary endpoint) still gives a 79.38% reduction versus continued AdamW. The result therefore does not rely entirely on a single high-error task.

### The value of the gate versus acquisition

Task-active acquisition with the relative gate improved mean extrapolation MSE to 1.173186 with eight accepted replacements, no harmful accepts and 64 task observations. It improved five paired cases versus the primary random arm, worsened one and tied six. But the simpler gate-only control reached 1.262238 with seven accepted replacements and 48 task observations. It improved five cases versus the primary and worsened none. Active acquisition is only 7.06% better than gate-only on mean error, at 16 additional task observations. The relative deployment decision is the strongest supported mechanism; a general advantage for active probing is not established.

The original absolute gate with random acquisition retained one replacement. The generic property screen retained four, three of which harmed the incumbent. Learned-reference acquisition remained weaker than task acquisition, even though its deployment decision used additional true task labels.

The best observed conventional relative-gate result was 11.439746 (one accepted replacement), with a 1,024-slot evolutionary bank. The best observed ungated conventional bank reached 4.363288 but had four harmful replacements and mean in-domain MSE 0.229213. These are secondary comparisons against limited search implementations, not a compute-matched claim. The frontier primary used fewer attempted candidate slots.

Two primary accepted candidates (cases 00 and 10) matched oracle-structure full and circuit MSE to numerical precision; the active arm matched four and gate-only five. Private generating expressions were not included in the pushed report, so these are numerical matches rather than independently established symbolic equivalences.

### Decision and lessons

**PASS for the frozen progression criteria.** The result supports selective LLM-guided function replacement on this restricted synthetic family when additional task supervision is available. It does not demonstrate training-cost savings, universal verification, task-oracle-free replacement, or automatic discovery of circuit boundaries. The twelve-task sample is exploratory, with one generation and one probe seed per case; the grammar and boundaries were specified in advance. Zero observed harmful accepts is not a guarantee of zero risk. The recorded report was audited rather than independently reproduced.

CF04 is closed. CF05 will investigate recursive compositional synthesis, comparing monolithic and decomposed discovery with matched candidate, observation and token budgets, measured costs, and an explicit gate-only control. Verification thresholds should remain frozen rather than be retuned on these outcomes.

[CF04d frozen protocol](https://github.com/protimroy/function_space_programming/tree/research/cf04d-relative-verification) · [Raw results](https://github.com/protimroy/function_space_programming/blob/research/cf04d-relative-verification/runs/cf04d-20261202T105615Z/cf04d-results.json)

## CF05a: Hierarchical refinement versus monolithic synthesis

Twelve fresh same-family tasks were evaluated using the CF04d incumbent-relative gate without changing its thresholds. All three arms shared eight initial frontier-generated candidates. Monolithic synthesis then proposed 24 unrestricted expressions; hierarchical synthesis proposed 24 replacements to addressed subtrees; the seeded random control applied the same structural scheduler with random subtree proposals. All received the same 48 independent task observations for the deployment gate.

**Primary hypothesis: failed.** The hierarchical arm did not achieve the frozen 10% OOD improvement over monolithic synthesis. Coverage, catastrophic acceptance and in-domain noninferiority criteria passed. All three arms had mean verified OOD MSE 2.390142, ID MSE 0.001364, five accepted replacements and no harmful accepts. Continued AdamW achieved OOD MSE 5.334621; the original network achieved 5.785765. The best observed conventional verified bank (GP, 1024 attempted slots, seed 0) achieved 3.041555 with three accepted replacements. This repeats the selective replacement result on fresh tasks, but not the hierarchical advantage.

<div class="fsp-table-scroll" role="region" aria-label="CF05a results and generation costs" tabindex="0"><table class="fsp-data-table"><thead><tr><th scope="col">Arm</th><th scope="col" class="fsp-number">Ungated OOD</th><th scope="col" class="fsp-number">Gated OOD</th><th scope="col" class="fsp-number">Accepted</th><th scope="col" class="fsp-number">Valid slots</th><th scope="col" class="fsp-number">Logical calls</th><th scope="col" class="fsp-number">Reported tokens</th><th scope="col" class="fsp-number">API seconds</th></tr></thead><tbody><tr><td>Monolithic</td><td class="fsp-number">2.159840</td><td class="fsp-number">2.390142</td><td class="fsp-number">5/12</td><td class="fsp-number">231/384</td><td class="fsp-number">48</td><td class="fsp-number">162747</td><td class="fsp-number">1910.85</td></tr>
<tr><td>Hierarchical</td><td class="fsp-number">3.132657</td><td class="fsp-number">2.390142</td><td class="fsp-number">5/12</td><td class="fsp-number">288/384</td><td class="fsp-number">48</td><td class="fsp-number">155836</td><td class="fsp-number">1613.10</td></tr>
<tr><td>LLM-seeded random subtree</td><td class="fsp-number">3.195549</td><td class="fsp-number">2.390142</td><td class="fsp-number">5/12</td><td class="fsp-number">297/384</td><td class="fsp-number">12</td><td class="fsp-number">36324</td><td class="fsp-number">483.95</td></tr></tbody></table></div>

<figure class="scientific-figure fsp-editorial" id="cf05a-editorial" aria-labelledby="cf05a-editorial-heading"><div class="fig-kicker">CF05a · Generation expenditure</div><div class="fig-head" id="cf05a-editorial-heading">Same verified result, much less inference</div><p class="fig-dek">Provider-reported input and output tokens · 12 cases · linear scale, zero baseline</p><div class="fig-row "><span>Monolithic</span><span class="fig-track" aria-hidden="true"><i class="fig-bar" style="width:100.0000%"></i></span><span class="fig-value">162,747</span></div><div class="fig-row "><span>Hierarchical</span><span class="fig-track" aria-hidden="true"><i class="fig-bar" style="width:95.7535%"></i></span><span class="fig-value">155,836</span></div><div class="fig-row primary"><span>LLM-seeded random subtree</span><span class="fig-track" aria-hidden="true"><i class="fig-bar" style="width:22.3193%"></i></span><span class="fig-value">36,324</span></div><div class="fig-note"><span class="fig-stat">77.68%</span> fewer tokens for the seeded random arm. All three arms achieve the same verified OOD MSE (2.390142) and coverage (5/12).</div><figcaption><span class="figure-explanation">The common initial call is charged to each logical arm. Provider-reported tokens are not measurements of total training compute, cost or energy.</span><span class="figure-source"><a href="https://github.com/protimroy/function_space_programming/blob/research/cf05-hierarchical-synthesis/runs/cf05a-20261202T120247Z/cf05-results.json">Source: committed experiment results</a></span></figcaption></figure>

<style id="fsp-mechanism-explorer-css">
.site-reference #content .content .fsp-mechanism{margin:2.5rem 0;padding:1rem 0;border-block:1px solid var(--article-line);text-align:left;font-style:normal;color:var(--article-fg)}
.fsp-mechanism .mx-kicker{font-size:.72rem;letter-spacing:.075em;color:var(--article-muted);font-weight:650;margin:0 0 .35rem}
.fsp-mechanism .mx-title{font-size:clamp(1.1rem,2.3vw,1.5rem);line-height:1.25;font-weight:650;letter-spacing:-.025em;margin:0 0 .5rem}
.fsp-mechanism .mx-dek,.fsp-mechanism .mx-small{font-size:.84rem;color:var(--article-muted);line-height:1.5}
.fsp-mechanism .mx-controls{display:grid;grid-template-columns:minmax(0,1.6fr) minmax(0,1fr);gap:.7rem 1.2rem;margin:1rem 0}
.fsp-mechanism .mx-controls[hidden]{display:none}
.fsp-mechanism label{display:block;font-size:.82rem;font-weight:550;color:var(--article-fg)}
.fsp-mechanism select{display:block;width:100%;min-height:40px;margin-top:.25rem;padding:.35rem .5rem;background:var(--article-paper);color:var(--article-fg);border:1px solid var(--article-line);font:inherit;border-radius:3px}
.fsp-mechanism input[type=range]{display:block;width:100%;accent-color:var(--site-data-positive);margin:.4rem 0}
.fsp-mechanism .mx-controls output{float:right;font-variant-numeric:tabular-nums;color:var(--article-muted)}
.fsp-mechanism .mx-chart svg{display:block;width:100%;height:auto;max-width:43rem;margin:0 auto;font-family:inherit}
.fsp-mechanism .mx-domain{fill:var(--article-panel)}.fsp-mechanism .mx-grid{stroke:var(--article-line);stroke-width:.65;fill:none}
.fsp-mechanism .mx-tick{font-size:10px;fill:var(--article-muted);font-variant-numeric:tabular-nums}
.fsp-mechanism .mx-target{stroke:var(--article-fg);stroke-width:1.8;fill:none}
.fsp-mechanism .mx-candidate{stroke:var(--site-data-positive);stroke-width:2;stroke-dasharray:5 3;fill:none}
.fsp-mechanism .mx-legend{display:flex;flex-wrap:wrap;gap:.5rem 1.25rem;font-size:.8rem;margin:.7rem 0}
.fsp-mechanism .mx-legend span:before{content:"";display:inline-block;vertical-align:middle;border-top:2px solid currentColor;width:1.5rem;margin-right:.4rem}
.fsp-mechanism .mx-legend .mx-key-candidate:before{color:var(--site-data-positive);border-top-style:dashed}
.fsp-mechanism .mx-metrics{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:.8rem;margin:1rem 0;border-top:1px solid var(--article-line);padding-top:.7rem}
.fsp-mechanism .mx-metrics span{display:block;font-size:.76rem;color:var(--article-muted)}
.fsp-mechanism .mx-metrics strong{display:block;font-size:1.2rem;line-height:1.3;font-variant-numeric:tabular-nums;color:var(--article-fg)}
.fsp-mechanism .mx-formula{overflow-wrap:anywhere;font-size:.83rem;line-height:1.55}
.fsp-mechanism .mx-formula code{white-space:normal;color:inherit}
.fsp-mechanism .mx-note{padding-left:.8rem;border-left:2px solid var(--article-line);font-size:.86rem;line-height:1.5;margin:.9rem 0}
.fsp-mechanism .mx-outcome{font-size:.82rem;font-weight:650;color:var(--site-data-positive)}
.fsp-mechanism .mx-outcome.rejected{color:var(--site-data-negative)}
.fsp-mechanism figcaption{text-align:left;font-style:normal}
@media(max-width:600px){.fsp-mechanism .mx-controls{grid-template-columns:1fr}.fsp-mechanism .mx-controls select{font-size:16px}.fsp-mechanism .mx-tick{font-size:12px}.fsp-mechanism .mx-metrics strong{font-size:1.05rem}}
</style>
<figure class="scientific-figure fsp-mechanism" aria-label="CF05a mechanism explorer">
<div class="mx-kicker">CF05a / EXECUTABLE MECHANISMS</div>
<div class="mx-title">One function, many possible explanations.</div>
<p class="mx-dek">Inspect the actual hidden target and the monolithic editor's selected expression. Sweep one input while holding the other two fixed.</p>
<div class="mx-controls" hidden>
<label>Recorded case<select class="mx-case"><option value="0">00 · Equivalent structure</option><option value="1">02 · Equivalent after rescaling</option><option value="2" selected>04 · Rejected approximation</option><option value="3">08 · Cancellation of quadratic terms</option></select></label>
<label>Sweep variable<select class="mx-axis"><option value="0">x</option><option value="1">y</option><option value="2" selected>z</option></select></label>
<label class="mx-fixed-label"><span>Fixed x</span> <output>0.75</output><input type="range" min="-1" max="1" step=".05" value=".75" class="mx-fixed"></label>
<label class="mx-fixed-label"><span>Fixed y</span> <output>0.75</output><input type="range" min="-1" max="1" step=".05" value=".75" class="mx-fixed"></label>
</div>
<div class="mx-legend"><span>Hidden target</span><span class="mx-key-candidate">Synthesized candidate</span></div>
<div class="mx-chart"><svg viewBox="0 0 440 238" role="img" aria-label="Scaled odd components of the target and candidate, plotted against z"><rect class="mx-domain" x="140.25" y="22" width="186.50" height="179"/><path class="mx-grid" d="M47 201.00H420"/><text class="mx-tick" x="40" y="204.00" text-anchor="end">-11.9</text><path class="mx-grid" d="M47 156.25H420"/><text class="mx-tick" x="40" y="159.25" text-anchor="end">-5.96</text><path class="mx-grid" d="M47 111.50H420"/><text class="mx-tick" x="40" y="114.50" text-anchor="end">0</text><path class="mx-grid" d="M47 66.75H420"/><text class="mx-tick" x="40" y="69.75" text-anchor="end">5.96</text><path class="mx-grid" d="M47 22.00H420"/><text class="mx-tick" x="40" y="25.00" text-anchor="end">11.9</text><path class="mx-grid" d="M47.00 22V201"/><text class="mx-tick" x="47.00" y="216" text-anchor="middle">-2</text><path class="mx-grid" d="M140.25 22V201"/><text class="mx-tick" x="140.25" y="216" text-anchor="middle">-1</text><path class="mx-grid" d="M233.50 22V201"/><text class="mx-tick" x="233.50" y="216" text-anchor="middle">0</text><path class="mx-grid" d="M326.75 22V201"/><text class="mx-tick" x="326.75" y="216" text-anchor="middle">1</text><path class="mx-grid" d="M420.00 22V201"/><text class="mx-tick" x="420.00" y="216" text-anchor="middle">2</text><text class="mx-tick" x="233.50" y="13" text-anchor="middle">training range along swept axis</text><path class="mx-target" d="M47.00 28.63 L47.93 29.46 L48.87 30.28 L49.80 31.10 L50.73 31.91 L51.66 32.72 L52.60 33.53 L53.53 34.33 L54.46 35.13 L55.39 35.92 L56.33 36.71 L57.26 37.49 L58.19 38.28 L59.12 39.05 L60.06 39.83 L60.99 40.59 L61.92 41.36 L62.85 42.12 L63.78 42.88 L64.72 43.63 L65.65 44.38 L66.58 45.12 L67.52 45.86 L68.45 46.59 L69.38 47.33 L70.31 48.05 L71.25 48.78 L72.18 49.49 L73.11 50.21 L74.04 50.92 L74.98 51.63 L75.91 52.33 L76.84 53.03 L77.77 53.72 L78.71 54.41 L79.64 55.10 L80.57 55.78 L81.50 56.46 L82.43 57.13 L83.37 57.80 L84.30 58.46 L85.23 59.12 L86.16 59.78 L87.10 60.43 L88.03 61.08 L88.96 61.73 L89.89 62.37 L90.83 63.00 L91.76 63.63 L92.69 64.26 L93.63 64.89 L94.56 65.50 L95.49 66.12 L96.42 66.73 L97.36 67.34 L98.29 67.94 L99.22 68.54 L100.15 69.13 L101.09 69.73 L102.02 70.31 L102.95 70.89 L103.88 71.47 L104.82 72.05 L105.75 72.62 L106.68 73.18 L107.61 73.74 L108.55 74.30 L109.48 74.85 L110.41 75.40 L111.34 75.95 L112.28 76.49 L113.21 77.02 L114.14 77.56 L115.07 78.08 L116.00 78.61 L116.94 79.13 L117.87 79.64 L118.80 80.16 L119.73 80.66 L120.67 81.17 L121.60 81.67 L122.53 82.16 L123.47 82.65 L124.40 83.14 L125.33 83.62 L126.26 84.10 L127.19 84.58 L128.13 85.05 L129.06 85.51 L129.99 85.97 L130.93 86.43 L131.86 86.89 L132.79 87.34 L133.72 87.78 L134.66 88.22 L135.59 88.66 L136.52 89.09 L137.45 89.52 L138.38 89.95 L139.32 90.37 L140.25 90.78 L141.18 91.19 L142.12 91.60 L143.05 92.01 L143.98 92.41 L144.91 92.80 L145.84 93.19 L146.78 93.58 L147.71 93.96 L148.64 94.34 L149.57 94.72 L150.51 95.09 L151.44 95.46 L152.37 95.82 L153.31 96.18 L154.24 96.53 L155.17 96.88 L156.10 97.23 L157.03 97.57 L157.97 97.91 L158.90 98.24 L159.83 98.57 L160.76 98.90 L161.70 99.22 L162.63 99.53 L163.56 99.85 L164.50 100.16 L165.43 100.46 L166.36 100.76 L167.29 101.06 L168.23 101.35 L169.16 101.64 L170.09 101.92 L171.02 102.20 L171.96 102.48 L172.89 102.75 L173.82 103.01 L174.75 103.28 L175.69 103.54 L176.62 103.79 L177.55 104.04 L178.48 104.29 L179.41 104.53 L180.35 104.77 L181.28 105.00 L182.21 105.23 L183.15 105.46 L184.08 105.68 L185.01 105.90 L185.94 106.11 L186.88 106.32 L187.81 106.53 L188.74 106.73 L189.67 106.92 L190.60 107.12 L191.54 107.30 L192.47 107.49 L193.40 107.67 L194.34 107.85 L195.27 108.02 L196.20 108.19 L197.13 108.35 L198.06 108.51 L199.00 108.66 L199.93 108.81 L200.86 108.96 L201.80 109.11 L202.73 109.24 L203.66 109.38 L204.59 109.51 L205.53 109.64 L206.46 109.76 L207.39 109.88 L208.32 109.99 L209.25 110.10 L210.19 110.21 L211.12 110.31 L212.05 110.40 L212.99 110.50 L213.92 110.59 L214.85 110.67 L215.78 110.75 L216.72 110.83 L217.65 110.90 L218.58 110.97 L219.51 111.03 L220.45 111.09 L221.38 111.15 L222.31 111.20 L223.24 111.25 L224.18 111.29 L225.11 111.33 L226.04 111.37 L226.97 111.40 L227.91 111.43 L228.84 111.45 L229.77 111.47 L230.70 111.48 L231.63 111.49 L232.57 111.50 L233.50 111.50 L234.43 111.50 L235.37 111.49 L236.30 111.48 L237.23 111.47 L238.16 111.45 L239.09 111.43 L240.03 111.40 L240.96 111.37 L241.89 111.33 L242.83 111.29 L243.76 111.25 L244.69 111.20 L245.62 111.15 L246.56 111.09 L247.49 111.03 L248.42 110.97 L249.35 110.90 L250.29 110.83 L251.22 110.75 L252.15 110.67 L253.08 110.59 L254.02 110.50 L254.95 110.40 L255.88 110.31 L256.81 110.21 L257.75 110.10 L258.68 109.99 L259.61 109.88 L260.54 109.76 L261.48 109.64 L262.41 109.51 L263.34 109.38 L264.27 109.24 L265.20 109.11 L266.14 108.96 L267.07 108.81 L268.00 108.66 L268.94 108.51 L269.87 108.35 L270.80 108.19 L271.73 108.02 L272.66 107.85 L273.60 107.67 L274.53 107.49 L275.46 107.30 L276.39 107.12 L277.33 106.92 L278.26 106.73 L279.19 106.53 L280.13 106.32 L281.06 106.11 L281.99 105.90 L282.92 105.68 L283.86 105.46 L284.79 105.23 L285.72 105.00 L286.65 104.77 L287.59 104.53 L288.52 104.29 L289.45 104.04 L290.38 103.79 L291.31 103.54 L292.25 103.28 L293.18 103.01 L294.11 102.75 L295.05 102.48 L295.98 102.20 L296.91 101.92 L297.84 101.64 L298.77 101.35 L299.71 101.06 L300.64 100.76 L301.57 100.46 L302.50 100.16 L303.44 99.85 L304.37 99.53 L305.30 99.22 L306.24 98.90 L307.17 98.57 L308.10 98.24 L309.03 97.91 L309.96 97.57 L310.90 97.23 L311.83 96.88 L312.76 96.53 L313.69 96.18 L314.63 95.82 L315.56 95.46 L316.49 95.09 L317.43 94.72 L318.36 94.34 L319.29 93.96 L320.22 93.58 L321.15 93.19 L322.09 92.80 L323.02 92.41 L323.95 92.01 L324.88 91.60 L325.82 91.19 L326.75 90.78 L327.68 90.37 L328.62 89.95 L329.55 89.52 L330.48 89.09 L331.41 88.66 L332.35 88.22 L333.28 87.78 L334.21 87.34 L335.14 86.89 L336.07 86.43 L337.01 85.97 L337.94 85.51 L338.87 85.05 L339.81 84.58 L340.74 84.10 L341.67 83.62 L342.60 83.14 L343.54 82.65 L344.47 82.16 L345.40 81.67 L346.33 81.17 L347.27 80.66 L348.20 80.16 L349.13 79.64 L350.06 79.13 L351.00 78.61 L351.93 78.08 L352.86 77.56 L353.79 77.02 L354.73 76.49 L355.66 75.95 L356.59 75.40 L357.52 74.85 L358.45 74.30 L359.39 73.74 L360.32 73.18 L361.25 72.62 L362.19 72.05 L363.12 71.47 L364.05 70.89 L364.98 70.31 L365.92 69.73 L366.85 69.13 L367.78 68.54 L368.71 67.94 L369.64 67.34 L370.58 66.73 L371.51 66.12 L372.44 65.50 L373.38 64.89 L374.31 64.26 L375.24 63.63 L376.17 63.00 L377.11 62.37 L378.04 61.73 L378.97 61.08 L379.90 60.43 L380.83 59.78 L381.77 59.12 L382.70 58.46 L383.63 57.80 L384.56 57.13 L385.50 56.46 L386.43 55.78 L387.36 55.10 L388.30 54.41 L389.23 53.72 L390.16 53.03 L391.09 52.33 L392.03 51.63 L392.96 50.92 L393.89 50.21 L394.82 49.49 L395.75 48.78 L396.69 48.05 L397.62 47.33 L398.55 46.59 L399.49 45.86 L400.42 45.12 L401.35 44.37 L402.28 43.63 L403.22 42.88 L404.15 42.12 L405.08 41.36 L406.01 40.59 L406.94 39.83 L407.88 39.05 L408.81 38.28 L409.74 37.49 L410.68 36.71 L411.61 35.92 L412.54 35.13 L413.47 34.33 L414.40 33.53 L415.34 32.72 L416.27 31.91 L417.20 31.10 L418.13 30.28 L419.07 29.46 L420.00 28.63"/><path class="mx-candidate" d="M47.00 29.92 L47.93 30.73 L48.87 31.54 L49.80 32.35 L50.73 33.15 L51.66 33.95 L52.60 34.74 L53.53 35.53 L54.46 36.32 L55.39 37.10 L56.33 37.87 L57.26 38.65 L58.19 39.42 L59.12 40.18 L60.06 40.94 L60.99 41.70 L61.92 42.45 L62.85 43.20 L63.78 43.94 L64.72 44.68 L65.65 45.42 L66.58 46.15 L67.52 46.88 L68.45 47.60 L69.38 48.32 L70.31 49.04 L71.25 49.75 L72.18 50.46 L73.11 51.16 L74.04 51.86 L74.98 52.56 L75.91 53.25 L76.84 53.94 L77.77 54.62 L78.71 55.30 L79.64 55.97 L80.57 56.65 L81.50 57.31 L82.43 57.98 L83.37 58.63 L84.30 59.29 L85.23 59.94 L86.16 60.59 L87.10 61.23 L88.03 61.87 L88.96 62.50 L89.89 63.13 L90.83 63.76 L91.76 64.38 L92.69 65.00 L93.63 65.61 L94.56 66.22 L95.49 66.83 L96.42 67.43 L97.36 68.03 L98.29 68.62 L99.22 69.21 L100.15 69.79 L101.09 70.38 L102.02 70.95 L102.95 71.53 L103.88 72.09 L104.82 72.66 L105.75 73.22 L106.68 73.78 L107.61 74.33 L108.55 74.88 L109.48 75.42 L110.41 75.96 L111.34 76.50 L112.28 77.03 L113.21 77.56 L114.14 78.08 L115.07 78.60 L116.00 79.12 L116.94 79.63 L117.87 80.14 L118.80 80.64 L119.73 81.14 L120.67 81.64 L121.60 82.13 L122.53 82.62 L123.47 83.10 L124.40 83.58 L125.33 84.06 L126.26 84.53 L127.19 84.99 L128.13 85.46 L129.06 85.92 L129.99 86.37 L130.93 86.82 L131.86 87.27 L132.79 87.71 L133.72 88.15 L134.66 88.58 L135.59 89.01 L136.52 89.44 L137.45 89.86 L138.38 90.28 L139.32 90.70 L140.25 91.11 L141.18 91.51 L142.12 91.91 L143.05 92.31 L143.98 92.70 L144.91 93.09 L145.84 93.48 L146.78 93.86 L147.71 94.24 L148.64 94.61 L149.57 94.98 L150.51 95.35 L151.44 95.71 L152.37 96.06 L153.31 96.42 L154.24 96.76 L155.17 97.11 L156.10 97.45 L157.03 97.79 L157.97 98.12 L158.90 98.45 L159.83 98.77 L160.76 99.09 L161.70 99.41 L162.63 99.72 L163.56 100.03 L164.50 100.33 L165.43 100.63 L166.36 100.93 L167.29 101.22 L168.23 101.51 L169.16 101.79 L170.09 102.07 L171.02 102.34 L171.96 102.62 L172.89 102.88 L173.82 103.15 L174.75 103.41 L175.69 103.66 L176.62 103.91 L177.55 104.16 L178.48 104.40 L179.41 104.64 L180.35 104.87 L181.28 105.10 L182.21 105.33 L183.15 105.55 L184.08 105.77 L185.01 105.99 L185.94 106.20 L186.88 106.40 L187.81 106.60 L188.74 106.80 L189.67 106.99 L190.60 107.18 L191.54 107.37 L192.47 107.55 L193.40 107.73 L194.34 107.90 L195.27 108.07 L196.20 108.24 L197.13 108.40 L198.06 108.55 L199.00 108.71 L199.93 108.86 L200.86 109.00 L201.80 109.14 L202.73 109.28 L203.66 109.41 L204.59 109.54 L205.53 109.66 L206.46 109.78 L207.39 109.90 L208.32 110.01 L209.25 110.12 L210.19 110.23 L211.12 110.33 L212.05 110.42 L212.99 110.51 L213.92 110.60 L214.85 110.68 L215.78 110.76 L216.72 110.84 L217.65 110.91 L218.58 110.98 L219.51 111.04 L220.45 111.10 L221.38 111.16 L222.31 111.21 L223.24 111.25 L224.18 111.30 L225.11 111.33 L226.04 111.37 L226.97 111.40 L227.91 111.43 L228.84 111.45 L229.77 111.47 L230.70 111.48 L231.63 111.49 L232.57 111.50 L233.50 111.50 L234.43 111.50 L235.37 111.49 L236.30 111.48 L237.23 111.47 L238.16 111.45 L239.09 111.43 L240.03 111.40 L240.96 111.37 L241.89 111.33 L242.83 111.30 L243.76 111.25 L244.69 111.21 L245.62 111.16 L246.56 111.10 L247.49 111.04 L248.42 110.98 L249.35 110.91 L250.29 110.84 L251.22 110.76 L252.15 110.68 L253.08 110.60 L254.02 110.51 L254.95 110.42 L255.88 110.33 L256.81 110.23 L257.75 110.12 L258.68 110.01 L259.61 109.90 L260.54 109.78 L261.48 109.66 L262.41 109.54 L263.34 109.41 L264.27 109.28 L265.20 109.14 L266.14 109.00 L267.07 108.86 L268.00 108.71 L268.94 108.55 L269.87 108.40 L270.80 108.24 L271.73 108.07 L272.66 107.90 L273.60 107.73 L274.53 107.55 L275.46 107.37 L276.39 107.18 L277.33 106.99 L278.26 106.80 L279.19 106.60 L280.13 106.40 L281.06 106.20 L281.99 105.99 L282.92 105.77 L283.86 105.55 L284.79 105.33 L285.72 105.10 L286.65 104.87 L287.59 104.64 L288.52 104.40 L289.45 104.16 L290.38 103.91 L291.31 103.66 L292.25 103.41 L293.18 103.15 L294.11 102.88 L295.05 102.62 L295.98 102.34 L296.91 102.07 L297.84 101.79 L298.77 101.51 L299.71 101.22 L300.64 100.93 L301.57 100.63 L302.50 100.33 L303.44 100.03 L304.37 99.72 L305.30 99.41 L306.24 99.09 L307.17 98.77 L308.10 98.45 L309.03 98.12 L309.96 97.79 L310.90 97.45 L311.83 97.11 L312.76 96.76 L313.69 96.42 L314.63 96.06 L315.56 95.71 L316.49 95.35 L317.43 94.98 L318.36 94.61 L319.29 94.24 L320.22 93.86 L321.15 93.48 L322.09 93.09 L323.02 92.70 L323.95 92.31 L324.88 91.91 L325.82 91.51 L326.75 91.11 L327.68 90.70 L328.62 90.28 L329.55 89.86 L330.48 89.44 L331.41 89.01 L332.35 88.58 L333.28 88.15 L334.21 87.71 L335.14 87.27 L336.07 86.82 L337.01 86.37 L337.94 85.92 L338.87 85.46 L339.81 84.99 L340.74 84.53 L341.67 84.06 L342.60 83.58 L343.54 83.10 L344.47 82.62 L345.40 82.13 L346.33 81.64 L347.27 81.14 L348.20 80.64 L349.13 80.14 L350.06 79.63 L351.00 79.12 L351.93 78.60 L352.86 78.08 L353.79 77.56 L354.73 77.03 L355.66 76.50 L356.59 75.96 L357.52 75.42 L358.45 74.88 L359.39 74.33 L360.32 73.78 L361.25 73.22 L362.19 72.66 L363.12 72.09 L364.05 71.53 L364.98 70.95 L365.92 70.38 L366.85 69.79 L367.78 69.21 L368.71 68.62 L369.64 68.03 L370.58 67.43 L371.51 66.83 L372.44 66.22 L373.38 65.61 L374.31 65.00 L375.24 64.38 L376.17 63.76 L377.11 63.13 L378.04 62.50 L378.97 61.87 L379.90 61.23 L380.83 60.59 L381.77 59.94 L382.70 59.29 L383.63 58.63 L384.56 57.98 L385.50 57.31 L386.43 56.65 L387.36 55.97 L388.30 55.30 L389.23 54.62 L390.16 53.94 L391.09 53.25 L392.03 52.56 L392.96 51.86 L393.89 51.16 L394.82 50.46 L395.75 49.75 L396.69 49.04 L397.62 48.32 L398.55 47.60 L399.49 46.88 L400.42 46.15 L401.35 45.42 L402.28 44.68 L403.22 43.94 L404.15 43.20 L405.08 42.45 L406.01 41.70 L406.94 40.94 L407.88 40.18 L408.81 39.42 L409.74 38.65 L410.68 37.87 L411.61 37.10 L412.54 36.32 L413.47 35.53 L414.40 34.74 L415.34 33.95 L416.27 33.15 L417.20 32.35 L418.13 31.54 L419.07 30.73 L420.00 29.92"/><text class="mx-tick" x="233.50" y="234" text-anchor="middle">Input z</text></svg></div>
<div class="mx-metrics"><div><span>Slice MSE · |swept input| ≤ 1</span><strong class="mx-inside">0.0003769</strong></div><div><span>Slice MSE · |swept input| &gt; 1</span><strong class="mx-outside">0.01159</strong></div></div>
<div class="mx-formula"><div>Raw target: <code class="mx-truth">(((cos(x) × z))² × (y × x))</code></div><div>Raw candidate: <code class="mx-program">((y × (z)²) × (sin((x + x)) × cos((sin(x) × 1))))</code></div><div class="mx-small">Scaled odd projection: <span class="mx-scale">9.165081 / 4.676912</span> (target / candidate); h(x,y,z) = [p(x,y,z) − p(x,−y,z)] / 2.</div></div>
<div class="mx-note"><div class="mx-outcome rejected">Case 04 · Gate rejected</div><div class="mx-explain">The candidate substitutes a different polynomial–trigonometric interaction for the true x–z dependence. It improves the recorded mean OOD error but fails the independent relative gate. A gate rejection is not proof of an incorrect function.</div><p class="mx-small mx-recorded">Recorded full-network held-out OOD MSE: incumbent 10.911369; candidate 6.976758; oracle structure 0.372025.</p></div>
<figcaption><span class="figure-explanation">Live numerical evaluation of recorded expressions, not a replay of the original test set. The chart compares scaled odd components of branch A only. Slice MSE averages 201 points in the central interval and 200 outside it; the two fixed inputs stay in the training cube. Full-network MSE includes frozen branch B and is read from the committed report. No model inference is performed.</span><span class="figure-source"><a href="https://github.com/protimroy/function_space_programming/blob/research/cf05-hierarchical-synthesis/runs/cf05a-20261202T120247Z/cf05-results.json">Source: CF05a results</a> · <a href="https://github.com/protimroy/function_space_programming/tree/research/cf05-hierarchical-synthesis/runs/cf05a-20261202T120247Z">Candidate banks</a></span></figcaption></figure>
<script id="fsp-mechanism-explorer-js">
(function(){
"use strict";
const data=[{"id":"00","name":"00 · Equivalent structure","truth":"mul tanh abs sub half z add sub sub y x add one z mul mul x one x","scale":2.9799358565103917,"program":"mul y abs tanh sub z half","coef":2.980343563992889,"original":1.1176680432769102,"oracle":0.010845680550398848,"rank":0.010845680550398848,"accepted":true,"axis":2,"fixed":[0.75,0.75,0],"explain":"The odd projection cancels every term independent of y. The synthesized expression preserves the remaining y × tanh(|z − ½|) structure, with a separately fitted scalar."},{"id":"02","name":"02 · Equivalent after rescaling","truth":"abs add sub sq x x mul z mul add y y sq z","scale":3.651384416376711,"program":"abs add mul half mul x sub one x mul y mul z sq z","coef":-7.335474902674527,"original":9.428252566583813,"oracle":0.03685889863570287,"rank":0.03685889863570288,"accepted":true,"axis":1,"fixed":[0.6,0,1.2],"explain":"The candidate reverses the sign of the even term and halves the argument. Odd projection and scalar fitting recover the equivalent shape; the coefficients are not exactly identical to the teacher."},{"id":"04","name":"04 · Rejected approximation","truth":"mul sq mul cos x z mul y x","scale":9.165080932767099,"program":"mul mul y sq z mul sin add x x cos mul sin x one","coef":4.676911506367088,"original":10.911369402613838,"oracle":0.3720249170345959,"rank":6.976758154351864,"accepted":false,"axis":2,"fixed":[0.75,0.75,0],"explain":"The candidate substitutes a different polynomial–trigonometric interaction for the true x–z dependence. It improves the recorded mean OOD error but fails the independent relative gate. A gate rejection is not proof of an incorrect function."},{"id":"08","name":"08 · Cancellation of quadratic terms","truth":"sub sq sub add one half mul y z sq sub x mul z y","scale":0.7513584149713024,"program":"mul mul y z sub add one half x","coef":-1.5028317888095781,"original":3.0645314541869175,"oracle":0.007770925333195286,"rank":0.007770925333195287,"accepted":true,"axis":0,"fixed":[0,0.8,1.2],"explain":"Expanding the two squares cancels the shared quadratic term. Odd projection leaves 2yz(x − 1½). The compact candidate represents the same mechanism up to scalar."}];
function parse(s){const t=s.split(" ");let i=0;const u=["sin","cos","tanh","abs","sq"],b=["add","sub","mul"];function walk(){const op=t[i++];if(["x","y","z","one","half"].includes(op))return [op];if(u.includes(op))return [op,walk()];if(b.includes(op))return [op,walk(),walk()];throw Error("unknown op "+op)}const a=walk();if(i!==t.length)throw Error("trailing tokens");return a}
function calc(t,p){const [op,a,b]=t;if(op==="x")return p[0];if(op==="y")return p[1];if(op==="z")return p[2];if(op==="one")return 1;if(op==="half")return .5;const v=calc(a,p);if(op==="sin")return Math.sin(v);if(op==="cos")return Math.cos(v);if(op==="tanh")return Math.tanh(v);if(op==="abs")return Math.abs(v);if(op==="sq")return v*v;const w=calc(b,p);if(op==="add")return v+w;if(op==="sub")return v-w;if(op==="mul")return v*w;throw Error("invalid op")}
function odd(t,p,c){return c*(calc(t,p)-calc(t,[p[0],-p[1],p[2]]))/2}
function series(d,axis,fixed){const t=parse(d.truth),c=parse(d.program),out=[];for(let i=0;i<=400;i++){const x=-2+i*.01,p=fixed.slice();p[axis]=x;out.push({x,t:odd(t,p,d.scale),c:odd(c,p,d.coef)})}return out}
function metrics(s){let a=0,b=0,n=0,m=0;for(const p of s){let e=(p.t-p.c)**2;if(Math.abs(p.x)<=1+1e-9){a+=e;n++}else{b+=e;m++}}return {inside:a/n,outside:b/m,n,m}}
function expression(t){const [o,a,b]=t;if(o==="one")return "1";if(o==="half")return "½";if(!a)return o;if(o==="sq")return "("+expression(a)+")²";if(o==="abs")return "|"+expression(a)+"|";if(!b)return o+"("+expression(a)+")";return "("+expression(a)+({add:" + ",sub:" − ",mul:" × "}[o])+expression(b)+")"}
function svg(s,axis){const W=440,H=238,L=47,R=420,T=22,B=201;const lo=Math.min(0,...s.flatMap(p=>[p.t,p.c])),hi=Math.max(0,...s.flatMap(p=>[p.t,p.c]));const max=Math.max(1e-6,Math.abs(lo),Math.abs(hi))*1.08;const xx=v=>L+(v+2)/4*(R-L),yy=v=>T+(max-v)/(2*max)*(B-T);const f=n=>n.toFixed(2),line=k=>s.map((p,i)=>(i?"L":"M")+f(xx(p.x))+" "+f(yy(p[k]))).join(" ");const fmt=v=>Math.abs(v)>=100||Math.abs(v)<.01&&v!==0?v.toExponential(1):Number(v.toPrecision(3)).toString();return '<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="Scaled odd components of the target and candidate, plotted against '+["x","y","z"][axis]+'"><rect class="mx-domain" x="'+f(xx(-1))+'" y="'+T+'" width="'+f(xx(1)-xx(-1))+'" height="'+(B-T)+'"/>'+[-1,-.5,0,.5,1].map(q=>'<path class="mx-grid" d="M'+L+' '+f(yy(q*max))+'H'+R+'"/><text class="mx-tick" x="'+(L-7)+'" y="'+f(yy(q*max)+3)+'" text-anchor="end">'+fmt(q*max)+'</text>').join("")+[-2,-1,0,1,2].map(q=>'<path class="mx-grid" d="M'+f(xx(q))+' '+T+'V'+B+'"/><text class="mx-tick" x="'+f(xx(q))+'" y="'+(B+15)+'" text-anchor="middle">'+q+'</text>').join("")+'<text class="mx-tick" x="'+f(xx(0))+'" y="13" text-anchor="middle">training range along swept axis</text><path class="mx-target" d="'+line("t")+'"/><path class="mx-candidate" d="'+line("c")+'"/><text class="mx-tick" x="'+f(xx(0))+'" y="234" text-anchor="middle">Input '+["x","y","z"][axis]+'</text></svg>'}
function init(root){
 if(root.dataset.mxBound)return;
 const q=s=>root.querySelector(s),caseEl=q(".mx-case"),axisEl=q(".mx-axis"),labels=Array.from(root.querySelectorAll(".mx-fixed-label")),inputs=labels.map(l=>l.querySelector("input"));
 let d=data[2],axis=2,fixed=d.fixed.slice();
 // Clamp the initial fixed coordinates to the actual training cube.
 function loadControls(){
  const ids=[0,1,2].filter(i=>i!==axis);
  ids.forEach((k,j)=>{fixed[k]=Math.max(-1,Math.min(1,fixed[k])); labels[j].querySelector("span").textContent="Fixed "+["x","y","z"][k];inputs[j].value=fixed[k];labels[j].querySelector("output").textContent=Number(inputs[j].value).toFixed(2)});
 }
 function render(){
  const ids=[0,1,2].filter(i=>i!==axis);ids.forEach((k,j)=>{fixed[k]=Number(inputs[j].value);labels[j].querySelector("output").textContent=fixed[k].toFixed(2)});
  const s=series(d,axis,fixed),m=metrics(s);q(".mx-chart").innerHTML=svg(s,axis);
  q(".mx-inside").textContent=m.inside.toPrecision(4);q(".mx-outside").textContent=m.outside.toPrecision(4);
  q(".mx-truth").textContent=expression(parse(d.truth));q(".mx-program").textContent=expression(parse(d.program));q(".mx-scale").textContent=d.scale.toPrecision(7)+" / "+d.coef.toPrecision(7);
  const o=q(".mx-outcome");o.textContent="Case "+d.id+" · Gate "+(d.accepted?"accepted":"rejected");o.classList.toggle("rejected",!d.accepted);
  q(".mx-explain").textContent=d.explain;q(".mx-recorded").textContent="Recorded full-network held-out OOD MSE: incumbent "+d.original.toFixed(6)+"; candidate "+d.rank.toFixed(6)+"; oracle structure "+d.oracle.toFixed(6)+".";
 }
 caseEl.addEventListener("change",()=>{d=data[Number(caseEl.value)];axis=d.axis;fixed=d.fixed.slice();axisEl.value=axis;loadControls();render()});
 axisEl.addEventListener("change",()=>{axis=Number(axisEl.value);loadControls();render()});
 inputs.forEach(el=>el.addEventListener("input",render));
 loadControls();render();q(".mx-controls").hidden=false;root.dataset.mxBound="true";
}
function boot(){document.querySelectorAll(".fsp-mechanism").forEach(init)}
if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",boot,{once:true});else boot();
})();
</script>

### Interactive computational graph: two squares, one product

<style id="fsp-graph-css">
.site-reference #content .content .fsp-graph{margin:2.5rem 0;padding:1rem 0;border-block:1px solid var(--article-line);text-align:left;font-style:normal;color:var(--article-fg)}
.fsp-graph .gx-kicker{font-size:.72rem;font-weight:650;letter-spacing:.075em;color:var(--article-muted);margin-bottom:.3rem}
.fsp-graph .gx-title{font-size:clamp(1.1rem,2.3vw,1.5rem);font-weight:650;line-height:1.25;letter-spacing:-.025em;margin-bottom:.5rem}
.fsp-graph .gx-dek,.fsp-graph .gx-small{color:var(--article-muted);font-size:.83rem;line-height:1.5}
.fsp-graph .gx-steps{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:0;margin:1rem 0}
.fsp-graph .gx-steps[hidden],.fsp-graph .gx-inputs[hidden]{display:none}
.fsp-graph .gx-step{border:0;border-bottom:2px solid var(--article-line);background:transparent;color:var(--article-muted);font:inherit;font-size:.82rem;text-align:left;padding:.55rem .35rem;min-height:44px;cursor:pointer}
.fsp-graph .gx-step[aria-pressed=true]{border-color:var(--site-data-positive);color:var(--article-fg);font-weight:650}
.fsp-graph .gx-step b{display:block;font-size:.75rem;font-variant-numeric:tabular-nums}
.fsp-graph .gx-stage{font-weight:650;font-size:.95rem;margin:.75rem 0 .3rem}
.fsp-graph .gx-formula{font-size:clamp(.88rem,2vw,1.12rem);line-height:1.5;overflow-wrap:anywhere;font-family:inherit;color:var(--article-fg)}
.fsp-graph .gx-graph svg{width:100%;max-width:40rem;height:auto;display:block;margin:.8rem auto;font-family:inherit}
.fsp-graph .gx-edge{fill:none;stroke:var(--article-muted);stroke-width:.8;opacity:.7}
.fsp-graph .gx-arrow{fill:none;stroke:var(--article-muted);stroke-width:.8}
.fsp-graph .gx-node rect{fill:var(--article-panel);stroke:var(--article-line);stroke-width:.8}
.fsp-graph .gx-node.active rect{stroke:var(--site-data-positive);stroke-width:1.4}
.fsp-graph .gx-node.muted rect{stroke-dasharray:3 2}
.fsp-graph .gx-node .gx-op{fill:var(--article-fg);font-size:11px;font-weight:600}
.fsp-graph .gx-node.active .gx-op{fill:var(--site-data-positive)}
.fsp-graph .gx-node .gx-num{fill:var(--article-muted);font-size:10px;font-variant-numeric:tabular-nums}
.fsp-graph .gx-inputs{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:1rem;margin:1rem 0}
.fsp-graph .gx-inputs label{display:block;font-size:.85rem;font-weight:550}
.fsp-graph .gx-inputs output{float:right;font-variant-numeric:tabular-nums;color:var(--article-muted)}
.fsp-graph .gx-inputs input{display:block;width:100%;accent-color:var(--site-data-positive);margin:.35rem 0}
.fsp-graph .gx-metrics{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:.6rem;border-top:1px solid var(--article-line);padding-top:.8rem;margin:1rem 0}
.fsp-graph .gx-metrics span{display:block;font-size:.75rem;color:var(--article-muted);line-height:1.4}
.fsp-graph .gx-metrics strong{display:block;font-size:1.05rem;font-variant-numeric:tabular-nums}
.fsp-graph .gx-explain{font-size:.88rem;line-height:1.55;border-left:2px solid var(--site-data-positive);padding-left:.75rem}
.fsp-graph figcaption{text-align:left;font-style:normal}
@media(max-width:600px){.fsp-graph .gx-steps{grid-template-columns:repeat(2,minmax(0,1fr))}.fsp-graph .gx-inputs{grid-template-columns:1fr;gap:.4rem}.fsp-graph .gx-metrics{grid-template-columns:1fr 1fr}.fsp-graph .gx-node .gx-op{font-size:12px}.fsp-graph .gx-node .gx-num{font-size:11px}}
</style>
<figure class="scientific-figure fsp-graph" id="cf05a-computational-graph" aria-label="CF05a Case 08 computational graph derivation">
<div class="gx-kicker">CF05a / COMPUTATIONAL ANATOMY</div>
<div class="gx-title">Two squares, one product.</div>
<p class="gx-dek">Follow the algebra of a recovered mechanism, from the hidden teacher's expression to the compact program proposed by the frontier editor.</p>
<div class="gx-steps" hidden><button type="button" class="gx-step" data-step="0" aria-pressed="true"><b>01</b>Original</button><button type="button" class="gx-step" data-step="1" aria-pressed="false"><b>02</b>Expand</button><button type="button" class="gx-step" data-step="2" aria-pressed="false"><b>03</b>Project</button><button type="button" class="gx-step" data-step="3" aria-pressed="false"><b>04</b>Replace</button></div>
<div class="gx-stage">Original expression</div><div class="gx-formula">p = (1½ − yz)² − (x − yz)²</div>
<div class="gx-graph"><svg viewBox="0 0 480 320" role="img" aria-label="Original expression graph"><path class="gx-edge" d="M325 48 V59.5 H375 V71"/><path class="gx-arrow" d="M372 66 L375 71 L378 66"/><path class="gx-edge" d="M425 48 V59.5 H375 V71"/><path class="gx-arrow" d="M372 66 L375 71 L378 66"/><path class="gx-edge" d="M55 48 V92 H130 V136"/><path class="gx-arrow" d="M127 131 L130 136 L133 131"/><path class="gx-edge" d="M195 48 V92 H340 V136"/><path class="gx-arrow" d="M337 131 L340 136 L343 131"/><path class="gx-edge" d="M375 111 V123.5 H130 V136"/><path class="gx-arrow" d="M127 131 L130 136 L133 131"/><path class="gx-edge" d="M375 111 V123.5 H340 V136"/><path class="gx-arrow" d="M337 131 L340 136 L343 131"/><path class="gx-edge" d="M130 176 V188 H130 V200"/><path class="gx-arrow" d="M127 195 L130 200 L133 195"/><path class="gx-edge" d="M340 176 V188 H340 V200"/><path class="gx-arrow" d="M337 195 L340 200 L343 195"/><path class="gx-edge" d="M130 240 V253 H235 V266"/><path class="gx-arrow" d="M232 261 L235 266 L238 261"/><path class="gx-edge" d="M340 240 V253 H235 V266"/><path class="gx-arrow" d="M232 261 L235 266 L238 261"/><g class="gx-node normal"><rect x="12" y="8" width="86" height="40" rx="3"/><text class="gx-op" x="55" y="25" text-anchor="middle">1½</text><text class="gx-num" x="55" y="40" text-anchor="middle">1.5</text></g><g class="gx-node normal"><rect x="152" y="8" width="86" height="40" rx="3"/><text class="gx-op" x="195" y="25" text-anchor="middle">x</text><text class="gx-num" x="195" y="40" text-anchor="middle">0.5</text></g><g class="gx-node normal"><rect x="282" y="8" width="86" height="40" rx="3"/><text class="gx-op" x="325" y="25" text-anchor="middle">y</text><text class="gx-num" x="325" y="40" text-anchor="middle">0.75</text></g><g class="gx-node normal"><rect x="382" y="8" width="86" height="40" rx="3"/><text class="gx-op" x="425" y="25" text-anchor="middle">z</text><text class="gx-num" x="425" y="40" text-anchor="middle">1</text></g><g class="gx-node active"><rect x="332" y="71" width="86" height="40" rx="3"/><text class="gx-op" x="375" y="88" text-anchor="middle">y × z</text><text class="gx-num" x="375" y="103" text-anchor="middle">0.75</text></g><g class="gx-node normal"><rect x="87" y="136" width="86" height="40" rx="3"/><text class="gx-op" x="130" y="153" text-anchor="middle">1½ − u</text><text class="gx-num" x="130" y="168" text-anchor="middle">0.75</text></g><g class="gx-node normal"><rect x="297" y="136" width="86" height="40" rx="3"/><text class="gx-op" x="340" y="153" text-anchor="middle">x − u</text><text class="gx-num" x="340" y="168" text-anchor="middle">-0.25</text></g><g class="gx-node normal"><rect x="87" y="200" width="86" height="40" rx="3"/><text class="gx-op" x="130" y="217" text-anchor="middle">square</text><text class="gx-num" x="130" y="232" text-anchor="middle">0.563</text></g><g class="gx-node normal"><rect x="297" y="200" width="86" height="40" rx="3"/><text class="gx-op" x="340" y="217" text-anchor="middle">square</text><text class="gx-num" x="340" y="232" text-anchor="middle">0.063</text></g><g class="gx-node active"><rect x="178" y="266" width="114" height="40" rx="3"/><text class="gx-op" x="235" y="283" text-anchor="middle">subtract</text><text class="gx-num" x="235" y="298" text-anchor="middle">0.5</text></g></svg></div>
<div class="gx-inputs" hidden><label>x <output>0.50</output><input type="range" min="-2" max="2" step=".05" value="0.5"></label><label>y <output>0.75</output><input type="range" min="-2" max="2" step=".05" value="0.75"></label><label>z <output>1.00</output><input type="range" min="-2" max="2" step=".05" value="1"></label></div>
<p class="gx-explain">The hidden teacher contains two squares. Follow the shared product u = yz into both branches. This is the recorded generating expression, not the trained MLP graph.</p>
<div class="gx-metrics"><div><span>Scaled target A</span><strong class="gx-target">-1.127038</strong></div><div><span>Scaled candidate A</span><strong class="gx-candidate">-1.127124</strong></div><div><span>Absolute difference</span><strong class="gx-gap">8.62e-5</strong></div></div>
<details><summary>Complete algebra and recorded coefficients</summary><p>Let u = yz and a = 1½. The raw teacher is p = (a − u)² − (x − u)² = a² − x² + 2u(x − a). Odd projection yields h = 2u(x − a). The candidate q = u(a − x) = −h/2. The teacher scale is 0.7513584149713024; the exact matching candidate coefficient is -1.5027168299426048, while the recorded fitted coefficient is -1.5028317888095781. The small difference in scaled output is therefore expected.</p><p>Recorded full-network OOD MSE: incumbent 3.064531454; candidate and oracle structure 0.007770925 (equal to numerical precision). The oracle structure reference also fits its coefficient; it is not the exact scaled teacher.</p></details>
<figcaption><span class="figure-explanation">An analytical derivation of the recorded Case 08 expressions, not a replay of the LLM's private reasoning or an extracted neural activation graph. Node values are computed in the browser. The graph groups the shared product and shows intermediate algebraic forms; no new neural inference is performed.</span><span class="figure-source"><a href="https://github.com/protimroy/function_space_programming/blob/research/cf05-hierarchical-synthesis/runs/cf05a-20261202T120247Z/cf05-results.json">Source: CF05a report</a> · <a href="https://github.com/protimroy/function_space_programming/blob/research/cf05-hierarchical-synthesis/runs/cf05a-20261202T120247Z/case-08/cf05-monolithic.json">Recorded candidate and coefficient</a></span></figcaption></figure>
<script id="fsp-graph-js">
(function(){"use strict";
function calc(x,y,z){const a=1.5,u=y*z,p=(a-u)**2-(x-u)**2,m=(a+u)**2-(x+u)**2,h=(p-m)/2,c=u*(a-x);return {a,u,p,m,h,c,e:a*a-x*x,k:2*u*(x-a),target:0.7513584149713024*h,candidate:-1.5028317888095781*c}}
function graph(step,x,y,z){
 const v=calc(x,y,z), fmt=n=>Math.abs(n)<.0005?"0":Number(n.toFixed(3)).toString();
 const nodes=[],edges=[];
 const node=(id,cx,cy,label,value,kind="normal",w=86)=>{nodes.push({id,cx,cy,label,value,kind,w});return id};
 const edge=(a,b)=>edges.push([a,b]);
 const n=(id,cx,cy,label,value,kind,w)=>node(id,cx,cy,label,value,kind,w);
 if(step===0){
 n("a",55,28,"1½",v.a);n("x",195,28,"x",x);n("y",325,28,"y",y);n("z",425,28,"z",z);
 n("u",375,91,"y × z",v.u,"active");edge("y","u");edge("z","u");
 n("l",130,156,"1½ − u",v.a-v.u);n("r",340,156,"x − u",x-v.u);edge("a","l");edge("x","r");edge("u","l");edge("u","r");
 n("l2",130,220,"square",(v.a-v.u)**2);n("r2",340,220,"square",(x-v.u)**2);edge("l","l2");edge("r","r2");
 n("p",235,286,"subtract",v.p,"active",114);edge("l2","p");edge("r2","p");
 }else if(step===1){
 n("a",100,28,"1½",v.a);n("x",235,28,"x",x);n("u",370,28,"u = yz",v.u);
 n("e",110,114,"(1½)² − x²",v.e,"muted",126);edge("a","e");edge("x","e");
 n("k",350,114,"2u(x − 1½)",v.k,"active",138);edge("a","k");edge("x","k");edge("u","k");
 n("p",235,205,"even + odd",v.p,"normal",134);edge("e","p");edge("k","p");
 n("same",235,286,"p(x,y,z)",v.p,"active",134);edge("p","same");
 }else if(step===2){
 n("e",100,28,"even term",v.e,"muted",104);n("k",235,28,"odd term",v.k,"active",104);n("neg",370,28,"−odd term",-v.k,"active",104);
 n("p",125,120,"p(y) = E + K",v.p,"normal",142);n("m",345,120,"p(−y) = E − K",v.m,"normal",154);
 edge("e","p");edge("e","m");edge("k","p");edge("neg","m");
 n("diff",235,205,"subtract",v.p-v.m,"active",112);edge("p","diff");edge("m","diff");
 n("h",235,286,"divide by 2",v.h,"active",128);edge("diff","h");
 }else{
 n("y",75,28,"y",y);n("z",180,28,"z",z);n("a",300,28,"1½",v.a);n("x",405,28,"x",x);
 n("u",128,106,"y × z",v.u,"active");edge("y","u");edge("z","u");
 n("d",352,106,"1½ − x",v.a-x,"active",112);edge("a","d");edge("x","d");
 n("c",235,195,"multiply",v.c,"active",110);edge("u","c");edge("d","c");
 n("f",235,286,"× fitted scalar",v.candidate,"active",142);edge("c","f");
 }
 const by=Object.fromEntries(nodes.map(n=>[n.id,n]));
 return '<svg viewBox="0 0 480 320" role="img" aria-label="'+["Original expression graph","Expanded even and odd terms","Odd projection graph","Compact candidate graph"][step]+'">'+edges.map(([a,b])=>{const A=by[a],B=by[b],sy=A.cy+20,ey=B.cy-20,mid=(sy+ey)/2;return '<path class="gx-edge" d="M'+A.cx+' '+sy+' V'+mid+' H'+B.cx+' V'+ey+'"/><path class="gx-arrow" d="M'+(B.cx-3)+' '+(ey-5)+' L'+B.cx+' '+ey+' L'+(B.cx+3)+' '+(ey-5)+'"/>'}).join("")+nodes.map(N=>'<g class="gx-node '+N.kind+'"><rect x="'+(N.cx-N.w/2)+'" y="'+(N.cy-20)+'" width="'+N.w+'" height="40" rx="3"/><text class="gx-op" x="'+N.cx+'" y="'+(N.cy-3)+'" text-anchor="middle">'+N.label+'</text><text class="gx-num" x="'+N.cx+'" y="'+(N.cy+12)+'" text-anchor="middle">'+fmt(N.value)+'</text></g>').join("")+'</svg>';
}
const stages=[["Original expression","p = (1½ − yz)² − (x − yz)²","The hidden teacher contains two squares. Follow the shared product u = yz into both branches. This is the recorded generating expression, not the trained MLP graph."],["Expand and collect","p = [(1½)² − x²] + 2yz(x − 1½)","Both squares contain (yz)². Subtraction cancels that term. The remaining expression separates into an even term E and an odd term K in y."],["Project onto the odd component","h = [p(y) − p(−y)] / 2 = 2yz(x − 1½)","The even term is identical when y changes sign; subtraction eliminates it. The odd term reverses sign and is doubled before division by two."],["Replace with the compact program","q = yz(1½ − x) = −h/2","The recorded candidate has the same functional shape up to a factor of −½. The independently fitted coefficient absorbs the sign and scale; it differs slightly from the exact teacher-matching coefficient."]];
function init(root){if(root.dataset.gxBound)return;const q=s=>root.querySelector(s),buttons=Array.from(root.querySelectorAll(".gx-step")),inputs=Array.from(root.querySelectorAll(".gx-inputs input"));let step=0;
function render(){const values=inputs.map(el=>Number(el.value)),v=calc(...values);inputs.forEach((el,i)=>el.parentElement.querySelector("output").textContent=values[i].toFixed(2));buttons.forEach((b,i)=>b.setAttribute("aria-pressed",String(i===step)));q(".gx-stage").textContent=stages[step][0];q(".gx-formula").textContent=stages[step][1];q(".gx-explain").textContent=stages[step][2];q(".gx-graph").innerHTML=graph(step,...values);q(".gx-target").textContent=v.target.toFixed(6);q(".gx-candidate").textContent=v.candidate.toFixed(6);q(".gx-gap").textContent=Math.abs(v.target-v.candidate).toExponential(2);}
buttons.forEach(b=>b.addEventListener("click",()=>{step=Number(b.dataset.step);render()}));inputs.forEach(el=>el.addEventListener("input",render));render();q(".gx-steps").hidden=false;q(".gx-inputs").hidden=false;root.dataset.gxBound="true";}
function boot(){document.querySelectorAll(".fsp-graph").forEach(init)}if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",boot,{once:true});else boot();
})();
</script>

The hierarchical arm generated more valid proposals than the monolithic arm, yet its ungated OOD error was 45.04% higher. The LLM-seeded random subtree control matched verified performance with 75% fewer logical calls and approximately 77.68% fewer reported tokens. All five accepted computations were represented in the shared initial eight-proposal bank; the hierarchical variants in cases 00 and 02 are algebraically equivalent after accounting for the odd projection and scalar fit. Cases 00, 02 and 08 matched oracle-structure error to numerical precision. The other seven tasks fell back to the incumbent. The initial-bank replay was not part of CF05a; the subsequent CF05a-R audit below establishes identical selective deployment.

The lesson is that constrained global-score subtree refinement is not independently verified recursive synthesis. The next diagnostic should distinguish candidate-bank quality, ranking and acceptance using existing artifacts before purchasing more inference. The subsequent audit determines whether a fresh evidence-allocation experiment is justified. No further threshold tuning is justified by this result.

[CF05a frozen protocol and raw results](https://github.com/protimroy/function_space_programming/tree/research/cf05-hierarchical-synthesis/runs/cf05a-20261202T120247Z)

## CF05a-R: The missing computation was not always missing

CF05a-R replays the original twelve tasks with the candidate banks, scalar coefficients, gate inputs and held-out evaluations frozen. The first eight proposals alone reproduce the deployed mean OOD MSE of 2.390142 and ID MSE of 0.001364, with five accepted replacements and no harmful accepts. Every later prefix of the monolithic, hierarchical and seeded random banks produces the same deployed result. The eight-proposal strategy uses 36,324 reported tokens instead of 162,747 for monolithic refinement, a 77.68% reduction in generation tokens, not total training cost.

<figure class="scientific-figure fsp-editorial" id="cf05ar-regret" aria-labelledby="cf05ar-regret-title"><div class="fig-kicker">CF05a-R · ATTRIBUTION</div><div class="fig-head" id="cf05ar-regret-title">Better functions were already in the bank.</div><p class="fig-dek">Mean OOD MSE across 12 reused tasks. Each horizontal segment represents an additive loss gap, not a new measured deployment.</p><div style="display:flex;flex-wrap:wrap;gap:.4rem 1rem;font-size:.8rem;margin:.8rem 0"><span>■ Oracle floor</span><span style="color:var(--site-data-negative)">■ Gate exclusion</span><span style="color:var(--site-data-positive)">■ Selection regret</span></div><div style="margin:1rem 0"><div style="display:flex;justify-content:space-between;gap:1rem;font-size:.86rem;margin-bottom:.3rem"><strong>Initial eight proposals</strong><span style="font-variant-numeric:tabular-nums">2.390 deployed</span></div><div role="img" aria-label="Initial eight proposals: oracle floor 1.213, gate exclusion regret 0.295, selection regret 0.882" style="display:flex;height:1rem;background:var(--article-panel)"><span style="width:48.53942823999999%;background:var(--article-muted);opacity:.55"></span><span style="width:11.795625560000001%;background:var(--site-data-negative)"></span><span style="width:35.27063584%;background:var(--site-data-positive)"></span></div><div style="font-size:.75rem;color:var(--article-muted);margin-top:.3rem;font-variant-numeric:tabular-nums">Oracle 1.213 · Gate-constrained oracle 1.508</div></div><div style="margin:1rem 0"><div style="display:flex;justify-content:space-between;gap:1rem;font-size:.86rem;margin-bottom:.3rem"><strong>Monolithic · 32</strong><span style="font-variant-numeric:tabular-nums">2.390 deployed</span></div><div role="img" aria-label="Monolithic · 32: oracle floor 1.067, gate exclusion regret 0.435, selection regret 0.888" style="display:flex;height:1rem;background:var(--article-panel)"><span style="width:42.69608144%;background:var(--article-muted);opacity:.55"></span><span style="width:17.4049%;background:var(--site-data-negative)"></span><span style="width:35.504708199999996%;background:var(--site-data-positive)"></span></div><div style="font-size:.75rem;color:var(--article-muted);margin-top:.3rem;font-variant-numeric:tabular-nums">Oracle 1.067 · Gate-constrained oracle 1.503</div></div><div style="margin:1rem 0"><div style="display:flex;justify-content:space-between;gap:1rem;font-size:.86rem;margin-bottom:.3rem"><strong>Hierarchical · 32</strong><span style="font-variant-numeric:tabular-nums">2.390 deployed</span></div><div role="img" aria-label="Hierarchical · 32: oracle floor 1.021, gate exclusion regret 0.045, selection regret 1.324" style="display:flex;height:1rem;background:var(--article-panel)"><span style="width:40.8438206%;background:var(--article-muted);opacity:.55"></span><span style="width:1.80718936%;background:var(--site-data-negative)"></span><span style="width:52.95467964000001%;background:var(--site-data-positive)"></span></div><div style="font-size:.75rem;color:var(--article-muted);margin-top:.3rem;font-variant-numeric:tabular-nums">Oracle 1.021 · Gate-constrained oracle 1.066</div></div><div class="fig-note"><span class="fig-stat">74.94%</span> of the seed-bank regret is attributable to selection. Case 04 accounts for 94.63% of that selection regret.</div><figcaption><span class="figure-explanation">The oracle floor includes abstention. Gate exclusion and selection regrets sum to the difference between actual deployment and the test-informed floor. Neither oracle can be used as a prospective selection policy. OOD alone is not a matched-quality comparison.</span><span class="figure-source"><a href="https://github.com/protimroy/function_space_programming/blob/research/cf05a-selection-audit/runs/cf05a-r-20261203T231929Z/cf05a-r-results.json">Source: frozen-bank audit</a></span></figcaption></figure>

<div class="fsp-table-scroll" role="region" aria-label="CF05a-R oracle and deployment losses" tabindex="0"><table class="fsp-data-table"><thead><tr><th scope="col">Bank</th><th scope="col" class="fsp-number">Deployed</th><th scope="col" class="fsp-number">Gate oracle</th><th scope="col" class="fsp-number">Bank oracle</th><th scope="col" class="fsp-number">Selection regret</th><th scope="col" class="fsp-number">Gate exclusion</th></tr></thead><tbody><tr><td>Initial eight proposals</td><td class="fsp-number">2.390142</td><td class="fsp-number">1.508376</td><td class="fsp-number">1.213486</td><td class="fsp-number">0.881766</td><td class="fsp-number">0.294891</td></tr><tr><td>Monolithic · 32</td><td class="fsp-number">2.390142</td><td class="fsp-number">1.502525</td><td class="fsp-number">1.067402</td><td class="fsp-number">0.887618</td><td class="fsp-number">0.435123</td></tr><tr><td>Hierarchical · 32</td><td class="fsp-number">2.390142</td><td class="fsp-number">1.066275</td><td class="fsp-number">1.021096</td><td class="fsp-number">1.323867</td><td class="fsp-number">0.045180</td></tr></tbody></table></div>

Ten of twelve initial banks contain at least one test-improving function; seven contain a beneficial candidate that passes the existing gate, but only five actually deploy. In Case 04, the selected candidate has held-out MSE 7.061637 and fails the gate, while another initial proposal has MSE 0.897988 and passes. The incumbent scores 10.911369. Hierarchical refinement also produces a useful missed candidate in Case 11. The bottleneck is not exclusively generation: the ranking policy can discard good available computations.

These are retrospective test-informed bounds. The audit did not evaluate the larger conventional banks, and gate exclusion is not necessarily an error because OOD-only oracle choices ignore other quality constraints. The results are concentrated in a small number of reused cases; they do not establish a general selection advantage.

[Audit results](https://github.com/protimroy/function_space_programming/blob/research/cf05a-selection-audit/runs/cf05a-r-20261203T231929Z/cf05a-r-results.json)

### CF05b: Spend evidence on selection or acceptance?

CF05b is the final same-family synthetic selection experiment: twelve fresh tasks, one batch of eight attempted proposals, fixed coefficients, and at most 48 additional task observations per arm. Gate-only uses 32 OOD and 16 ID observations for acceptance. Random and disagreement-based selection use 16 disjoint OOD ranking observations, followed by 16 OOD and 16 ID acceptance observations. The existing gate thresholds remain fixed; smaller acceptance samples intentionally test allocation of a fixed supervision budget rather than pure ranking in isolation. Random-probe is the frozen primary comparison: require at least 10% lower mean OOD MSE, no more than 10% higher ID MSE, coverage at least equal to the baseline and 50%, and zero catastrophic accepts. Active selection is secondary. After this experiment, prioritize training efficiency on a small Transformer with computable and associative tasks, with learned, hand-authored, conventional and LLM-synthesized controls at matched quality.

[CF05b implementation](https://github.com/protimroy/function_space_programming/tree/research/cf05b-evidence-selection)

### CF05b results: End of the synthetic selection series

The final prospective selector experiment failed its frozen primary criteria. Random-probe selection was 2.71% worse than gate-only on mean OOD error, 5.08% worse on ID error, and accepted five of twelve replacements rather than the required six. No harmful or catastrophic accepted replacement was observed. The secondary disagreement-probe arm improved mean OOD error by 3.19% relative to gate-only, improving two paired cases and tying ten, but also missed the coverage requirement. There is no post hoc promotion of this arm.

<figure class="scientific-figure fsp-editorial" id="cf05b-final" aria-labelledby="cf05b-final-title"><div class="fig-kicker">CF05b · FIXED SUPERVISION BUDGET</div><div class="fig-head" id="cf05b-final-title">Better ranking does not guarantee better deployment.</div><p class="fig-dek">Mean held-out extrapolation MSE · 12 fresh tasks · lower is better</p><div class="fig-row "><span>Original network</span><span class="fig-track" aria-hidden="true"><i class="fig-bar" style="width:100.0000%"></i></span><span class="fig-value">10.838</span></div><div class="fig-row "><span>Continued AdamW</span><span class="fig-track" aria-hidden="true"><i class="fig-bar" style="width:94.4123%"></i></span><span class="fig-value">10.232</span></div><div class="fig-row accent"><span>Gate only</span><span class="fig-track" aria-hidden="true"><i class="fig-bar" style="width:67.9404%"></i></span><span class="fig-value">7.363</span></div><div class="fig-row accent"><span>Random probes · primary</span><span class="fig-track" aria-hidden="true"><i class="fig-bar" style="width:69.7824%"></i></span><span class="fig-value">7.563</span></div><div class="fig-row accent"><span>Disagreement probes</span><span class="fig-track" aria-hidden="true"><i class="fig-bar" style="width:65.7765%"></i></span><span class="fig-value">7.129</span></div><div class="fig-note">The primary random-probe arm is <strong>2.71% worse</strong> than gate-only after acceptance. All three policies improve extrapolation relative to continued AdamW, but in-domain error remains higher.</div><figcaption><span class="figure-explanation">Each selector uses 48 additional task observations; the probe arms trade 16 OOD gate labels for ranking labels. All share the same one-shot candidate bank. Disagreement probing is secondary.</span><span class="figure-source"><a href="https://github.com/protimroy/function_space_programming/blob/research/cf05b-evidence-selection/runs/cf05b-20261204T001730Z/cf05b-results.json">Source: committed CF05b results</a></span></figcaption></figure>

<div class="fsp-table-scroll" role="region" aria-label="CF05b final selection outcomes" tabindex="0"><table class="fsp-data-table"><thead><tr><th scope="col">Method</th><th scope="col" class="fsp-number">ID MSE</th><th scope="col" class="fsp-number">Deployed OOD</th><th scope="col" class="fsp-number">Ungated OOD</th><th scope="col" class="fsp-number">Accepted</th></tr></thead><tbody><tr><td>Original network</td><td class="fsp-number">0.005595</td><td class="fsp-number">10.837712</td><td class="fsp-number">—</td><td class="fsp-number">—</td></tr>
<tr><td>Continued AdamW</td><td class="fsp-number">0.001753</td><td class="fsp-number">10.232128</td><td class="fsp-number">—</td><td class="fsp-number">—</td></tr>
<tr><td>Gate only</td><td class="fsp-number">0.005677</td><td class="fsp-number">7.363187</td><td class="fsp-number">30.394152</td><td class="fsp-number">4/12</td></tr>
<tr><td>Random probes · primary</td><td class="fsp-number">0.005965</td><td class="fsp-number">7.562817</td><td class="fsp-number">18.980343</td><td class="fsp-number">5/12</td></tr>
<tr><td>Disagreement probes</td><td class="fsp-number">0.005539</td><td class="fsp-number">7.128668</td><td class="fsp-number">33.040779</td><td class="fsp-number">5/12</td></tr></tbody></table></div>

All three FSP configurations improve extrapolation relative to continued AdamW by 26.09–30.33%, but their mean in-domain MSE is 3.16–3.40 times higher. This is not matched predictive quality. The generation stage used 12 successful calls, 75 valid candidates out of 96 attempts, 37,018 reported tokens and 454.81 cumulative API seconds.

Random probing reduced ungated mean OOD error from 30.394152 to 18.980343, yet did not improve deployed performance. The disagreement arm's ungated mean was 33.040779, including a rejected Case 10 proposal with MSE 308.042819 against incumbent 14.423152. The existing gate is useful in all three arms; additional ranking evidence has not established a consistent deployed advantage under a fixed budget.

CF05b closes the synthetic selection investigation. Gate-only is the simplest default, not a proven universally superior selector. The study uses twelve same-family tasks, known circuit boundaries, privileged task labels and one generation/probe seed per task. The smaller gate sample is intentional but prevents isolating ranking effects from acceptance effects. No independent reproduction or power calculation was performed. The next research phase, CF06, must evaluate training efficiency on a Transformer with computable and associative subtasks, beginning with a hand-authored oracle control to establish attainable benefit, followed by conventional and LLM-synthesized functions. Compare at matched quality, including synthesis and verification expenditure. No training-cost savings have yet been demonstrated.

[CF05b raw results](https://github.com/protimroy/function_space_programming/blob/research/cf05b-evidence-selection/runs/cf05b-20261204T001730Z/cf05b-results.json)

## CF06a: Computing instead of learning computation

The next phase asks whether explicit computation can reduce a Transformer's learning burden. Each input contains a mode, context, two operands and a query. Lookup predicts a random context-specific permutation of the first operand; arithmetic predicts that same permutation of the modular sum. The injected function supplies only an index, never the answer or association table. All four arms use the same two-layer causal Transformer with 69,760 trainable parameters, paired initialization and training data. Raw-index and subtraction controls isolate the role of the correct computation from an extra feature channel.

<figure class="scientific-figure fsp-editorial" id="cf06a-crossings" aria-labelledby="cf06a-crossings-title"><div class="fig-kicker">CF06a · ORACLE COMPUTATION</div><div class="fig-head" id="cf06a-crossings-title">The arithmetic bottleneck disappears.</div><p class="fig-dek">Training steps at first joint development target crossing, or the censored training limit.</p><div style="margin:.8rem 0"><div style="display:flex;justify-content:space-between;font-size:.86rem;gap:1rem"><strong>Standard</strong><span>&gt;3,000 (censored)</span></div><div style="height:1rem;background:var(--article-panel);margin-top:.3rem"><span style="display:block;width:100%;height:100%;background:var(--article-muted);opacity:0.55"></span></div></div><div style="margin:.8rem 0"><div style="display:flex;justify-content:space-between;font-size:.86rem;gap:1rem"><strong>Raw index</strong><span>&gt;3,000 (censored)</span></div><div style="height:1rem;background:var(--article-panel);margin-top:.3rem"><span style="display:block;width:100%;height:100%;background:var(--article-muted);opacity:0.55"></span></div></div><div style="margin:.8rem 0"><div style="display:flex;justify-content:space-between;font-size:.86rem;gap:1rem"><strong>Wrong function</strong><span>&gt;3,000 (censored)</span></div><div style="height:1rem;background:var(--article-panel);margin-top:.3rem"><span style="display:block;width:100%;height:100%;background:var(--article-muted);opacity:0.55"></span></div></div><div style="margin:.8rem 0"><div style="display:flex;justify-content:space-between;font-size:.86rem;gap:1rem"><strong>Correct function</strong><span>200</span></div><div style="height:1rem;background:var(--article-panel);margin-top:.3rem"><span style="display:block;width:6.666666666666667%;height:100%;background:var(--site-data-positive);opacity:1"></span></div></div><figcaption><span class="figure-explanation">The correct-function arm crosses at step 200 in all five seeds; none of the fifteen control runs crosses by step 3,000. This is a censored step-budget separation, not a measured finite speedup at matched quality.</span><span class="figure-source"><a href="https://github.com/protimroy/function_space_programming/blob/research/cf06a-training-efficiency/runs/cf06a-20261204T041526Z/cf06a-results.json">Source: CF06a full run</a></span></figcaption></figure>

<div class="fsp-table-scroll" role="region" aria-label="CF06a held-out accuracy and target crossings" tabindex="0"><table class="fsp-data-table"><thead><tr><th scope="col">Arm</th><th scope="col" class="fsp-number">ID lookup</th><th scope="col" class="fsp-number">ID arithmetic</th><th scope="col" class="fsp-number">OOD lookup</th><th scope="col" class="fsp-number">OOD arithmetic</th><th scope="col" class="fsp-number">Target crossings</th></tr></thead><tbody><tr><td>Standard</td><td class="fsp-number">99.48%</td><td class="fsp-number">2.71%</td><td class="fsp-number">99.67%</td><td class="fsp-number">0.81%</td><td class="fsp-number">0/5</td></tr><tr><td>Raw index</td><td class="fsp-number">99.17%</td><td class="fsp-number">6.35%</td><td class="fsp-number">98.90%</td><td class="fsp-number">1.25%</td><td class="fsp-number">0/5</td></tr><tr><td>Wrong function</td><td class="fsp-number">98.85%</td><td class="fsp-number">7.29%</td><td class="fsp-number">99.34%</td><td class="fsp-number">1.54%</td><td class="fsp-number">0/5</td></tr><tr><td>Correct function</td><td class="fsp-number">100.00%</td><td class="fsp-number">100.00%</td><td class="fsp-number">100.00%</td><td class="fsp-number">100.00%</td><td class="fsp-number">5/5</td></tr></tbody></table></div>

All five correct-function runs reach the joint development criterion at 200 steps and achieve 100% accuracy on all four held-out strata (7,360 correct predictions across the five tasks). None of the fifteen controls reaches the target by 3,000 steps, including the ID-only joint target. Controls learn the lookup associations but fail to generalize arithmetic composition.

Per run, the exact arm consumes 25,600 training examples, 128,000 input tokens and an estimated 53.35 GFLOPs including development evaluation. Standard consumes 384,000 examples, 1.92 million tokens and 791.51 GFLOPs without reaching the target. Median setup/train/development wall time is 1.517 versus 19.990 seconds on an RTX 3080 using PyTorch 2.14.1+cu130. Median sampled board energy is approximately 93 versus 1,450 joules, but the exact runs have only two power samples each. These are observed expenditures at different achieved quality, not matched-quality savings. The dense proxy excludes several non-matrix operations and human design cost; board energy is not whole-system energy.

The formal efficiency gate fails because no paired control reaches target, so no finite matched-quality speedup is measured. The result demonstrates an attainable benefit of manually supplied computation on this task, not LLM discovery, natural-language pretraining, or a general inability of Transformers to learn modular arithmetic. The audit uses committed workstation artifacts, not independent replication.

[CF06a results](https://github.com/protimroy/function_space_programming/blob/research/cf06a-training-efficiency/runs/cf06a-20261204T041526Z/cf06a-results.json)

### CF06b: Blinded discovery versus deterministic synthesis

CF06b tests discovery rather than hand specification. Eight fresh hidden functions come from a finite 10,416-program modular grammar. A common set of 17 lookup anchors fixes the latent index convention, and 24 task-label observations support ranking. The selected candidate must pass all 32 independent verification observations before injection; otherwise fall back to the standard model. Random and LLM methods receive eight attempted proposals; deterministic enumeration searches the entire grammar. Compare verified held-out successes and measured discovery, verification and training time. This deliberately strong conventional control can falsify an LLM-specific advantage. The protocol requires at least seven successful verified LLM deployments, no fewer than enumeration, oracle-noninferior held-out quality and at least 20% lower median paired total observed wall time. No outcomes yet.

[CF06b frozen protocol](https://github.com/protimroy/function_space_programming/blob/research/cf06b-latent-synthesis/experiments/CF06B_PROTOCOL.md)

### CF06b results: Exact recovery without an economic advantage

CF06b recovers the hidden computational mechanism from anchored task labels rather than receiving the generating expression. The oracle, enumeration and LLM arms recover all eight functions with exact agreement on all 289 operand pairs per case. Their selected canonical programs and downstream predictive metrics agree in every case, with joint development crossing at 200 steps in every successful run. The random arm rejects all eight banks and falls back to the standard Transformer, which never reaches the joint target by 3,000 steps.

<figure class="scientific-figure fsp-editorial" id="cf06b-cost" aria-labelledby="cf06b-cost-title"><div class="fig-kicker">CF06b · SYNTHESIS COST</div><div class="fig-head" id="cf06b-cost-title">Identical functions. Unequal discovery costs.</div><p class="fig-dek">Median observed discovery + verification + training/development wall time, in seconds. Only successful arms are compared here.</p><div style="margin:.8rem 0"><div style="display:flex;justify-content:space-between;gap:1rem;font-size:.86rem"><strong>Oracle</strong><span>1.906 s</span></div><div style="height:1rem;background:var(--article-panel);margin-top:.3rem"><span style="display:block;width:10.587944444444444%;height:100%;background:var(--site-data-positive)"></span></div></div><div style="margin:.8rem 0"><div style="display:flex;justify-content:space-between;gap:1rem;font-size:.86rem"><strong>Enumeration</strong><span>1.883 s</span></div><div style="height:1rem;background:var(--article-panel);margin-top:.3rem"><span style="display:block;width:10.459166666666667%;height:100%;background:var(--site-data-positive)"></span></div></div><div style="margin:.8rem 0"><div style="display:flex;justify-content:space-between;gap:1rem;font-size:.86rem"><strong>LLM</strong><span>17.564 s</span></div><div style="height:1rem;background:var(--article-panel);margin-top:.3rem"><span style="display:block;width:97.5793888888889%;height:100%;background:var(--site-data-negative)"></span></div></div><div class="fig-note"><span class="fig-stat">8.51×</span> median paired LLM/enumeration wall-time ratio. Both recover all eight functions exactly.</div><figcaption><span class="figure-explanation">The oracle excludes human design cost. The median paired ratio differs from the ratio of marginal medians. Provider-side computation and energy are unknown.</span><span class="figure-source"><a href="https://github.com/protimroy/function_space_programming/blob/research/cf06b-latent-synthesis/runs/cf06b-20261204T045238Z/cf06b-results.json">Source: CF06b full run</a></span></figcaption></figure>

<div class="fsp-table-scroll" role="region" aria-label="CF06b recovery and training outcomes" tabindex="0"><table class="fsp-data-table"><thead><tr><th scope="col">Arm</th><th scope="col" class="fsp-number">Successful tasks</th><th scope="col" class="fsp-number">ID arithmetic</th><th scope="col" class="fsp-number">OOD arithmetic</th><th scope="col" class="fsp-number">Median total s</th></tr></thead><tbody><tr><td>Standard</td><td class="fsp-number">0/8</td><td class="fsp-number">39.32%</td><td class="fsp-number">24.36%</td><td class="fsp-number">23.693 *</td></tr><tr><td>Random</td><td class="fsp-number">0/8</td><td class="fsp-number">39.32%</td><td class="fsp-number">24.36%</td><td class="fsp-number">24.290 *</td></tr><tr><td>Oracle</td><td class="fsp-number">8/8</td><td class="fsp-number">100.00%</td><td class="fsp-number">99.84%</td><td class="fsp-number">1.906</td></tr><tr><td>Enumeration</td><td class="fsp-number">8/8</td><td class="fsp-number">100.00%</td><td class="fsp-number">99.84%</td><td class="fsp-number">1.883</td></tr><tr><td>LLM</td><td class="fsp-number">8/8</td><td class="fsp-number">100.00%</td><td class="fsp-number">99.84%</td><td class="fsp-number">17.564</td></tr></tbody></table></div>

The primary decision is FAIL on economic advantage. The three quality and coverage requirements pass, but the median paired LLM/enumeration elapsed-time ratio is 8.511, not at most 0.8. The LLM's first proposal fits all 24 observations in every case; its selected program is correct throughout the full domain. Across eight successful API calls, 34 of 64 attempted slots are valid distinct canonical programs, with 7,230 reported tokens and 115.824 cumulative API seconds. Median discovery time is 15.639 seconds for the LLM versus 0.01896 seconds for enumeration; the median paired discovery ratio is 789.675. API retry failures are not included in recorded successful-call costs.

The structural explanation is that lookup anchors invert the latent permutation and expose equations linear in the eight coefficients over the finite field GF(17). Even exhaustive enumeration is cheap. Modular elimination with constrained nullspace or support search is a stronger potential conventional solver; min(a,b)+max(a,b)=a+b creates a known basis dependency. This solver was not tested in CF06b. There is no reason to optimize frontier inference further for this grammar.

The result supports automatically synthesized functional injection, not an LLM-specific advantage. The known grammar and intermediate interface, structured lookup anchors, eight cases and single generation per case restrict the claim. Standard and random rows marked * are censored at the training cap, not matched-quality timing comparisons. Provider FLOPs and energy are unavailable, and the results have not been independently reproduced. Next: CF06c should establish an attainable learned baseline under equal intermediate supervision, then measure matched-quality resource costs. Future LLM discovery must address unknown functional structure rather than known-basis coefficient recovery.

[CF06b results](https://github.com/protimroy/function_space_programming/blob/research/cf06b-latent-synthesis/runs/cf06b-20261204T045238Z/cf06b-results.json)

## What the evidence establishes

The finite sparse experiments found no LLM-specific advantage. The nested-program experiments demonstrate that a frontier editor can propose algebraically equivalent mechanisms within a specified grammar and can achieve strong in-domain candidate efficiency on four tasks. They do not establish benefit from causal traces, reliable extrapolation, compute savings, automatic circuit localization or replacement of general-purpose pretraining.

CF04d provides prospective evidence that an incumbent-relative gate can preserve useful replacements under additional task supervision. Competitive total cost and transfer beyond this synthetic family remain unresolved.

[Research repository](https://github.com/protimroy/function_space_programming) · [Research thread](/pro-log/function-space-programming-thread/)

*Evidence note: the report was assembled from committed workstation artifacts and their recorded evaluation outputs, not independent reruns. CF04a–c are retrospective; CF04d uses twelve fresh tasks. The CF04c chart is derived from the committed result JSON.*
