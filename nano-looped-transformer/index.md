# Nano-Looped Transformers — A visual introduction

Canonical URL: https://www.protimroy.com/pro-log/nano-looped-transformer/

Part I · Updated December 3, 2026

Executable companion: [nano.py](https://www.protimroy.com/pro-log/nano-looped-transformer/nano.py). The interactive labs and diagrams are available in the HTML page. The starter is unexecuted here.

A visual, code-first guide to recurrent depth on a consumer GPU.

Part I · Foundations and first implementation · December 2, 2026


A looped Transformer replaces a sequence of independently learned layers with a smaller block that is applied repeatedly. That one change separates how much the model knows (its learned parameters) from how much computation it executes (its recurrent depth), imperfectly but usefully. This tutorial develops the intuition from ordinary attention to a small language model you can train yourself. No performance results are claimed for the starter until it has been run.


[Architecture](#what)[Compute lab](#budget)[Attention](#attention)[Dynamics lab](#dynamics)[Algorithm lab](#algorithm)[Literature](#papers)[Build and train](#build)[Advanced audit](#advanced)


## 1. From ordinary depth to recurrent depth


Original architecture illustration. The four applications on the right reuse exactly one set of weights. They are not four independent layers and not four generated tokens.
For a batch of B token sequences of length T, the residual stream is H ∈ ℝB×T×d. An ordinary model uses Hₗ₊₁ = Fₗ(Hₗ). The simplest looped model instead starts from H₀ = E(tokens)+P(positions), applies Hₖ₊₁ = Fθ(Hₖ) for K iterations and decodes the last state. A core of L unique blocks gives effective depth L×K. Sharing is implemented by constructing modules once, outside the loop. No new tokens are generated between these applications.




### Token recurrence

An RNN receives a new input at each sequence step. Autoregressive decoding similarly advances the available prefix.



### Depth recurrence

Each iteration refines the currently available prefix representation. Causal masking remains in force at every block.



### Persistence

Carrying state across requests is a different mechanism. The starter resets state for each forward pass.




## 2. Interactive architecture and compute lab


Change unique layers, loops, width and context. This calculator uses the exact parameter count of our bias-free linear projections, learned byte and position embeddings, and affine LayerNorms. It excludes biases from linear layers, ties the output head, and does not add prelude/coda blocks. Compute is an analytical forward-matmul estimate, not a profiler measurement.


Width d 128Unique blocks L 1Loops K 4Context T 128
Unique parameters246,528Untied counterpart837,888Effective depth4Approx. forward FLOPs / sequence0.24G

Calculated architecture quantities; identical effective depth implies approximately the same dense forward matrix arithmetic. Parameters include embeddings and normalization, so the reduction is not exactly K-fold.
One block contains QKV (3d²), attention output (d²), two MLP matrices (8d²) and two affine LayerNorms (4d). Thus P=(256+T)d+L(12d²+4d)+2d. The untied comparison replaces L with LK. The estimate per sequence is LK(24Td²+4T²d)+2T·256d, using dense full attention arithmetic and counting two FLOPs per multiply-add. Actual causal SDPA can omit work, and normalization, nonlinearities and backward computation are not included.




## 3. What one loop actually does


Original schematic of a pre-norm decoder block. The attention residual gathers context; the MLP transforms each token's representation. Both paths preserve an additive residual stream.
Attention splits a projected residual into queries, keys and values. For one head A = softmax(QKᵀ/√dₕ + M), where M masks future positions; the output is AV. Each loop computes new Q, K and V from the updated residual. Because the same parameters receive different states, identical weights do not imply identical attention maps. A shared MLP can also perform different computations depending on its input. See [Attention Is All You Need](https://arxiv.org/abs/1706.03762) and [PyTorch SDPA](https://docs.pytorch.org/docs/stable/generated/torch.nn.functional.scaled_dot_product_attention.html).


Illustrative binary allowed-attention pattern, not measured attention weights.


## 4. Interactive dynamics lab: why additional loops can help or hurt


Start with a scalar residual update hₖ₊₁ = hₖ+g·w·hₖ. Its exact solution is hₖ=(1+gw)ᵏh₀. Drag the parameters to see decay, oscillation, stagnation and divergence. This toy model isolates one mathematical mode; real networks have nonlinear, state-dependent Jacobians and multiple interacting directions.


Residual slope w −2.50Gate g 0.40Multiplier0.00RegimeContractingCalculated trajectory with h₀=1 and 16 applications. The vertical scale adapts to the largest absolute state. A frozen or converged state is not necessarily a correct solution.
For a general transition F, Jₖ=∂F/∂H at Hₖ, and the gradient through depth contains products Jₖ…J₀. This is the same family of credit-assignment problem studied in RNNs. Residual paths, normalization and gates can modify stability; they cannot guarantee algorithmic correctness. See [Pascanu et al. (2013)](https://arxiv.org/abs/1211.5063), [LSTM (1997)](https://doi.org/10.1162/neco.1997.9.8.1735) and [Deep Equilibrium Models (2019)](https://arxiv.org/abs/1909.01377).




## 5. Interactive algorithm lab: pointer chasing


A directed permutation provides known intermediate results. The target is πʰ(s). Step through a toy cycle below. A real benchmark randomizes node names and edges, controls cycle length and tests whether the model actually learned a serial or parallel algorithm.


Completed reference hops 3A → D → B → F

Exact symbolic computation, not a trained model prediction. A permutation can admit inverse or pointer-doubling shortcuts; one loop per hop is a hypothesis to test.


## 6. A guided literature review: what each paper teaches us


Read in conceptual order, not simply by publication date. Each paper answers a distinct question. The advanced audit below contains the larger bibliography and critique of recent mechanisms.


Paper | What it establishes | What to reproduce in Nano | 

[Universal Transformers](https://arxiv.org/abs/1807.03819) (2019) | Shared self-attentive depth recurrence and optional adaptive computation; not identical to a decoder-only LM. | One recurrent block; position-aware causal variant first. | 

[ALBERT](https://arxiv.org/abs/1909.11942) (2020) | Cross-layer parameter sharing in an encoder improves parameter efficiency; no proof of test-time reasoning. | Compare unique parameters and effective depth. | 

[Can You Learn an Algorithm?](https://arxiv.org/abs/2106.04537) (2021) and [Extrapolation without Overthinking](https://arxiv.org/abs/2202.05826) (2022) | Recurrent neural algorithm synthesis and input recall/progressive training to mitigate overthinking. | Fixed versus varied compute; later input reinjection. | 

[Looped Transformers as Programmable Computers](https://arxiv.org/abs/2301.13196) (2023) | Constructive expressivity of weight-tied transformers, not proof that SGD learns the construction. | Distinguish expressivity from learned execution. | 

[Looped Transformers for Length Generalization](https://arxiv.org/abs/2409.15647) (2025) | Iterative RASP-L operations can support length generalization with suitable training. | Test unseen lengths separately from unseen loop counts. | 

[Reasoning with Latent Thoughts](https://arxiv.org/abs/2502.17416) (2025) | Depth can be computationally valuable independently of parameter count on selected tasks. | Matched-depth and matched-parameter baselines. | 

[Scaling up Test-Time Compute with Latent Reasoning](https://arxiv.org/abs/2502.05171) (2025) | Large recurrent-depth language model (3.5B parameters); inference scaling feasibility. | Sweep loops on a fixed checkpoint; do not assume monotonic gains. | 

[A Mechanistic Analysis of Looped Reasoning Language Models](https://arxiv.org/abs/2604.11791) (2026) | Layer-wise recurring inference stages and stability evidence. | Trace homologous layers across loops, not only output. | 

[Inside the Loop](https://arxiv.org/abs/2610.24135v2) (2026) | Weight-tied algorithm acquisition and causal intermediate representations in permutation traversal; comparison has architectural/optimization confounds. | Probe then intervene; reproduce before changing architecture. | 

[Beyond the Training Horizon](https://arxiv.org/abs/2609.33144) (2026) | Decodable content can become unusable for further computation. | Investigate functional validity and recovery after basic reproduction. | 

Redrawn published data: Sesodia et al. v2, Table 1, 16-node permutation traversal, 4×8 tied versus 32-layer untied. These are five-seed success counts, not our results; initialization and depth conditioning differ across the paper's models.


## 7. Build Nano: the minimal reference implementation


The companion script is deliberately small: byte embeddings, learned positions, bias-free QKV, causal SDPA, pre-norm residuals, a GELU MLP, a shared core, tied output weights and ordinary AdamW. It is a teaching baseline rather than a faithful reproduction of Huginn or Universal Transformers. It supports both tied and untied configurations using the same code.


[Download nano.py](nano.py) · Research repository: [nano-looped-transformers](https://github.com/protimroy/nano-looped-transformers) (private; access may be required).


class Nano(nn.Module):
    def __init__(self, d=128, heads=4, context=128, core_layers=1, loops=4):
        super().__init__()
        self.context, self.loops = context, loops
        self.emb = nn.Embedding(256,d)
        self.pos = nn.Embedding(context,d)
        self.core = nn.ModuleList([Block(d,heads) for _ in range(core_layers)])
        self.norm = nn.LayerNorm(d)
        self.apply(self.init_weights)

    @staticmethod
    def init_weights(m):
        if isinstance(m,(nn.Linear,nn.Embedding)):
            nn.init.normal_(m.weight,std=.02)

    def logits(self,h):
        return F.linear(self.norm(h), self.emb.weight)

    def forward(self, tokens, loops=None, trace=False):
        k = self.loops if loops is None else loops
        if k < 1 or tokens.shape[1] > self.context:
            raise ValueError("Invalid loops or context length")
        h = self.emb(tokens) + self.pos(torch.arange(tokens.shape[1],device=tokens.device))
        states = []
        for _ in range(k):
            for block in self.core:
                h = block(h)
            if trace:
                states.append(h)
        z = self.logits(h)
        return (z,states) if trace else z



Read the core loop first. ModuleList constructs each unique block once; calling the same module K times accumulates gradients from all K applications. A newly created block inside the loop would not implement the intended sharing. In the head, F.linear uses the embedding weight directly; no second parameter matrix is allocated. In training, next-token labels are the input shifted one byte; cross-entropy is computed at every token position on the final iteration.




### Consumer GPU recipe


Setting | Smoke / teaching baseline | After profiling | 
Vocabulary | 256 raw bytes | 256 raw bytes (or separately train a tokenizer) | 
Width / heads | 128 / 4 | 256 / 4 or 8 | 
Context | 128 | 256 | 
Core × loops | 1 × 4 | 2 × 4 | 
Microbatch | 8 sequences | Increase only after measuring peak memory | 
Unique params | 246,528 | 1,706,496 (2 blocks, d=256, T=256) | 

Use an existing PyTorch environment. No CUDA or PyTorch reinstallation is required if your environment already works. Save a UTF-8 text corpus you are authorized to use as data.txt; the script uses a contiguous 90/10 split and samples fixed validation batches. For a serious corpus split, use separate documents to avoid repeated-content leakage. Do not interpret byte-level CE as word-token perplexity; bits per byte = CE / ln 2.


uv run --no-sync python nano.py --self-test
uv run --no-sync python nano.py --data data.txt --steps 10 --device cuda
uv run --no-sync python nano.py --data data.txt --steps 1000 --device cuda --checkpoint tied.pt
uv run --no-sync python nano.py --data data.txt --steps 1000 --device cuda --core-layers 4 --loops 1 --checkpoint untied.pt
uv run --no-sync python nano.py --data data.txt --steps 1000 --device cuda --core-layers 1 --loops 1 --checkpoint shallow.pt
The source includes a CPU self-test for forward and shared-gradient parity, prefix invariance at every captured loop and exact parameter count. It prints validation CE, bits/byte, a loop-count evaluation sweep and peak allocated CUDA memory. It has not been executed in this publication pass; these commands are proposed acceptance tests, not reported runs.




### Memory intuition

Unique parameters save weights, gradients and optimizer state. For FP32 AdamW a rough lower-order model-state estimate is 16 bytes per parameter (weights + gradients + two FP32 moments), excluding temporary buffers and activations. Backpropagation through depth still needs intermediate activations or recomputation; memory can scale with K even though parameter count does not. BF16 autocast is used on supported CUDA devices while weights remain FP32. If memory is exceeded, reduce microbatch first, then context; use gradient accumulation or checkpointing in a later version. Do not infer training speed or actual VRAM from parameter count alone.




## 8. Turn the tutorial into an experiment


Start with three models: 1×4 tied, 4×1 untied, 1×1 shallow. Keep data, context, width, seed list and optimizer settings aligned; tune learning rates separately and match tuning effort. The first comparison approximately matches executed depth, the second matches unique parameters. Record wall time, executed tokens, actual memory and estimated compute. Add a validation-controlled inference-depth sweep K=1,2,4,8,16 using the same checkpoint and batches. Do not select the best loop count on the held-out test set. Use at least three seeds for exploratory claims, and report all failed runs.


Next, instrument the loop with trace=True and compare intermediate readouts, normalized state displacement and perturbation recovery. A logit lens is only a diagnostic; its decoding success does not prove causal use. Add a separate pointer benchmark after the language-model smoke passes. The advanced audit's 16/32-layer reproduction is separate from this small educational baseline.




## 9. The three-part learning path



### Part I · Build

Understand the equations, run the self-test, train the byte model and produce real loss/VRAM/throughput curves.



### Part II · Experiment

Compare tied and untied models, investigate extrapolation and algorithmic tasks, then evaluate gating against fixed scaling and training controls.



### Part III · Explain

Visualize layer-wise state dynamics, perform causal interventions, distinguish stable solutions from premature convergence, investigate error recovery.


Study exercises: derive the parameter formula; explain why all prefix states remain causal; prove the sum-of-gradients identity; use the dynamics lab to find a stable scalar gate; compare matched compute and matched parameters; explain why a readable intermediate node may not be usable by the next step.




# Advanced reading

# Nano-Looped Transformer: Foundations of Recurrent Depth

Canonical URL: https://www.protimroy.com/pro-log/nano-looped-transformer/

Updated: December 2, 2026

[← Pro-Log](/pro-log/)

Foundational reading companion to Part I · November 30, 2026

This narrative review develops a mathematical vocabulary for recurrent-depth language models and a research agenda for [nano-looped-transformer](https://github.com/protimroy/nano-looped-transformers). It is not a systematic review or a report of original experiments. Primary-source abstracts and selected accessible text support the contemporary evidence below; the classical bibliography provides further reading.

## 1. Recurrence is a choice of computational axis

An Elman recurrent network updates h(t+1)=f(W h(t)+U x(t+1)+b), tying W across sequence positions. A standard Transformer instead applies independently parameterized blocks across depth. A looped Transformer ties the depth transition: H(k+1)=Fθ(H(k),X), with H a T-by-d matrix and X the available input. The token axis, computational iteration axis, and persistence across interactions are distinct. Recurrence across depth does not imply recurrence across interactions. Causal language modeling requires every token representation to depend only on its prefix, including in every refinement pass.

Weight tying trades independent operators for repeated use of one operator. In a linear example H(k)=A^k H(0), eigenvalues determine amplification and attenuation; the untied analogue has product A(k)…A(1). Tying reduces unique parameters but not necessarily arithmetic. Nonlinear residual attention can implement different operations at different iterations because the state itself changes. Explicit iteration embeddings further break time homogeneity, but learned absolute iteration tables may extrapolate poorly.

## 2. Credit assignment and memory

[Elman (1990)](https://doi.org/10.1016/0364-0213(90)90002-E) established a simple recurrent context mechanism. [Bengio, Simard and Frasconi (1994)](https://doi.org/10.1109/72.279181) analyzed long-range training difficulty; [Pascanu, Mikolov and Bengio (2013)](https://arxiv.org/abs/1211.5063) examined exploding and vanishing gradients. The depth-recurrent analogue is immediate: dH(K)/dH(0)=J(K−1)…J(0), with J(k) the state-transition Jacobian. The parameter gradient sums contributions from every application of the shared operator. Weight sharing does not eliminate activation storage for exact backpropagation.

[Hochreiter and Schmidhuber (1997)](https://doi.org/10.1162/neco.1997.9.8.1735) introduced LSTM and a dedicated memory path; the forget gate followed in [Gers, Schmidhuber and Cummins (2000)](https://doi.org/10.1162/089976600300015015). Modern LSTM uses c'=f⊙c+i⊙u. Holding gates fixed, the direct derivative is diag(f). This is not the full Jacobian, but explains why an additive memory highway can preserve signals. [Cho et al. (2014)](https://arxiv.org/abs/1406.1078) introduced the GRU family of simpler selective updates. The lesson for depth recurrence is to separate preserving a partial result from transforming it; whether an additional memory stream beats the existing residual stream remains empirical.

## 3. Gating as control of a dynamical system

Write a shared residual block as H'=H+Δθ(H). A gate yields H'=H+gφ(H)⊙Δθ(H). Flattening the state, J=I+diag(g)JΔ+diag(Δ)Jg. The last term prevents a general stability guarantee. For constant scalar g and linear residual w, the multiplier is 1+gw; contraction requires |1+gw|<1. At g=0 the state is frozen, not solved. State-dependent gating resembles a learned integration step, but arbitrary feature-wise gates are not literally scalar time integration.

[Highway Networks (2015)](https://arxiv.org/abs/1505.00387) and [ResNet (2015)](https://arxiv.org/abs/1512.03385) establish depth-wise gating and additive residual paths. [Parisotto et al., GTrXL (2020)](https://proceedings.mlr.press/v119/parisotto20a.html) report improved optimization in reinforcement learning with gated Transformer residual architecture. This is important prior art, not evidence that gates improve recurrent-depth causal language models. [Neural ODEs (2018)](https://arxiv.org/abs/1806.07366) provide the continuous-depth analogy. Compare ungated, fixed scaling, learned constant scaling, token gates and channel gates before claiming selective control. A token-wise linear gate requires d+1 parameters; separate attention and MLP gates require 2(d+1). Soft gates do not save the cost of computing their candidates.

## 4. Bidirectionality and computational topology

[Schuster and Paliwal (1997)](https://doi.org/10.1109/78.650093) provide forward and reverse sequence recurrences with distinct states. [Bahdanau et al. (2014)](https://arxiv.org/abs/1409.0473) use attention to access source representations rather than relying on a single summary. [Vaswani et al. (2017)](https://arxiv.org/abs/1706.03762) replace obligatory sequential source processing with attention; bidirectional encoder attention and causal decoder attention have different information boundaries.

Depth-wise bidirectionality is not access to future tokens. Given a completed forward trace H(0)…H(K), define B(K)=H(K), B(k)=Gφ(B(k+1),H(k),X). Predict from B(0). This is a second learned inference pass, not gradient backpropagation and not inversion of F. It resembles smoothing and bidirectional message passing, but later latent states are computations of the same observations, not independent future measurements. Predictive coding ([Rao and Ballard, 1999](https://doi.org/10.1038/4580)) and [feedback networks (2016)](https://arxiv.org/abs/1602.05179) supply adjacent concepts, not identical architectures. Compare equal-cost forward-only refinement, forward access to stored history, and reverse traversal with matched fusion capacity. Test prefix invariance by perturbing future tokens; reverse depth alone is safe only when all constituent operations preserve causality.

## 5. From shared depth to adaptive depth

[Graves (2016), Adaptive Computation Time](https://arxiv.org/abs/1603.08983) learns computational duration with a cost incentive. [Dehghani et al., Universal Transformers (ICLR 2019)](https://arxiv.org/abs/1807.03819) combine shared self-attentive refinement with optional position-level halting; reported gains span algorithmic and language tasks. Their conditional universality result does not imply that SGD discovers arbitrary programs. [ALBERT (2020)](https://arxiv.org/abs/1909.11942) explores cross-layer sharing for encoder parameter efficiency: tying alone is not adaptive reasoning.

[Bai, Kolter and Koltun (2019), Deep Equilibrium Models](https://arxiv.org/abs/1909.01377) solve H*=F(H*,X) and use implicit differentiation. If I−J is invertible, dH*/dθ=(I−J)⁻¹∂F/∂θ. This is distinct from finite unrolling. A contraction in a suitable norm on an invariant complete domain guarantees a unique fixed point, but local spectral radius below one is only a local stability criterion under suitable smoothness. Non-normal Jacobians can transiently amplify. A stable fixed point need not encode the correct answer; some algorithms require transient states or cycles. Halting should be judged by task accuracy versus actual compute, not displacement alone.

## 6. Expressivity versus learnability

[Giannou et al. (2023)](https://arxiv.org/abs/2301.13196) construct looped encoders with manually specified weights and an input-encoded program and memory. This provides an existence construction, not evidence of spontaneous program discovery. [Yang et al. (2024)](https://arxiv.org/abs/2311.12424) examine iterative in-context data fitting with shared blocks; the scope is selected learning algorithms, not general language modeling. The useful intuition is a reusable update rule, analogous to running multiple steps of an iterative solver. The appropriate test is held-out task complexity, with depth extrapolation separated from sequence-length extrapolation.

## 7. Contemporary language-model evidence

[Geiping et al. (2025)](https://arxiv.org/abs/2502.05171) report a 3.5B-parameter recurrent-depth model trained on 800B tokens, with benchmark improvements as inference recurrence increases. Their evidence supports feasibility at substantial scale, not universal superiority over iso-FLOP dense models or token chain-of-thought. Read the [conference paper](https://openreview.net/pdf/14c70cb9442ba3067a5abf112e08a003028eec21.pdf) for architecture, training and inference details. [Kohli et al. (2026), Loop, Think, & Generalize](https://arxiv.org/abs/2604.07822) report controlled compositional generalization and depth extrapolation, alongside degradation from excessive loops. This is preprint evidence and motivates evaluating the full depth curve rather than selecting its best point.

Two recent narrative syntheses, [Looped Language Models (October 2026 preprint)](https://www.preprints.org/manuscript/202610.1404) and [Parallax's October 2026 survey](https://parallax.ink/research/en/looped-transformer-survey), identify comparison-budget and systems caveats. They are discovery aids, not independent experimental replications; their claims should be checked against original studies before promotion into research conclusions.

## 8. Beyond a stationary operator

Hierarchical recurrence separates fast H and slow S updates; [Hierarchical Multiscale Recurrent Neural Networks](https://arxiv.org/abs/1609.01704) provide a sequence-axis antecedent. Conditional sharing sets θ(k)=θ+Δθ(k); [HyperNetworks](https://arxiv.org/abs/1609.09106) establish generated weights as prior art. Attention over prior recurrent states is another alternative to repeatedly compressing the trace into one state. Persistence across examples is a separate research question, requiring reset policies, contamination tests and a clear memory budget; [Transformer-XL](https://arxiv.org/abs/1901.02860) is a relevant sequence-memory precedent. These variants change distinct design dimensions: state, topology, update rule, scheduling and lifetime. They should not be bundled into the first experiment.

## 9. Compute and experimental design

For width d, sequence length T and K applications, a dense Transformer core has arithmetic on the order of K(Td²+T²d), assuming fixed MLP expansion. Unique core parameters need not grow with K. Training activation memory and conventional per-iteration KV caches can grow with K, and serial loop dependency can increase latency. A hard routing scheme only saves arithmetic if skipped work is actually omitted. Report unique parameters, actual tokens, estimated FLOPs, peak allocated memory, latency and throughput separately. An untied four-block model, one-block model, and four-loop tied model are distinct controls; a single comparison cannot match all budgets simultaneously.

First verify forward and gradient parity against an explicitly tied unroll, and causality. Next compare parameter and compute controls on language modeling and pointer chasing with held-out hop counts. Evaluate K=1,2,4,8,16,32 without tuning on the test set. Add fixed residual scaling before learned gating, then independent attention/MLP gates. Advance backward refinement only after the same-cost forward-history control is implemented. Use multiple seeds and report losses at every tested depth, including deterioration. Mechanistic measurements should include normalized state displacement, intermediate readout loss (not necessarily calibrated), Jacobian-vector products, finite-time perturbation growth and state interventions. A finite-time growth estimate is not proof of asymptotic chaos.

## 10. Reading exercises and research questions

- Derive the shared-weight gradient for a scalar three-step recurrence and compare it with three independent weights.
- Derive the gated Jacobian above and find a gate that stabilizes w=−2.5; explain why no positive constant gate contracts w=+0.5.
- Draw the causal dependency graph for two forward and two backward depth steps, and identify every possible future-token leakage path.
- Compare the implicit-gradient expression with a geometric series of Jacobians around a contractive fixed point; identify the convergence assumptions.
- Design an iso-compute control for a model retaining all intermediate representations. Explain why a parameter match alone is insufficient.
The research question is not whether recurrent depth or gating is new. It is whether selective control of latent updates or topology yields reproducible benefits beyond simpler, resource-matched alternatives. The initial platform will remain minimal; no original experimental evidence is claimed here.

## 11. Literature audit: from recurrence to computational usability

December 2, 2026 · Evidence and design review, not original experimental results. This update examines primary paper text for the four core studies, with selected additional primary abstracts and sections for competing methods. It is a targeted narrative audit, not a systematic review or executed replication.

### 11.1 Algorithm acquisition: reproduce before modifying

[Sesodia et al., Inside the Loop: A Mechanistic Study of Looped Transformers on Permutation Traversal](https://arxiv.org/html/2610.24135v2) (v2, November 16, accepted to NeurIPS 2026; title revised from v1) studies a shuffled directed cycle with a known intermediate state at each hop. Section 4 and Table 1 compare a 4-layer block repeated 8 times with a 32-layer untied model.

Published 16-node task results, Table 1: number of successful seeds out of five.

| Peak LR | Tied | Untied |
| --- | --- | --- |
| 0.001 | 5/5 | 0/5 |
| 0.0003 | 5/5 | 4/5 |
| 0.0001 | 1/5 | 1/5 |

The comparison does not isolate tying: Methods §3.2 and Appendix A describe iteration embeddings and zero-initialized residual output projections in the tied model but not in the untied model. Independently tune learning rates, and cross initialization and depth-conditioning with tying. At matched effective depth, arithmetic is approximately matched, but parameters and optimizer state are not. The source uses width 256, eight attention heads, SwiGLU, RMSNorm, RoPE, 100k steps and a hop curriculum. No tested effective depth of eight or less solves the complete task. Treat our eight-layer implementation as a smoke test rather than a faithful reproduction.

For an N-cycle, forward h and backward N−h reach the same answer. Moreover, pointer doubling computes p_{j+1}(v)=p_{j}(p_{j}(v)), allowing a parallel shortcut. Use sufficiently long cycles, shuffled edge order, fixed-length and length-shifted evaluations, separate forward/reverse hypotheses, and first-query scoring. The paper's training-time last-query metric has a copying baseline; first-query exact answers and all-hop success must be reported independently. Its causal staircase evidence does not establish extrapolation beyond trained loop counts. See §5, §6 and [reference implementation](https://github.com/magnus-sesodia/insidetheloop) (not executed here).

### 11.2 Dynamics: fixed points are not necessarily completed computations

[Blayney et al., A Mechanistic Analysis of Looped Reasoning Language Models](https://arxiv.org/html/2604.11791v2) (v2 November 16) distinguishes virtual layers from unique layers. With F=f_{L}∘…∘f_{1}, a block-level fixed point H*=F(H*) permits different intermediate layer states. Compare homologous layers across consecutive loops, not adjacent layers. §3–5 and Appendix C report cyclic organization and a controlled stability study in Parcae variants; their linear transition analysis has architecture-specific assumptions. Huginn's attention mixing is a counterexample to universal mirroring. Appendix D also documents non-fixed-point trajectories. Neither a small displacement nor stable attention establishes correctness or causal reasoning.

Use normalized displacement, output KL, task progress, state norm and perturbation growth together. For scalar damping F_{g}=(1−g)I+gF, local eigenvalues transform as 1−g+gλ; positive damping cannot stabilize a real eigenvalue above one. A gate can slow a correct algorithm as well as suppress instability. A phase-specific diagnostic is preferable to imposing contraction at every step.

### 11.3 Computational status: information is not enough

[Liang, Jin and Pan, Beyond the Training Horizon](https://arxiv.org/html/2609.33144v1) (v1 September 27), §§4–6 and Appendices D–G, describes two complete configurations, MR-Loop and DR-Loop, not an isolated recurrence-schedule ablation. One uses a fixed accumulator and moving relation selection, the other an advancing frontier. Their interventions distinguish semantic content from whether that content is ready for the next operation. Both configurations exhibit failures on long chains; faithful intermediate trajectories are not required for every successful answer.

Hypothesis: decompose the operational role of a latent state into semantic value and execution status, without assuming a literal disentangled vector representation. At matched task phase, compare fresh versus aged donors carrying the same correct value, matched random-direction interventions, receiver-state swaps, and clean, corrupted, and repaired counterfactual rollouts. Probe on held-out instances and seeds. A restoration intervention that injects the gold next answer is an oracle localization experiment, not a deployable repair algorithm. Distinguish first error, transient return, sustained recovery, and final answer accuracy.

#### Quantitative evidence: decodability versus execution

In [Liang et al., Appendix G.3](https://arxiv.org/html/2609.33144v1), an aged donor retained 96.9% entity argmax decodability, yet its next-hop score was much lower than that of a fresh donor. The following values are reported next-hop scores, not classification accuracy or results from this project.

Published computational-status intervention results (Appendix G.3).

| Intervention | Next-hop score |
| --- | --- |
| Fresh donor | 0.650 |
| Aged donor | 0.038 |
| Aged + restoration direction | 0.698 |
| Fresh − restoration direction | 0.031 |

For a semantic decoder D, D(H)=D(H′) does not imply D(F(H,X))=D(F(H′,X)). Decoding equivalence is weaker than functional equivalence. A restoration intervention must preserve the represented value without leaking the next answer; a learned intervention must generalize across held-out instances and seeds.

### 11.4 Expressivity and the speed of an algorithm

[Saunshi et al., Reasoning with Latent Thoughts](https://arxiv.org/abs/2502.17416) (ICLR 2025), §5, constructs shared-depth solutions and a CoT simulation that requires additional scratchpad positions and representational resources. It is not a proof that training discovers a readable chain of thought. Their language-model results also motivate separating perplexity from reasoning evaluations.

[Zhang et al., When Does Recurrence Become an Algorithm?](https://arxiv.org/abs/2607.20594) (July 2026 preprint) studies convergence-time scaling on group word problems. Its reported frontier speed is related to the training budget, and late-trajectory similarity can conceal distinct early computational mechanisms. Measure the first sustained arrival at a correct task state, across length and iteration budgets, with interventions on early as well as late loops. Do not assume one hop per loop. [Fan et al. (ICLR 2025)](https://arxiv.org/abs/2409.15647) and [Kohli et al. (2026)](https://arxiv.org/abs/2604.07822) are additional training-schedule and extrapolation controls.

### 11.5 Novelty stress test

Several originally proposed architectural directions already have direct prior art. The following is a screening map, not a claim that all methods are equivalent or fully reproduced.

| Proposed mechanism | Closest literature | Implication |
| --- | --- | --- |
| Learned residual gating | [Gated Recurrent Transformers](https://arxiv.org/abs/2608.15062); [Rectifying Latent Dynamics](https://arxiv.org/abs/2611.37814) (Nov 27) | State- and depth-dependent update regulation is existing work; test against fixed scaling, clipping and prior gated methods. |
| Separate gated memory | [MeSH](https://arxiv.org/abs/2510.07739); [LSTM-UT](https://arxiv.org/abs/2609.19521v3) | Bounded state and selective read/write are prior art; more storage is not necessarily more usable memory. |
| Attention over depth history | [ARLoop](https://arxiv.org/abs/2611.05234) | Include a sliding-window history baseline for reverse-depth refinement. |
| Hierarchy | [SpiralFormer](https://arxiv.org/abs/2602.11698) | Multi-resolution recursion is prior art. |
| Stable recurrence and halting | [Fixed-Point Reasoners](https://arxiv.org/abs/2606.18206); [Parcae](https://proceedings.colm.cc/paper_files/paper/2026/hash/881259965dacb9f42967aae84a157283-Abstract-Conference.html) | Convergence-based halting and stable loop design have direct precedents. |
| Residual topology | [Hyperloop Transformers](https://arxiv.org/abs/2604.21254) | Compare state transport mechanisms before proposing more complex topology. |

Reverse-depth refinement remains an open candidate, not a novelty finding. The strongest near-term research question is whether preserving or restoring computational readiness, rather than merely stabilizing or storing representations, improves held-out execution. The November 27 RLD paper is particularly close to our proposed learned update control; its abstract reports mitigation of overthinking through depth modulation, residual rectification and clipping. Full mechanism and code comparison is required before designing a competing architecture.

### 11.6 Decision and staged protocol

R00: verify explicit unroll parity, shared-parameter gradients, causal prefix invariance, unique parameter count, activation capture and GPU smoke tests. R01: reproduce published tied and untied settings before causal ablation; use effective depth 16/32 only after profiling and budget review. R02: identify task-state transitions with probes and causal patches, including shortcut and same-value donor controls. R03: diagnose phase-specific failures and native recovery. R04: only if a measurable bottleneck exists, compare fixed damping, learned control, clipping and a prior-art gated baseline. R05: consider reverse refinement or memory only after the earlier gates pass. Match training tokens, executed layer evaluations and tuning opportunities; report actual FLOPs, latency, activation storage and unique parameters separately. Predefine validation-based model selection and untouched test grids, paired data seeds and confidence intervals; retain failed runs. The audit is a GO for foundational experiments and a HOLD for new architectural claims.

## 12. Learning reliable recurrent computation: deeper literature review

December 2, 2026 · Narrative extension of the foundational audit. We examine the theoretical and experimental ancestry of latent computational readiness. Original derivations and proposed protocols below are conceptual contributions, not measured results or established novelty. Evidence comes from primary-source abstracts, conference records and selected full-text sections; no code replication has been performed.

### 12.1 From recurrence to algorithm synthesis

[Schwarzschild et al. (NeurIPS 2021), Can You Learn an Algorithm?](https://proceedings.neurips.cc/paper_files/paper/2021/hash/3501672ebc68a5524629080e3ef60aef-Abstract.html) show that iterative neural networks can generalize from easier to harder instances in prefix sums, mazes and chess. [Bansal et al. (NeurIPS 2022), Extrapolation without Overthinking](https://arxiv.org/abs/2202.05826) add direct access to the problem input and progressive training from intermediate states. Thus input recall, long-horizon overthinking and training the repeatability of an update were already central problems before contemporary looped language models. Our recall baseline is necessary, not novel. [Fan et al. (ICLR 2025)](https://arxiv.org/abs/2409.15647) analyze tasks composed of repeated RASP-L operations. A reusable operator must be learnable, not merely expressive.

[Liu et al., Transformers Learn Shortcuts to Automata](https://arxiv.org/abs/2210.10749) establish that fixed-depth architectures can learn parallelized automaton computations. [Veličković et al., CLRS (ICML 2022)](https://proceedings.mlr.press/v162/velickovic22a.html) supply algorithm traces across task families, while [Jürß et al. (2024)](https://proceedings.mlr.press/v231/jurss24a.html) show how a stack and trajectory sampling can align a graph processor with recursive algorithms. Architectural alignment is a broader problem than choosing a shared Transformer block. Use a classical algorithm and a task-aligned neural processor as diagnostic controls; do not claim that a generic Transformer is the optimal computational substrate.

### 12.2 The training contract selects a computational algorithm

[Zhang et al. (2026), When Does Recurrence Become an Algorithm?](https://arxiv.org/abs/2607.20594) report a computation-frontier speed proportional to the training length/recurrence-budget ratio in controlled group-word tasks (fitted exponent 0.98 ± 0.04, R²=0.99). This is a setting-specific finding, not a general law. It implies that matching inference depth without matching training contracts is insufficient. Let n be task length, K training loops, and v the estimated number of positions advanced per loop. The illustrative relation v≈n/K predicts that doubling task size at fixed v doubles required loops. Alternative mechanisms, such as parallel scans, invalidate this inference. Measure early frontier velocity and the first sustained correct state, rather than assume a one-hop-per-loop alignment.

[Kolokolov (Nov 22, 2026), Loop-Count Schedules in Looped Transformers](https://arxiv.org/abs/2611.29704) compares fixed and randomized recurrence in 46–110M-parameter models. The preprint associates training schedules including one pass with smaller subsequent gated updates than schedules beginning at two passes. This cautions against treating randomized depth as a single intervention. Cross fixed K, a distribution with minimum one, and a distribution with minimum two; match expected executed compute and use equivalent endpoint supervision. A loss at every depth can create pressure to solve early, defeating the objective of learning a genuinely incremental rule.

### 12.3 A formal distinction: decoding equivalence versus transition equivalence

Let X denote the full available input, s the reference algorithm state, H the model state, D a fixed semantic decoder, F_X the learned transition and A_X the reference transition. A necessary criterion for exact one-step algorithmic simulation on a reachable set V is the commuting condition D(F_X(H))=A_X(D(H)) for all H in V. It is not enough to satisfy D(H)=s at the final training depth. The reference state must include all variables required for the next operation, including the task phase or program counter if appropriate. If two states have identical decoded entities but different legitimate phases, differing successors need not be a failure of the network; they may indicate that the chosen abstraction is incomplete.

Original conceptual diagram. Decoding after the model transition should agree with applying the reference algorithm after decoding, within the stated abstraction and domain.
Define finite-horizon behavioral equivalence on a continuation family C: H ~_{m,C} H′ iff their decoded trajectories agree for every valid continuation in C over the next m steps. Equality of current labels is only m=0. A useful representation should support a sufficiently long continuation, not merely produce a readable answer. This is analogous to transition-preserving state abstraction and relates to [Geiger et al., Causal Abstractions of Neural Networks (2021)](https://arxiv.org/abs/2106.02997). [Distributed alignment search (2024)](https://proceedings.mlr.press/v236/geiger24a) allows an interpretable variable to align with a distributed subspace rather than an individual neuron. These methods suggest interventions to test the abstraction; a successful probe cannot establish it alone.

Analytical toy example: let H=(z,q) with z a scalar semantic value and q a continuous readiness variable. Set D(H)=z and F(z,q)=(z+q,q/2). Both (3,1) and (3,0) decode to 3, but their next values are 4 and 3. Even a state that begins with readiness q=1 loses operational progress on later steps. The example is deliberately not a model of a particular Transformer; it illustrates a missing state variable and why a decoder can be accurate while transitions fail.

### 12.4 Readiness is relational, not necessarily a scalar gate

The earlier audit emphasized fresh/aged sender states in [Liang et al. (2026)](https://arxiv.org/html/2609.33144v1). Appendix F adds a crucial receiver-side result: swapping the receiving position to its unprocessed residual can impair composition despite correct relation decoding. The paper notes that phase is not isolated from norm and geometry. The implication is that readiness may belong to an interaction, not a single vector. Proposed operational definition: R(H_s,H_r,X) is the conditional probability that the next reference transition succeeds under a specified intervention and context. This is a measurable behavioral property, not a presumed neuron or a universal scalar.

Construct a crossed sender/receiver transplant experiment with fresh and aged donors, matching entity, relation, task phase, and position whenever possible. Use four cells and estimate the interaction contrast I=R_ff−R_fa−R_af+R_aa; report paired uncertainty and raw cell outcomes. Compare norm-matched donors, random directions with matched magnitude, position/depth controls, and independent donor and direction-estimation sets. A significant interaction is evidence against a purely additive readiness model, not proof of a specific circuit. Filter cases where the recipient target equals the original donor successor, and test multi-step continuation rather than only immediate readout. Report interventions both restoring and destroying behavior, as sufficiency and necessity need not coincide.

### 12.5 Control-theoretic perspective: stabilize errors, not all dynamics

Let H*_k be a task-consistent reference latent trajectory, H_k=H*_k+e_k, and δ_k=F_X(H*_k)−H*_(k+1). To first order e_(k+1)=J_k e_k+δ_k, where J_k is evaluated at H*_k. If an intervention keeps the relevant error component contractive, with bound ρ in [0,1) and local defect at most ε, the simplified norm bound is ||e_K||≤ρ^K||e_0||+ε(1−ρ^K)/(1−ρ). Without contraction (ρ=1) the bound grows as ||e_0||+Kε. This result assumes a common norm, uniform bounds on the relevant neighborhood and either exact linear dynamics or controlled nonlinear remainder. It does not establish that real Transformers satisfy those assumptions. Along a progressing trajectory, the direction of useful state change need not contract. The ideal target is recovery transverse to a task-consistent trajectory or invariant set, not forced convergence of the whole state.

For output stability, if the winning logit margin is m and each competing logit difference has Lipschitz constant at most L, any perturbation of norm less than m/L preserves the decoded winner. To guarantee all future outputs, one needs a bound on cumulative displacement or an invariant margin-preserving region; one small observed step is insufficient. [Viakhirev et al., Think Shallow, Solve Deep (2026)](https://arxiv.org/abs/2608.18222) directly investigate terminal fixed-point objectives and depth safety. Their prior art means that terminal stability is a baseline, not our contribution. [Solve the Loop: Attractor Models (2026)](https://arxiv.org/abs/2605.12466) and [Looped Transformers as Optimizers (2026)](https://arxiv.org/abs/2609.37379) supply equilibrium and optimizer-inspired alternatives. These two are screened at abstract level; their objectives should be compared before choosing an architecture.

### 12.6 Numerical stability and scaling are distinct from functional correctness

[Prairie et al., Parcae (2026)](https://arxiv.org/html/2604.12946v1) study residual explosion and stable recurrent parameterizations using a state-transition perspective and scaling experiments. [Wang et al., On the Residual Scaling of Looped Transformers (2026)](https://arxiv.org/abs/2606.18524) analyze correlated loop updates and derive scaling involving loop count and core depth under their assumptions. A simple illustrative calculation clarifies the distinction: for K residual increments with identical variance σ² and pairwise correlation c, the variance of their sum is σ²[K+cK(K−1)]. Independent increments suggest K^−1/2 scaling; fully aligned increments suggest K^−1. This is a toy second-moment argument, not a derivation of a complete initialization recipe. Train stability is a confound in every tied/untied comparison; log residual norms and gradient statistics, and tune both fairly.

[Zhuang et al., What Makes Recurrence Effective in Looped Language Models (Sept 2026)](https://arxiv.org/abs/2609.36636) report a knowledge/reasoning tradeoff and propose history-state injection with depth conditioning. Their findings caution that input recall alone may not solve extended-depth degradation. [Liu et al., Rectifying Latent Dynamics (Nov 27, 2026)](https://arxiv.org/html/2611.37814v1) freeze the base model while fitting update modulation and residual rectification, alongside clipping. The contrast with our proposal is not that we adjust residuals while they do not: it is whether a causal, task-conditional diagnostic distinguishes computation-preserving repair from generic smoothing, and whether it predicts generalization. An architectural claim remains on HOLD.

### 12.7 Error propagation and recovery as separate phenomena

The chain rule gives P(all K transitions correct)=∏ P(step k correct | all previous steps correct); independence is not needed for this identity. The special case p^K assumes constant conditional success probability p. Final correctness can exceed this probability when errors can be repaired or shortcuts reach the correct answer. For a deliberately simplified two-state Markov model, let a=P(valid next | valid) and b=P(valid next | invalid), with constant transition rates. Then u_(k+1)=a u_k+b(1−u_k). If |a−b|<1, u converges to b/(1−a+b). With a=.98, b=0 and u_0=1, u_64≈.274; with a=.98 and b=.2, u_64≈.909. The latter demonstrates why recovery can change long-horizon behavior even if local error rate is unchanged. These are analytical illustrations, not measured model parameters. Define validity by the reference state at the proper phase; phase-dependent rates, latent dependencies and accidental correct answers require richer analysis.

[Mordvintsev et al., Growing Neural Cellular Automata (2020)](https://doi.org/10.23915/distill.00023) demonstrate learned regeneration after damage in a recurrent local-update system. [Professor Forcing (2016)](https://arxiv.org/abs/1610.09038) studies train-versus-rollout dynamics in sequence RNNs. These are adjacent precedents for damage training and distribution shift, not equivalent to latent reasoning or proof that they transfer. Compare untrained diagnostic restoration, perturbation training, progressive training and input recall before a learned readiness controller. Train on perturbations sampled without test-label access; allow matched compute and identical tuning budgets. Keep supervised reference traces a separately labeled oracle regime.

### 12.8 Measurement hierarchy and revised experimental decision

[Hewitt and Liang (2019)](https://aclanthology.org/D19-1275/) motivate control tasks and probe selectivity. [Zhang and Nanda (2024)](https://arxiv.org/abs/2309.16042) motivate sensitivity checks over patching metrics and corruption choices. Fit probes on training trajectories only; use held-out graph/chain instances, seed-level replication, random-label controls and a constant-capacity readout. Record four distinct evidence tiers: endpoint behavior, state decodability, one-step causal interchange, and multi-step functional continuation. Avoid interpreting patch success as a unique circuit or patch failure as absence of information. A donor that directly contains the target answer is an oracle diagnostic, not a deployable solution.

| Hypothesis | Discriminating test | Falsifier |
| --- | --- | --- |
| H1: local transition degradation | Compare conditional next-step correctness after correct prefixes across depth and task phases | Failure explained by insufficient loops, shortcut or stopping alone |
| H2: readiness beyond semantic value | Same-value fresh/aged donor and receiver factorial; norm and geometry controls | Effect vanishes after phase/position/confidence matching |
| H3: native repair is limited | Known-state perturbations; first error and sustained recovery curves; collision-free tasks | Recovery equals chance or is already robust enough that repair offers no improvement |
| H4: learned functional preservation helps | Compare with recall, progressive training, terminal stability, fixed damping, clipping and budget-matched gate | No held-out improvement over strongest tuned simple baseline |

R00 stays architecture verification. R01 is controlled reproduction. R02 must establish the chosen algorithm abstraction with interventions. R03 measures conditional degradation and recovery on both permutation traversal and a second family (e.g. finite-state composition or prefix sums). R04 tests causal restoration without gold-answer leakage. R05 is authorized only if the preceding effect is reproducible. At this stage the review supports a falsifiable direction, not the novelty of a proposed method. Further full-text audits of alternative transition design and actual implementation replication are outstanding. The three-part research thread remains intact.
