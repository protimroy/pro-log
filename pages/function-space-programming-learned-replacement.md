---
slug: /function-space-programming-learned-replacement
title: "Beyond Weight Editing: Learned Function Replacement"
description: "A controlled test of executable function replacement in trained networks."
canonical_url: "https://www.protimroy.com/pro-log/function-space-programming-learned-replacement/"
allow_html: true
options_toc: true
template: article.html
---

Research protocol · November 30, 2026

The earlier [partial negative result](/pro-log/function-space-programming-conclusion/) remains intact. **Does an LLM's understanding of learned neural computation allow it to find better functions than conventional optimization and random search?**

## Hypothesis

A trained neuron computes f(x) = activation(w·x+b). Weight editing modifies its parameters; function replacement can alter the computational form while preserving the interface. The relevant endpoint is network-level held-out loss, not isolated neuron fidelity.

## Protocol

B-181 begins with a frozen MNIST MLP. The pilot compares assistant-authored activation replacements, random weight edits and random nonlinear functions, using equal candidate counts and development-only selection. It does not establish an LLM-specific advantage: independent editor generations, LLM weight editing, gradient controls and matched complexity remain required. The full protocol will report paired seeds, loss, accuracy, latency and compute, including editor costs.

## Status

Phase I completed: mean test cross-entropy was 0.101300 (baseline), 0.100768 (authored), 0.101008 (random weights), and 0.100142 (random functions). Authored replacements improved all three seeds but lost to random function search on all three. This is not evidence of an LLM-specific advantage. The pilot is not self-FSP. Progress to pretrained language models and recursive self-editing is contingent on evidence.

