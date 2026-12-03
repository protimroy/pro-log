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

The hierarchical arm generated more valid proposals than the monolithic arm, yet its ungated OOD error was 45.04% higher. The LLM-seeded random subtree control matched verified performance with 75% fewer logical calls and approximately 77.68% fewer reported tokens. All five accepted computations were represented in the shared initial eight-proposal bank; the hierarchical variants in cases 00 and 02 are algebraically equivalent after accounting for the odd projection and scalar fit. Cases 00, 02 and 08 matched oracle-structure error to numerical precision. The other seven tasks fell back to the incumbent. A seed-only gate replay was not run, so the initial bank alone cannot yet be claimed to achieve identical selective deployment.

The lesson is that constrained global-score subtree refinement is not independently verified recursive synthesis. The next diagnostic should distinguish candidate-bank quality, ranking and acceptance using existing artifacts before purchasing more inference. A future CF05b should test identifiable local computational evidence with equal evidence access for flat and decomposed editors, plus deterministic composition controls, on fresh tasks. No further threshold tuning is justified by this result.

[CF05a frozen protocol and raw results](https://github.com/protimroy/function_space_programming/tree/research/cf05-hierarchical-synthesis/runs/cf05a-20261202T120247Z)

## What the evidence establishes

The finite sparse experiments found no LLM-specific advantage. The nested-program experiments demonstrate that a frontier editor can propose algebraically equivalent mechanisms within a specified grammar and can achieve strong in-domain candidate efficiency on four tasks. They do not establish benefit from causal traces, reliable extrapolation, compute savings, automatic circuit localization or replacement of general-purpose pretraining.

CF04d provides prospective evidence that an incumbent-relative gate can preserve useful replacements under additional task supervision. Competitive total cost and transfer beyond this synthetic family remain unresolved.

[Research repository](https://github.com/protimroy/function_space_programming) · [Research thread](/pro-log/function-space-programming-thread/)

*Evidence note: the report was assembled from committed workstation artifacts and their recorded evaluation outputs, not independent reruns. CF04a–c are retrospective; CF04d uses twelve fresh tasks. The CF04c chart is derived from the committed result JSON.*
