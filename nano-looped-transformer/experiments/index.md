# Thinking in Loops

Canonical URL: https://www.protimroy.com/pro-log/nano-looped-transformer/experiments/

Can Transformers learn to reuse computation? A hands-on investigation of recurrent depth, reasoning, and the hidden states that make computation possible.

[Parent: Nano-Looped Transformers — Foundations](https://www.protimroy.com/pro-log/nano-looped-transformer/)

Interactive laboratories are available in HTML. Measured results and illustrative models are distinguished.

**Research status:** R03 is closed with the semantic-transfer gate HOLD. RD00-A1/B are closed; C0-U1 and C0-P engineering verification passed; C0-F preparation is authorized, scientific evaluation remains HOLD. [Problem-first literature and novelty audit](https://www.protimroy.com/pro-log/nano-looped-transformer/#novelty-review). This is an educational diagnostic study, not a novelty claim. New training is gated on identifying a structural limitation of existing methods.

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

All three fresh seeds worsen at K8 and K16 relative to K4. Mean paired relative degradation is 11.13% and 42.58%, respectively. The best observed depth is K4, which is also the trained horizon. That is not evidence of convergence or a fixed point. It motivates the frozen dynamical diagnostics in section 11.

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

The run sequence is deliberately gated: R00 software verification → R01 pilot → R02 replication → R02-D frozen dynamics; R03-A failed → A1 representation diagnostic → A2 replication passed → B internal composition failed → B1 external composition passed. The correct scientific response to a failed gate was to isolate a mechanism rather than keep adding depth. The following sections examine supervision and causal interventions.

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



## 9. Credit assignment through a repeated block

A weight-tied Transformer is a dynamical system over depth, not over generated tokens. For a terminal loss ℓ(H_K), define δ_K=∂ℓ/∂H_K, J_k=∂Fθ(H_k)/∂H_k and B_k=∂Fθ(H_k)/∂θ at that application. Backpropagation through the unroll gives δ_k=J_kᵀδ_{k+1}. The shared parameter gradient is the sum of virtual contributions from every application, evaluated along the same trajectory.

`g = ∇θℓ = Σₖ Bₖᵀ δₖ₊₁;    δₖ = Jₖᵀ δₖ₊₁.`

The identity follows by expanding the total derivative of H_K with respect to θ, or by constructing independent copies θ₁…θ_K with identical values and differentiating their separate roles. Each virtual gradient is a partial derivative in that expanded model. Summing is exactly the tied gradient at equality of copies. Verify numerical parity before interpreting the geometry. Early gradients can be large, small, aligned or opposed: this is a property of the trajectory and Jacobian products, not a universal failure of tied depth.

**Scalar shared-gradient sandbox** — Illustrative exact mathematics. The toy state starts h₀=0, uses hₖ₊₁=w hₖ+1 and terminal loss ½(h_K−3)². Change w, depth and retained tail. Tail truncation omits earlier contributions while preserving the same forward loss. Available interactively in HTML.

For this scalar map g_k=(h_K−3)w^(K−1−k)h_k; summing yields the exact derivative. In actual networks, Jacobians are matrices and residual paths offer a direct gradient route, but products can rotate, amplify or attenuate directions. Truncated backpropagation changes the estimator; gradient checkpointing recomputes activations without changing the mathematical gradient. They are not interchangeable.

Attention routes information: for one head with o=Σ_j a_j v_j and logit s_j, ∂ℓ/∂s_j=a_j δ_oᵀ(v_j−o). High attention weight is neither high usefulness nor a causal attribution. The token embedding is also tied to the readout, so its gradients include both input and output roles. Interpret credit measures as geometry, not a causal circuit map.

**Check your understanding:** Can every virtual gradient have positive dot product with g even if truncation is inaccurate?

**Answer:** Yes. Contributions can point in different positive-aligned directions and have unequal magnitudes. Dropping earlier terms changes both magnitude and direction even without destructive conflict.

## 10. R00–R02-D — Measure credit rather than assume pathology

The credit audit makes virtual block copies and checks their summed gradient against the tied model. Use CPU FP64 and fixed 32-token windows for R02. Define coherence C=‖Σg_k‖/Σ‖g_k‖, tail error E_m=‖Σ_{last m}g_k−g‖/‖g‖, and tail cosine with g. C ranges between zero and one when defined; it is not cosine to an external oracle. Tail error can exceed one in other settings.

| Measured R02, 9 paired windows nested in 3 seeds | K4 | K8 |
| --- | --- | --- |
| Coherence | 0.65247 | 0.59748 |
| Last-two relative error | 0.85105 | 0.94846 |
| Last-two cosine | 0.55942 | 0.42460 |

All nine paired windows show worse coherence and tail approximation at K8. Every first virtual gradient norm exceeds the last in the 18 audits; every virtual gradient has positive dot product with the full gradient. Maximum reconstruction error is at floating-point tolerance. This does not establish destructive gradient conflict. There is no authorization to replace full BPTT by truncated training just because later gradients align strongly with one another.

| Matched reconstructed initialization vs trained | K4 init | K4 trained | K8 init | K8 trained |
| --- | --- | --- | --- | --- |
| Coherence | 0.73496 | 0.65247 | 0.70610 | 0.59748 |
| Tail-two relative error | 0.73340 | 0.85105 | 0.90114 | 0.94846 |
| Tail-two cosine | 0.73129 | 0.55942 | 0.60233 | 0.42460 |

R02-D reconstructs matched initialization from seeds, not from saved byte-identical step-zero checkpoints. Coherence drops and truncation error rises in every matched comparison. Yet the early-versus-late asymmetry was already present at initialization. Nested windows are not independent seeds. This motivates interpreting shared credit as a property of the unrolled computation, rather than labeling it an optimizer defect. The foundational tutorial's credit lab explains how to run credit.py and inspect per-loop and truncation CSVs.

**Immutable evidence:** [R00](https://github.com/protimroy/nano-looped-transformers/tree/1fbf4b29e58acd1fbf4f0c9cffc7cc789674768d/results/R00-local-01) · [R01](https://github.com/protimroy/nano-looped-transformers/tree/58ea5b77160d1dacc7520f54db976efc04ab106d/results/R01-pilot-01) · [R02](https://github.com/protimroy/nano-looped-transformers/tree/09e4033305cbb49641d6a8e6099f7dae913dd057/results/R02-replication-01) · [R02-D](https://github.com/protimroy/nano-looped-transformers/tree/e0d5df30a182b114ef99851d924ff59f27ff1c3a/results/R02-dynamics-01)

## 11. R02-D — The stability trap

At the language-model horizon, examine actual latent motion. Let the residual update be Δ(H)=F(H)−H; a damped continuation uses H′=H+αΔ(H). If α=0 after K4, the state freezes at the trained horizon. For positive scalar damping the local Jacobian is I+α(J_F−I). A real expanding eigenvalue λ>1 stays expanding for every α>0; damping can reduce drift without producing a stable fixed point.

| Native depth | K4 | K8 | K16 |
| --- | --- | --- | --- |
| Validation BPB | 3.4020 | 3.7807 | 4.8506 |
| Hidden RMS | 0.5783 | 1.0146 | 1.9156 |
| Adjacent cosine | 0.9705 | 0.9946 | 0.9990 |
| Relative update RMS | 0.3675 | 0.1598 | 0.0777 |
| KL from K4 (nats) | 0 | 0.2681 | 1.0020 |

**Measured damping versus stopping** — Measured R02-D. Select K and compare native, freeze and two positive damping coefficients. Values are measured means on the original checkpoints. Available interactively in HTML.

At K16, α=.25 reduces 82.69% of native excess loss relative to freeze, but every seed is still worse than stopping at K4 at K8 and K16. α=.5 also loses. Adjacent cosine approaches one and relative updates shrink while hidden RMS grows about 3.31× and loss worsens. Final LayerNorm is approximately positive-scale invariant, so magnitude alone cannot be the identified cause. Means of ratios are not ratios of means; avoid deriving absolute per-sample displacement from aggregate summaries. This is a no-go for scalar damping as an improvement over stopping under this recipe, not a universal rejection of gating.

The freeze diagnostic still computes the proposed update and discards it. It is a parity baseline, not a deployable speedup. The correct comparison is against the trained-horizon output, not only the bad native overrun. Future adaptive halting must include compute accounting and quality relative to stopping.

**Immutable evidence:** [R02-D](https://github.com/protimroy/nano-looped-transformers/tree/e0d5df30a182b114ef99851d924ff59f27ff1c3a/results/R02-dynamics-01)

## 12. R03-C — Teach the intermediate computation

Section 7 established that externally repeated one-hop calls work, but native two-hop prediction fails under the pilot recipe. The next intervention changes the objective, not the architecture. On H2 examples, use the true first successor s₁ as an auxiliary target for the K2 readout and s₂ as the K4 terminal target. The same tied readout is used at both depths. No true intermediate value is injected into the forward computation.

`L_terminal = CE(z₄,s₂);    L_midpoint = CE(z₄,s₂) + 0.5 CE(z₂,s₁).`

H1 batches keep terminal-only supervision. Two paired seeds 113 and 127 use the same initialization, batch order, 4,000 optimizer steps, graph stream and architecture within each pair; new fixed validation seed100123. The midpoint term changes gradient routing, target information, arithmetic and clipping scale. It is not an information-matched or compute-matched method comparison.

| Seed / objective | H1 K4 | H2 K4 | H2 input / K2 first successor |
| --- | --- | --- | --- |
| 113 terminal | 512/512 | 31/512 | 0/512 |
| 113 midpoint | 512/512 | 512/512 | 512/512 |
| 127 terminal | 512/512 | 453/512 | 0/512 |
| 127 midpoint | 512/512 | 512/512 | 512/512 |

**Paired objective learning curves** — Measured R03-C. Select a seed and inspect two-hop accuracy, midpoint accuracy or terminal CE. Curves use the actual logged steps. Available interactively in HTML.

Mean paired H2 improvement is 52.73 percentage points; both supervised arms are perfect by step3000. The terminal-only seed127 nearly solves H2 without the designated K2 readout decoding the first successor. Therefore neither intermediate supervision nor this particular decoder is proven necessary. In the supervised runs, early acquisition of a correct midpoint precedes reliable terminal prediction at sampled steps; timing is not causal mediation.

**Depth and task-horizon explorer** — Measured R03-C. Choose a checkpoint and hop count. K4 is marked; K outside training horizon and H3/H4 are descriptive probes. Available interactively in HTML.

Both midpoint models score 0% on true H2 at K2 because their readout predicts the first successor instead. At K6, H3 is 12.50% / 14.06%; at K8 H4 is 2.93% / 6.64%. Thus a fixed two-stage program and a readable intermediate state do not guarantee arbitrary composition. Unseen unary cue patterns confound these evaluations. Terminal seed127 retains H1 accuracy at K5–7, showing that depth degradation is seed-dependent, not universal.

**Immutable evidence:** [R03-C](https://github.com/protimroy/nano-looped-transformers/tree/2669502eebc4c93f7684b22735722fce86e14d73/results/R03-midpoint-01)

## 13. R03-C1 — From decodability to causal sufficiency

A probe or shared readout can recover information that downstream computation does not use. An interchange intervention swaps an internal activation produced by a donor trajectory into a recipient while leaving the remainder unchanged. Here the donor and recipient share a graph and H2 cue, but the donor start is (recipient start+1) mod16. Because the mapping is bijective, both first and second successors differ. Extract their K2 residual tensors and swap specified positions, then run two original blocks to K4.

```
# Conceptual activation patch; no optimization.
z_a, states_a = model(x_a, trace=True)
z_b, states_b = model(x_b, trace=True)
h = states_a[1].clone()        # after two shared applications
h[:, -1] = states_b[1][:, -1] # replace final query residual only
for _ in range(2):
    for block in model.core:
        h = block(h)
patched = model.logits(h[:, -1]).argmax(-1)
```

Check checkpoint hashes, original accuracies and numerical identity continuation. Full donor state swap must reproduce donor logits. Prefix positions preceding the first changed input token must match by causality. These controls prevent attributing a broken continuation implementation to the model. Conditional scores use only pairs where both unmodified final answers are correct. Low eligibility makes the estimate unstable.

**Same-graph activation interchange** — Measured R03-C1. Switch checkpoint and denominator. Identity and full-state are controls; the other swaps test which positions redirect behavior. Available interactively in HTML.

| Swap (eligible pairs) | Midpoint 113 | Midpoint 127 | Terminal 127 |
| --- | --- | --- | --- |
| Query only | 512/512 | 512/512 | 108/402 |
| Earlier start | 0/512 | 0/512 | 175/402 |
| Prefix only | 0/512 | 0/512 | 173/402 |
| Start + query | 512/512 | 512/512 | 399/402 |
| Full | 512/512 | 512/512 | 402/402 |

Both midpoint models redirect every eligible example with only the final query residual. Terminal seed127 needs both start and query to approach full transfer. Terminal seed113 has only one eligible pair: its conditional rate is meaningless. The observed objective-associated localization is limited to two supervised checkpoints and one substantially successful terminal checkpoint. It establishes sufficiency of a whole activation in these hybrid contexts, not necessity, unique mediation or a population-level change in learned algorithms.

**Immutable evidence:** [R03-C1](https://github.com/protimroy/nano-looped-transformers/tree/88b22f9eef8efc50a2d49c5e9669f407ae3fd99b/results/R03-midpoint-interchange-01)

## 14. R03-C2 — Semantic interchange across graphs

Same-graph interchange cannot distinguish first-successor transfer from donor terminal copying or original-query recomputation: all hypotheses predict the same donor final answer. Instead use distinct donor graph q and recipient graph p. Donor start c and first successor b=q(c). Construct valid cycles so the four candidate terminal labels are distinct in the different-value condition. In same-value mode b=p(a), so correct semantic continuation and the original recipient answer coincide.

`Desired continuation p(b); donor terminal q(b); recompute p(p(c)); ignore patch p(p(a)).`

A reusable computational interface should support recipient-graph continuation from the donor's intermediate value. The intervention is still artificial: the donor's whole K2 query residual is placed into a recipient context. Successful transfer is a test of functional compatibility, not proof of a unique semantic subspace. Compare identity, full state, query, start+query and norm-matched random direction; random direction has the same Euclidean perturbation magnitude but not matched structure.

**Cross-graph competing hypotheses** — Measured R03-C2. Change donor mode, checkpoint and intervention. Inspect the four output hypotheses and the midpoint decoder; same-value semantic and recipient bars overlap. Available interactively in HTML.

| Midpoint checkpoint | Same value | Different value | Random norm, different | Eligibility |
| --- | --- | --- | --- | --- |
| 113 | 448/512 (87.50%) | 461/512 (90.04%) | 22/512 | 512/512 each |
| 127 | 512/512 | 512/512 | 31/512 | 512/512 each |

Seed113 fails the frozen 90% gate for same-value transfer. Both checkpoints have 100% patched midpoint readout. In the different-value seed113 condition, 461 examples follow the semantic target, 46 follow the donor terminal, one recomputes from donor start, zero retain recipient answer, four produce another output. All 64 same-value failures follow the donor terminal. Seed127 is perfect in both conditions. Joint start/query transfer worsens accuracy in both checkpoints. Terminal controls have zero semantic eligibility, so conditional comparisons against supervised arms are undefined; their unconditional results remain available.

The result shows correct readout is insufficient for functional equivalence, and the two learned solutions differ in compatibility. It does not establish explicit terminal storage, a unique mediator or graph-independent invariance on arbitrary inputs. Donor graphs are constrained and were not explicitly excluded from original training; the two modes share recipients. Preserve the preregistered HOLD rather than relax the gate.

**A decodable-but-incompatible state** — Illustrative mechanism sandbox. Vary the donor terminal, decoded intermediate value and donor-context influence. The toy output scores mix recipient continuation with donor answer; this is an explanatory counterexample, not a fitted neural circuit. Available interactively in HTML.

**Check your understanding:** If two K2 states both decode to b, must replacing one by the other preserve the answer?

**Answer:** No. The future operator may depend on additional state features, graph-specific context or phase. Decoding equivalence is weaker than transition equivalence.

**Immutable evidence:** [R03-C2](https://github.com/protimroy/nano-looped-transformers/tree/af0f6303c30779c703ee2f72cc38cb951606a4b2/results/R03-cross-graph-01)

## 15. R03-C3 — Change the next transition without changing the midpoint

To distinguish specific donor next-transition sensitivity from general perturbation sensitivity, hold donor start and first successor fixed. Change the donor terminal by conjugating the single cycle with a transposition of its old terminal and another node. The semantic continuation p(b) stays fixed because the recipient is unchanged. A path-preserving nuisance transposition changes the same number of successor entries (three or four), leaving the complete donor two-hop path intact. This matches edge count, not exact edge locality or all distributional factors.

Reuse the R03-C2 recipients and donors, verify original donor hashes and original query-swap outcome counts, and verify each new graph with the independent parser. Both supervised checkpoints have all 512 pairs eligible per mode: recipient and all donor native final and midpoint readouts are correct. Report both all-pair behavior and the original semantic / original donor-copy subgroups. Empty subgroup denominators are undefined, not zero accuracy.

**Paired donor-terminal perturbation explorer** — Measured R03-C3. Choose seed, mode, original-outcome subgroup and measure. Follow the changed donor terminal, retain the old one, recover semantic continuation or inspect total output change. Available interactively in HTML.

| Seed113 original donor-copy subgroup | Same n=64 | Different n=46 |
| --- | --- | --- |
| Follow new donor terminal | 51/64 | 35/46 |
| Recover recipient continuation | 13/64 | 10/46 |
| Retain old donor terminal | 0/64 | 1/46 |
| Path-preserving control retains old terminal | 62/64 | 41/46 |

| All 512 eligible pairs / mode | Terminal changed | Path preserved |
| --- | --- | --- |
| Same value: output changed | 77/512 (15.04%) | 5/512 (0.98%) |
| Different value: output changed | 61/512 (11.91%) | 11/512 (2.15%) |

The terminal change is roughly 15.4× and 5.55× as disruptive by output-change frequency as the nuisance change in the two modes. Among original donor-copy cases, 86/110 follow the changed donor terminal across both modes. That aggregate is descriptive; modes reuse recipients. Seed113 same-value semantic accuracy remains 448/512 after terminal change and 447/512 after nuisance; different-value changes from 461/512 to 457/512 and 460/512. Seed127 remains perfect across all tested interventions; no donor-copy subgroup exists.

The strong behavioral dependence on donor next-transition information is not proof that a specific precomputed terminal is explicitly stored at K2. The whole residual may carry graph-associated features influencing future computation. A diagnostic with matched edge counts cannot isolate all nuisance changes. We stop at this bounded diagnosis, rather than automatically introduce another training objective or subspace intervention.

**Immutable evidence:** [R03-C3](https://github.com/protimroy/nano-looped-transformers/tree/c47c5035031a24d84045eaa33e243b3c0a5f784d/results/R03-donor-terminal-01)

## 16. What would a valid recurrent computational state mean?

Let H be a latent state with phase and graph context, D(H) the decoded intermediate value, and F_X the learned operator conditioned on input/context X. The desired one-step abstract transition A_X induces a commuting relation on a relevant set of reachable states V: D(F_X(H))=A_X(D(H)). If a computation takes two applications per transition, replace F by the two-application operator with the appropriate phase. Our evidence shows this relation is not guaranteed simply by correct native terminal outputs and readouts.

`D(H)=D(H′)  ⇏  D(F_X(H))=D(F_X(H′)).`

A stronger operational notion is functional equivalence for m valid continuations: H and H′ are equivalent if their decoded continuation trajectories agree for every admissible context and every step up to m. m=0 reduces to readout equivalence. The R03-C2/C3 swaps test selected one-transition continuations in hybrid contexts, not all contexts or arbitrary trajectories. They cannot certify the entire equivalence relation.

An illustrative stability model has e_{k+1}≈J_k e_k+δ_k, where δ is transition error. If a common norm has ‖J_k‖≤ρ<1 and ‖δ_k‖≤ε, then ‖e_K‖≤ρ^K‖e₀‖+ε(1−ρ^K)/(1−ρ). But progress directions need not be contractive; contraction can erase valid computation. A model can decode correct values, have apparently stable states, and still fail a semantic continuation. Separate local transition correctness, sustained native recovery, and a genuinely learned correction mechanism.

The literature companion in the foundational tutorial discusses permutation traversal, looped-model mechanisms, causal abstraction, depth recurrence and recovery. This campaign is a minimal local demonstration with a sorted 16-node task, a small Transformer, and a narrow set of interventions; it does not establish novelty over that literature, a scaling result or a new optimizer. Before a new training campaign, preregister a fresh validation and held-out test, more seeds, a second task family, matched objectives and compute, explicit phase controls, and a causal recovery criterion. Do not use the current diagnostic set to tune and then claim independent confirmation.

| Research gate | Decision |
| --- | --- |
| R00 numerical verification | PASS |
| R02 replicated tied-vs-controls / overrun | Measured; no demonstrated tied superiority |
| R02-D scalar damping vs stopping | NO-GO under tested recipe |
| R03-A original unordered lookup | FAIL |
| R03-A2 structured lookup | PASS |
| R03-B internal composition | FAIL |
| R03-B1 external rollout | PASS |
| R03-C fixed-horizon midpoint objective | PASS |
| R03-C1 same-graph interchange | PASS |
| R03-C2 robust cross-context transfer | HOLD |
| R03-C3 bounded diagnosis | Complete; gate unchanged |
| Beyond-horizon validity / autonomous error recovery | Unestablished |

The scientific outcome is a reproducible failure mode, not an optimized architecture. Close the bounded R03 campaign. Preserve negative results and all caveats. No new training is initiated by this article.

**Check your understanding:** Propose a falsifier for the hypothesis that correct readout is insufficient under interventions.

**Answer:** Preregister an intervention family, contexts and held-out trajectories. If every correctly decoded eligible state supports correct continued transitions at a reliably high rate across seeds and controls, the predicted compatibility deficit is contradicted in that defined domain. This does not prove universal equivalence.

## 17. Reproduce the audits

Use the existing local checkout and checkpoints. The canonical code and manifests are in nano-looped-transformers. The source commits and artifact links above preserve historical snapshots; the current master includes subsequent reviews. Never silently substitute retrained checkpoints. The checkpoint SHA checks, original prediction parity, independent graph parser, and identity/full continuation controls are essential.

```
cd ~/Documents/nano-looped-transformers
# Original result IDs are retained; use a unique new ID for replication.
CUDA_VISIBLE_DEVICES=0 uv run --active --no-sync bash scripts/run_r03c1.sh R03-midpoint-interchange-02
CUDA_VISIBLE_DEVICES=0 uv run --active --no-sync bash scripts/run_r03c2.sh R03-cross-graph-02
CUDA_VISIBLE_DEVICES=0 uv run --active --no-sync bash scripts/run_r03c3.sh R03-donor-terminal-02
# Review each exit_code.txt, summary.json and manifest before proceeding.
```

The C2/C3 scripts expect the named earlier result directories and local last.pt files. Check prerequisites and review the output before progressing; the listed commands are reference instructions, not an executed new replication. Use stage_results.py to stage only small named artifacts. Browser labs are read-only views of measured snapshots and analytical toys, not a substitute for the PyTorch experiments. The held-out test split remains untouched.


## 18. RD00 — Scale, transport, and the limits of bulk sensitivity

In the frozen language-model checkpoints, a fourfold increase in activation magnitude reduced residual derivative gain by approximately 75% (RD00-A1). For an ideal pre-LayerNorm sublayer F(cx)/c = x + B(LN(x))/c for positive c when normalization epsilon is ignored; the whole sequential block obeys this only approximately. Norm matching largely removed the early/late sensitivity difference, but not the difference in predictive quality: K4 matched to K12 norms continued to 3.30156 BPB, compared with 4.68739 BPB at native K12. Stable or slowly changing representations are not necessarily useful computational states.

RD00-B separated token-local and cross-token transport. Below are seed-level geometric means of paired late/early off-local relative RMS sensitivity ratios. A ratio near one is not evidence of Jacobian equality or equivalent semantic computation.

| Trained seed | Native | Matched small | Matched large |
| --- | --- | --- | --- |
| 13 | 0.406792 | 0.928177 | 0.901692 |
| 23 | 0.403627 | 0.882894 | 0.874667 |
| 37 | 0.455391 | 1.033266 | 1.033868 |

The frozen primary criterion (all three trained seeds outside [0.9, 1.1] in the same direction at both matched starting scales) was not met. This is a null primary result, not an equivalence test. Across sampled trained cells, the restricted/remainder tangent cross term was negative in 107/108 cells versus 29/108 at reconstructed initialization. These are descriptive, correlated cells, not independent models. The identity ‖a+b‖² = ‖a‖² + ‖b‖² + 2⟨a,b⟩ explains the interference measurement, but its sign alone cannot establish harmful cancellation, source reconstruction, or a causal mechanism of overthinking. The restriction acts at loop boundaries, not individual attention edges. Close generic bulk transport work.

**Evidence:** [RD00-A1 review](https://github.com/protimroy/nano-looped-transformers/blob/894d45e9a7acf5a8d665079504a79c13b0c7bcde/docs/rd00-a1-review.md) · [RD00-B review](https://github.com/protimroy/nano-looped-transformers/blob/c6b389c60f5fb549e6ae1a79a2bfe24c024a0a8d/docs/rd00-b-review.md)


## 19. RD00-C — From readable state to reusable computation

The next question is whether a recurrent representation can be reused in another graph while still implementing the recipient's transition rule. The earlier R03-C2/C3 results motivate this without establishing factorization: seed 113 sometimes follows the donor terminal despite a correct midpoint readout, whereas seed 127 is compatible in the tested contexts. All graphs in this task family are directed cycles on 16 nodes; hold out labeled assignments, not unlabeled topology, which is identical by construction.

Let U be an orthonormal candidate midpoint subspace fitted only on calibration graphs, P = UUᵀ, and Δ = hD − hR. Compare the native query hR, semantic interchange hR + PΔ, complement interchange hR + (I−P)Δ, and full query interchange hD. The activation partition is exact; the downstream function need not be additive. With a fixed semantic-minus-donor logit contrast m, the factorial interaction is m(hD) − m(hR+PΔ) − m(hR+(I−P)Δ) + m(hR). Hard-max and log-odds margins can themselves introduce interaction even with affine logits. Centered class means over 16 node identities give rank at most 15 in the width-128 residual stream.

For a fixed-midpoint donor-terminal change dc, compare Pdc against a raw direction of the same displacement norm from the same projected anchor. Include rank-matched random subspaces (expected fraction of contextual energy captured k/d), matched nuisance controls, and a ceiling-aware paired error-recovery criterion. These are proposed scientific tests, not results. Predictive utility must use K3 measurements to predict the later K4 endpoint, not contemporaneous outcomes.

| Outcome | Target |
| --- | --- |
| Recipient-consistent transition | TR(v) |
| Donor terminal copy | TD(v) |
| Native recipient | TR(u) |
| Recompute from donor start | TR²(sD) |

Require all four targets distinct for the primary different-midpoint condition. Other output mass is unexplained, not automatically invalid. Calibration and evaluation graph assignments must be disjoint; training disjointness requires separate provenance. The science remains on HOLD pending calibration, a frozen statistical protocol and immutable hashes.


## 20. RD00-C0 — Verify intervention mechanics before evaluation

C0-U1 mathematical unit tests passed 22/22 on the workstation (reported 5.31 seconds, one warning). C0-P then replayed only the archived R03-C/C2 graphs and original frozen midpoint checkpoints on CPU FP32. No new scientific evaluation examples, calibration fitting, training or architectural changes were used.

| Archived query swap | Seed 113 | Seed 127 |
| --- | --- | --- |
| Same midpoint | 448/512 | 512/512 |
| Different midpoint | 461/512 | 512/512 |

Exact archived aggregate count parity was recovered across 2,048 pairs. Checkpoint, validation, donor and target hashes matched. All eight recorded numerical checks had zero maximum error; 192 auxiliary finite query edits were nonzero. Supervisor exit 0, 15.5944 s wall time, 789.3398 MiB peak process RSS, under the 300 s and 2 GiB limits. NumPy was unavailable, producing a nonfatal warning in this Torch-only run.

A LayerNorm input hook can observe the post-attention residual but changing its input alone does not replace the residual skip. The mid-loop intervention adapter explicitly executes the existing block operations and checks identity state/logit parity, independent continuation, causal prefix preservation and sublayer telescoping. Aggregate archived counts are available, not per-example historical logits; zero current-backend discrepancies do not imply cross-device bitwise replay.

Decision: RD00-A1 closed, RD00-B closed with null primary result, C0-U1 and C0-P engineering PASS. C0-F preparation GO: freeze graph splits, rank, amplitudes, eligibility, matched controls, statistical estimands and artifact hashes before new evaluation activation access. RD00-C scientific execution, architecture changes and additional training HOLD. R03-C2 robustness gate unchanged. No semantic factorization or novelty claim.

**Evidence:** [C0-P protocol](https://github.com/protimroy/nano-looped-transformers/blob/52ccd7f625da014d57fc1ac42c8566325e238431/docs/rd00-c0-p-protocol.md) · [Immutable C0-P evidence](https://github.com/protimroy/nano-looped-transformers/tree/17837b15597a684e0432b6cdb021e49f316f1fd8/results/RD00-C0P-feasibility-01)