[Research code](https://github.com/protimroy/function_space_programming/tree/research/b-181-learned-function-replacement) · [Research thread](/pro-log/function-space-programming-thread/)

## Phase II — Structural synthesis

Central question: Does an LLM's understanding of learned neural computation allow it to find better functions than conventional optimization and random search? Phase II structure pilot cf10f7f: reuse three checkpoints; 8 neurons per seed, 4 proposals each; bounded two-operation residual grammar over 10 basis functions. Real, shuffled, blind independent Ollama contexts; random, gradient-ranked + projected Adam, exhaustive 45-pair + Adam. Select on editor split, inspect second development partition; both exploratory due to Phase I reuse. Report tokens, gradient steps, wall time, loss and accuracy. No fresh confirmation or claim of local-minimum escape. Full WSP and unrestricted synthesis remain future work.

[Implementation](https://github.com/protimroy/function_space_programming/blob/research/b-181-learned-function-replacement/experiments/b181_structure.py)

## Phase II — Exploratory result

Phase II v3 completed (run b181-structure-v3-20261201T065900Z). All 9 contexts validated on first attempt, 288/288 proposals structurally valid. Mean second-development-partition CE: baseline .113934, real .113522, shuffled .117934, blind .113823, random .113239, gradient-ranked .112854, exhaustive .114052. Real beats blind on 2/3 seeds and shuffled on all 3 seeds, but loses to gradient-ranked on all 3 and random on mean. Real improves baseline 2/3 seeds; candidate hit rates (any positive CE delta) real 21/96, shuffled 11/96, blind 15/96, random 30/96, gradient 44/96. Mean real generation 21.965s vs gradient search .412s (not end-to-end matched timing). No optimization advantage, no fresh confirmation; diagnostic utility suggestive, not established. Next proposed: predictive FSP on fixed finite candidate bank, compare diagnostic-informed predictions to analytical/gradient and random rankings; evaluate precision/recall and top-k regret on fresh partitions. Raw: https://github.com/protimroy/function_space_programming/blob/research/b-181-learned-function-replacement/runs/b181-structure-v3-20261201T065900Z/results.json

## CF01 — Blind circuit synthesis

CF01 blind circuit synthesis completed: 4 hidden tasks, 12/12 first-attempt valid editor contexts, 48 valid proposals; none contained exact support (0/48). Mean in-domain / extrapolation MSE: original .000820195 / 4.922530; continued Adam .000220067 / 4.112838; random .121148438 / 15.322676; exhaustive 2.276e-14 / 1.956e-12 (4/4 exact support); trace symbolic .000173800 / .798356 (2/4 exact); IO-only LLM .018272438 / 7.213961; trace LLM .085338276 / 18.994479; shuffled LLM .044701462 / 13.779844. Trace LLM worse than IO-only in 4/4 cases; no LLM-specific advantage. Trace-symbolic is an 80.6% extrapolation MSE reduction vs continued Adam. This benchmark has known circuit boundaries, a planted four-term grammar, and a cheap exhaustive baseline; not evidence against all LLM editors or larger program spaces. Raw: https://github.com/protimroy/function_space_programming/blob/research/cf01-blind-circuit-synthesis/runs/cf01-blind-20261201T081420Z/results.json. Correction to B-181 v3: real diagnostics beat shuffled on 3/3, blind on 2/3, not 3/3.

## CF02 — Tool-assisted circuit optimization (protocol)

CF02 tool-assisted circuit optimization: test whether adaptive LLM orchestration adds value over identical deterministic tools. Fresh CF01-format planted tasks; IO/real trace/shuffled trace modes, two distinct analysis queries per context (marginal, conditional, stability, trace_fit where available), four final structures, common least-squares fit and selection. Controls: fixed tools + rank fusion, replay LLM-selected tools + deterministic fusion, direct no-tool LLM, random, exhaustive, continued Adam. Record raw requests/responses and token/time costs; no evaluator-only files read by generation. Calibration only: known boundaries, 2025 enumerable structures, tool ranking cost not equivalent to inference; not a general optimization claim. Implementation f4b58fa, runtime verification pending. https://github.com/protimroy/function_space_programming/tree/research/cf02-tool-assisted-circuit-optimization

## CF02 — Results

CF02 completed on four fresh tasks (run cf02-tools-20261201T083502Z). Mean extrapolation MSE: exhaustive, fixed and replay controls 2.1885e-12 (4/4 exact); tool-assisted LLM .721477 (2/4 exact), continued Adam 11.224356, original 13.287415, direct IO 18.537483, direct trace 22.581855, direct shuffled 20.693702, random 25.474329. Tool-assisted in-domain MSE .00283864 vs continued Adam .000308685. LLM selected marginal then conditional in all 12 contexts, never trace_fit; IO/trace/shuffled have identical winning structures and scores, so no actual circuit-trace contrast in agent arms. Deterministic replay recovers all mechanisms using the same tool output; inspected IO proposal banks omit true support in failed cases 00/03 even though conditional lists rank both correct pairs first. S1/S2 pass; S3 untested in agent behavior; S4/S5/S6 fail. No LLM-specific advantage. Calibration benchmark saturated; recommend stop expanding this grammar, use harder compositional out-of-grammar tasks with meaningful partial causal evidence, frontier editor and matched controls only after preregistration. Raw: https://github.com/protimroy/function_space_programming/blob/research/cf02-tool-assisted-circuit-optimization/runs/cf02-tools-20261201T083502Z/cf02-results.json

## CF03 — Compositional circuit synthesis (protocol)

CF03 compositional circuit synthesis: fresh hidden nested expressions, 25-node/depth-5 prefix grammar, nonlinear teacher filters, trained two-branch target network; replace A with B frozen. Partial causal evidence: 16 learned ablation effects, no full weights or hidden activations. IO/trace/shuffled conditions; 32 attempted slots per policy/case/mode, invalid/duplicate attempts count, four batches of eight, scalar least-squares fitting, development selection, independent in-domain/extrapolation and circuit/patch MSE. Random, symbolic beam and evolutionary controls; continued A-only AdamW and oracle structure reference. Local Ollama and configurable chat-completions API provider. No API calls or runtime tests performed yet; limited beam/evolution controls are not comprehensive symbolic-regression baselines, 4 tasks exploratory, known circuit boundary and teacher grammar. Commit 8b85982. https://github.com/protimroy/function_space_programming/tree/research/cf03-compositional-circuits

## CF03 — Results

CF03 run cf03-20261201T084828Z evaluated: 4 tasks, 32 attempted slots per context. Frontier gpt-6.2-astra (compatible provider) valid slots 205/384; local qwen3.5:9b 68/384. Frontier IO/trace/shuffled mean ID MSE .002146/.004674/.002544; OOD 469.492647/444.131242/401.655553. Continued Adam .000996 ID, 9.994427 OOD; original 10.128372 OOD; beam-trace 11.778783, random 14.279797, evolution-trace 15.316551, local-trace 16.151705, oracle .081215. Frontier beats Adam on cases 00–02 in all modes; catastrophic case03 OOD 1875.717/1774.668/1603.580. True antisymmetrized case03 is cos(.5+x²+z²)*sin(yz) times scale; editor substitutes polynomial interactions and fails under distribution shift. Case01 frontier recovers algebraically equivalent abs(y+z*cos(x)) in all modes (oracle-identical output MSE .017207; circuit MSE 1.243e-6). Case02 trace/shuffled near oracle; no causal evidence advantage established. ID frontier IO beats random ~267x at equal attempted slots, not equal compute; no overall OOD or cost advantage. Local-trace case02 fallback to original due to zero valid candidates. 4 synthetic cases, known boundary, restricted grammar, weak 32-slot conventional controls, no independent reproduction. CF04 recommendation: blind fresh tasks, bounded/stability-aware program selection and independent stress probes; stronger budget sweeps and validity-preserving representation; do not select by observed test outcomes. Raw https://github.com/protimroy/function_space_programming/blob/research/cf03-compositional-circuits/runs/cf03-20261201T084828Z/cf03-results-local-frontier.json

## CF04a/b — Retrospective verification and search-budget audit

CF04a/b retrospective CF03 candidate audit and conventional search-budget sweeps. Fixed illustrative property screens: relative dev MSE <= .1, sampled amplitude <= 8 times dev residual RMS, sampled gradient norm <=20 times RMS, conservative real-arithmetic interval amplitude <=16 times RMS on [-2,2]^3; complexity penalty .001 per simplified node. Compare original dev selection, complexity, screening with dev fallback, screening with abstention retaining original circuit. Unlabeled stress points, no private files during selection; hash manifest frozen before evaluation. Sweep random, beam, evolution, tournament GP at 32/128/512/1024 slots; configurable independent search seeds. All candidate banks get same screening. No new API calls/retraining. Retrospective thresholds not calibrated for confirmation; interval arithmetic not outward-rounded certified; sampled derivatives not global bounds; no proof of target equivalence; fresh CF04c/d still needed. Runtime testing pending. Implementation 2df6d00. https://github.com/protimroy/function_space_programming/tree/research/cf04-verified-synthesis
