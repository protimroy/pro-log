# ALOPEX: A Partial Negative Result

Canonical URL: https://www.protimroy.com/pro-log/alopex-partial-negative-result/
Author/site attribution: Protim Roy

Rendered public text (figures and interactive behavior may be omitted):

#   ALOPEX: A Partial Negative Result 

From correlative neural learning to an unresolved small-language-model scale test.

Contents

## Abstract

 This report reconstructs the progression from global consequence feedback to local activation measurements and learned hidden-credit maps. The evidence establishes limited learning and parameter-scale execution, but not competitive convergence at small-language-model scale. Later verifier-gated and inverse-problem controls sharpen the explanation: a direction measurement is not a full gradient, finite work depends on curvature, and evaluation overhead can erase the value of an otherwise safe correction. We retain the original historical reader as the primary evidence record and interpret its results against these subsequent controls.

## Interpretation of the scaling evidence

 The comparison must distinguish three questions: does the update contain useful credit; does the resulting finite movement improve the objective; and does the improvement justify the observation and actuator cost? For an isotropic independent sign probe in dimension 12,730, the RMS cosine to a fixed gradient is about 0.886%. This is a reference for random coverage, not an upper bound on structured or adaptive probes. GCL-03 shows that even exact loss and gradient observations along an old subspace leave transverse curvature undetermined; GCL-04 shows that repeated observations can improve precision within a span without identifying its complement.

 The later ALOPEX-U null gate (five paired seeds, 75 probe events) accepted zero corrections and matched all reported equal-step losses exactly, yet its compute-proxy-matched median loss was 51.42% worse because fewer base updates fit the budget. This was a workstation-audit transcription with an example-count proxy, not an independently verified wall-time benchmark. It closes the tested residual mechanism, not all complementary learning rules.

## A controlled test of the cost of measuring credit

 Can a supplementary learner safely stay idle when the base optimizer already has the gradient? The pre-v0.1 ALOPEX-U experiment placed a probe and verifier alongside the base update. Under this null condition, a useful supplement should apply zero correction and stay within a prespecified 1% median loss penalty. Those are separate requirements. The first tests cancellation, the second asks what the measurement displaced.

