# Inside the Loop: Credit Assignment and Computational Dynamics

Canonical URL: https://www.protimroy.com/pro-log/nano-looped-transformer/mechanisms/

Part III of the Nano-Looped Transformer thread · December 3, 2026

A mechanistic investigation of shared credit, fixed-horizon dynamics, intermediate supervision, activation interchange, and computational-state compatibility.

[Building a Looped Transformer from Scratch](https://www.protimroy.com/pro-log/nano-looped-transformer/) · [Does Recurrent Depth Improve Language Models?](https://www.protimroy.com/pro-log/nano-looped-transformer/experiments/) · [Inside the Loop: Credit Assignment and Computational Dynamics](https://www.protimroy.com/pro-log/nano-looped-transformer/mechanisms/)

## 1. Credit assignment through a repeated block

A weight-tied Transformer is a dynamical system over depth, not over generated tokens. For a terminal loss ℓ(H_K), define δ_K=∂ℓ/∂H_K, J_k=∂Fθ(H_k)/∂H_k and B_k=∂Fθ(H_k)/∂θ at that application. Backpropagation through the unroll gives δ_k=J_kᵀδ_{k+1}. The shared parameter gradient is the sum of virtual contributions from every application, evaluated along the same trajectory.

`g = ∇θℓ = Σₖ Bₖᵀ δₖ₊₁;    δₖ = Jₖᵀ δₖ₊₁.`

The identity follows by expanding the total derivative of H_K with respect to θ, or by constructing independent copies θ₁…θ_K with identical values and differentiating their separate roles. Each virtual gradient is a partial derivative in that expanded model. Summing is exactly the tied gradient at equality of copies. Verify numerical parity before interpreting the geometry. Early gradients can be large, small, aligned or opposed: this is a property of the trajectory and Jacobian products, not a universal failure of tied depth.

**Scalar shared-gradient sandbox** — Illustrative exact mathematics. The toy state starts h₀=0, uses hₖ₊₁=w hₖ+1 and terminal loss ½(h_K−3)². Change w, depth and retained tail. Tail truncation omits earlier contributions while preserving the same forward loss. Available interactively in HTML.

For this scalar map g_k=(h_K−3)w^(K−1−k)h_k; summing yields the exact derivative. In actual networks, Jacobians are matrices and residual paths offer a direct gradient route, but products can rotate, amplify or attenuate directions. Truncated backpropagation changes the estimator; gradient checkpointing recomputes activations without changing the mathematical gradient. They are not interchangeable.

Attention routes information: for one head with o=Σ_j a_j v_j and logit s_j, ∂ℓ/∂s_j=a_j δ_oᵀ(v_j−o). High attention weight is neither high usefulness nor a causal attribution. The token embedding is also tied to the readout, so its gradients include both input and output roles. Interpret credit measures as geometry, not a causal circuit map.

**Check your understanding:** Can every virtual gradient have positive dot product with g even if truncation is inaccurate?

**Answer:** Yes. Contributions can point in different positive-aligned directions and have unequal magnitudes. Dropping earlier terms changes both magnitude and direction even without destructive conflict.

## 2. R00–R02-D — Measure credit rather than assume pathology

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

R02-D reconstructs matched initialization from seeds, not from saved byte-identical step-zero checkpoints. Coherence drops and truncation error rises in every matched comparison. Yet the early-versus-late asymmetry was already present at initialization. Nested windows are not independent seeds. This motivates interpreting shared credit as a property of the unrolled computation, rather than labeling it an optimizer defect. The existing Part I credit lab explains how to run credit.py and inspect per-loop and truncation CSVs.

**Immutable evidence:** [R00](https://github.com/protimroy/nano-looped-transformers/tree/1fbf4b29e58acd1fbf4f0c9cffc7cc789674768d/results/R00-local-01) · [R01](https://github.com/protimroy/nano-looped-transformers/tree/58ea5b77160d1dacc7520f54db976efc04ab106d/results/R01-pilot-01) · [R02](https://github.com/protimroy/nano-looped-transformers/tree/09e4033305cbb49641d6a8e6099f7dae913dd057/results/R02-replication-01) · [R02-D](https://github.com/protimroy/nano-looped-transformers/tree/e0d5df30a182b114ef99851d924ff59f27ff1c3a/results/R02-dynamics-01)

## 3. R02-D — The stability trap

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

## 4. R03-C — Teach the intermediate computation

The previous chapter established that externally repeated one-hop calls work, but native two-hop prediction fails under the pilot recipe. The next intervention changes the objective, not the architecture. On H2 examples, use the true first successor s₁ as an auxiliary target for the K2 readout and s₂ as the K4 terminal target. The same tied readout is used at both depths. No true intermediate value is injected into the forward computation.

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

## 5. R03-C1 — From decodability to causal sufficiency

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

## 6. R03-C2 — Semantic interchange across graphs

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

## 7. R03-C3 — Change the next transition without changing the midpoint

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

## 8. What would a valid recurrent computational state mean?

Let H be a latent state with phase and graph context, D(H) the decoded intermediate value, and F_X the learned operator conditioned on input/context X. The desired one-step abstract transition A_X induces a commuting relation on a relevant set of reachable states V: D(F_X(H))=A_X(D(H)). If a computation takes two applications per transition, replace F by the two-application operator with the appropriate phase. Our evidence shows this relation is not guaranteed simply by correct native terminal outputs and readouts.

`D(H)=D(H′)  ⇏  D(F_X(H))=D(F_X(H′)).`

A stronger operational notion is functional equivalence for m valid continuations: H and H′ are equivalent if their decoded continuation trajectories agree for every admissible context and every step up to m. m=0 reduces to readout equivalence. The R03-C2/C3 swaps test selected one-transition continuations in hybrid contexts, not all contexts or arbitrary trajectories. They cannot certify the entire equivalence relation.

An illustrative stability model has e_{k+1}≈J_k e_k+δ_k, where δ is transition error. If a common norm has ‖J_k‖≤ρ<1 and ‖δ_k‖≤ε, then ‖e_K‖≤ρ^K‖e₀‖+ε(1−ρ^K)/(1−ρ). But progress directions need not be contractive; contraction can erase valid computation. A model can decode correct values, have apparently stable states, and still fail a semantic continuation. Separate local transition correctness, sustained native recovery, and a genuinely learned correction mechanism.

The literature companion in Part I discusses permutation traversal, looped-model mechanisms, causal abstraction, depth recurrence and recovery. This campaign is a minimal local demonstration with a sorted 16-node task, a small Transformer, and a narrow set of interventions; it does not establish novelty over that literature, a scaling result or a new optimizer. Before a new training campaign, preregister a fresh validation and held-out test, more seeds, a second task family, matched objectives and compute, explicit phase controls, and a causal recovery criterion. Do not use the current diagnostic set to tune and then claim independent confirmation.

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

## 9. Reproduce the audits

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

