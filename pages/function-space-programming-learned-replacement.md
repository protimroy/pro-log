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

Phase II v3 completed (run b181-structure-v3-20261201T065900Z). All 9 contexts validated on first attempt, 288/288 proposals structurally valid. Mean second-development-partition CE: baseline .113934, real .113522, shuffled .117934, blind .113823, random .113239, gradient-ranked .112854, exhaustive .114052. Real beats blind and shuffled on all 3 seeds, but loses to gradient-ranked on all 3 and random on mean. Real improves baseline 2/3 seeds; candidate hit rates (any positive CE delta) real 21/96, shuffled 11/96, blind 15/96, random 30/96, gradient 44/96. Mean real generation 21.965s vs gradient search .412s (not end-to-end matched timing). No optimization advantage, no fresh confirmation; diagnostic utility suggestive, not established. Next proposed: predictive FSP on fixed finite candidate bank, compare diagnostic-informed predictions to analytical/gradient and random rankings; evaluate precision/recall and top-k regret on fresh partitions. Raw: https://github.com/protimroy/function_space_programming/blob/research/b-181-learned-function-replacement/runs/b181-structure-v3-20261201T065900Z/results.json