### Paired design and endpoint

 The audit matched five seeds and fixed the allowance at 480 example-based proxy units per run. The base arm spent 240 units on forward evaluations and 240 on backward evaluations. The supplemented arm spent 360 on forward evaluations and 120 on backward evaluations. That left room for 120 base steps. At step 120, the reported losses agreed for every seed. At the end of the allowance the base arm had taken twice as many updates.

 Table II.1. Loss after the same 480-unit allowance, rounded for display 

 | Seed | Base | With probes | Relative increase

 | 11 | 0.41118 | 0.62362 | 51.66%

 | 23 | 0.39721 | 0.60421 | 52.11%

 | 37 | 0.43440 | 0.63819 | 46.91%

 | 53 | 0.42394 | 0.62986 | 48.57%

 | 71 | 0.40537 | 0.61383 | 51.42%

 The last column divides the difference in each pair by its own base loss. The median of the five ratios was 51.42%. All five penalties exceeded the tolerance. The 75 probe events came from 15 repeated checks per seed, so the endpoint comparison has five pairs. The workstation audit (https://github.com/protimroy/alopex_2026/blob/c76e64026d22565538d7930144b77e394d675ee6/alopex-u/docs/STOP_DECISION_2026-12-02.md) supplies the unrounded values and the other control arms.

### What the verifier actually saw

 Every proposed correction in the primary arm had zero norm. Consequently, zero acceptances cannot establish whether the verifier could discriminate useful proposals from harmful ones. A separate random arm made 75 nonzero proposals. The verifier applied 20, with zero false acceptances and 18 false rejections under the protocol’s same-batch labels. Those labels concern the immediate batch. They leave the effect of applying a proposal on future batches unresolved.

 These results explain the stopping decision. The base trajectory had a measurable opportunity cost even when the supplement stayed idle. A claim about convergence at larger scale would additionally require a complete training horizon, comparable resource accounting and repeated runs. The archived reader below records which of those conditions each historical experiment met.

 Two later studies make the information cost precise. In GCL-03 and GCL-04 (https://www.protimroy.com/pro-log/alopex-evidence/#supplemental-scaling-evidence-gcl-03-and-gcl-04), two losses agreed in value and gradient at eleven points along one axis yet changed by 0.02 and 0.18 on the same transverse step. In the separate eight-dimensional Gaussian design, two full-rank collections of 64 probes supplied 8.789 and 2.317 nats under independent noise. The first example shows what an observed trajectory can miss. The second shows how much precision can vary even after the design reaches full rank.

 The derivations, comparison table, source records and information-gain figure are in the supplemental scaling audit (https://www.protimroy.com/pro-log/alopex-evidence/#supplemental-scaling-audit). Chapter III examines local credit and Chapter IV compact transport. The full historical report below retains its original section sequence, equation index, interactive results and bibliography.

###### Constrain the claim before scaling again

Historical retrospective. The detailed reader below preserves the original evidence atlas and mathematical appendix, with scientific corrections integrated into the text. The former SLM proposal is an archived counterfactual research plan, superseded by the December 2 null-gate decision and December 15 synthesis. The original unedited historical reader remains available at the pinned source revision (https://github.com/protimroy/pro-log/blob/acb1cb84ccab60860e20c89dc037adcb63d40699/pages/alopex-partial-negative-result.md).

The article uses chronological reconstruction only where source records establish the sequence. It does not assign undocumented intent to missing experiments or reinterpret unrecovered versions as successful or failed ablations.

The documented sequence is: global consequence measurements; temporal reuse of consequence; same-batch replay; block-local interventions; hidden activation interventions; exact directional measurements; and finally a learned output-to-hidden credit operator. Each transition changed the information available to the learner or the representation in which that information was stored.

The historical ALOPEX lineage itself is older than neural-network optimization. Harth and Tzanakou used adaptive perturbation and correlation to identify visual receptive fields. Harth & Tzanakou, 1974 (https://www.protimroy.com/pro-log/alopex-partial-negative-result/#ref-harth1974alopex) Unnikrishnan and Venugopal later formulated ALOPEX for feedforward and recurrent neural networks, assigning learning signal from correlations between parameter changes and changes in global error. Unnikrishnan & Venugopal, 1994 (https://www.protimroy.com/pro-log/alopex-partial-negative-result/#ref-unnikrishnan1994alopex) Bia simplified that neural ALOPEX family further. Bia, 2001 (https://www.protimroy.com/pro-log/alopex-partial-negative-result/#ref-bia2001alopexb)

Those papers establish the historical family around repeated perturbation, observed consequence, and retained correlation. Later variants in this repository alter the state representation, measurement channel, and actuator and are therefore described by their explicit mechanisms rather than by name alone.

The primary historical baseline is now available rather than inferred from recovered code alone. Roy's 2023 MSc thesis reports that mini-batch ALOPEX-B on a 784→10 MNIST logistic model improved over SGD but did not converge as quickly as Adam, while a gradient-seeded direction variant reported lower training loss in fewer epochs than both Adam and SGD in that small-model experiment. The thesis also identifies the one-global-error/high-dimensional search problem explicitly and proposes fused GPU execution and momentum as future work. Roy, 2023 (https://www.protimroy.com/pro-log/alopex-partial-negative-result/#ref-roy2023thesis) These results are important historical evidence, but they are not evidence for hidden-layer credit assignment or SLM-scale training.

The general neural-training claim is evaluated below using the repository's own quality, depth, scale, and timing results together with external methods that address the same credit-assignment problem.

The five research threads are connected, but they answer different questions. Threads I–III are retrospective and evidence-led. Thread IV separates the strong general-competitiveness claim from the narrower hypotheses that remain unresolved. The former Thread V outlined an unexecuted SLM-scale test; that proposal is archived, not the next experiment.

Literature / external evidenceFrozen empirical evidenceDerived / analytical conclusionHypothesis / future testLimitation / evidence boundary

### Research questions

This retrospective is organized around four empirical questions rather than one optimizer leaderboard:

- What information does each intervention actually observe? 
- Does making a directional coefficient exact improve learning when credit space, memory, and actuator are held fixed? 
- What changes when the persistent object becomes a learned credit map rather than a correlation trace? 
- How do quality, depth, parameter scale, and systems cost change together—and what evidence would actually close the neural-training hypothesis? 

The article therefore keeps mechanism experiments, full-quality comparisons, systems measurements, historical audits, and teaching models as distinct evidence classes. A positive result in one class does not establish another.

### Literature review: alternatives to conventional backpropagation

The relevant literature is heterogeneous because “without backpropagation” can refer to different information constraints. The methods below are grouped by the information they use and by the credit-assignment problem they solve.

Function-value and zeroth-order optimization. SPSA estimates update directions from paired objective evaluations without coordinatewise derivatives. Spall, 1992 (https://www.protimroy.com/pro-log/alopex-partial-negative-result/#ref-spall1992spsa) Modern random-direction and derivative-free analyses make the dependence on dimension, structure, and oracle assumptions explicit. Nesterov & Spokoiny, 2017 (https://www.protimroy.com/pro-log/alopex-partial-negative-result/#ref-nesterov2017random), Larson et al., 2019 (https://www.protimroy.com/pro-log/alopex-partial-negative-result/#ref-larson2019dfo), Liu et al., 2020 (https://www.protimroy.com/pro-log/alopex-partial-negative-result/#ref-liu2020primer) MeZO demonstrates an in-place zeroth-order implementation for pretrained language-model fine-tuning, including nondifferentiable task objectives, while DeepZero adds coordinate structure, sparsity, and feature reuse for from-scratch deep-network training. Malladi et al., 2023 (https://www.protimroy.com/pro-log/alopex-partial-negative-result/#ref-malladi2023mezo), Chen et al., 2024 (https://www.protimroy.com/pro-log/alopex-partial-negative-result/#ref-chen2024deepzero) These methods establish that forward-only or function-value optimization can be practical in selected settings; their access assumptions and training regimes differ from ALOPEX's feed-forward CIFAR experiments.

Forward-mode directional derivatives. Forward-mode automatic differentiation computes exact directional derivatives without a reverse-mode pass. Baydin et al., 2018 (https://www.protimroy.com/pro-log/alopex-partial-negative-result/#ref-baydin2018ad), Baydin et al., 2022 (https://www.protimroy.com/pro-log/alopex-partial-negative-result/#ref-baydin2022forward) Subsequent work reduces variance by changing direction choice, localizing objectives, or perturbing activations rather than full parameter vectors. Fournier et al., 2023 (https://www.protimroy.com/pro-log/alopex-partial-negative-result/#ref-fournier2023forward), Ren et al., 2023 (https://www.protimroy.com/pro-log/alopex-partial-negative-result/#ref-ren2023forwardlocal), Bacho & Chu, 2024 (https://www.protimroy.com/pro-log/alopex-partial-negative-result/#ref-bacho2024forward) This literature directly motivates the article's distinction between directional measurement exactness and coverage of the hidden-credit space.

Perturbation-based local credit. Weight perturbation and node perturbation estimate credit from changes in global outcome produced by local interventions. Analyses show that the intervention space affects learning efficiency and variance. Werfel et al., 2005 (https://www.protimroy.com/pro-log/alopex-partial-negative-result/#ref-werfel2005curves), Dalm et al., 2023 (https://www.protimroy.com/pro-log/alopex-partial-negative-result/#ref-dalm2026node), Züge et al., 2023 (https://www.protimroy.com/pro-log/alopex-partial-negative-result/#ref-zuge2023perturbation) Activation-Space ALOPEX belongs to this broad class because it moves the intervention from parameters into hidden activations while preserving a downstream consequence measurement.

Fixed and learned feedback pathways. Feedback alignment shows that useful error signals can be transmitted through feedback weights that are not equal to the forward weights; direct feedback alignment routes output error directly to hidden layers through fixed random projections. Lillicrap et al., 2014 (https://www.protimroy.com/pro-log/alopex-partial-negative-result/#ref-lillicrap2016feedback), Nøkland, 2016 (https://www.protimroy.com/pro-log/alopex-partial-negative-result/#ref-nokland2016direct) Synthetic gradients instead train a predictor of downstream credit so modules can update without waiting for the complete downstream computation. Jaderberg et al., 2017 (https://www.protimroy.com/pro-log/alopex-partial-negative-result/#ref-jaderberg2017synthetic) Learned Credit-Map Hybrid is closest to this learned-credit family: it uses sparse hidden JVP observations to update a reusable output-to-hidden operator, then applies AdamW to the reconstructed parameter evidence.

Energy-based and predictive-coding methods. Equilibrium propagation computes objective gradients in an energy-based network through free and weakly clamped relaxation phases rather than a conventional reverse-mode backward pass. Scellier & Bengio, 2017 (https://www.protimroy.com/pro-log/alopex-partial-negative-result/#ref-scellier2017equilibrium) Predictive-coding work subsequently showed how local inference dynamics can approximate backpropagated gradients on differentiable computation graphs. Millidge et al., 2020 (https://www.protimroy.com/pro-log/alopex-partial-negative-result/#ref-millidge2020predictive) PC-ALM extends this line with layer-local primal-dual dynamics and explicit dual variables that accumulate constraint errors. In linear networks, Seely and Gould show that the equilibrium multipliers recover exact backpropagation credit; their nonlinear experiments cover residual MLPs through depth 128. Seely & Gould, 2026 (https://www.protimroy.com/pro-log/alopex-partial-negative-result/#ref-seely2026pcalm)

Local objectives that change the training problem. Forward-Forward removes the conventional backward pass by training each layer with positive and negative data under a local goodness objective. Hinton, 2022 (https://www.protimroy.com/pro-log/alopex-partial-negative-result/#ref-hinton2022forwardforward) This is a different methodological choice from estimating the gradient of the original supervised objective. It is included because it demonstrates that some backprop-free methods change the objective rather than only changing how credit for a fixed objective is transported.

The literature therefore separates at least three questions that are sometimes conflated: whether derivatives are available, whether the global supervised objective is retained, and whether credit is transported globally or generated from local dynamics. The ALOPEX branches in this article occupy different points in that space: Two-Timescale Activation-Space ALOPEX is derivative-free, Matched-JVP Control and Learned Credit-Map Hybrid use directional derivatives, and Learned Credit-Map Hybrid additionally learns a credit map and uses AdamW actuation.

### Terminology used throughout the article

SearchEvidence status13 / 13 rows

Fixed nomenclature used throughout the ALOPEX article

 |  |  |  |  |  | 

 | Activation-JVP ALOPEX | Early HFD / HFD v0.1 | Replaces finite activation consequence with exact activation-space directional derivatives while retaining C/S-style state. | Exact directional derivatives / JVPs | C/S normalization; custom clipped actuator | Mechanism source partially recovered

 | Activation-Space ALOPEX | v43 | Perturbs hidden activations/preactivations and reconstructs local parameter evidence from downstream consequence. | No analytic derivative required for sensor | Persistent correlative state; custom actuator | Recovered historical branch

 | ALOPEX | historical family name | Historical family based on perturbation, observed consequence, and correlation. | Family-dependent | Family-dependent | Historical literature

 | Block-Replay ALOPEX | v13 | Restricts each replayed intervention to one layer or block to improve spatial attribution. | No analytic derivative required | Block-local persistent replay credit | Recovered historical branch

 | Coordinate-JVP Adam | Coordinate-HFD | Sparse coordinate JVP control with Adam-style first/second moments and decoupled decay. | Sparse coordinate JVP | Adam m/v; Adam-style actuator | Recorded historical control

 | Gradient-Seeded ALOPEX | v10 | Makes the gradient-seeded warmup access contract explicit before stochastic ALOPEX updates. | Gradient during warmup; later stochastic updates | Correlative state | Recovered historical branch

 | Historical-Credit ALOPEX | v11 | Credits the previous update from later loss change rather than explicit antithetic probes. | No analytic derivative required | Matrix-aware persistent state | Recovered historical branch

 | Learned Credit-Map Hybrid | HFD-JP | Learns an output-to-hidden credit map from sparse hidden/logit JVP supervision and actuates reconstructed evidence with AdamW. | Sparse hidden/logit JVP supervision | Learned A + Adam/AdamW moments and actuation | Recorded CIFAR/scaling/depth/timing evidence

 | Matched-JVP Control | Forward-CS | Sensor-control branch replacing finite probes with matched per-example directional JVP coefficients. | Exact JVP | Same repaired C/S comparison target and custom actuator | Verified archival 2-seed pilot

 | Mini-Batch Correlative ALOPEX | BIA / v8 | Recovered PyTorch translation, distinct from the available TensorFlow V8 notebook using compute_gradients at epoch zero. | Gradient-seeded warmup in recovered default; later stochastic updates | BIA-style stochastic state | Primary thesis located; code equivalence unresolved

 | Same-Batch Replay ALOPEX | v12 | Replays the previous batch after the update to measure the consequence on the same examples. | No analytic derivative required | Persistent replay credit | Recovered historical branch

 | Temporal-Credit ALOPEX | ALOPEX-TC | Separate recurrent program for long-horizon temporal credit. | Separate experimental line | Temporal credit state | Not adjudicated by feed-forward closure

 | Two-Timescale Activation-Space ALOPEX | FS-2T | Derivative-free activation-space branch with structured persistent C/S plus a current transient path. | Function evaluations only | Structured persistent C/S + transient; custom actuator | Repaired mechanism + short pilot

“Directional derivative” is used generically for JVP-based sensing. Parameter-JVP ALOPEX is the parameter-space branch; Activation-JVP ALOPEX is the hidden-activation branch; Matched-JVP Control is the controlled sensor substitution for Two-Timescale Activation-Space ALOPEX; and Learned Credit-Map Hybrid is the learned-credit method with AdamW actuation. Legacy version IDs are retained only for provenance.

Reader evidence data (https://www.protimroy.com/pro-log/assets/alopex/evidence-5d9d5dcb81e4.json)  · Archived verification report (https://www.protimroy.com/pro-log/assets/alopex/archived-verification-b50c62f7cd9a.md)

The verification report is an archived record, not a local rerun. Its historical early-HFD recovery status was later updated; see the recovery section below. The separate schema-v2 campaign remains staging: it cannot support new headline performance, causal, or multiseed conclusions until complete and its release checks pass.

Evidence and provenance

###### Thread I — A correlative learner meets credit assignment

A small perturbation of parameters Δθ\Delta\theta changes a differentiable loss approximately by

ΔL≈∇θL⊤Δθ.\Delta L \approx \nabla_\theta L^\top \Delta\theta.

Even if the scalar ΔL\Delta L is measured perfectly, it is one inner product. Many possible gradients are consistent with that one number. This is an identifiability problem before it is a noise problem.

SPSA made an important version of this trade explicit: two function evaluations can estimate a stochastic gradient without a query count that grows directly with parameter dimension. Spall, 1992 (https://www.protimroy.com/pro-log/alopex-partial-negative-result/#ref-spall1992spsa) That sits inside a much broader stochastic-approximation and gradient-free lineage, from Robbins–Monro and Kiefer–Wolfowitz to modern random-direction methods. Robbins & Monro, 1951 (https://www.protimroy.com/pro-log/alopex-partial-negative-result/#ref-robbins1951stochastic), Kiefer & Wolfowitz, 1952 (https://www.protimroy.com/pro-log/alopex-partial-negative-result/#ref-kiefer1952stochastic), Nesterov & Spokoiny, 2017 (https://www.protimroy.com/pro-log/alopex-partial-negative-result/#ref-nesterov2017random), Liu et al., 2020 (https://www.protimroy.com/pro-log/alopex-partial-negative-result/#ref-liu2020primer) But constant query count is not constant information. As dimensionality rises, the variance and geometry of the estimator become decisive.

The recovered Mini-Batch ALOPEX-BIA translation in this repository is treated as a starting instrument with a limited view of causality. It keeps coordinate-specific direction state, but a scalar consequence controls stochastic decisions across a large parameter set. It is not correct to say that every coordinate moves identically. It is correct to say that the observed consequence is globally compressed.

Recovered-code audit · not thesis attribution

### Eight source observations define what the historical starting point actually supports.

 | ID | Observation | Recovered-source finding | Interpretation boundary

 | RC-01 | Gradient access | Epoch 0 seeds directions with loss.backward() on every minibatch by default. | Recovered translation is not strictly gradient-free by default.

 | RC-02 | Spatial credit | One global probability controls coordinate-specific stored directions and random keep/flip draws. | Global probability is not dense per-parameter loss credit.

 | RC-03 | Loss pairing | Pre/post losses are evaluated on the same minibatch. | The suspected cross-batch subtraction defect is not supported by this translation.

 | RC-04 | Feedback timing | Previous-step loss difference controls the next movement. | Delay is verified source ordering; whether it is harmful is a separate empirical question.

 | RC-05 | Initialization | Loss difference, probability, denominator and random directions are explicitly initialized. | Undefined initialization is not supported for this translation.

 | RC-06 | Objective | Manual softmax + 1e-5 before log differs from stable standard cross-entropy. | Objective identity must be held fixed in comparisons.

 | RC-07 | Architecture | Default recovered model is 784→10 logistic regression, 7,850 parameters. | It cannot establish hidden-layer credit assignment.

 | RC-08 | Protocol | Defaults specify seeds/epochs/test evaluation but are configuration, not executed-run evidence. | Equal epochs do not imply equal compute or repeated-run uncertainty.

The recovered translation also corrected one suspected defect in the historical story. Its pre/post losses are evaluated on the same mini-batch. The older hypothesis that it simply subtracts losses from unrelated consecutive batches is not supported by this source. The remaining timing issue is different: the measured consequence influences later stochastic motion, so the feedback can become stale as parameters and batches change.

That distinction becomes important later. One can improve statistical pairing without solving credit assignment. One can eliminate a timing confound without increasing spatial resolution. One can make a signal cleaner and still ask it to answer an underdetermined question.

Subsequent branches are compared by their explicit information contracts: what is measured, where the intervention is applied, what state persists, and how that state produces an update.

###### Gradient-Seeded → Block-Replay — measurement repairs reveal a credit problem

### Gradient-Seeded ALOPEX: make information access explicit

The recovered Gradient-Seeded ALOPEX notebook (legacy Gradient-Seeded ALOPEX) begins from a simple correction. If gradient information is used throughout the warmup epoch, implement and describe that honestly. Its warmup direction is

D←−sign⁡(∇θLB).D \leftarrow -\operatorname{sign}(\nabla_\theta L_B).

The point is less the exact warmup mechanism than the methodological lesson. “Gradient-free” and “backprop-free” are not decorative labels. They are access contracts. A method that consults a gradient, even only during initialization or warmup, occupies a different problem class from a method that can operate through score-only evaluation.

### Historical-Credit ALOPEX: make the measurement cheaper

Antithetic measurement can be expensive because it asks the objective to evaluate positive and negative interventions. Historical-Credit ALOPEX asked whether temporal credit could replace those extra measurements. Instead of explicit plus/minus consequence, it used historical loss change to credit the previous update:

Zt=(−ΔEt)Δθt−1.Z_t = (-\Delta E_t)\Delta\theta_{t-1}.

The intended advantage is fewer explicit intervention evaluations: a previous update is scored using a later objective evaluation.

The resulting loss difference is not attributable only to that update. The model changed, the sampled examples can change, and a global scalar still has to assign credit across many degrees of freedom.

### Same-Batch Replay ALOPEX: replay the same evidence

Same-Batch Replay ALOPEX repairs the temporal measurement by storing the previous batch's loss before an update, then replaying that same batch after the update:

ΔEt=L(θt;Bt−1)−Lstored(θt−1;Bt−1).\Delta E_t = L(\theta_t;B_{t-1}) - L_{\mathrm{stored}}(\theta_{t-1};B_{t-1}).

This replay asks whether the previous parameter move improved the same examples on which it was applied.

But measurement repair and credit repair are not the same thing.

If all layers moved, one replayed scalar can still fail to identify which layer's movement helped. Same-Batch Replay ALOPEX makes the consequence more interpretable while leaving spatial attribution compressed.

### Block-Replay ALOPEX: restrict what is allowed to move

Block-Replay ALOPEX addresses that ambiguity by updating only one layer or block per mini-batch. Now the replay reward can be associated with the component that changed:

Zℓ,t=rtΔWℓ,t−1.Z_{\ell,t}=r_t\Delta W_{\ell,t-1}.

This changes the intervention design by allowing only one layer or block to move, reducing the number of simultaneous causes associated with the replayed scalar.

That is the bridge to the later work. The use of persistent state and separated update rates also sits near the historical two-timescale ALOPEX and stochastic-approximation literature, though the recovered Historical-Credit through Block-Replay rules are not identical to those convergence settings. Sastry et al., 2002 (https://www.protimroy.com/pro-log/alopex-partial-negative-result/#ref-sastry2002timescale), Borkar, 1997 (https://www.protimroy.com/pro-log/alopex-partial-negative-result/#ref-borkar1997timescales)

This pattern is broader than ALOPEX. Derivative-free optimization becomes more tractable when structure limits the effective search space. General DFO surveys and random-direction analyses make clear that oracle structure, dimension, and direction design are part of the method contract. Larson et al., 2019 (https://www.protimroy.com/pro-log/alopex-partial-negative-result/#ref-larson2019dfo), Kozak et al., 2021 (https://www.protimroy.com/pro-log/alopex-partial-negative-result/#ref-kozak2021orthogonal) Random subspace results distinguish raw parameter count from useful optimization dimension. Li et al., 2018 (https://www.protimroy.com/pro-log/alopex-partial-negative-result/#ref-li2018intrinsic) DeepZero later makes a similar systems point for large models: scalable zeroth-order training requires coordinate, sparsity, and feature structure rather than treating the network as an undifferentiated flat vector. Chen et al., 2024 (https://www.protimroy.com/pro-log/alopex-partial-negative-result/#ref-chen2024deepzero)

The next recovered branch changed the intervention space from parameters to hidden representations.

###### Thread II — move the intervention into function space

Automatic differentiation separates two operations that ordinary backprop often fuses in practice: computing a derivative and choosing how that derivative travels through a network. Forward mode propagates tangents from inputs toward outputs; reverse mode propagates cotangents from outputs toward inputs. Baydin et al., 2018 (https://www.protimroy.com/pro-log/alopex-partial-negative-result/#ref-baydin2018ad)

For a scalar objective LL and direction uu, a JVP can provide the exact directional derivative

JL(θ)u=∇θL⊤u.J_L(\theta)u = \nabla_\theta L^\top u.

That coefficient is exact for the chosen direction. It is not the full gradient unless enough independent directions are measured or some additional structural assumption reconstructs the missing components.

Forward-gradient work makes this distinction explicit. Baydin et al., 2022 (https://www.protimroy.com/pro-log/alopex-partial-negative-result/#ref-baydin2022forward) Subsequent forward-gradient studies focus directly on the variance and alignment gap that appears when directional measurements replace reverse-mode credit. Fournier et al., 2023 (https://www.protimroy.com/pro-log/alopex-partial-negative-result/#ref-fournier2023forward), Bacho & Chu, 2024 (https://www.protimroy.com/pro-log/alopex-partial-negative-result/#ref-bacho2024forward) Related local-learning work shows that moving perturbations into activation space can reduce variance and shorten the credit path. Ren et al., 2023 (https://www.protimroy.com/pro-log/alopex-partial-negative-result/#ref-ren2023forwardlocal)

Activation-Space ALOPEX belongs in this second family of ideas, while retaining ALOPEX-style persistence. Perturbation learning has a longer neural lineage of its own—weight perturbation, node perturbation, and dynamic perturbation all ask how much useful credit can be recovered from consequences without ordinary reverse-mode transport. Werfel et al., 2005 (https://www.protimroy.com/pro-log/alopex-partial-negative-result/#ref-werfel2005curves), Dalm et al., 2023 (https://www.protimroy.com/pro-log/alopex-partial-negative-result/#ref-dalm2026node), Züge et al., 2023 (https://www.protimroy.com/pro-log/alopex-partial-negative-result/#ref-zuge2023perturbation)

Its conceptual move is:

- intervene at a hidden site; 
- measure the downstream loss consequence of that intervention; 
- preserve per-example consequence rather than collapsing the batch too early; 
- use cached local activity to reconstruct parameter evidence; 
- accumulate persistent correlation over repeated measurements. 

The frozen Activation-Space ALOPEX mathematical contract makes that sequence explicit: hidden interventions preserve per-example consequence, cached local inputs realize hidden credit into parameter evidence, and the probe radius follows activation scale.

Activation-Space ALOPEX · frozen mathematical contract

#### Intervene in hidden space, then reconstruct local parameter evidence.

a=XW1⊤+b1,ak±=a±σξka=XW_1^\top+b_1,\qquad a_k^\pm=a\pm\sigma\xi_k

Hidden preactivations are perturbed rather than every scalar weight.

ck,b=Eb(ab−σξk,b)−Eb(ab+σξk,b)2σ,g^afav=1K∑k=1Kckξkc_{k,b}=\frac{E_b(a_b-\sigma\xi_{k,b})-E_b(a_b+\sigma\xi_{k,b})}{2\sigma},\qquad \widehat g_a^{\mathrm{fav}}=\frac1K\sum_{k=1}^Kc_k\xi_k

Keep the consequence per example and per sampled direction.

sW1=(g^afav)⊤XB,sb1=mean⁡B(g^afav)s_{W_1}=\frac{(\widehat g_a^{\mathrm{fav}})^\top X}{B},\qquad s_{b_1}=\operatorname{mean}_B(\widehat g_a^{\mathrm{fav}})

Cached local inputs turn hidden credit into first-layer parameter evidence.

σt=max⁡ ⁣(σmin⁡,rtRMS⁡EMA(a))\sigma_t=\max\!\left(\sigma_{\min},r_t\operatorname{RMS}_{\mathrm{EMA}}(a)\right)

The finite-difference radius follows the running activation scale.

e=q(y)−softmax⁡(z),sW2=e⊤h/Be=q(y)-\operatorname{softmax}(z),\qquad s_{W_2}=e^\top h/B

The frozen hybrid output head uses a supervised local signal.

The intervention has changed from “which weight change caused this?” to “which hidden representation change mattered downstream?”

Function-space intervention changes the dimensionality and structure of the measurement interface, not the objective itself. An activation perturbation remains useful only insofar as downstream loss changes provide task-relevant credit.

This is a representational argument, not a claim that the neural-network loss surface or function space can be faithfully reduced to two dimensions.

Activation-JVP ALOPEX then swaps the finite activation-consequence sensor for an exact activation-space directional derivative while retaining modernized correlative dynamics. The recovered source records the following ordering: persistent correlation is updated first, the slower scale observes the newly updated credit squared, and the normalized signal drives a clipped additive step.

Early HFD v0.1 · recovered digits source

#### Exact hidden JVPs changed the sensor, not the C/S actuator.

Ct=ρCt−1+(1−ρ)MtC_t=\rho C_{t-1}+(1-\rho)M_t

St=νSt−1+(1−ν)Ct2S_t=\nu S_{t-1}+(1-\nu)C_t^2

Pt=CtSt+ϵ,θt+1=θt+ηclip⁡(Pt,−c,c)P_t=\frac{C_t}{\sqrt{S_t}+\epsilon},\qquad \theta_{t+1}=\theta_t+\eta\operatorname{clip}(P_t,-c,c)

S observes the newly updated persistent credit, not raw M squared.

### The repaired derivative-free branch: Two-Timescale Activation-Space ALOPEX

Two-Timescale Activation-Space ALOPEX returns to a strictly derivative-free sensor while preserving the function-space move. It measures antithetic per-example hidden consequence at unchanged parameters, stores persistent credit in a bilateral low-rank basis, retains a full stateless transient path for current evidence, then combines the two only at actuation. Periodic basis refresh aligns the new basis before state transport; the elementwise transport used for the slower scale remains a documented heuristic rather than exact covariance transport.

Two-Timescale Activation-Space ALOPEX · repaired derivative-free branch

#### Persistent low-rank credit and a full stateless transient path coexist.

g~i,b=1K∑kℓb(ai−σiξkb)−ℓb(ai+σiξkb)2σiξkb\widetilde g_{i,b}=\frac1K\sum_k\frac{\ell_b(a_i-\sigma_i\xi_{kb})-\ell_b(a_i+\sigma_i\xi_{kb})}{2\sigma_i}\xi_{kb}

Antithetic per-example consequence is measured at each hidden preactivation site.

Mt=(goutU)⊤(hinV)BM_t=\frac{(g_{\mathrm{out}}U)^\top(h_{\mathrm{in}}V)}{B}

Bilateral bases compress current local weight credit into persistent coordinates.

Ct=ρCt−1+(1−ρ)Mt,St=νSt−1+(1−ν)Ct2C_t=\rho C_{t-1}+(1-\rho)M_t,\qquad S_t=\nu S_{t-1}+(1-\nu)C_t^2

Pt=clip⁡ ⁣(CtSt+ϵ,−umax⁡,umax⁡),ΔWpersistent=UPtV⊤P_t=\operatorname{clip}\!\left(\frac{C_t}{\sqrt{S_t}+\epsilon},-u_{\max},u_{\max}\right),\qquad \Delta W_{\mathrm{persistent}}=UP_tV^\top

The persistent component is lifted back to the full weight matrix.

gfresh=clip⁡ ⁣(gRMS⁡(g)+ϵ,−umax⁡,umax⁡),ΔWtransient=gfresh⊤hinBg_{\mathrm{fresh}}=\operatorname{clip}\!\left(\frac{g}{\operatorname{RMS}(g)+\epsilon},-u_{\max},u_{\max}\right),\qquad \Delta W_{\mathrm{transient}}=\frac{g_{\mathrm{fresh}}^\top h_{\mathrm{in}}}{B}

Fresh current credit keeps an uncompressed stateless path.

ΔW=λpΔWpersistent+λtΔWtransient,W←W+ηΔW\Delta W=\lambda_p\Delta W_{\mathrm{persistent}}+\lambda_t\Delta W_{\mathrm{transient}},\qquad W\leftarrow W+\eta\Delta W

Both paths combine only at actuation.

C′=Ru⊤CRv,S′≈∣Ru∣⊤S∣Rv∣C'=R_u^\top C R_v,\qquad S'\approx |R_u|^\top S|R_v|

C transports as coordinates during basis refresh; elementwise S transport is heuristic rather than covariance-exact.

The persistent C/S state can denoise repeated evidence, but after a change in the local objective, the same memory can continue to justify updates using stale credit. That tradeoff follows from the documented recurrence; it does not require a toy simulation to establish.

The four-axis decomposition is the comparison framework for the rest of the article. A method may change one axis without changing the others. A complete-method result that changes all four axes cannot attribute the improvement to one mechanism.

The later matched sensor control isolates the measurement channel while retaining the repaired C/S comparison target.

###### Exactness is not coverage

Suppose the useful hidden credit is gg, but the learner observes only directions in the columns of UU. Even if every directional coefficient is exact, the learner can reconstruct at most the component of gg represented by the observed span.

If PUP_U is the projector onto that span,

g=PUg+(I−PU)g.g = P_Ug + (I-P_U)g.

Exact measurement can improve the first term. It does not reveal the second.

The distinction is algebraic: exactness describes the directional coefficient, whereas coverage describes the span of measured directions. Exactness is a property of the coefficient. Coverage is a property of the measurement basis.

A finite central difference and an exact JVP differ in coefficient error, but both still observe only the chosen directions. The parallel parameter-space Parameter-JVP branch makes the distinction explicit through a finite-rank coverage operator.

Parameter-JVP ALOPEX · coverage geometry

#### Exact directional coefficients still pass through a rank-limited observation operator.

L(θ+σu)−L(θ−σu)2σ=g⊤u+O(σ2)\frac{L(\theta+\sigma u)-L(\theta-\sigma u)}{2\sigma}=g^\top u+O(\sigma^2)

c^(u)=−DuL u\widehat c(u)=-D_uL\,u

An exact JVP removes the truncation term for the chosen direction.

c^K=−1K∑k=1K(g⊤uk)uk=−AKg\widehat c_K=-\frac1K\sum_{k=1}^K(g^\top u_k)u_k=-A_Kg

AK=1K∑k=1Kukuk⊤,rank⁡(AK)≤KA_K=\frac1K\sum_{k=1}^Ku_ku_k^\top,\qquad \operatorname{rank}(A_K)\le K

Finite K bounds the realized directional coverage.

ui∈{−1/d,+1/d},E[uu⊤]=I/du_i\in\{-1/\sqrt d,+1/\sqrt d\},\qquad \mathbb E[uu^\top]=I/d

The frozen globally normalized Rademacher construction has a constant expectation scale.

Measurement exactness and reconstruction coverage are separate mathematical objects.

This result is restricted to the recorded short matched pilot and does not establish a general claim about JVPs in ALOPEX variants. The pilot is short, uses a small number of seeds, and tests one design. Persistent filtering, normalization, clipping, direction selection, and learning horizon can all mediate whether cleaner measurements alter final behavior.

Under the stated mechanism hypothesis, this result reduced support for sensor noise as the primary bottleneck.

Under the tested sensor-noise hypothesis, a matched exact directional measurement was expected to improve the repaired C/S comparison. No consistent improvement was observed across the two recorded calibration seeds. The subsequent branch therefore changed the persistent representation by learning reusable credit structure.

There is another subtlety. A normalized directional estimator can be unbiased in expectation over a random direction distribution while any one realized low-rank span remains incomplete. An expectation statement does not make one finite set of measured directions informationally complete. Online subspace-estimation work such as PETRELS is relevant precisely because a useful low-rank basis must itself be estimated and tracked when the underlying geometry changes. Chi et al., 2012 (https://www.protimroy.com/pro-log/alopex-partial-negative-result/#ref-chi2013petrels)

This result motivated the subsequent learned-credit branch, which changed the persistent representation rather than only the sensor.

###### Thread III — learn the credit map

For example bb at hidden site ii, Learned Credit-Map Hybrid predicts hidden credit from the current output residual ebe_b:

g^i,b=sbAi,teb.\widehat g_{i,b}=s_bA_{i,t}e_b.

The ordering is crucial. Ai,tA_{i,t} is the old learned operator. It predicts before the current observation arrives.

Sparse hidden-space JVPs then measure selected directional information about the current local Jacobian. Those observations update the operator:

Ai,t+1=Ai,t+Ui[mean⁡b(Mi,b/sb)−Ui⊤Ai,t].A_{i,t+1}=A_{i,t}+U_i\left[ \operatorname{mean}_b(M_{i,b}/s_b)-U_i^\top A_{i,t} \right].

The new observation does not retroactively improve the prediction that was already used for the current step. It trains future credit.

This makes AA qualitatively different from C/S. C/S integrates evidence along repeated directions. AA is a learned map from output condition to hidden credit, conceptually closer to learned/synthetic credit mechanisms than to a pure stochastic correlation trace. Jaderberg et al., 2017 (https://www.protimroy.com/pro-log/alopex-partial-negative-result/#ref-jaderberg2017synthetic), Maheswaranathan et al., 2018 (https://www.protimroy.com/pro-log/alopex-partial-negative-result/#ref-maheswaranathan2019guided)

Predicted hidden credit is realized locally into parameter evidence, after which Learned Credit-Map Hybrid switches actuator families entirely: reconstructed evidence drives Adam first/second moments, bias correction, and decoupled weight decay.

Learned Credit-Map Hybrid · local realization + AdamW

#### The learned-credit branch changes both persistent representation and actuator.

GW=δa⊤hinB,Gb=mean⁡B(δa)G_W=\frac{\delta a^\top h_{\mathrm{in}}}{B},\qquad G_b=\operatorname{mean}_B(\delta a)

Predicted hidden credit is realized locally into parameter evidence.

mt=β1mt−1+(1−β1)Gt,vt=β2vt−1+(1−β2)Gt2m_t=\beta_1m_{t-1}+(1-\beta_1)G_t,\qquad v_t=\beta_2v_{t-1}+(1-\beta_2)G_t^2

Adam moments track reconstructed parameter evidence G, not C/S.

m^t=mt1−β1t,v^t=vt1−β2t\widehat m_t=\frac{m_t}{1-\beta_1^t},\qquad \widehat v_t=\frac{v_t}{1-\beta_2^t}

θt=(1−ηtλ)θt−1−ηtm^tv^t+ϵ\theta_t=(1-\eta_t\lambda)\theta_{t-1}-\eta_t\frac{\widehat m_t}{\sqrt{\widehat v_t}+\epsilon}

Decoupled weight decay and adaptive descent complete the actuator.

This is why Learned Credit-Map Hybrid cannot be described as “the same ALOPEX state with a better sensor.” It changed the persistent representation and the actuator. Kingma & Ba, 2015 (https://www.protimroy.com/pro-log/alopex-partial-negative-result/#ref-kingma2015adam), Loshchilov & Hutter, 2019 (https://www.protimroy.com/pro-log/alopex-partial-negative-result/#ref-loshchilov2019adamw)

The recorded distinction remains explicit: the old learned operator predicts credit for the current step; new directional observations supervise the operator used on subsequent steps. No browser micro-run is presented as canonical training evidence.

This identity distinction is required for causal attribution. Relative to repaired C/S, Learned Credit-Map Hybrid changes the form of persistent memory, the supervision of that memory, the current-credit predictor, and the actuator. The complete-method result is evidence about Learned Credit-Map Hybrid as a combined method; it is not a causal ablation isolating the Jacobian prior.

The canonical CIFAR result remains bounded. In the canonical shallow residual-MLP comparison, Learned Credit-Map Hybrid stayed within the project's predeclared five-percentage-point practical gap criterion relative to AdamW. It did not close the gap, establish equivalence, or win on accuracy.

The canonical comparison contains only three paired training seeds. The recorded observations and their arithmetic summaries must therefore be interpreted as small-sample evidence, not as an equivalence claim.

A learned credit map also creates new failure modes. It can be stale. It can average away example-conditioned structure. It can be biased by its own prediction family. A shared output-to-hidden operator can fail when two examples share predictor inputs but require different hidden credit.

Learned Credit-Map Hybrid combines a learned credit model with sparse directional supervision and AdamW actuation. This places it in a broader class of methods that alter the credit pathway, including feedback alignment, direct feedback alignment, and synthetic-gradient methods. Lillicrap et al., 2014 (https://www.protimroy.com/pro-log/alopex-partial-negative-result/#ref-lillicrap2016feedback), Nøkland, 2016 (https://www.protimroy.com/pro-log/alopex-partial-negative-result/#ref-nokland2016direct), Jaderberg et al., 2017 (https://www.protimroy.com/pro-log/alopex-partial-negative-result/#ref-jaderberg2017synthetic) Relative to the historical ALOPEX formulations, the mechanism now contains additional learned state and a different actuator.

###### Scaling and systems — where the remaining gap becomes structural

Interpretation of the historical controls. FS-2T/Forward-CS changes more than coverage: the C/S actuator smooths C and its square; with nu=0.99 and negligible epsilon the first nonzero ratio approaches 10 (125 times the 0.08 cap) and constant-signal limit approaches 1 (12.5 times the cap). Basis moment transport is heuristic. The v70 CNN ladder is channel-DC-only, with an extra AdamW forward and unpaired initialization/loader RNG; the separate source repair is unexecuted. V42/v43 method bundles differ in head preconditioning, label smoothing and schedule; they are not isolated actuator comparisons. The recovered source includes v23–v42 material; the complete version-by-version lineage remains incomplete. The local full-text audit of Bia (2001) (https://github.com/protimroy/alopex_2026/blob/5a2780df1ff2398fec5a274b68dd6e0835d37ccc/reference/alopex-b.pdf) identifies Eq. (19) positive-decay smoothing and Eqs. (24)/(26) lagged error, with inconsistent signs in the printed sums (18)/(20)/(22). The sign-corrected implementation is not a paper-faithful empirical replication.

A fixed directional rank sounds attractive because it avoids storing or measuring a full dense Jacobian. But fixed rank does not imply fixed difficulty as depth grows.

A direction injected into an early hidden site must influence later transformations before the output can measure its consequence. Repeating that process across multiple sites creates suffix work. A persistent learned prior must also remain useful as the intervening representation changes.

The recorded scaling family shows an asymmetry: the tested width increases retained smaller Learned Credit-Map Hybrid/AdamW gaps than the tested depth increases.

### Methodology: what counts as one experiment

The empirical programme contains several different statistical objects. The training seed is the independent unit for the paired Learned Credit-Map Hybrid/AdamW quality summaries. Per-epoch evaluations from one trajectory are repeated measurements, not extra samples. Checkpoint-identical backend reruns repeat an outcome rather than creating a new one. Timing windows measure systems variance and are not pooled with training seeds. The historical CNN record contains replicate aggregates rather than recoverable paired seed identities.

For the canonical paired analysis, the training-seed difference and its exploratory Student-t interval are defined explicitly rather than inferred from unpaired method spreads.

Methodology · paired quality analysis

#### The statistical unit is the training seed, not the epoch.

ds=aAdamW,s−aHFD,s,d‾=1n∑sdsd_s=a_{\mathrm{AdamW},s}-a_{\mathrm{HFD},s},\qquad \overline d=\frac1n\sum_s d_s

d‾ ± t0.975,n−1sdn\overline d\ \pm\ t_{0.975,n-1}\frac{s_d}{\sqrt n}

With n=3, this interval is exploratory and conditional on the recorded paired design.

For the canonical cohort, n=3n=3. This is a training-seed interval conditional on one shared test set. It is not an equivalence test, a population confidence interval over new datasets, or justification for treating the scaling ladder as one larger sample.

Matching is equally important. Canonical pairs share initialization, first augmented batch, architecture, split, horizon, and step count. The narrative pilot and latest GPU pairs additionally record the full training-batch sequence hash. Equal steps still do not imply equal objective queries, JVP work, wall time, or memory.

Methodology · experimental units

### Do not pool experiments that answer different questions.

 | Cohort | Architecture | Seeds / unit | Horizon | Evaluation

 | canonical-shallow | residual MLP; W512, 7 hidden stages | 1523, 1524, 1525 | 50 epochs; 19,500 steps | official test

 | latest-gpu-depth32 | residual MLP; W512, 32 hidden stages | 1523, 1524, 1525 | 50 epochs; 19,500 steps | official test

 | mechanism-calibration | residual MLP; W512, 7 hidden stages | 1519, 1520 | 390 steps | held-out training validation

 | scaling-width1024 | residual MLP; W1024, 7 hidden stages | 3 paired seeds | 50 epochs; 19,500 steps | official test

 | scaling-width2048 | residual MLP; W2048, 7 hidden stages | 3 paired seeds | 50 epochs; 19,500 steps | official test

 | scaling-depth16 | residual MLP; W512, 16 hidden stages | 3 paired seeds | 50 epochs; 19,500 steps | official test

 | scaling-depth32 | residual MLP; W512, 32 hidden stages | 3 paired seeds | 50 epochs; 19,500 steps | official test

 | scaling-depth64 | residual MLP; W512, 64 hidden stages | incomplete; no completed pairs | 50 epochs planned | official test

 | historical-v70-cnn | Historical CNN Probe Extension; spatial_modes=1 (channel DC only); duplicate AdamW forward and unpaired arm RNG | 5 replicate aggregates | 1,170 steps | validation

Training / test examples50,000 / 10,000

Directional rank per hidden site16

Directions per full step (d7; d16=256, d32=512)112

Base learning rate0.001

Prior update rate1

Residual correctiondisabled · biased predictor

Minimum / strong mean-gap gates5 / 2 percentage points

Sample SD conventionddof = 1

A training seed is the independent unit for the paired quality summaries. Epochs inside one trajectory are repeated measurements, checkpoint-identical backend reruns are not new samples, and timing windows are not training seeds.

### Canonical result: keep the seeds visible

Frozen empirical result · three paired seeds

### The canonical shallow result is a small-n paired experiment.

Learned Credit-Map Hybrid57.79%SD 0.50 pp

AdamW60.93%SD 0.34 pp

Paired gap3.13 pp95% exploratory interval 2.711–3.556 pp

SeedLearned Credit-Map HybridAdamWGap5 pp gate

152357.25%60.55%3.30 ppmet

152458.24%61.20%2.96 ppmet

152557.89%61.03%3.14 ppmet

strong criterion ≤2 pppractical criterion ≤5 pp

Passing the 5 pp engineering gate does not establish parity or equivalence. The interval describes variation across the three recorded training seeds sharing one official CIFAR-10 test set.

Frozen trajectories · not extra samples

### The canonical gap emerges across the training horizon, not only at the endpoint.

Learned Credit-Map Hybrid · solidAdamW · dashed

Each line is one recorded seed. Connecting evaluations improves readability; it does not create additional observations or increase n beyond three paired runs.

### Width and depth quality are separate from parameter count

Frozen scaling evidence

### Width scaled farther than depth before the quality boundary failed.

0 pp2 pp strong5 pp practical6 pp

W512 · d7complete

3.13 pp

W1024 · d7complete

3.01 pp

W2048 · d7complete

4.12 pp

W512 · d16complete

4.37 pp

W512 · d32complete

5.16 pp

W512 · d32 · latest GPUcomplete-separate-snapshot

5.13 pp

Width branch: W512 → W1024 → W2048 remained inside the 5 pp engineering boundary, though none met the 2 pp stronger criterion.

Depth branch: d16 widened to 4.37 pp and the completed d32 cohort reached 5.16 pp. The separate latest d32 GPU snapshot remained at 5.127 pp.

The observed widening quality gap from depth 7 to 16 to 32 is frozen evidence. A proposed layerwise credit-attenuation explanation remains a hypothesis: the recovered per-layer off-policy diagnostic (https://github.com/protimroy/alopex_2026/blob/5a2780df1ff2398fec5a274b68dd6e0835d37ccc/hfd_prior_diagnostic_results/prior_diagnosis.json) records cosine alignment falling from 0.998 to 0.675 (fresh-mean oracle 0.721). This supports input-dependent hidden-credit degradation in that snapshot, but does not establish a unique causal account of the final accuracy gap.

Experiment scale trajectory · parameter count

### 33 parameters → 113.3 million

The feed-forward programme expanded by 3.43 million×, covering 6.54 orders of magnitude. The final point is SLM-scale by parameter count only—not by architecture, task difficulty, or demonstrated capability.

largest executed MLP113,315,850mechanism-scale execution

Mechanism / systems scale113.3M residual MLP3072 → 4096 → 6×4096 → 10

Parameters113,315,850Two-Timescale Activation-Space ALOPEX scaling campaign

What this experiment established

K=4, rank=64, changing minibatches, derivative-free consequence probes, no reverse-mode autodiff.

executed scaling reference; not a convergence benchmark

quality / convergence experimentmechanism-scale execution

Experiment ladderWhat changed at each scale

- 1 · XORProve the correlative update can solve a nonlinear toy network at all.33 params
- 2 · MNISTMove credit into hidden activation space and train a ~million-parameter MLP.814K
- 3 · CIFAR W512First canonical real-image residual-MLP Learned Credit-Map Hybrid comparison with matched AdamW.3.15M
- 4 · Width scalingHold seven hidden stages and expand W512 → W1024 → W2048.3.15M → 31.49M
- 5 · Depth scalingHold W512 and expand d7 → d16 → d32; quality gap worsens with depth.3.15M → 9.72M
- 6 · 100M+ mechanism scaleTest whether low-rank persistent function-space credit still executes when the MLP enters a small-language-model parameter regime.113.3M

Depth branch: parameter count was not the whole scaling problem

W512 · d16 · 5.52M3072 → 512 → 15×512 → 10

Learned Credit-Map Hybrid 58.33% vs AdamW 62.70%; gap 4.37 pp.

frozen 3-seed scaling result

W512 · d32 · 9.72M3072 → 512 → 31×512 → 10

Completed later depth-32 cohorts crossed the 5 pp practical gap boundary.

separate completed deep snapshot

Parameter count measures scale, not equivalence of evidence. The Learned Credit-Map Hybrid CIFAR points are full quality experiments; the 113.3M point demonstrates executable mechanism/system scale and must not be read as a 113M convergence or AdamW-competitive result.

The scale chart makes another distinction visible. The programme did reach a 113.3M-parameter residual MLP, roughly the parameter regime of a small language model, but that endpoint was a mechanism/scaling execution rather than a full convergence benchmark. The frozen CIFAR Learned Credit-Map Hybrid family contains the recorded quality comparisons; the 113.3M-parameter endpoint is classified separately as mechanism-scale execution. Parameter count therefore records how far the mechanism was pushed; it does not by itself upgrade the evidentiary strength of the result.

### Scaling is not competitiveness

The 113.3M result answers an engineering question: can the intervention, persistent state, and local update machinery still be expressed and executed when the MLP becomes very large? In that bounded sense, yes. The low-rank function-space state avoided a parameter-sized persistent C/S tensor, the probe count remained fixed, and the implementation could operate in a parameter regime associated with small language models.

But competitive neural training asks a harder question: does the credit signal remain accurate enough to train deep networks near a strong first-order reference? The internal evidence is much weaker there. In the archived Learned Credit-Map Hybrid family, the canonical shallow case was roughly three percentage points behind matched AdamW, depth 16 widened to roughly four and a half points, and the completed depth-32 cohorts crossed the declared five-point practical gap boundary. The 113.3M mechanism-scale run does not reverse that trend because it was not a 113M convergence benchmark.

The external PC-ALM comparison is evaluated in Thread IV because it addresses the same local-credit problem under a different method, task protocol, and compute contract. It is not part of the frozen ALOPEX evidence.

Canonical replay · verified evidence master

### Compare the evidence without hiding neighboring results.

Tables are primary. Search, filter and sort the rows; quantitative blocks can switch to charts generated from the same filtered data.

Frozen / verified-derived values

Quality / scaling

#### Width and depth stay visible together

SearchPractical gateEvidence

6 / 6 rows

Frozen Learned Credit-Map Hybrid versus AdamW width/depth evidence

 |  |  |  |  |  | 

 | W1024 · d7 | 58.53% | 61.54% | 3.01 pp | Inside ≤5 pp gate | scaling

 | W512 · d7 | 57.79% | 60.93% | 3.13 pp | Inside ≤5 pp gate | canonical

 | W2048 · d7 | 57.96% | 62.09% | 4.12 pp | Inside ≤5 pp gate | scaling

 | W512 · d16 | 58.33% | 62.70% | 4.37 pp | Inside ≤5 pp gate | scaling

 | W512 · d32 · latest | 57.86% | 62.99% | 5.127 pp | Outside ≤5 pp gate | latest GPU snapshot

 | W512 · d32 · historical | 58.00% | 63.16% | 5.16 pp | Outside ≤5 pp gate | scaling

The latest depth-32 snapshot is a separate GPU audit from the historical depth-32 scaling row. They remain separate rather than pooled.

Systems timing

#### Resident-step cost is a separate systems axis

Search

2 / 2 rows

Corrected resident-step timing snapshot

 |  |  |  |  | 

 | AdamW | 2.104 ms | 4 | 512 | 1

 | Learned Credit-Map Hybrid | 5.203 ms | 4 | 512 | 1

Learned Credit-Map Hybrid / AdamW ratio: 2.473×; delta: +3.099 ms. Separate 16-of-128 measurement-example protocol with FP16 tangent GEMM operands. One session. Process-wide memory peaks are not isolated optimizer-memory measurements.

Sensor control

#### The short mechanism pilot is not a final leaderboard

Search

4 / 4 rows

390-step mechanism calibration

 |  |  |  | 

 | Learned Credit-Map Hybrid | 44.14% | held-out-training-validation | 2

 | AdamW | 42.61% | held-out-training-validation | 2

 | Two-Timescale Activation-Space ALOPEX | 29.70% | held-out-training-validation | 2

 | Matched-JVP Control | 28.75% | held-out-training-validation | 2

2 seeds · 390-step mechanism calibration. Exact-JVP sensor substitution changed the two Two-Timescale Activation-Space ALOPEX outcomes by +0.04 pp and -1.94 pp.

CNN negative

#### Keep the failed extension in the same evidence surface

Search

2 / 2 rows

Historical CNN extension result

 |  |  |  |  | 

 | AdamW | 58.056% | 5 | 1170 | historical-negative

 | Historical CNN Probe Extension | 42.264% | 5 | 1170 | historical-negative

Historical gap: 15.792 pp. This branch/protocol is not Learned Credit-Map Hybrid CNN evidence.

Evidence provenance

Acceptance contract: publication/tests/integration/publication-data.test.mjs

Independent verification summary: reference_notebooks_with_scripts/backprop_free_blog_v1/backprop_free_blog_v1/VERIFIED_REPORT.md

Algorithm lineage boundary: reference_notebooks_with_scripts/backprop_free_blog_v1/backprop_free_blog_v1/LINEAGE.md

The corrected resident-step measurement for the depth-32 snapshot records Learned Credit-Map Hybrid at roughly 2.47× the AdamW step latency in that configuration.

Removing a conventional backward pass therefore did not establish a lower complete-step cost for Learned Credit-Map Hybrid.

Forward-only methods can trade reverse-mode memory for additional forward evaluations, tangent propagation, probe calls, state, offloading, or communication. Classical checkpointing already illustrates that memory and recomputation form a systems trade rather than a single scalar notion of efficiency. Chen et al., 2016 (https://www.protimroy.com/pro-log/alopex-partial-negative-result/#ref-chen2016checkpoint) MeZO reports an in-place zeroth-order implementation for large pretrained models with inference-like memory use and support for nondifferentiable task objectives. Malladi et al., 2023 (https://www.protimroy.com/pro-log/alopex-partial-negative-result/#ref-malladi2023mezo) But that systems result does not transfer automatically to Learned Credit-Map Hybrid, which retains a different set of states and derivative requirements.

A compute comparison therefore requires more than equal optimizer steps. Depending on the deployment question, the relevant budget may be objective queries, forward-equivalent work, JVPs, wall time, accelerator memory, host memory, or communication.

The same care applies to numerical validation. Some historical deep BF16 audits failed their relative-error gate; the isolated FP32 deep experiment passed its own numerical check. A numerical pass permits interpretation of that experiment. It does not convert a quality miss into a performance success.

Finally, the historical CNN extension recorded a large negative gap under a different branch/protocol. It is retained as historical negative evidence and is not classified as Learned Credit-Map Hybrid CNN evidence.

Negative results · retained in main text

### Rejected hypotheses are part of the result.

 | Hypothesis | Intervention | Observed result | What it ruled out | Evidence

 | More coordinate bandwidth fixes credit | Coordinate-JVP Adam CIFAR control | Did not materially close the historical gap | Bandwidth alone was not enough; the control already used Adam-style m/v. | historical control

 | An exact sensor fixes C/S | Matched-JVP Control matched sensor substitution | Mixed / no consistent improvement across the two calibration seeds | Removing finite-difference coefficient error did not create missing directional coverage. | 2-seed mechanism pilot

 | Smoothing the learned prior fixes Learned Credit-Map Hybrid | Prior-smoothing development ablation | Did not pass its declared improvement gate | Temporal smoothing alone did not remove the residual quality gap. | archived development record

 | Kernel fusion solves the remaining problem | Fused numerical variants | Some variants violated exactness checks | Systems optimization cannot trade away the mathematical contract. | numerical audit

 | Exact grouped normalization is automatically faster | Exact grouped-normalization path | Mathematically exact path was slower | Correctness and speed were separate gates. | systems audit

 | MLP results transfer to convolution automatically | Historical CNN Probe Extension | 42.264% vs 58.056% AdamW at 1,170 steps; 15.792 pp gap | The MLP result did not establish architecture transfer. | historical negative · 5 replicates

###### Thread IV — a bounded negative result at the end of the optimizer campaign

### Distinguish the problem classes

Avoiding conventional backpropagation can be motivated by different constraints:

- layer-local or biologically motivated credit assignment; 
- activation-memory limits; 
- absence of derivative access; 
- nondifferentiable objectives; 
- delayed or discrete system outcomes; 
- black-box interfaces that expose only scalar evaluations. 

A method addressing one constraint is not automatically a comparator for the others. PC-ALM is relevant here because the ALOPEX program had moved into the local credit-assignment problem for ordinary differentiable feed-forward networks.

### Internal evidence at the point of closure

The recorded Learned Credit-Map Hybrid results establish four facts relevant to that problem.

First, the canonical W512/d7 comparison gives Learned Credit-Map Hybrid about 57.79% accuracy and AdamW about 60.93%, a mean gap of approximately 3.13 percentage points across three paired seeds. Second, the gap increases in the recorded depth sweep: approximately 4.37 points at d16 and 5.16 points at d32. Third, the corrected resident-step timing snapshot records 5.203 ms for Learned Credit-Map Hybrid and 2.104 ms for AdamW, or approximately 2.47× the resident-step latency under the separate 16-of-128 measurement-example FP16-tangent protocol, not the FP32 quality cohort. Fourth, the 113.3M-parameter Two-Timescale Activation-Space ALOPEX result demonstrates mechanism execution at that parameter count; it is not a convergence or quality result.

These observations do not identify one cause for the quality gap. The depth microscope therefore keeps observed accuracy gaps separate from its non-empirical credit-retention model.

### What PC-ALM establishes

PC-ALM is an augmented-Lagrangian predictive-coding method. It treats hidden activations as optimization variables and introduces a layer-local dual variable for each layer constraint. The local dynamics perform primal descent and dual ascent. In the linear setting, the paper proves that the equilibrium multipliers recover the backpropagation credit signals while communication remains local. Seely & Gould, 2026 (https://www.protimroy.com/pro-log/alopex-partial-negative-result/#ref-seely2026pcalm)

For nonlinear residual MLPs, Seely and Gould report experiments through depth 128 and state that PC-ALM matches backpropagation performance across the tested width-depth regimes, including deep narrow networks in which standard predictive coding degrades. Seely & Gould, 2026 (https://www.protimroy.com/pro-log/alopex-partial-negative-result/#ref-seely2026pcalm) Their September 2026 Sakana AI publication extends the demonstration to residual MLPs through 1,000 layers on MNIST and reports performance within roughly two percentage points of backpropagation across that sweep. It also reports experiments on Fashion-MNIST, CIFAR-10, Tiny ImageNet, and ResNet-18 configurations. Sakana AI, 2026 (https://www.protimroy.com/pro-log/alopex-partial-negative-result/#ref-sakana2026pcalm1000)

The theoretical and empirical claims have different scopes. Exact recovery of backpropagation credit is established for the linear equilibrium analysis. The nonlinear results are empirical. The 1,000-layer result is a later public extension rather than part of the May paper's depth-128 nonlinear study.

### Why PC-ALM raises the bar without closing the question

The comparison is not a direct leaderboard because the implementations, architectures, tasks, and compute contracts differ. The decision follows from overlap in the scientific target.

Search8 / 8 rows

ALOPEX/HFD and PC-ALM evidence compared only on explicitly named dimensions; this is not a matched leaderboard

 |  |  |  | 

 | Black-box applicability | Derivative-free FS-2T can operate from function evaluations | Requires differentiable local network dynamics | PC-ALM does not address score-only black-box optimization

 | Credit mechanism | Sparse directional measurement plus persistent or learned reconstruction | Layer-local primal-dual inference | Different mechanisms

 | Exact-credit result | Exact only along measured JVP directions; unmeasured span must be reconstructed | Exact backpropagation credit at linear equilibrium | Exactness is established over different objects; only PC-ALM provides full backprop-credit equivalence in its linear equilibrium analysis

 | Extreme depth / scale | FS-2T reaches 113.3M parameters by width/parameter count; no competitive deep result | Public MNIST demonstration through d1000 | Parameter count and credit depth are separate scaling axes

 | Nonlinear depth | Recorded HFD-JP gap increases from d7 to d32 | Reported nonlinear residual-MLP experiments through d128 | PC-ALM depth range extends beyond the recorded HFD-JP sweep; protocols are not matched

 | Systems result | HFD-JP measured at ~2.47× AdamW resident-step latency in the separate 16/128-example FP16-tangent snapshot | Iterative local inference; reported setup scales inference iterations with depth | Neither record establishes a universal compute advantage

 | Target problem | Backprop-free/local hidden credit in differentiable networks | Layer-local hidden credit in differentiable networks | Direct problem overlap

 | Transformer / SLM evidence | No autoregressive Transformer/SLM training result; the 113.3M record establishes execution only | No Transformer/autoregressive language-model training result in the cited primary sources | The SLM-scale question remains empirically open; image-MLP depth results cannot be treated as a matched language-model result

The implication is specific. The repository contains (1) a Learned Credit-Map Hybrid quality gap that increased in the recorded depth sweep, (2) a corrected resident-step timing result above AdamW, and (3) no demonstrated quality result showing superiority over strong gradient baselines. PC-ALM addresses the same local-credit objective with an exact linear-equilibrium credit result and nonlinear residual-MLP experiments extending substantially beyond the recorded Learned Credit-Map Hybrid depth sweep. That invalidates any claim that ALOPEX is already the leading answer to local credit assignment; it does not establish how either method behaves on an autoregressive Transformer SLM.

On that evidence, the strongest claim must be withdrawn: the recorded experiments do not establish ALOPEX as a competitive general-purpose neural-network trainer. The absence of a matched language-model study at SLM scale limits generalization; it does not overturn the negative findings or mandate further training. PC-ALM is therefore a demanding external reference point, not the empirical result that closes the ALOPEX programme.

The failure modes separate into measurement accuracy, credit coverage, state staleness, architecture transfer, and systems cost. These dimensions matter independently: terms such as “exact,” “local,” and “forward-only” do not determine training quality or computational efficiency.

###### Thread V — the historical SLM proposal (not executed)

### Parameter count was demonstrated; language-model training was not

The 113.3M-parameter Two-Timescale Activation-Space ALOPEX experiment matters because it shows that the mechanism can be instantiated at a parameter count associated with small language models. It does not show that the method can train a language model, reach competitive validation loss, preserve long-horizon optimization stability, or do so at an acceptable compute budget.

That distinction is now central. Parameter scalability answers “can the state and update machinery exist at this size?” Training competitiveness asks a harder question: “does the method improve the model fast enough, accurately enough, and cheaply enough as the architecture and objective become language-model-like?”

The article therefore does not use the 113.3M result as an SLM result. It uses it as the upper endpoint of the current mechanism-scaling trajectory.

### PC-ALM is a stronger comparator, but not yet an SLM result

PC-ALM materially changes the evidence landscape for local credit assignment. Its linear analysis connects equilibrium multipliers to exact backpropagation adjoints, and its nonlinear evidence extends through very deep residual MLPs on image tasks. Seely & Gould, 2026 (https://www.protimroy.com/pro-log/alopex-partial-negative-result/#ref-seely2026pcalm), Sakana AI, 2026 (https://www.protimroy.com/pro-log/alopex-partial-negative-result/#ref-sakana2026pcalm1000) That is stronger depth evidence than the current ALOPEX record.

But the scope is not interchangeable with the next ALOPEX question. The cited PC-ALM paper and official reference implementation do not report Transformer or autoregressive language-model training. The public 1,000-layer result is a residual-MLP MNIST experiment, not a 1,000-layer language model. This does not weaken the PC-ALM result; it limits what can be inferred from it.

Consequently, PC-ALM falsifies one narrative—“ALOPEX remains compelling simply because it avoids a conventional backward pass”—without settling another: whether the particular activation-space measurement + persistent state + actuator combinations developed here have useful scaling behavior in SLM training.

### Why an SLM is a different stress test

A language model changes several interacting dimensions at once. Credit must move through repeated residual blocks, attention and feed-forward sublayers, normalization, embeddings and an autoregressive token loss. Sequence length changes activation-memory pressure. Weight sharing and repeated token statistics create structure that does not appear in the same form in the recorded CIFAR MLPs. The optimization target is evaluated over many token predictions rather than one image label.

None of those facts imply that ALOPEX will improve. They explain why an image-MLP comparison is not sufficient to assert failure or success at the language-model frontier.

The relevant hypotheses should therefore remain separated:

- Quality hypothesis. The validation-loss/perplexity gap to AdamW may remain large or grow with scale. 
- Scaling hypothesis. Activation-space intervention may avoid the parameter-dimensional degradation of naive parameter perturbation strongly enough that the gap behaves differently with width and depth. 
- Systems hypothesis. A forward-heavy method may trade extra directional/JVP work for a different memory profile; that trade must be measured rather than inferred. 
- Learned-credit hypothesis. A reusable credit operator may benefit from repeated Transformer structure, but its predictor bias, staleness, supervision cost and AdamW actuator remain confounds until ablated. 

### What would count as evidence

A credible SLM result cannot be “the code ran at 100M parameters.” It must report at least validation cross-entropy/perplexity against training tokens, wall-clock time, tokens per second, peak accelerator memory, forward/JVP/probe-equivalent work, failure rate across seeds, and the quality gap at matched budgets.

The same experiment should preserve the article's four-axis decomposition. A comparison that changes the sensor, state and actuator simultaneously can establish a complete-method result, but not which mechanism caused it. Therefore the full-method benchmark and the causal ablations must be reported separately.

The programme should also keep a strong null outcome. If the quality gap grows with model scale, if the method becomes substantially more expensive without a compensating memory advantage, or if long-horizon training becomes unstable, those are publishable negative results rather than reasons to change the benchmark after the fact.

###### Archived SLM-scale experiment design (not executed)

### Experimental question

For a fixed decoder-only Transformer family and fixed data pipeline, how does the gap between ALOPEX-family credit assignment and ordinary backpropagation change as model size increases from a tiny language model to roughly the 100M-parameter regime?

The primary comparator is AdamW with ordinary reverse-mode backpropagation. The ALOPEX side should include at least the strongest strictly derivative-free activation-space branch and the strongest learned/forward-credit branch whose implementation is sufficiently frozen to reproduce. Methods that use JVPs or AdamW actuation must be labelled as such; they are not to be described as derivative-free.

PC-ALM should remain an external literature reference unless and until there is a controlled Transformer implementation under the same training protocol. An image-MLP result should not be inserted into the SLM table as though it were a matched baseline.

### Scale ladder

The benchmark should use one architecture family and increase scale without changing the scientific question:

- mechanism stage: approximately 1–5M parameters, short deterministic runs used to validate update ordering, loss accounting and instrumentation; 
- small stage: approximately 10–30M parameters, enough training to expose optimization stability and early scaling behavior; 
- SLM stage: approximately 80–150M parameters, where the existing 113.3M mechanism-execution result can be replaced by an actual language-model training result. 

Exact widths, depths, sequence length, vocabulary, data mixture and token budget must be frozen before the comparative runs. The model family should remain conventional enough that a strong AdamW baseline is straightforward and reproducible.

### Matching rules

“Same number of optimizer steps” is not a sufficient budget. Each run should expose:

- training tokens consumed; 
- forward passes, backward passes, JVPs and perturbation probes; 
- forward-equivalent compute or measured accelerator time; 
- peak device memory and, if used, host/offload memory; 
- tokens per second; 
- validation cross-entropy and perplexity; 
- seed-to-seed variance and numerical failures. 

For the primary quality comparison, every method sees the same training data in the same order and the same validation split. For the systems comparison, report both matched-token and matched-wall-time views rather than selecting whichever makes one method look stronger.

### Causal ablations

The complete methods answer whether a practical recipe works. The mechanism question requires controlled ablations:

- finite activation consequence versus matched activation JVP while holding state and actuator fixed; 
- stateless versus persistent C/S credit under the same measurement channel; 
- fixed/random low-rank basis versus refreshed basis at matched directional budget; 
- learned credit map versus non-learned persistent state under a common actuator where technically possible; 
- custom ALOPEX actuation versus Adam/AdamW actuation when the available evidence representation permits both. 

These ablations prevent a positive or negative full-method result from being attributed to the wrong component.

### Decision rule

The article should not pre-write the outcome. Before running the scale ladder, freeze a competitiveness tolerance for validation loss/perplexity and a systems budget. Then interpret the result as follows:

- gap narrows or stays bounded with a meaningful systems advantage: continue the neural-training programme; 
- gap stays bounded but costs substantially more with no compensating constraint advantage: retain the scientific mechanism but not a competitiveness claim; 
- gap grows materially with scale or training becomes unstable: strengthen the current partial negative result into a scale-dependent negative result; 
- mixed outcome: report the regime boundary explicitly rather than collapsing it into “works” or “fails.” 

###### Evidence, limitations, and publication contract

The article labels frozen evidence, derived conclusions, limitations, literature, and prospective hypotheses at the point where each claim appears. This guards against a recurring failure in technical communication: a smooth narrative can make heterogeneous evidence sound equally certain.

The retrospective has several hard boundaries.

Threats to validity

### Three different uncertainty classes should not be collapsed into one disclaimer.

Internal / statistical

- Only three paired seeds support the canonical and completed scaling quality summaries.
- Paired initialization and batch hashes reduce known noise sources but do not eliminate tuning or implementation confounds.
- Epochs within one trajectory and checkpoint-identical backend reruns are not independent replications.
- The pilot is a sensor control inside C/S; comparisons with Learned Credit-Map Hybrid also change memory and actuation.
- No multiplicity-adjusted inference is claimed across the scaling ladder.

External / construct

- Positive quality evidence is limited to a residual-MLP CIFAR-10 family.
- The historical CNN result belongs to another branch and is negative.
- Autoregressive Transformers and SLM training remain untested by the neural-training evidence; LoRA, agents, verifier objectives and continual learning are separate untested regimes.
- Equal optimizer steps are not equal objective-query, JVP, wall-time or memory budgets.
- Resident-step latency is not end-to-end training throughput.

Source / review completeness

- The MSc thesis is now a primary source; the recovered TensorFlow V8 notebook is available; identity with the exact submitted version remains unresolved, so recovered-code equivalence is unresolved.
- Early HFD has a recovered digits mechanism source, but six requested historical artifacts remain unlocated.
- A passing file hash verifies identity, not historical execution correctness.
- The complete narrative verifier and checkpoint tensor comparison were not independently rerun during publication preparation.
- Historical architecture and seed identities remain incomplete for some negative records.

### Primary thesis located; recovered V8 notebook available; exact submitted revision unresolved

The MSc thesis is now available from the University of Guelph Atrium and can support page-level claims about the written work. Roy, 2023 (https://www.protimroy.com/pro-log/alopex-partial-negative-result/#ref-roy2023thesis) The exact submitted TensorFlow notebook remains unresolved, so equivalence between the recovered PyTorch translation and the thesis-era implementation must not be assumed.

### Partial early-HFD recovery

The recovered digits mechanism source supports important update-order claims. It is not a complete reproduction of the historical HFD experimental family.

### Small seed counts

Several headline comparisons rely on only three paired seeds. Exploratory intervals and paired initialization help interpretation but do not turn that sample into a strong equivalence test.

### Different compute contracts

Equal optimizer steps do not imply equal sensor calls, tangent work, forward evaluations, resident-step time, or memory. Each systems claim must name its accounting unit.

### No demonstrated Transformer or SLM training result

Nothing in the current evidence demonstrates ALOPEX on an autoregressive Transformer or small language model. The 113.3M-parameter record is mechanism execution, not language-model convergence. The cited PC-ALM evidence is also based on residual MLP/image-classification settings rather than a matched Transformer language-model protocol.

### Reproducibility and provenance

The publication evidence pipeline aims to retain the following provenance for empirical results:

- source artifact; 
- source hash; 
- method/cohort; 
- replication unit; 
- seeds; 
- split; 
- horizon; 
- calculation; 
- evidence class; 
- known limitations; 
- downloadable machine-readable values. 

A passing file hash verifies identity. It does not prove that the historical execution was correct. Recomputed arithmetic verifies the calculation from supplied rows. It is not an independent rerun of training.

Those distinctions are represented in the UI evidence classes and provenance panels. The separate schema-v2 campaign remains in staging. No new headline performance, causal or multiseed conclusion is valid until that campaign is complete and its release checks pass.

The article therefore treats provenance as an explicit publication requirement rather than an optional visual overlay. Claims remain qualified by the source and evaluation contract that supports them.

###### Conclusion — a bounded negative result

The strongest recorded learned-credit branch, Learned Credit-Map Hybrid, remained below AdamW in the canonical CIFAR comparison (approximately 57.79% versus 60.93% across three paired seeds). Its accuracy gap widened with depth and exceeded the predeclared five-percentage-point practical threshold in the completed depth-32 cohorts. In the corrected resident-step timing snapshot, it took approximately 2.47× as long as AdamW per step, under the separate 16-of-128-example FP16-tangent measurement protocol. The reported 18.3× canonical FP32 wall-clock ratio is a distinct comparison. The separate 113.3M-parameter Two-Timescale Activation-Space execution demonstrates that its mechanism can run at large parameter count; it does not establish convergence, accuracy parity, or language-model training.

The central technical finding is the separation of measurement × credit space × persistent state × actuator. Making directional measurements exact did not solve missing directional coverage in the recorded matched pilot. Learning reusable credit improved the bounded mechanism but changed the model of persistent credit and the actuator, and did not remove the observed quality and systems limitations.

The main limitations are small seed counts, partially recovered historical sources, unequal access and compute contracts across some comparisons, and the absence of a matched autoregressive SLM training result. These limits prevent an inference of universal failure. A matched SLM-scale comparison would address a different empirical question; none was performed. The bounded conclusion stands independently of that archived proposal.

### Complete mathematical appendix

The following reference retains all 38 equation entries from the former algorithm equation atlas, without live training, controls, or a simulated loss landscape. It covers the source-audited measurement and update contracts of six method families, including the AdamW comparison baseline. The derivations integrated with the main text remain in place; this appendix provides the complete method-by-method inventory.

Mathematical appendix · complete method contracts

### The equations behind each method

Six algorithm families, with the original mathematical definitions and interpretation of every expression. Equations are method specifications, not evidence of training convergence or competitiveness.

Finite consequence · hidden function space

#### Activation-Space ALOPEX

Activation-Space ALOPEX moves stochastic measurement from the full weight vector into hidden preactivation space, preserves per-example consequence, reconstructs local parameter evidence, and retains persistent normalized ALOPEX-family state.

Measurement access: Antithetic per-example downstream consequences at a hidden intervention site.

- 

a=XW1⊤+b1,ak±=a±σξka=XW_1^\top+b_1,\qquad a_k^\pm=a\pm\sigma\xi_k

Intervene on hidden preactivations, not independently on every scalar weight.

- 

ck,b=Eb(ab−σξk,b)−Eb(ab+σξk,b)2σc_{k,b}=\frac{E_b(a_b-\sigma\xi_{k,b})-E_b(a_b+\sigma\xi_{k,b})}{2\sigma}

Per-example favorable central-difference coefficient.

- 

g^afav=1K∑k=1Kckξk\widehat g_a^{\mathrm{fav}}=\frac1K\sum_{k=1}^K c_k\xi_k

Rank-K hidden-space reconstruction.

- 

sW1=(g^afav)⊤XB,sb1=mean⁡B(g^afav)s_{W_1}=\frac{(\widehat g_a^{\mathrm{fav}})^\top X}{B},\qquad s_{b_1}=\operatorname{mean}_B(\widehat g_a^{\mathrm{fav}})

Cached local inputs realize hidden credit into first-layer parameter evidence.

- 

e=q(y)−softmax⁡(z),sW2=e⊤h/Be=q(y)-\operatorname{softmax}(z),\qquad s_{W_2}=e^\top h/B

The frozen hybrid uses an analytic supervised output-head channel.

- 

σt=max⁡ ⁣(σmin⁡,rt RMS⁡EMA(a))\sigma_t=\max\!\left(\sigma_{\min},r_t\,\operatorname{RMS}_{\mathrm{EMA}}(a)\right)

Finite-probe radius follows activation scale; the frozen schedule anneals the relative factor.

- 

Ct=ρCt−1+(1−ρ)st,St=βSt−1+(1−β)Ct2C_t=\rho C_{t-1}+(1-\rho)s_t,\quad S_t=\beta S_{t-1}+(1-\beta)C_t^2

Persistent normalized evidence. This does not make Activation-Space ALOPEX identical to the later repaired Two-Timescale Activation-Space branch.

- 

θt=θt−1+ηtclip⁡ ⁣(CtSt+ϵ,−c,c)\theta_t=\theta_{t-1}+\eta_t\operatorname{clip}\!\left(\frac{C_t}{\sqrt{S_t}+\epsilon},-c,c\right)

Favorable evidence becomes a bounded additive update.

Exact JVP · hidden function space · C/S

#### Activation-JVP ALOPEX

The recovered Activation-JVP ALOPEX mechanism changes the sensor, not the persistent state: exact hidden-space directional derivatives replace finite activation probes while C/S and the clipped additive actuator remain.

Measurement access: Analytic per-example hidden JVPs in the recovered sklearn-digits mechanism source.

- 

DξEb(a)=ddεEb(a+εξ)∣ε=0D_{\xi}E_b(a)=\left.\frac{\mathrm d}{\mathrm d\varepsilon}E_b(a+\varepsilon\xi)\right|_{\varepsilon=0}

Exact per-example hidden directional coefficient.

- 

Mt=−1K∑k=1KDξkE(a) ξkM_t=-\frac1K\sum_{k=1}^K D_{\xi_k}E(a)\,\xi_k

Favorable hidden credit reconstructed from exact directional measurements.

- 

Ct=ρCt−1+(1−ρ)MtC_t=\rho C_{t-1}+(1-\rho)M_t

Fast persistent correlation.

- 

St=νSt−1+(1−ν)Ct2S_t=\nu S_{t-1}+(1-\nu)C_t^2

The slower scale observes the newly updated C squared.

- 

Pt=CtSt+ϵP_t=\frac{C_t}{\sqrt{S_t}+\epsilon}

Normalized persistent credit.

- 

θt+1=θt+η clip⁡(Pt,−c,c)\theta_{t+1}=\theta_t+\eta\,\operatorname{clip}(P_t,-c,c)

Recovered digits source uses a clipped additive actuator.

Derivative-free · low-rank persistent + full transient

#### Two-Timescale Activation-Space ALOPEX

The repaired derivative-free branch measures hidden consequence with antithetic probes, stores long-lived credit bilaterally in a low-rank basis, and adds a stateless full transient term before the custom additive update.

Measurement access: K antithetic per-example loss probes at each linear preactivation site; no JVP or reverse-mode hidden credit.

- 

g~i,b=1K∑kℓb(ai−σiξkb)−ℓb(ai+σiξkb)2σiξkb\widetilde g_{i,b}=\frac1K\sum_k\frac{\ell_b(a_i-\sigma_i\xi_{kb})-\ell_b(a_i+\sigma_i\xi_{kb})}{2\sigma_i}\xi_{kb}

Per-example derivative-free hidden credit; all measurements occur before parameter commit.

- 

Mt=(goutU)⊤(hinV)BM_t=\frac{(g_{\mathrm{out}}U)^\top(h_{\mathrm{in}}V)}{B}

Bilateral projection compresses current local weight credit into persistent coordinates.

- 

Ct=ρCt−1+(1−ρ)Mt,St=νSt−1+(1−ν)Ct2C_t=\rho C_{t-1}+(1-\rho)M_t,\qquad S_t=\nu S_{t-1}+(1-\nu)C_t^2

Modern two-state persistent memory; S follows updated C squared.

- 

Pt=clip⁡ ⁣(CtSt+ϵ,−umax⁡,umax⁡),ΔWpersistent=UPtV⊤P_t=\operatorname{clip}\!\left(\frac{C_t}{\sqrt{S_t}+\epsilon},-u_{\max},u_{\max}\right),\qquad \Delta W_{\mathrm{persistent}}=UP_tV^\top

Persistent low-rank component.

- 

gfresh=clip⁡ ⁣(gRMS⁡(g)+ϵ,−umax⁡,umax⁡)g_{\mathrm{fresh}}=\operatorname{clip}\!\left(\frac{g}{\operatorname{RMS}(g)+\epsilon},-u_{\max},u_{\max}\right)

Current hidden credit also keeps an uncompressed stateless path.

- 

ΔWtransient=gfresh⊤hinB\Delta W_{\mathrm{transient}}=\frac{g_{\mathrm{fresh}}^\top h_{\mathrm{in}}}{B}

Full batch-local transient reconstruction.

- 

ΔW=λpΔWpersistent+λtΔWtransient,W←W+ηΔW\Delta W=\lambda_p\Delta W_{\mathrm{persistent}}+\lambda_t\Delta W_{\mathrm{transient}},\qquad W\leftarrow W+\eta\Delta W

Persistent and transient components combine only after measurement.

- 

C′=Ru⊤CRv,S′≈∣Ru∣⊤S∣Rv∣C'=R_u^\top C R_v,\qquad S'\approx |R_u|^\top S|R_v|

Aligned basis refresh transports C in coordinates; elementwise S transport is a documented heuristic, not covariance-exact transport.

Exact directional derivative · parameter space

#### Parameter-JVP ALOPEX

The parallel parameter-space JVP branch makes the coverage problem explicit: exact coefficients are still filtered through a rank-limited direction operator.

Measurement access: K exact parameter-space scalar JVPs.

- 

DuL(θ)=ddεL(θ+εu)∣ε=0=∇θL⊤uD_uL(\theta)=\left.\frac{\mathrm d}{\mathrm d\varepsilon}L(\theta+\varepsilon u)\right|_{\varepsilon=0}=\nabla_\theta L^\top u

One exact scalar slope along u.

- 

c^(u)=−DuL u\widehat c(u)=-D_uL\,u

One favorable directional credit vector.

- 

c^K=−1K∑k=1K(g⊤uk)uk=−AKg\widehat c_K=-\frac1K\sum_{k=1}^K(g^\top u_k)u_k=-A_Kg

Finite-rank reconstruction from K exact coefficients.

- 

AK=1K∑k=1Kukuk⊤,rank⁡(AK)≤KA_K=\frac1K\sum_{k=1}^K u_ku_k^\top,\qquad \operatorname{rank}(A_K)\le K

Coverage operator, not generally an orthogonal projector.

- 

ui∈{±1/d}⟹E[uu⊤]=I/du_i\in\{\pm1/\sqrt d\}\quad\Longrightarrow\quad\mathbb E[uu^\top]=I/d

Frozen globally-normalized Rademacher directions introduce a constant expectation scale.

- 

L(θ+σu)−L(θ−σu)2σ=g⊤u+O(σ2)\frac{L(\theta+\sigma u)-L(\theta-\sigma u)}{2\sigma}=g^\top u+O(\sigma^2)

Finite differences add truncation error; exact JVP removes this term but not A_K.

Learned hidden credit · sparse JVP supervision · AdamW

#### Learned Credit-Map Hybrid

The Learned Credit-Map Hybrid predicts present hidden credit from the old Jacobian prior A, uses current sparse JVP observations to improve A for future steps, locally reconstructs parameter evidence, and actuates that evidence with AdamW.

Measurement access: Sparse exact hidden-space logit JVPs supervise a persistent output-to-hidden predictor.

- 

g^i,b=sbAi,teb\widehat g_{i,b}=s_bA_{i,t}e_b

Old A predicts current hidden credit from the output residual.

- 

Ai,t+1=Ai,t+Ui ⁣[mean⁡b(Mi,b/sb)−Ui⊤Ai,t]A_{i,t+1}=A_{i,t}+U_i\!\left[\operatorname{mean}_b(M_{i,b}/s_b)-U_i^\top A_{i,t}\right]

Current directional logit-Jacobian observations update the prior only for future steps.

- 

GW=δa⊤hinB,Gb=mean⁡B(δa)G_W=\frac{\delta a^\top h_{\mathrm{in}}}{B},\qquad G_b=\operatorname{mean}_B(\delta a)

Local analytic reconstruction realizes predicted hidden credit into parameter evidence.

- 

mt=β1mt−1+(1−β1)Gt,vt=β2vt−1+(1−β2)Gt2m_t=\beta_1m_{t-1}+(1-\beta_1)G_t,\qquad v_t=\beta_2v_{t-1}+(1-\beta_2)G_t^2

Adam moments track reconstructed parameter evidence, not C/S.

- 

m^t=mt1−β1t,v^t=vt1−β2t\widehat m_t=\frac{m_t}{1-\beta_1^t},\qquad \widehat v_t=\frac{v_t}{1-\beta_2^t}

Bias-corrected moments.

- 

θt=(1−ηtλ)θt−1−ηtm^tv^t+ϵ\theta_t=(1-\eta_t\lambda)\theta_{t-1}-\eta_t\frac{\widehat m_t}{\sqrt{\widehat v_t}+\epsilon}

Decoupled AdamW actuation.

Reverse-mode first order

#### AdamW

AdamW provides the dense-gradient reference used by the canonical CIFAR pairs.

Measurement access: A dense gradient tensor for every trainable parameter.

- 

gt=∇θLt(θt−1)g_t=\nabla_\theta L_t(\theta_{t-1})

Dense minibatch gradient from reverse mode.

- 

mt=β1mt−1+(1−β1)gt,vt=β2vt−1+(1−β2)gt2m_t=\beta_1m_{t-1}+(1-\beta_1)g_t,\qquad v_t=\beta_2v_{t-1}+(1-\beta_2)g_t^2

Adaptive first and second moments.

- 

m^t=mt/(1−β1t),v^t=vt/(1−β2t)\widehat m_t=m_t/(1-\beta_1^t),\qquad \widehat v_t=v_t/(1-\beta_2^t)

Bias correction.

- 

θt=(1−ηtλ)θt−1−ηtm^tv^t+ϵ\theta_t=(1-\eta_t\lambda)\theta_{t-1}-\eta_t\frac{\widehat m_t}{\sqrt{\widehat v_t}+\epsilon}

Decoupled weight decay plus adaptive descent.

Method assumptions and notation follow the audited repository contracts. The matched-sensor pilot, training-quality outcomes, and systems benchmarks are reported separately in the evidence sections. The historical baseline and recovered branches do not share identical derivative-access or actuator contracts.

### References

Audited research bibliography72 accepted records

Search bibliography

Showing 72 of 72 records.

- 

01

Harth & Tzanakou, 1974A · ALOPEX lineage

ALOPEX: A stochastic method for determining visual receptive fields

Erich Harth, Evangelia Tzanakou · Vision Research

Correlations between interventions and system responses motivate the original receptive-field ALOPEX procedure.

Primary record ↗ (https://doi.org/10.1016/0042-6989(74)90024-8)metadata-checkedcited in article

↩1 (https://www.protimroy.com/pro-log/alopex-partial-negative-result/#citation-harth1974alopex-1)
- 

02

Unnikrishnan & Venugopal, 1994A · ALOPEX lineage

Alopex: A Correlation-Based Learning Algorithm for Feedforward and Recurrent Neural Networks

K. P. Unnikrishnan, K. P. Venugopal · Neural Computation

Parameter/error correlations support an ALOPEX formulation for feedforward and recurrent networks.

Primary record ↗ (https://doi.org/10.1162/neco.1994.6.3.469)Archived PDF ↗ (https://github.com/protimroy/alopex_2026/blob/5a2780df1ff2398fec5a274b68dd6e0835d37ccc/reference/alopex-94.pdf)Full-text reference available; local source auditcited in article

↩1 (https://www.protimroy.com/pro-log/alopex-partial-negative-result/#citation-unnikrishnan1994alopex-1)
- 

03

Bia, 2001A · ALOPEX lineage

Alopex-B: A New, Simpler, but yet Faster Version of the Alopex Training Algorithm

Alejandro Bia · International Journal of Neural Systems

ALOPEX-B simplifies the stochastic training rule and removes its annealing schedule.

Primary record ↗ (https://doi.org/10.1142/S0129065701000928)Archived PDF ↗ (https://github.com/protimroy/alopex_2026/blob/5a2780df1ff2398fec5a274b68dd6e0835d37ccc/reference/alopex-b.pdf)Full-text equations locally audited; replication untestedcited in article

↩1 (https://www.protimroy.com/pro-log/alopex-partial-negative-result/#citation-bia2001alopexb-1)
- 

04

Roy, 2023A · ALOPEX lineage

Mini-Batch Alopex-b For Training Neural Networks

Protim Roy · MSc thesis, University of Guelph

The thesis reports mini-batch ALOPEX-B on MNIST logistic regression improving over SGD but converging more slowly than Adam, and a gradient-seeded direction variant reaching lower training loss in fewer epochs than Adam and SGD in the reported small-model experiment.

Primary record ↗ (https://hdl.handle.net/10214/27818)primary-source-checkedcited in article

↩1 (https://www.protimroy.com/pro-log/alopex-partial-negative-result/#citation-roy2023thesis-1)↩2 (https://www.protimroy.com/pro-log/alopex-partial-negative-result/#citation-roy2023thesis-2)↩3 (https://www.protimroy.com/pro-log/alopex-partial-negative-result/#citation-roy2023thesis-3)
- 

05

Sastry et al., 2002A · ALOPEX lineage

Two Timescale Analysis of the Alopex Algorithm for Optimization

P. S. Sastry, M. Magesh, K. P. Unnikrishnan · Neural Computation

A modified 2t-Alopex admits analysis through two-timescale stochastic approximation.

Primary record ↗ (https://doi.org/10.1162/089976602760408044)abstract-metadata-checkedcited in article

↩1 (https://www.protimroy.com/pro-log/alopex-partial-negative-result/#citation-sastry2002timescale-1)
- 

06

Robbins & Monro, 1951B · Stochastic approximation

A Stochastic Approximation Method

Herbert Robbins, Sutton Monro · The Annals of Mathematical Statistics

Noisy regression observations can drive a recursive root-finding procedure.

Primary record ↗ (https://doi.org/10.1214/aoms/1177729586)metadata-checkedcited in article

↩1 (https://www.protimroy.com/pro-log/alopex-partial-negative-result/#citation-robbins1951stochastic-1)
- 

07

Kiefer & Wolfowitz, 1952B · Stochastic approximation

Stochastic Estimation of the Maximum of a Regression Function

J. Kiefer, J. Wolfowitz · The Annals of Mathematical Statistics

Paired noisy function observations support stochastic maximization of a regression function.

Primary record ↗ (https://doi.org/10.1214/aoms/1177729392)metadata-checkedcited in article

↩1 (https://www.protimroy.com/pro-log/alopex-partial-negative-result/#citation-kiefer1952stochastic-1)
- 

08

Borkar, 1997B · Stochastic approximation

Stochastic approximation with two time scales

Vivek S. Borkar · Systems &amp; Control Letters

Coupled stochastic approximation can be analyzed through separated limiting dynamics.

Primary record ↗ (https://doi.org/10.1016/S0167-6911(97)90015-3)metadata-checkedcited in article

↩1 (https://www.protimroy.com/pro-log/alopex-partial-negative-result/#citation-borkar1997timescales-1)
- 

09

Spall, 1992B · Stochastic approximation

Multivariate stochastic approximation using a simultaneous perturbation gradient approximation

James C. Spall · IEEE Transactions on Automatic Control

Simultaneous perturbation estimates a multivariate gradient from a pair of objective measurements.

Primary record ↗ (https://doi.org/10.1109/9.119632)metadata-checkedcited in article

↩1 (https://www.protimroy.com/pro-log/alopex-partial-negative-result/#citation-spall1992spsa-1)↩2 (https://www.protimroy.com/pro-log/alopex-partial-negative-result/#citation-spall1992spsa-2)
- 

10

Nesterov & Spokoiny, 2017C · Zeroth-order optimization

Random Gradient-Free Minimization of Convex Functions

Yurii Nesterov, Vladimir Spokoiny · Foundations of Computational Mathematics

Random gradient-free minimization has function-class-dependent complexity guarantees.

Primary record ↗ (https://doi.org/10.1007/s10208-015-9296-2)metadata-checkedcited in article

↩1 (https://www.protimroy.com/pro-log/alopex-partial-negative-result/#citation-nesterov2017random-1)↩2 (https://www.protimroy.com/pro-log/alopex-partial-negative-result/#citation-nesterov2017random-2)
- 

11

Larson et al., 2019C · Zeroth-order optimization

Derivative-free optimization methods

Jeffrey Larson, Matt Menickelly, Stefan M. Wild · Acta Numerica

Derivative-free optimization includes direct-search and model-based methods as well as random estimators.

Primary record ↗ (https://doi.org/10.1017/S0962492919000060)abstract-metadata-checkedcited in article

↩1 (https://www.protimroy.com/pro-log/alopex-partial-negative-result/#citation-larson2019dfo-1)↩2 (https://www.protimroy.com/pro-log/alopex-partial-negative-result/#citation-larson2019dfo-2)
- 

12

Liu et al., 2020C · Zeroth-order optimization

A Primer on Zeroth-Order Optimization in Signal Processing and Machine Learning

Sijia Liu, Pin-Yu Chen, Bhavya Kailkhura, Gaoyuan Zhang, Alfred Hero, Pramod K. Varshney · IEEE Signal Processing Magazine

Zeroth-order optimization separates function-value sensing from update construction.

Primary record ↗ (https://doi.org/10.1109/MSP.2020.3003837)metadata-checkedcited in article

↩1 (https://www.protimroy.com/pro-log/alopex-partial-negative-result/#citation-liu2020primer-1)↩2 (https://www.protimroy.com/pro-log/alopex-partial-negative-result/#citation-liu2020primer-2)
- 

13

Kozak et al., 2021C · Zeroth-order optimization

Zeroth order optimization with orthogonal random directions

David Kozak, Cesare Molinari, Lorenzo Rosasco, Luis Tenorio, Silvia Villa · arXiv preprint arXiv:2107.03941

Orthogonal random directions organize derivative-free measurements with stated convergence conditions.

Primary record ↗ (https://arxiv.org/abs/2107.03941)abstract-metadata-checkedcited in article

↩1 (https://www.protimroy.com/pro-log/alopex-partial-negative-result/#citation-kozak2021orthogonal-1)
- 

14

Malladi et al., 2023C · Zeroth-order optimization

Fine-Tuning Language Models with Just Forward Passes

Sadhika Malladi, Tianyu Gao, Eshaan Nichani, Alex Damian, Jason D. Lee, Danqi Chen, Sanjeev Arora · Advances in Neural Information Processing Systems

In-place finite-difference estimation enables low-memory pretrained language-model tuning.

Primary record ↗ (https://arxiv.org/abs/2305.17333)abstract-metadata-checkedcited in article

↩1 (https://www.protimroy.com/pro-log/alopex-partial-negative-result/#citation-malladi2023mezo-1)↩2 (https://www.protimroy.com/pro-log/alopex-partial-negative-result/#citation-malladi2023mezo-2)
- 

15

Chen et al., 2024C · Zeroth-order optimization

DeepZero: Scaling up Zeroth-Order Optimization for Deep Model Training

Aochuan Chen, Yimeng Zhang, Jinghan Jia, James Diffenderfer, Jiancheng Liu, Konstantinos Parasyris, Yihua Zhang, Zheng Zhang, Bhavya Kailkhura, Sijia Liu · International Conference on Learning Representations

Coordinate-oriented zeroth-order training addresses scalability of deep-model optimization.

Primary record ↗ (https://arxiv.org/abs/2310.02025)abstract-metadata-checkedcited in article

↩1 (https://www.protimroy.com/pro-log/alopex-partial-negative-result/#citation-chen2024deepzero-1)↩2 (https://www.protimroy.com/pro-log/alopex-partial-negative-result/#citation-chen2024deepzero-2)
- 

16

Yu et al., 2025C · Zeroth-order optimization

Zeroth-Order Fine-Tuning of LLMs in Random Subspaces

Ziming Yu, Pan Zhou, Sike Wang, Jia Li, Mi Tian, Hua Huang · Proceedings of the IEEE/CVF International Conference on Computer Vision

Random-subspace zeroth-order tuning exploits a restricted update space for LLM adaptation.

Primary record ↗ (https://doi.org/10.1109/ICCV51701.2025.00426)metadata-checkedcited in article

- 

17

Salimans et al., 2017C · Zeroth-order optimization

Evolution Strategies as a Scalable Alternative to Reinforcement Learning

Tim Salimans, Jonathan Ho, Xi Chen, Szymon Sidor, Ilya Sutskever · arXiv manuscript

Evolution strategies use shared random seeds to communicate scalar evaluations across workers.

Primary record ↗ (https://arxiv.org/abs/1703.03864)abstract-metadata-checkedbackground / atlas

- 

18

Chen et al., 2024C · Zeroth-order optimization

Enhancing Zeroth-order Fine-tuning for Language Models with Low-rank Structures

Yiming Chen, Yuan Zhang, Liyuan Cao, Kun Yuan, Zaiwen Wen · arXiv manuscript

Low-rank zeroth-order estimators can carry momentum with reduced auxiliary storage.

Primary record ↗ (https://arxiv.org/abs/2410.07698)abstract-metadata-checkedcited in article

- 

19

Sun et al., 2025C · Zeroth-order optimization

TeZO: Empowering the Low-Rankness on the Temporal Dimension in the Zeroth-Order Optimization for Fine-tuning LLMs

Yan Sun, Tiansheng Huang, Liang Ding, Li Shen, Dacheng Tao · arXiv manuscript

Temporal low-rank structure reuses perturbation factors across optimization steps.

Primary record ↗ (https://arxiv.org/abs/2501.19057)abstract-metadata-checkedcited in article

- 

20

Lin et al., 2026C · Zeroth-order optimization

AGZO: Activation-Guided Zeroth-Order Optimization for LLM Fine-Tuning

Wei Lin, Yining Jiang, Qingyu Song, Qiao Xiang, Hong Xu · arXiv manuscript

Activation-derived subspaces guide parameter perturbations toward layer-relevant directions.

Primary record ↗ (https://arxiv.org/abs/2601.17261)abstract-metadata-checkedcited in article

- 

21

Behric et al., 2025C · Zeroth-order optimization

ConMeZO: Adaptive Descent-Direction Sampling for Gradient-Free Finetuning of Large Language Models

Lejs Deen Behric, Liang Zhang, Bingcong Li, Kiran Koshy Thekumparampil · arXiv manuscript

A momentum-centered cone concentrates zeroth-order direction sampling.

Primary record ↗ (https://arxiv.org/abs/2511.02757)abstract-metadata-checkedcited in article

- 

22

Duchi et al., 2013C · Zeroth-order optimization

Optimal rates for zero-order convex optimization: the power of two function evaluations

John C. Duchi, Michael I. Jordan, Martin J. Wainwright, Andre Wibisono · arXiv manuscript

Two function evaluations improve achievable stochastic convex optimization rates with explicit dimensional dependence.

Primary record ↗ (https://arxiv.org/abs/1312.2139)abstract-metadata-checkedbackground / atlas

- 

23

Pearlmutter, 1994D · Forward derivatives

Fast Exact Multiplication by the Hessian

Barak A. Pearlmutter · Neural Computation

Directional differentiation computes Hessian-vector products without forming a dense Hessian.

Primary record ↗ (https://doi.org/10.1162/neco.1994.6.1.147)abstract-metadata-checkedbackground / atlas

- 

24

Baydin et al., 2018D · Forward derivatives

Automatic Differentiation in Machine Learning: a Survey

Atilim Gunes Baydin, Barak A. Pearlmutter, Alexey Andreyevich Radul, Jeffrey Mark Siskind · Journal of Machine Learning Research

Forward tangents and reverse adjoints differentiate executed programs with different computational tradeoffs.

Primary record ↗ (https://arxiv.org/abs/1502.05767)abstract-metadata-checkedcited in article

↩1 (https://www.protimroy.com/pro-log/alopex-partial-negative-result/#citation-baydin2018ad-1)↩2 (https://www.protimroy.com/pro-log/alopex-partial-negative-result/#citation-baydin2018ad-2)
- 

25

Baydin et al., 2022D · Forward derivatives

Gradients without Backpropagation

Atilim Gunes Baydin, Barak A. Pearlmutter, Don Syme, Frank Wood, Philip Torr · arXiv preprint arXiv:2202.08587

Random directional derivatives can define an unbiased forward-gradient estimator.

Primary record ↗ (https://arxiv.org/abs/2202.08587)abstract-metadata-checkedcited in article

↩1 (https://www.protimroy.com/pro-log/alopex-partial-negative-result/#citation-baydin2022forward-1)↩2 (https://www.protimroy.com/pro-log/alopex-partial-negative-result/#citation-baydin2022forward-2)
- 

26

Ren et al., 2023D · Forward derivatives

Scaling Forward Gradient With Local Losses

Mengye Ren, Simon Kornblith, Renjie Liao, Geoffrey Hinton · International Conference on Learning Representations

Local losses and activity perturbations address forward-gradient scaling.

Primary record ↗ (https://arxiv.org/abs/2210.03310)abstract-metadata-checkedcited in article

↩1 (https://www.protimroy.com/pro-log/alopex-partial-negative-result/#citation-ren2023forwardlocal-1)↩2 (https://www.protimroy.com/pro-log/alopex-partial-negative-result/#citation-ren2023forwardlocal-2)
- 

27

Fournier et al., 2023D · Forward derivatives

Can Forward Gradient Match Backpropagation?

Louis Fournier, Stéphane Rivaud, Eugene Belilovsky, Michael Eickenberg, Edouard Oyallon · Proceedings of the 40th International Conference on Machine Learning

Informative directions from local gradients improve on isotropic forward-gradient guesses.

Primary record ↗ (https://arxiv.org/abs/2306.06968)abstract-metadata-checkedcited in article

↩1 (https://www.protimroy.com/pro-log/alopex-partial-negative-result/#citation-fournier2023forward-1)↩2 (https://www.protimroy.com/pro-log/alopex-partial-negative-result/#citation-fournier2023forward-2)
- 

28

Bacho & Chu, 2024D · Forward derivatives

Low-variance Forward Gradients using Direct Feedback Alignment and momentum

Florian Bacho, Dominique Chu · Neural Networks

Forward direct feedback alignment learns low-variance feedback using activity-perturbed derivatives and momentum.

Primary record ↗ (https://arxiv.org/abs/2212.07282)abstract-metadata-checkedcited in article

↩1 (https://www.protimroy.com/pro-log/alopex-partial-negative-result/#citation-bacho2024forward-1)↩2 (https://www.protimroy.com/pro-log/alopex-partial-negative-result/#citation-bacho2024forward-2)
- 

29

Werfel et al., 2005E · Perturbation learning

Learning Curves for Stochastic Gradient Descent in Linear Feedforward Networks

Justin Werfel, Xiaohui Xie, H. Sebastian Seung · Neural Computation

Linear-network learning curves distinguish weight- and node-perturbation scaling.

Primary record ↗ (https://doi.org/10.1162/089976605774320539)abstract-metadata-checkedcited in article

↩1 (https://www.protimroy.com/pro-log/alopex-partial-negative-result/#citation-werfel2005curves-1)↩2 (https://www.protimroy.com/pro-log/alopex-partial-negative-result/#citation-werfel2005curves-2)
- 

30

Fiete & Seung, 2006E · Perturbation learning

Gradient Learning in Spiking Neural Networks by Dynamic Perturbation of Conductances

Ila R. Fiete, H. Sebastian Seung · Physical Review Letters

Conductance perturbations connect stochastic neural activity to reward-gradient learning.

Primary record ↗ (https://doi.org/10.1103/PhysRevLett.97.048104)metadata-checkedbackground / atlas

- 

31

Dalm et al., 2023E · Perturbation learning

Node Perturbation Can Effectively Train Multi-Layer Neural Networks

Sander Dalm, Marcel van Gerven, Nasir Ahmad · arXiv manuscript

Directional-derivative alignment and input decorrelation improve node-perturbation learning.

Primary record ↗ (https://arxiv.org/abs/2310.00965)abstract-metadata-checkedcited in article

↩1 (https://www.protimroy.com/pro-log/alopex-partial-negative-result/#citation-dalm2026node-1)↩2 (https://www.protimroy.com/pro-log/alopex-partial-negative-result/#citation-dalm2026node-2)
- 

32

Züge et al., 2023E · Perturbation learning

Weight versus Node Perturbation Learning in Temporally Extended Tasks: Weight Perturbation Often Performs Similarly or Better

Paul Züge, Christian Klos, Raoul-Martin Memmesheimer · Physical Review X

Temporally extended tasks can favor weight perturbation or erase node-perturbation advantages.

Primary record ↗ (https://doi.org/10.1103/PhysRevX.13.021006)metadata-checkedcited in article

↩1 (https://www.protimroy.com/pro-log/alopex-partial-negative-result/#citation-zuge2023perturbation-1)↩2 (https://www.protimroy.com/pro-log/alopex-partial-negative-result/#citation-zuge2023perturbation-2)
- 

33

Lillicrap et al., 2014F · Local credit assignment

Random feedback weights support learning in deep neural networks

Timothy P. Lillicrap, Daniel Cownden, Douglas B. Tweed, Colin J. Akerman · arXiv manuscript

Fixed random feedback pathways can supply useful error information during learning.

Primary record ↗ (https://arxiv.org/abs/1411.0247)abstract-metadata-checkedcited in article

↩1 (https://www.protimroy.com/pro-log/alopex-partial-negative-result/#citation-lillicrap2016feedback-1)↩2 (https://www.protimroy.com/pro-log/alopex-partial-negative-result/#citation-lillicrap2016feedback-2)
- 

34

Nøkland, 2016F · Local credit assignment

Direct Feedback Alignment Provides Learning in Deep Neural Networks

Arild Nøkland · arXiv manuscript

Direct random connections route output errors to hidden layers.

Primary record ↗ (https://arxiv.org/abs/1609.01596)abstract-metadata-checkedcited in article

↩1 (https://www.protimroy.com/pro-log/alopex-partial-negative-result/#citation-nokland2016direct-1)↩2 (https://www.protimroy.com/pro-log/alopex-partial-negative-result/#citation-nokland2016direct-2)
- 

35

Lee et al., 2014F · Local credit assignment

Difference Target Propagation

Dong-Hyun Lee, Saizheng Zhang, Asja Fischer, Yoshua Bengio · arXiv manuscript

Learned inverses and difference corrections construct layer targets.

Primary record ↗ (https://arxiv.org/abs/1412.7525)abstract-metadata-checkedbackground / atlas

- 

36

Meulemans et al., 2021F · Local credit assignment

Credit Assignment in Neural Networks through Deep Feedback Control

Alexander Meulemans, Matilde Tristany Farinha, Javier García Ordóñez, Pau Vilimelis Aceituno, João Sacramento, Benjamin F. Grewe · arXiv manuscript

Feedback control drives outputs toward targets and provides local credit signals.

Primary record ↗ (https://arxiv.org/abs/2106.07887)abstract-metadata-checkedbackground / atlas

- 

37

Scellier & Bengio, 2017F · Local credit assignment

Equilibrium Propagation: Bridging the Gap Between Energy-Based Models and Backpropagation

Benjamin Scellier, Yoshua Bengio · Frontiers in Computational Neuroscience

Equilibrium propagation computes objective gradients in energy-based networks through free and weakly clamped relaxation phases rather than a conventional reverse-mode pass.

Primary record ↗ (https://www.frontiersin.org/journals/computational-neuroscience/articles/10.3389/fncom.2017.00024/full)primary-source-checkedcited in article

↩1 (https://www.protimroy.com/pro-log/alopex-partial-negative-result/#citation-scellier2017equilibrium-1)
- 

38

Nøkland & Eidnes, 2019F · Local credit assignment

Training Neural Networks with Local Error Signals

Arild Nøkland, Lars Hiller Eidnes · arXiv manuscript

Layerwise supervised losses generate local error signals.

Primary record ↗ (https://arxiv.org/abs/1901.06656)abstract-metadata-checkedbackground / atlas

- 

39

Frenkel et al., 2019F · Local credit assignment

Learning without feedback: Fixed random learning signals allow for feedforward training of deep neural networks

Charlotte Frenkel, Martin Lefebvre, David Bol · arXiv manuscript

Fixed projections of one-hot targets provide feedforward hidden-layer training signals.

Primary record ↗ (https://arxiv.org/abs/1909.01311)abstract-metadata-checkedbackground / atlas

- 

40

Jaderberg et al., 2017G · Synthetic / learned credit

Decoupled Neural Interfaces using Synthetic Gradients

Max Jaderberg, Wojciech Marian Czarnecki, Simon Osindero, Oriol Vinyals, Alex Graves, David Silver, Koray Kavukcuoglu · arXiv preprint arXiv:1608.05343

Predicted gradients decouple module updates from downstream computation.

Primary record ↗ (https://arxiv.org/abs/1608.05343)abstract-metadata-checkedcited in article

↩1 (https://www.protimroy.com/pro-log/alopex-partial-negative-result/#citation-jaderberg2017synthetic-1)↩2 (https://www.protimroy.com/pro-log/alopex-partial-negative-result/#citation-jaderberg2017synthetic-2)↩3 (https://www.protimroy.com/pro-log/alopex-partial-negative-result/#citation-jaderberg2017synthetic-3)
- 

41

Andrychowicz et al., 2016G · Synthetic / learned credit

Learning to learn by gradient descent by gradient descent

Marcin Andrychowicz, Misha Denil, Sergio Gomez, Matthew W. Hoffman, David Pfau, Tom Schaul, Brendan Shillingford, Nando de Freitas · arXiv manuscript

A recurrent learned optimizer maps optimization observations to parameter updates.

Primary record ↗ (https://arxiv.org/abs/1606.04474)abstract-metadata-checkedbackground / atlas

- 

42

Maheswaranathan et al., 2018G · Synthetic / learned credit

Guided evolutionary strategies: Augmenting random search with surrogate gradients

Niru Maheswaranathan, Luke Metz, George Tucker, Dami Choi, Jascha Sohl-Dickstein · arXiv manuscript

Surrogate-gradient subspaces can guide evolutionary random search.

Primary record ↗ (https://arxiv.org/abs/1806.10230)abstract-metadata-checkedcited in article

↩1 (https://www.protimroy.com/pro-log/alopex-partial-negative-result/#citation-maheswaranathan2019guided-1)
- 

43

Metz et al., 2022G · Synthetic / learned credit

VeLO: Training Versatile Learned Optimizers by Scaling Up

Luke Metz, James Harrison, C. Daniel Freeman, Amil Merchant, Lucas Beyer, James Bradbury, Naman Agrawal, Ben Poole, Igor Mordatch, Adam Roberts, Jascha Sohl-Dickstein · arXiv manuscript

Meta-training at scale produces a gradient-consuming learned optimizer.

Primary record ↗ (https://arxiv.org/abs/2211.09760)abstract-metadata-checkedbackground / atlas

- 

44

Li et al., 2018H · Subspaces & low-rank structure

Measuring the Intrinsic Dimension of Objective Landscapes

Chunyuan Li, Heerad Farkhoor, Rosanne Liu, Jason Yosinski · International Conference on Learning Representations

Random-subspace training measures a task-specific intrinsic optimization dimension.

Primary record ↗ (https://arxiv.org/abs/1804.08838)abstract-metadata-checkedcited in article

↩1 (https://www.protimroy.com/pro-log/alopex-partial-negative-result/#citation-li2018intrinsic-1)
- 

45

Johnson & Lindenstrauss, 1984H · Subspaces & low-rank structure

Extensions of Lipschitz mappings into a Hilbert space

William B. Johnson, Joram Lindenstrauss · Contemporary Mathematics

Finite sets admit low-dimensional embeddings with controlled distance distortion.

Primary record ↗ (https://doi.org/10.1090/conm/026/737400)metadata-checkedbackground / atlas

- 

46

Achlioptas, 2003H · Subspaces & low-rank structure

Database-friendly random projections: Johnson-Lindenstrauss with binary coins

Dimitris Achlioptas · Journal of Computer and System Sciences

Simple discrete random projections can preserve distances efficiently.

Primary record ↗ (https://doi.org/10.1016/S0022-0000(03)00025-4)metadata-checkedbackground / atlas

- 

47

Halko et al., 2009H · Subspaces & low-rank structure

Finding structure with randomness: Probabilistic algorithms for constructing approximate matrix decompositions

Nathan Halko, Per-Gunnar Martinsson, Joel A. Tropp · arXiv manuscript

Random sampling identifies approximate matrix ranges before reduced factorizations.

Primary record ↗ (https://arxiv.org/abs/0909.4061)abstract-metadata-checkedbackground / atlas

- 

48

Oja, 1982H · Subspaces & low-rank structure

Simplified neuron model as a principal component analyzer

Erkki Oja · Journal of Mathematical Biology

A normalized local update extracts a principal component from streaming inputs.

Primary record ↗ (https://doi.org/10.1007/BF00275687)metadata-checkedbackground / atlas

- 

49

Chi et al., 2012H · Subspaces & low-rank structure

PETRELS: Parallel Subspace Estimation and Tracking by Recursive Least Squares from Partial Observations

Yuejie Chi, Yonina C. Eldar, Robert Calderbank · arXiv manuscript

Discounted recursive least squares tracks low-dimensional structure from partial observations.

Primary record ↗ (https://arxiv.org/abs/1207.6353)abstract-metadata-checkedcited in article

↩1 (https://www.protimroy.com/pro-log/alopex-partial-negative-result/#citation-chi2013petrels-1)
- 

50

Schönemann, 1966H · Subspaces & low-rank structure

A Generalized Solution of the Orthogonal Procrustes Problem

Peter H. Schönemann · Psychometrika

Orthogonal Procrustes alignment minimizes squared discrepancy between coordinate frames.

Primary record ↗ (https://doi.org/10.1007/BF02289451)abstract-metadata-checkedbackground / atlas

- 

51

Kingma & Ba, 2015I · Optimizers & systems

Adam: A Method for Stochastic Optimization

Diederik P. Kingma, Jimmy Ba · International Conference on Learning Representations

Adaptive first and second moments transform noisy parameter gradients into updates.

Primary record ↗ (https://arxiv.org/abs/1412.6980)abstract-metadata-checkedcited in article

↩1 (https://www.protimroy.com/pro-log/alopex-partial-negative-result/#citation-kingma2015adam-1)
- 

52

Loshchilov & Hutter, 2019I · Optimizers & systems

Decoupled Weight Decay Regularization

Ilya Loshchilov, Frank Hutter · International Conference on Learning Representations

Decoupled weight decay separates shrinkage from the adaptive gradient update.

Primary record ↗ (https://arxiv.org/abs/1711.05101)abstract-metadata-checkedcited in article

↩1 (https://www.protimroy.com/pro-log/alopex-partial-negative-result/#citation-loshchilov2019adamw-1)
- 

53

Chen et al., 2016I · Optimizers & systems

Training Deep Nets with Sublinear Memory Cost

Tianqi Chen, Bing Xu, Chiyuan Zhang, Carlos Guestrin · arXiv manuscript

Recomputation trades extra forward work for reduced activation storage.

Primary record ↗ (https://arxiv.org/abs/1604.06174)abstract-metadata-checkedcited in article

↩1 (https://www.protimroy.com/pro-log/alopex-partial-negative-result/#citation-chen2016checkpoint-1)
- 

54

Shazeer & Stern, 2018I · Optimizers & systems

Adafactor: Adaptive Learning Rates with Sublinear Memory Cost

Noam Shazeer, Mitchell Stern · arXiv manuscript

Factored second-moment statistics reduce matrix-parameter optimizer storage.

Primary record ↗ (https://arxiv.org/abs/1804.04235)abstract-metadata-checkedbackground / atlas

- 

55

Gupta et al., 2018I · Optimizers & systems

Shampoo: Preconditioned Stochastic Tensor Optimization

Vineet Gupta, Tomer Koren, Yoram Singer · arXiv manuscript

Tensor-axis preconditioners exploit matrix structure in stochastic updates.

Primary record ↗ (https://arxiv.org/abs/1802.09568)abstract-metadata-checkedbackground / atlas

- 

56

Sohl-Dickstein, 2024I · Optimizers & systems

The Boundary of Neural Network Trainability is Fractal

Jascha Sohl-Dickstein · arXiv preprint arXiv:2402.06184

Trainability boundaries can have fine structure under optimizer hyperparameter changes.

Primary record ↗ (https://arxiv.org/abs/2402.06184)abstract-metadata-checkedbackground / atlas

- 

57

Hu et al., 2021J · Post-training / temporal context

LoRA: Low-Rank Adaptation of Large Language Models

Edward J. Hu, Yelong Shen, Phillip Wallis, Zeyuan Allen-Zhu, Yuanzhi Li, Shean Wang, Lu Wang, Weizhu Chen · arXiv manuscript

Low-rank adapters restrict trainable updates while keeping pretrained weights fixed.

Primary record ↗ (https://arxiv.org/abs/2106.09685)abstract-metadata-checkedbackground / atlas

- 

58

Houlsby et al., 2019J · Post-training / temporal context

Parameter-Efficient Transfer Learning for NLP

Neil Houlsby, Andrei Giurgiu, Stanislaw Jastrzebski, Bruna Morrone, Quentin de Laroussilhe, Andrea Gesmundo, Mona Attariyan, Sylvain Gelly · arXiv manuscript

Task-specific adapter modules enable parameter-efficient transfer.

Primary record ↗ (https://arxiv.org/abs/1902.00751)abstract-metadata-checkedbackground / atlas

- 

59

Kirkpatrick et al., 2016J · Post-training / temporal context

Overcoming catastrophic forgetting in neural networks

James Kirkpatrick, Razvan Pascanu, Neil Rabinowitz, Joel Veness, Guillaume Desjardins, Andrei A. Rusu, Kieran Milan, John Quan, Tiago Ramalho, Agnieszka Grabska-Barwinska, Demis Hassabis, Claudia Clopath, Dharshan Kumaran, Raia Hadsell · arXiv manuscript

Importance-weighted constraints reduce forgetting across sequential tasks.

Primary record ↗ (https://arxiv.org/abs/1612.00796)abstract-metadata-checkedbackground / atlas

- 

60

Williams, 1992J · Post-training / temporal context

Simple statistical gradient-following algorithms for connectionist reinforcement learning

Ronald J. Williams · Machine Learning

Score-function estimators connect stochastic choices and scalar reinforcement.

Primary record ↗ (https://doi.org/10.1007/BF00992696)metadata-checkedbackground / atlas

- 

61

Bellec et al., 2019J · Post-training / temporal context

Biologically inspired alternatives to backpropagation through time for learning in recurrent neural nets

Guillaume Bellec, Franz Scherr, Elias Hajek, Darjan Salaj, Robert Legenstein, Wolfgang Maass · arXiv manuscript

Eligibility traces combine local temporal information with top-down learning signals.

Primary record ↗ (https://arxiv.org/abs/1901.09049)abstract-metadata-checkedbackground / atlas

- 

62

Dang et al., 2026C · Zeroth-order optimization

FZOO: Fast Zeroth-Order Optimizer for Fine-Tuning Large Language Models towards Adam-Scale Speed

Sizhe Dang, Yangyang Guo, Yanjun Zhao, Xiaodong Zheng, Guang Dai, Ivor Tsang, Haishan Ye · International Conference on Learning Representations

FZOO uses batched one-sided zeroth-order estimates and Rademacher perturbations to reduce forward-pass cost relative to MeZO, reporting Adam-scale convergence speed in selected fine-tuning settings.

Primary record ↗ (https://openreview.net/pdf?id=NMlF3YjS8E)primary-source-checkedcited in article

- 

63

Wang et al., 2026C · Zeroth-order optimization

High-Throughput and Memory-Efficient Zeroth-Order Fine-tuning LLMs with Distributed Parallel Computing

Liangyu Wang, Huanyi Xie, Di Wang · Findings of the Association for Computational Linguistics: ACL 2026

DistZO2 distributes zeroth-order offloaded fine-tuning across multiple GPUs and reports a 3× throughput improvement over ZO2 on OPT-175B.

Primary record ↗ (https://aclanthology.org/2026.findings-acl.2128/)primary-source-checkedcited in article

- 

64

Millidge et al., 2020F · Local credit assignment

Predictive Coding Approximates Backprop along Arbitrary Computation Graphs

Beren Millidge, Alexander Tschantz, Christopher L. Buckley · arXiv:2006.04182

Predictive-coding dynamics can approximate backpropagated gradients on general differentiable computation graphs using local state and error updates.

Primary record ↗ (https://arxiv.org/abs/2006.04182)primary-source-checkedcited in article

↩1 (https://www.protimroy.com/pro-log/alopex-partial-negative-result/#citation-millidge2020predictive-1)
- 

65

Hinton, 2022F · Local credit assignment

The Forward-Forward Algorithm: Some Preliminary Investigations

Geoffrey Hinton · arXiv:2212.13345

Forward-Forward replaces the conventional backward pass with separate positive and negative forward passes and layer-local goodness objectives.

Primary record ↗ (https://arxiv.org/abs/2212.13345)primary-source-checkedcited in article

↩1 (https://www.protimroy.com/pro-log/alopex-partial-negative-result/#citation-hinton2022forwardforward-1)
- 

66

Seely & Gould, 2026F · Local credit assignment

Augmented Lagrangian Predictive Coding

Jeffrey Seely, Julian Gould · arXiv:2605.31022

PC-ALM uses layer-local primal-dual dynamics to distribute supervised credit; the paper proves exact equilibrium backpropagation credit in linear networks and analyzes nonlinear residual MLPs through depth 128.

Primary record ↗ (https://arxiv.org/abs/2605.31022)primary-source-checkedcited in article

↩1 (https://www.protimroy.com/pro-log/alopex-partial-negative-result/#citation-seely2026pcalm-1)↩2 (https://www.protimroy.com/pro-log/alopex-partial-negative-result/#citation-seely2026pcalm-2)↩3 (https://www.protimroy.com/pro-log/alopex-partial-negative-result/#citation-seely2026pcalm-3)↩4 (https://www.protimroy.com/pro-log/alopex-partial-negative-result/#citation-seely2026pcalm-4)
- 

67

Sakana AI, 2026F · Local credit assignment

Augmented Lagrangian Predictive Coding: training 1000-layer networks without backpropagation

Jeffrey Seely, Julian Gould · Sakana AI research publication

The September 2026 public extension reports PC-ALM training residual MLPs through 1,000 layers on MNIST with performance close to backpropagation.

Primary record ↗ (https://pub.sakana.ai/pc-alm/)primary-source-checkedcited in article

↩1 (https://www.protimroy.com/pro-log/alopex-partial-negative-result/#citation-sakana2026pcalm1000-1)↩2 (https://www.protimroy.com/pro-log/alopex-partial-negative-result/#citation-sakana2026pcalm1000-2)
- 

68

Khattab et al., 2024H · Subspaces & low-rank structure

DSPy: Compiling Declarative Language Model Calls into Self-Improving Pipelines

Omar Khattab et al. · ICLR

DSPy represents language-model pipelines as optimizable programs whose parameters can be compiled against task metrics.

Primary record ↗ (https://arxiv.org/abs/2310.03714)primary-source-checkedcited in article

- 

69

Yuksekgonul et al., 2025H · Subspaces & low-rank structure

Optimizing generative AI by backpropagating language model feedback

Mert Yuksekgonul et al. · Nature

TextGrad uses natural-language feedback to optimize components of compound AI systems, including agentic systems.

Primary record ↗ (https://www.nature.com/articles/s41586-025-08661-4)primary-source-checkedcited in article

- 

70

Agrawal et al., 2025H · Subspaces & low-rank structure

GEPA: Reflective Prompt Evolution Can Outperform Reinforcement Learning

Lakshya A. Agrawal et al. · arXiv:2507.19457

GEPA reflects on complete trajectories in natural language to propose and select prompt updates.

Primary record ↗ (https://arxiv.org/abs/2507.19457)primary-source-checkedcited in article

- 

71

Pan et al., 2026H · Subspaces & low-rank structure

Retrospective Harness Optimization: Improving LLM Agents via Self-Preference over Trajectory Rollouts

Wenbo Pan et al. · arXiv:2606.05922

RHO optimizes an agent harness using past trajectories, re-solving selected tasks and choosing candidate harness updates through self-validation and self-preference.

Primary record ↗ (https://arxiv.org/abs/2606.05922)primary-source-checkedcited in article

- 

72

Song et al., 2026H · Subspaces & low-rank structure

ClawGym II: Exploring Black-Box RL on Agent Harness

Huatong Song et al. · arXiv:2608.16798

ClawGym II decouples opaque harness execution from policy optimization and studies black-box reinforcement learning through complex agent harnesses.

Primary record ↗ (https://arxiv.org/abs/2608.16798)primary-source-checkedcited in article

 Protim Roy (https://www.protimroy.com/) © 2026 · Built with Goku (https://github.com/sea-grass/goku)
