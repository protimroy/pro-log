# Does Recurrent Depth Improve Language Models?

Canonical URL: https://www.protimroy.com/pro-log/nano-looped-transformer/experiments/

Part II of the Nano-Looped Transformer thread · December 3, 2026

A reproducible experimental study of tied depth: from GPU verification and language-model controls to exact retrieval and computational composition.

[Building a Looped Transformer from Scratch](https://www.protimroy.com/pro-log/nano-looped-transformer/) · [Does Recurrent Depth Improve Language Models?](https://www.protimroy.com/pro-log/nano-looped-transformer/experiments/) · [Inside the Loop: Credit Assignment and Computational Dynamics](https://www.protimroy.com/pro-log/nano-looped-transformer/mechanisms/)

## 1. Establish what is being compared

The question is not whether weight sharing is possible: it is whether spending computation on repeated applications of the same learned transformation produces better generalization than using fewer operations or independent weights. A tied core is simultaneously a smaller parameter store and a deeper computational program. Those are different axes, and an experiment must preserve the distinction.

`H₀ = E(x) + P; Hₖ₊₁ = Fθ(Hₖ); z = Wᵀ LayerNorm(Hₖ).`

Nano uses a 256-byte embedding, learned positional embeddings, pre-normalized causal multihead self-attention, two residual paths, a 4d GELU feed-forward expansion, a final LayerNorm and tied output embeddings. Each unique block contains 12d² matrix weights and 4d normalization parameters. For context T, width d, L unique blocks and K repetitions, P=(256+T)d+L(12d²+4d)+2d. The count is exact for this implementation; bias-free projections matter. The approximate forward arithmetic per sequence is LK(24Td²+4T²d)+2T·256d, counting a multiply-add as two FLOPs. Attention is counted densely; backward, optimizer, and other overhead are omitted.

**Architecture and compute calculator** — Analytical sandbox. Change width, context, unique blocks, and repetitions. Compare parameter-matched and depth-matched models. This formula is not a GPU timing prediction. Available interactively in HTML.

| Arm | Unique blocks × repetitions | Unique parameters (T=128) | Approx. forward FLOPs/sequence |
| --- | --- | --- | --- |
| Shallow | 1 × 1 | 246,528 | 67,108,864 |
| Looped | 1 × 4 | 246,528 | 243,269,632 |
| Untied | 4 × 1 | 837,888 | 243,269,632 |

The shallow comparison matches parameter count but not computation. The untied comparison matches approximate dense forward computation but not parameter count. Neither comparison is universally fair: a scientific claim must state its resource constraint. We did not independently optimize each architecture's learning rate, and equal training steps do not establish equal optimized performance.

**Check your understanding:** Why is the untied model not a parameter-matched control?

**Answer:** Four independent blocks store four sets of block weights. Tied and untied models apply four blocks but have different unique parameter counts and potentially different optimization dynamics.

## 2. R00 — Verify before measuring

The first experiment is a software and numerical verification gate, not a benchmark. An explicitly copied unroll must reproduce the tied forward outputs; its virtual gradients must sum to the shared gradient. Earlier token states must not depend on changed future tokens. Count parameters independently, test in CPU FP64, then smoke-test the real GPU pipeline.

| Check | Observed result |
| --- | --- |
| CPU d32 / K2 | CE 5.537 → 5.5164 |
| GPU d128 / K4 / 10 steps | 8.0605 → 6.7731 BPB |
| GPU peak allocated | 40.916 MiB |
| Virtual-gradient reconstruction | Maximum absolute error 5.55×10⁻¹⁷ |
| GPU / framework | RTX 3080; PyTorch 2.12.0+cu130 |

The Tiny Shakespeare source contains 1,115,394 bytes. The contiguous train/validation/test partition contains 892,315 / 111,539 / 111,540 bytes. The training and evaluation sampling never crosses split boundaries; report sampled validation rather than silently labeling it test performance. R00 measured 10,240 training target bytes; the first step dominated its 7.53 seconds, so it is not a throughput comparison. At d32, random synthetic shared-depth gradients already exhibit nonuniform credit: coherence 0.8380, tail-one relative error 0.8947. The fact that this happens before training matters for interpreting later mechanistic measurements.

```
cd ~/Documents/nano-looped-transformers
# Use the existing uv/PyTorch environment; select the actual GPU index.
CUDA_VISIBLE_DEVICES=0 uv run --active --no-sync bash scripts/run_r00.sh R00-local-02
uv run --active --no-sync python scripts/stage_results.py R00-local-02
# Inspect staged manifests, metrics, exit code and logs before committing.
```

Runners reject an existing result directory and require a clean tracked tree. Reproducing an old run should use its immutable source commit and prerequisites rather than overwriting published results. Check the exact configuration and data hashes; the current master may contain later protocols. Model weights and datasets stay local. A clean exit is necessary but not a scientific pass.

**Immutable evidence:** [R00](https://github.com/protimroy/nano-looped-transformers/tree/1fbf4b29e58acd1fbf4f0c9cffc7cc789674768d/results/R00-local-01)

## 3. R01 and R02 — The language-model evidence

R01 is the pilot: seed 7, width/context 128, four heads, batch eight, AdamW learning rate 3×10⁻⁴, 1,000 steps and 1,024,000 target bytes for each arm. Bits per byte (BPB) = mean cross-entropy in nats / ln 2. On byte-level prediction this permits direct comparison at identical tokenization. It is not perplexity, which equals exp(cross-entropy).

| Run | Shallow BPB | Tied BPB | Untied BPB |
| --- | --- | --- | --- |
| R01 · seed 7 | 3.41209 | 3.41798 | 3.25046 |
| R02 · seed 13 | 3.43489 | 3.40391 | 3.28003 |
| R02 · seed 23 | 3.38541 | 3.40961 | 3.23726 |
| R02 · seed 37 | 3.41498 | 3.39227 | 3.22893 |
| R02 mean | 3.41176 | 3.40193 | 3.24874 |
| R02 sample SD | 0.02489 | 0.00884 | 0.02742 |

**Measured comparison explorer** — Measured R02. Select a seed or resource metric. Timing and memory are recorded training metrics, not predicted FLOPs. Available interactively in HTML.

R02 preregistered the same recipe across fresh seeds 13, 23 and 37. Tied minus shallow mean paired difference is −0.00983 BPB (SD 0.02976); two wins, one loss. Tied minus untied is +0.15319 BPB (SD 0.02578), about 4.72% worse than the untied mean. Tying saves 70.58% of unique parameters relative to the untied baseline but only modest peak memory in this tiny run. Mean training-only times 7.37 / 14.38 / 15.16 s and peak allocation 27.32 / 40.92 / 48.81 MiB; exclude validation and checkpoint overhead. These descriptive three-seed results cannot establish statistical equivalence, general architectural superiority or scaling laws.

The trade-off is instructive: repeating a small block does not guarantee a large improvement over shallow computation, and the larger untied model can use depth more effectively under this recipe. Unique weights, activation memory and arithmetic are separate quantities. A practical next study of model scaling would require independently tuned, fixed-budget comparisons and additional corpora, but the bounded campaign instead investigates why extra loops can fail.

**Immutable evidence:** [R01](https://github.com/protimroy/nano-looped-transformers/tree/58ea5b77160d1dacc7520f54db976efc04ab106d/results/R01-pilot-01) · [R02](https://github.com/protimroy/nano-looped-transformers/tree/09e4033305cbb49641d6a8e6099f7dae913dd057/results/R02-replication-01)

## 4. R02 — Does more inference compute help?

At inference we can vary K without changing learned parameters. If repeated computation implements a reusable process, a longer unroll may improve a task or preserve a correct completed state. But the training objective supervises K=4, not every possible extension. Additional applications can push activations off the trained trajectory.

| K | R01 BPB | R02 mean BPB | R02 sample SD |
| --- | --- | --- | --- |
| 1 | 6.5172 | 6.8844 | 1.2559 |
| 2 | 3.8839 | 3.9382 | 0.1758 |
| 4 | 3.4180 | 3.4019 | 0.0088 |
| 8 | 3.8230 | 3.7806 | 0.0184 |
| 16 | 4.8016 | 4.8504 | 0.1466 |

**Inference-depth measurement explorer** — Measured R02. Inspect a measured checkpoint depth. No interpolation is offered as a new observation; connected segments are visual guides. Available interactively in HTML.

All three fresh seeds worsen at K8 and K16 relative to K4. Mean paired relative degradation is 11.13% and 42.58%, respectively. The best observed depth is K4, which is also the trained horizon. That is not evidence of convergence or a fixed point. It motivates the frozen dynamical diagnostics in Part III.

**Check your understanding:** If a model has constant parameters, why can accuracy change with K?

**Answer:** The repeated map changes the residual state and thus the readout. Parameter sharing constrains which map is used, not whether its repeated application preserves valid predictions.

**Immutable evidence:** [R02](https://github.com/protimroy/nano-looped-transformers/tree/09e4033305cbb49641d6a8e6099f7dae913dd057/results/R02-replication-01) · [R02-D](https://github.com/protimroy/nano-looped-transformers/tree/e0d5df30a182b114ef99851d924ff59f27ff1c3a/results/R02-dynamics-01)

## 5. R03-A — Separate output vocabulary from algorithm acquisition

Language loss alone does not tell us which computation failed. Use a task with an exact reference algorithm: a uniformly sampled directed single cycle on 16 nodes. Serialize BOS, sixteen source/destination pairs in shuffled order, SEP, start, eight hop-cue slots (HOP repeated h times then PAD), and the final QUERY. The 44-token context uses node IDs 0–15 and a 256-token vocabulary. The target is pʰ(s), where p is the permutation and s is the start. The target node occurs in the graph but is not supplied as a separate answer. A parser checks cycle validity and independently computes the reference target.

**Pointer-chasing reference sandbox** — Illustrative exact algorithm. Change the query, number of hops, or edge order. Sorting does not change the mathematical map. This eight-node demonstration is not neural inference. Available interactively in HTML.

Train one-hop retrieval for 2,000 steps ×64 examples, seed101. Shallow 33/512, tied and untied 36/512 correct. Cross-entropy 2.7611 / 2.7833 / 2.7808 nats, near ln(16)=2.7726. Uniform full vocabulary is ln(256)=5.5452; legal random excluding the start is 1/15. The loss can decrease dramatically when the model learns the valid output vocabulary but never binds the correct source to destination. A simple task for a programmer is not necessarily an easy task for gradient descent.

In the original representation the final query token is constant at the first attention layer. Its initial query projection has no direct start identity. Later computation can route that identity, and attention can bind adjacent edge tokens, but both must be acquired. This is a structural hypothesis rather than an expressivity theorem.

**Immutable evidence:** [R03-A](https://github.com/protimroy/nano-looped-transformers/tree/a20df8e1eafcc831532176db14cad54f016be2d7/results/R03-lookup-01)

## 6. R03-A1 / A2 — Make retrieval learnable

First fit the original input on a fixed batch of 64 examples. R03-A1 reaches 64/64 training accuracy yet only 31/512 fresh graph predictions; capacity to memorize is not algorithm acquisition. Then use a 2×2 factorial on the same tied 1×4 model, seed and graph stream: shuffled vs sorted edge order, constant vs repeated start at the query position. Keep context length, targets, optimizer and training budget fixed. Sorting provides positional addresses; repeated start supplies identity directly to the query.

| Layout | Constant query | Start query |
| --- | --- | --- |
| Shuffled | 7.03% | 5.47% |
| Sorted | 7.03% | 98.05% |

**Representation factorial explorer** — Measured R03-A1. Inspect accuracy, CE, probability mass and target rank. The measures expose learning of legal outputs without correct retrieval. Available interactively in HTML.

The observed interaction on the accuracy scale is (98.05−7.03)−(5.47−7.03)=92.58 percentage points. Neither change alone passes. Shuffled/start reduces probability on the illegal start to 1.26%, yet correct target mass is only 6.55%. Sorted/start yields 42.97% target probability despite 98.05% accuracy. This is one exploratory seed and a representation selected on validation, not a replication of the factorial or evidence of a particular attention head.

R03-A2 freezes the easier representation and compares fresh seeds 103, 107, 109 on fresh validation graphs across all three architectures. A query-change intervention changes the start but not graph; a graph-change intervention conjugates a cycle by a transposition while preserving the start. Both require a different correct answer. The original and altered validation mappings are excluded from training. All nine models and 27 model/set comparisons exceed 90%. The controls are correlated, not independent test sets.

**One-hop replication and counterfactual explorer** — Measured R03-A2. Switch architecture and evaluation set. Shallow and untied are perfect; tied seed109 has the weakest acquisition. Available interactively in HTML.

One-hop structured retrieval is now established. The original unordered lookup remains unsolved. Since a single block solves the easier task, there is no demonstrated need for recurrent depth here. Move to composition, not a new architecture.

**Immutable evidence:** [R03-A1](https://github.com/protimroy/nano-looped-transformers/tree/b0169b41e8b6e36452cd80e6e76b40e09deb886a/results/R03-lookup-diagnostic-01) · [R03-A2](https://github.com/protimroy/nano-looped-transformers/tree/cee8e9e6c24570c6e0de725edb305df5efa324cb/results/R03-structured-replication-01)

## 7. R03-B / B1 — Internal versus external composition

Train three fresh models on alternating one-hop and two-hop batches, seed113, 4,000 steps ×64 (128,000 examples per trained hop). Evaluate matched graphs and starts at h1–4, changing only the hop cue and target. This separates retrieval from applying the retrieved node as the next query. H3 and H4 have unseen cue patterns, a confound for extrapolation.

| Native accuracy | Shallow | Looped | Untied |
| --- | --- | --- | --- |
| H1 | 100% | 100% | 100% |
| H2 | 6.84% | 5.86% | 7.23% |
| H3 | 5.86% | 6.25% | 5.08% |
| H4 | 8.59% | 8.40% | 7.42% |

The trained one-hop operation remains accurate at the native horizon. In the tied checkpoint, H1 is 89.06% at K3, 100% at K4 and 6.05% at K5. H2 stays below 8.01% throughout K1–8. This is an acquisition failure across models under one recipe, not evidence of inherent impossibility. In contrast, R03-B1 repeats the same learned one-hop invocation, rewriting the two occurrences of the query with the previous predicted node. No teacher forcing in free rollout. The controller itself supplies the recurrence.

`Native: fθ(p,s,h). External: sₜ₊₁ = fθ(p,sₜ,1), repeated h times.`

**Frozen composition explorer** — Measured R03-B1. Choose one of six frozen checkpoints and hops 1–4; inspect endpoint, all-prefix and teacher-forced accuracy and compute proxy. Available interactively in HTML.

All six models achieve perfect endpoint and prefix accuracy through four transitions; zero invalid outputs. This is 12,288 observed transition instances across correlated graph/checkpoint/hop combinations, not independent trials. The three A2 seed103 checkpoints were selected post hoc; A2 training disjointness from B validation was not explicitly verified. Native R03-B parity was checked. The shallow external controller uses h block applications; tied/untied external use 4h. The native tied call uses four regardless of h. Equal block counts are only a proxy, not equal measured wall time.

```
# Educational reference: use a model's one-hop prediction, not gold state.
state = start
for _ in range(hops):
    state = predict_one_hop(graph, state)
    if not 0 <= state < 16:
        raise ValueError('invalid rollout state')
return state
```

**Check your understanding:** Why doesn't this prove the hidden state of a looped model composes?

**Answer:** External decoding and re-encoding reset the input interface at each transition. A native recurrent operator must carry a functionally usable continuous state without that external reset.

**Immutable evidence:** [R03-B](https://github.com/protimroy/nano-looped-transformers/tree/32ad28d08d17e8c28fdc27400f51bde49f0606ab/results/R03-composition-01) · [R03-B1](https://github.com/protimroy/nano-looped-transformers/tree/fa2ebe1e3fc3a7cd0163a7a1f8d6f5ee84ec41ab/results/R03-external-composition-01)

## 8. Reproduce, audit, and decide

The run sequence is deliberately gated: R00 software verification → R01 pilot → R02 replication → R02-D frozen dynamics; R03-A failed → A1 representation diagnostic → A2 replication passed → B internal composition failed → B1 external composition passed. The correct scientific response to a failed gate was to isolate a mechanism rather than keep adding depth. Part III follows the fixed architecture into supervision and interventions.

```
# Canonical scripts live in nano-looped-transformers.
# Inspect docs/experiments.md and prerequisite run IDs before starting.
git rev-parse HEAD
uv run --active --no-sync python nano.py --help
# To inspect a completed run:
cat results/R03-composition-01/exit_code.txt
cat results/R03-composition-01/summary.json
uv run --active --no-sync python scripts/stage_results.py R03-composition-01
```

A reproducibility record includes source commit, file hashes, corpus/validation hashes, actual GPU, precision, seeds, run configurations, raw metrics, exit code, and decision. Private checkpoint files are not included in public article assets. Immutable repository links may require access. No held-out test or newly optimized model result is presented here. Existing data snapshots power the browser labs; nothing is trained in the browser.

**Check your understanding:** What would count as evidence of recurrent advantage?

**Answer:** A preregistered improvement over strong matched alternatives across independent seeds and task distributions, with explicit parameters, compute and tuning budgets, plus causal evidence if making a mechanism claim. Perfect one-hop accuracy or a successful external controller does not meet that bar.

