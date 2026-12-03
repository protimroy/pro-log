# Nano-Looped Transformers — A visual introduction

Canonical URL: https://www.protimroy.com/pro-log/nano-looped-transformer/

Part I · Updated December 3, 2026

[Thinking in Loops](https://www.protimroy.com/pro-log/nano-looped-transformer/experiments/) — one continuous research thread covering every experiment.

Executable companion: [nano.py](https://www.protimroy.com/pro-log/nano-looped-transformer/nano.py). The interactive labs and diagrams are available in the HTML page. The canonical experimental results and immutable source references are reported below and in the experimental research thread.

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




## 7. Build Nano-Looped Transformers by hand

Inspired by the small-code workflow of [nanoGPT](https://github.com/karpathy/nanoGPT) and the educational [Neural Networks: Zero to Hero](https://github.com/karpathy/nn-zero-to-hero) series. We are implementing our own byte-level causal decoder, not copying nanoGPT or reproducing a production recurrent-depth model. Read the code in order, type the small examples, predict tensor shapes, then compare with the downloadable reference. The implementation uses PyTorch tensor operations and autograd, not a model or training framework. Byte tokenization makes the full pipeline inspectable.

[nano.py · model and self-tests](nano.py) · [train.py · experiment runner](train.py) · [report.py · SVG charts](report.py). The earlier minimal trainer in nano.py remains for study; use train.py for recorded research runs.

### 7.1 Set up the workstation

Use an existing working Python/PyTorch environment (Python 3.10+ with a recent PyTorch 2.x build supporting SDPA and weights_only checkpoint loading). On a multi-GPU workstation, inspect nvidia-smi and choose the index of the RTX 3080 or another available card; the examples assume device index 0. Use your active environment's python, or prepend uv run --active --no-sync when working inside your existing uv project. Do not reinstall CUDA or torch just to follow this tutorial.

```
mkdir -p ~/Documents/nano-looped-tutorial
cd ~/Documents/nano-looped-tutorial
BASE=https://www.protimroy.com/pro-log/nano-looped-transformer
for f in nano.py train.py report.py; do
  curl --fail --location "$BASE/$f" -o "$f"
done
# Use your already working PyTorch environment.
python -c "import torch; print(torch.__version__, torch.version.cuda); print(torch.cuda.is_available()); print(torch.cuda.get_device_name(0) if torch.cuda.is_available() else 'CPU')"
nvidia-smi
```

Expect CUDA availability to be True for GPU runs. If not, fix the environment before proceeding. The CPU smoke below still works independently. No Docker, Transformers, Lightning, W&B or additional plotting dependencies are required.

### 7.2 Prepare bytes, splits and next-token targets

For a common teaching corpus, use Tiny Shakespeare from Karpathy's char-rnn repository, or a text corpus you are authorized to use. The Shakespeare text is public domain; verify any different dataset's terms. This is a small educational dataset, not a proxy for frontier pretraining.

```
curl --fail --location \
  https://raw.githubusercontent.com/karpathy/char-rnn/master/data/tinyshakespeare/input.txt \
  -o data.txt
wc -c data.txt
sha256sum data.txt
```

Encode every byte as an integer in [0,255]. No vocabulary file, special tokens, BPE merges or unknown-token handling are needed. Byte-level and character-level metrics are not interchangeable for general UTF-8. A byte sequence may end within a multi-byte character; the model learns bytes, and display uses replacement characters for invalid decoded sequences. The experiment runner uses an 80/10/10 contiguous split, distinct from the original nano.py quick trainer's 90/10 split. Do not compare their validation losses directly. For larger multi-document corpora prefer document-disjoint splits and deduplication. A small corpus may contain repeated passages across splits.

```
raw = b"hello world"
ids = torch.tensor(list(raw), dtype=torch.long)
x = ids[:5]  # h e l l o
y = ids[1:6] # e l l o space
print(x, y)
assert bytes(x.tolist()) == b"hello"
assert bytes(y.tolist()) == b"ello "
```

Figure 08 · DataTraining labels are shifted by one byteOriginal data-flow illustration. Training predicts every next byte in parallel; generation predicts one next byte at a time.
In train.py, each sampled window has T+1 bytes. The inputs are the first T and the labels are the last T. No window crosses split boundaries. Fixed validation sampling gives all configurations the same windows when batch, context and eval-batches agree; windows are sampled with replacement, so these estimates are not exhaustive corpus scores.

```
def batch(data, batch_size, context, rng, device):
    starts = torch.randint(len(data) - context, (batch_size,), generator=rng)
    window = data[starts[:, None] + torch.arange(context + 1)].long().to(device)
    return window[:, :-1], window[:, 1:]
```

### 7.3 Implement causal attention without a library abstraction

Start from H of shape (B,T,d). A bias-free projection creates Q,K,V each (B,T,d). Split into h heads of width d/h, transpose to (B,h,T,d/h), and compute QKᵀ/√(d/h). Softmax along key positions converts scores to weights; mask future positions before softmax. Multiply by V and concatenate heads. This exercise implements the attention arithmetic directly before switching to the efficient SDPA kernel.

```
import math
import torch
import torch.nn.functional as F

torch.manual_seed(7)
B, heads, T, dh = 2, 4, 8, 32
q, k, v = [torch.randn(B, heads, T, dh) for _ in range(3)]
scores = q @ k.transpose(-2, -1) / math.sqrt(dh)
allowed = torch.ones(T, T, dtype=torch.bool).tril()
weights = scores.masked_fill(~allowed, float("-inf")).softmax(-1)
manual = weights @ v
fused = F.scaled_dot_product_attention(q, k, v, is_causal=True)
torch.testing.assert_close(manual, fused, rtol=1e-5, atol=1e-6)
print(weights[0, 0])
print("PASS: manual causal attention agrees with SDPA")
```

| Tensor | Symbolic shape | Nano example |
| --- | --- | --- |
| Byte IDs | B × T | 8 × 128 |
| Residual | B × T × d | 8 × 128 × 128 |
| Q, K, V | B × h × T × d/h | 8 × 4 × 128 × 32 |
| Attention scores per batch | B × h × T × T | 8 × 4 × 128 × 128 |
| MLP expansion | B × T × 4d | 8 × 128 × 512 |
| Output logits | B × T × V | 8 × 128 × 256 |

The efficient version in nano.py calls [scaled_dot_product_attention](https://docs.pytorch.org/docs/stable/generated/torch.nn.functional.scaled_dot_product_attention.html) with is_causal=True; PyTorch selects a compatible implementation. The manual attention tensor is useful for study but may allocate O(T²) memory. SDPA may avoid materializing the full attention matrix. Do not request attention weights during training merely to visualize every head.

### 7.4 Construct a Transformer block

Pre-normalization makes the two residual updates explicit: U = H + Attention(LN₁(H)), then H′ = U + MLP(LN₂(U)). LayerNorm normalizes feature channels within each token, not across the sequence. The MLP is a pointwise two-layer network, expanding d to 4d with GELU and projecting back. All linear projections have no bias. Each unique block has 12d²+4d parameters.

```
class Block(nn.Module):
    def __init__(self, d, heads):
        super().__init__()
        assert d % heads == 0
        self.heads = heads
        self.n1 = nn.LayerNorm(d)
        self.n2 = nn.LayerNorm(d)
        self.qkv = nn.Linear(d, 3*d, bias=False)
        self.proj = nn.Linear(d, d, bias=False)
        self.up = nn.Linear(d, 4*d, bias=False)
        self.down = nn.Linear(4*d, d, bias=False)

    def forward(self, x):
        b, t, d = x.shape
        q, k, v = self.qkv(self.n1(x)).chunk(3, dim=-1)
        q, k, v = [a.reshape(b,t,self.heads,d//self.heads).transpose(1,2)
                   for a in (q,k,v)]
        a = F.scaled_dot_product_attention(q,k,v,is_causal=True,dropout_p=0.0)
        a = a.transpose(1,2).contiguous().reshape(b,t,d)
        x = x + self.proj(a)
        return x + self.down(F.gelu(self.up(self.n2(x))))
```

Exercise: print q.shape and x.shape inside Block.forward for one small input. Predict the shape before executing. Then replace the SDPA line with the manual implementation from §7.3 and compare the outputs in FP32 without dropout.

### 7.5 Turn depth into recurrence

Construct modules once and reuse them in the forward pass. A standard four-block Transformer is the special configuration with four unique blocks and one loop. The fully tied version has one unique block and four loops. Both start from token and learned positional embeddings. The head is a final LayerNorm followed by a matrix multiplication with the same embedding table, so input and output weights are tied independently of depth sharing.

```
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
```

A state H(k) depends on the same parameters at every iteration. To understand gradient accumulation, consider a scalar shared weight w. After three iterations h₃=w³h₀, so ∂h₃/∂w=3w²h₀. Autograd must sum all three occurrences, not just update the last layer.

```
import torch
w = torch.tensor(2.0, requires_grad=True)
h = torch.tensor(1.0)
for _ in range(3):
    h = w * h
h.backward()
print(h.item(), w.grad.item())  # expected 8, 12
```

For the full model, the shared gradient is the sum of contributions from each virtual application, with upstream gradients propagated through later applications. A simple diagnostic is to deep-copy the core into an explicitly untied unroll initialized with the same weights, compare forward outputs, and sum the gradients of the copied parameters. This establishes numerical equivalence at initialization, not the equivalence of future optimization trajectories.

Figure 09 · BackpropagationOne parameter, multiple gradient contributionsEach g includes the chain-rule contribution through subsequent applications. The drawing is conceptual, not a claim of equal gradient magnitudes.

### 7.6 Implement the objective and optimizer

The vocabulary contains 256 possibilities. Given logits z at a position and correct byte y, negative log-likelihood is −z_y + log∑ exp(z_j). Cross-entropy averages this over B×T targets. A uniform prediction gives ln(256)≈5.545 nats, or exactly 8 bits per byte; initialization need not equal that baseline. Bits per byte is CE/ln 2. Optimize with AdamW, clipping the global gradient norm to 1.0. The reference keeps weights in FP32 and uses BF16 autocast on supported CUDA cards. Gradient accumulation divides each microbatch loss by the number of microbatches before backward.

```
def ce(model, x, y, loops, device, bf16):
    with torch.autocast(device_type=device.type, dtype=torch.bfloat16, enabled=bf16):
        logits = model(x, loops=loops)
        return F.cross_entropy(logits.flatten(0, 1), y.flatten())
```

```
for step in range(1, cfg["steps"]+1):
                model.train()
                opt.zero_grad(set_to_none=True)
                total = torch.zeros((), device=device)
                for _ in range(cfg["accum"]):
                    x, y = batch(splits["train"], cfg["batch"], cfg["context"], rng, device)
                    loss = ce(model, x, y, cfg["loops"], device, bf16)
                    (loss / cfg["accum"]).backward()
                    total += loss.detach() / cfg["accum"]
                nnorm = torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)
                # Finite checks are deliberately explicit; this reference favors clarity over peak speed.
                if not torch.isfinite(nnorm):
                    raise RuntimeError(f"Nonfinite gradient at step {step}")
                opt.step()
                if step == 1 or step % cfg["eval_every"] == 0 or step == cfg["steps"]:
                    sync(device)
                    train_seconds += time.perf_counter() - start
                    record(step, total.item())
                    sync(device)
                    start = time.perf_counter()
```

The optimizer step modifies the shared parameters once, regardless of the loop count. The total number of training targets per optimizer step is batch × context × accumulation. For the initial model, 8×128×1=1,024 bytes per step. The loss reported during training is the most recent accumulated optimizer step; validation is the mean of fixed sampled windows, not a moving training average.

### 7.7 Validate before training

Do not start long runs until the model's CPU self-test passes. It checks output equivalence, shared parameter gradients, prefix invariance at each captured loop and exact parameter counting. Then use a tiny end-to-end CPU run to test the data pipeline and artifacts, followed by a CUDA smoke. Choose the correct CUDA_VISIBLE_DEVICES index if GPU 0 is not the intended card. Output directories must not already exist.

```
python nano.py --self-test
python train.py --data data.txt --out runs/cpu-smoke \
  --device cpu --precision fp32 --d 32 --context 32 \
  --batch 2 --loops 2 --steps 2 --eval-every 1 \
  --eval-batches 2 --eval-loops 1 2 --sample-bytes 0
CUDA_VISIBLE_DEVICES=0 python train.py --data data.txt \
  --out runs/gpu-smoke --device cuda --steps 10 \
  --eval-every 5 --eval-batches 2 --eval-loops 1 2 4 \
  --sample-bytes 0
```

GO criteria: the self-test passes; each run produces finite losses and gradients, a manifest, metrics.csv, best.pt, last.pt and depth.csv; the GPU smoke reports peak allocated memory. A ten-step smoke is a functional check, not evidence of learning. If CUDA memory is exhausted, first reduce batch and increase accumulation to preserve bytes per step; if context changes, the experiment changes. The reference scripts have not yet been executed in the publication environment.

### 7.8 Train three controls on a consumer GPU

| Arm | Unique × loops | Parameters | Interpretation |
| --- | --- | --- | --- |
| Shallow | 1 × 1 | 246,528 | Same parameter budget as tied |
| Tied | 1 × 4 | 246,528 | Recurrent-depth treatment |
| Untied | 4 × 1 | 837,888 | Same effective depth and approximate forward arithmetic as tied |

Train all three with the same dataset hash, seed, width 128, context 128, four heads, learning rate 3e-4, microbatch eight and 1,000 optimizer steps. The 1.024 million byte-target budget is a starting point, not a prediction of model quality. The GPU smoke establishes actual memory requirements. Avoid torch.compile initially; eager mode makes the implementation and traces easier to debug. Peak allocated VRAM excludes some CUDA context and allocator reservation; nvidia-smi measures a different quantity. Record both if relevant.

```
for spec in "shallow 1 1" "tied 1 4" "untied 4 1"; do
  read -r name layers loops <<< "$spec"
  CUDA_VISIBLE_DEVICES=0 python train.py --data data.txt \
    --out "runs/pilot-$name-s7" --device cuda \
    --d 128 --heads 4 --context 128 --batch 8 --accum 1 \
    --core-layers "$layers" --loops "$loops" \
    --steps 1000 --lr 0.0003 --seed 7 --eval-every 100
done
python report.py runs/pilot-{shallow,tied,untied}-s7 --out reports/pilot
```

These runs answer two different questions: how much does extra computation help at fixed parameters, and how does tying affect results at comparable depth? Neither comparison matches all resources. The training-time estimate excludes validation, checkpoint saves and final sampling/depth sweeps, but includes input batching, explicit finite-gradient checks and synchronization. It is not kernel-only throughput.

### 7.9 Sample text and change inference depth

Generation is autoregressive: feed the current context, apply K recurrent loops, take logits at the last position, divide by temperature, restrict to top-k logits, sample a byte, append it and repeat. Our reference recomputes the sliding prefix at each generated byte; it does not implement a KV cache. Learned absolute positions restart within the sliding context. Changing K is different from producing additional tokens.

```
@torch.inference_mode()
def sample(model, prompt, count, loops, device, seed, temperature=.8, top_k=40):
    if not prompt:
        raise ValueError("Prompt must be nonempty")
    model.eval()
    ids = torch.tensor(list(prompt.encode("utf-8")), device=device)[None, :]
    rng = torch.Generator().manual_seed(seed)
    for _ in range(count):
        logits = model(ids[:, -model.context:], loops=loops)[:, -1].float().cpu()
        logits /= temperature
        threshold = torch.topk(logits, min(top_k, logits.size(-1))).values[:, -1:]
        probs = (logits.masked_fill(logits < threshold, float("-inf"))).softmax(-1)
        token = torch.multinomial(probs, 1, generator=rng).to(device)
        ids = torch.cat((ids, token), dim=1)
    raw = bytes(ids[0].tolist())
    return raw.decode("utf-8", errors="replace")
```

For the tied arm, evaluate K=1,2,4,8,16 at the best checkpoint chosen using validation loss at its original training depth. The untied and shallow controls use K=1 by default; looping the entire untied core would be a different experimental intervention. The validation plot uses effective depth on its horizontal axis, enabling the tied depth-four point to align with the untied depth-four point. Do not assume the deepest point is best.

### 7.10 Reproduce results and export figures

After the pilot, freeze the protocol. Independently tuned learning rates are needed for a strong causal architecture comparison; the example below retains one learning rate and therefore tests a fixed training recipe, not independently optimized architecture quality. If tuning, use the same search budget per arm and validation only. The pilot seed is exploratory; for a stronger confirmatory study use fresh seeds such as 13, 23 and 37 instead of reusing seed 7. Preserve failed runs and report all prespecified seeds.

```
# After the pilot, freeze architecture and evaluation settings.
# Here the original learning rate is retained as an illustrative protocol.
for seed in 13 23 37; do
  for spec in "shallow 1 1" "tied 1 4" "untied 4 1"; do
    read -r name layers loops <<< "$spec"
    CUDA_VISIBLE_DEVICES=0 python train.py --data data.txt \
      --out "runs/confirm-$name-s$seed" --device cuda \
      --d 128 --heads 4 --context 128 --batch 8 --accum 1 \
      --core-layers "$layers" --loops "$loops" \
      --steps 1000 --lr 0.0003 --seed "$seed" --eval-every 100
  done
done
```

After selecting inference depth on validation, run held-out test evaluation once per final checkpoint. Do not optimize based on test results. The example below illustrates depth 4 and seed 13; substitute the frozen validation-selected depth and repeat for the appropriate arms and seeds.

```
# Example only: use the loop count actually chosen on validation.
python train.py --data data.txt --out runs/test-tied-s13 \
  --device cuda --load runs/confirm-tied-s13/best.pt --test-loops 4
python train.py --data data.txt --out runs/sample-tied-s13 \
  --device cuda --load runs/confirm-tied-s13/best.pt \
  --prompt "ROMEO:" --sample-bytes 500 --eval-loops 1 2 4 8 16
```

best.pt stores model weights, architecture and validation-selected step; last.pt stores final weights. --load is evaluation/sampling only, not a resume operation. Optimizer and RNG state are not saved, so exact continuation is not yet supported. PyTorch version, CUDA version, GPU, precision, source hashes, corpus hash, split sizes and seed are written in manifest.json. CUDA operations need not be bitwise deterministic; replication means report the distribution over runs, not assume identical outputs.

| Artifact | Evidence |
| --- | --- |
| manifest.json | Configuration, provenance, data/source hashes and device |
| metrics.csv | Training bytes, CE/BPB, cumulative training time, throughput, VRAM |
| depth.csv | Validation CE/BPB across inference depths |
| summary.json | Best checkpoint and total training resource use |
| best.pt / last.pt | Checkpoint weights (keep locally unless intentionally shared) |
| sample.txt | Qualitative generation using the fixed prompt and sampling settings |
| test.json | Held-out evaluation at prespecified depth, separate run directory |
| loss.svg / depth.svg / comparison.csv | Report utility output; actual recorded results only |

Run report.py on complete run directories. It compares corpus hashes and renders curves from CSV using only the standard library. It does not impute missing losses or claim independent tuning, statistical significance, or equal compute. For publication, include the manifest, metrics, depth, summary and test artifacts; report each seed, mean and spread, not just the best seed. Share source/data provenance, not private text or unnecessary model checkpoints. Use the same corpus and measurement settings across compared arms. The next article will use these actual outputs.

### 7.11 Scale cautiously and investigate architecture

Once the 246k model works, try width 256, context 256, two core layers, four loops (1,706,496 parameters, effective depth 8). Start with microbatch four and measure memory before increasing batch. BF16 reduces many activation costs, but the shared core is still evaluated repeatedly; parameter reduction alone does not imply proportional savings in activation memory or training time.

```
CUDA_VISIBLE_DEVICES=0 python train.py --data data.txt \
  --out runs/small-smoke --device cuda --d 256 --heads 4 \
  --context 256 --core-layers 2 --loops 4 --batch 4 \
  --steps 10 --eval-every 5 --eval-batches 2 --eval-loops 4 \
  --sample-bytes 0
```

Next research milestones: add a controlled input-reinjection path; independently vary training and inference loop counts; implement synthetic pointer traversal with known intermediate states; inspect loop-by-loop activations and causal interventions. Defer learned gating and adaptive halting until the base model and matched controls have established a failure mode. The minimal model does not implement iteration embeddings, random initial latent state, prelude/coda, truncated backpropagation, RoPE or adaptive halting; these are explicit research extensions, not omissions to hide.

Exercises: implement the three core shapes without using Nano; prove the parameter formula; compare the explicit unroll; modify the reference to record intermediate logits without supervising them; predict what happens when a trained model is evaluated at twice the training depth; compare fixed-depth and parameter-matched controls. Record predictions before running. A negative result is an experimental result.





## 8. Credit assignment: from 101 to recurrent-depth research

How does a final prediction teach the individual computations that produced it? This chapter separates optimization credit (derivatives of a specified objective), representational information (what is decodable) and causal contribution (what an intervention changes). They are related but not interchangeable. Work through the exercises before running the trained-model diagnostics. All numeric examples here are exact toy calculations; original experimental results are not yet available.

### 8.1 Credit assignment 101 — a mistake and a derivative

Suppose a model predicts ŷ=wx, and the desired output is y. Use L=½(ŷ−y)². The chain rule gives ∂L/∂w=(wx−y)x. For x=2, w=1, y=6, the prediction is 2, the loss is 8 and the derivative is −8. A gradient-descent step with learning rate 0.1 gives w′=1.8. The new loss is 2.88. A negative derivative means increasing the weight locally decreases the loss, not that the weight is intrinsically good or bad. A gradient is a sensitivity at a particular parameter point, input and objective; AdamW then transforms gradients using moments and weight decay.

```python
import torch
w = torch.tensor(1., requires_grad=True)
loss = 0.5 * (w * 2 - 6)**2
loss.backward()
print(loss.item(), w.grad.item())  # 8.0, -8.0
```

Rumelhart, Hinton and Williams' [Learning representations by back-propagating errors](https://doi.org/10.1038/323533a0) (1986) is a foundational reference. The underlying operation is reverse-mode differentiation. A loss provides a scalar objective but its derivative with respect to each parameter is a high-dimensional vector. The question is how informative those derivatives are, not whether the loss itself is scalar.

### 8.2 Chain rule, depth and the residual highway

For Hₗ₊₁=Fₗ(Hₗ;θₗ), define δₗ=∂L/∂Hₗ as a column vector (flatten the residual stream). With Jₗ=∂Fₗ/∂Hₗ and Bₗ=∂Fₗ/∂θₗ, reverse-mode differentiation gives δₗ=Jₗᵀδₗ₊₁ and gₗ=Bₗᵀδₗ₊₁. Different layers in an untied Transformer own different θₗ. In a residual layer F(H)=H+f(H), J=I+J_f. The identity path permits direct gradient flow but does not guarantee stable products; singular values, alignment and LayerNorm derivatives still matter.

Try two scalar transformations h₁=w₁x, h₂=w₂h₁ with L=½(h₂−y)². Derive ∂L/∂w₁=(h₂−y)w₂x and ∂L/∂w₂=(h₂−y)h₁. Then use autograd to verify. The early gradient depends on what happens downstream. This is the fundamental delayed-credit problem, even when the computations are fully differentiable.

### 8.3 Token-level credit: why an earlier token can learn from a later loss

For a causal language model L=(1/BT)∑ᵢ CE(zᵢ,yᵢ), every position produces a next-byte target. The logit derivative at one position is p−onehot(y), divided by BT for the mean loss. With a causal mask, output at position i cannot depend on a later input j>i. Conversely a loss at i can differentiate through any permitted earlier position j≤i via attention, residual paths and MLPs. Backward information flows opposite forward dependencies: this does not leak future tokens into inference. Distinguish gradients on input residuals from gradients on the shared embedding table: repeated token IDs and the tied output head contribute to that table through multiple paths. Even if an input token's activation has zero gradient, its embedding row may receive output-head credit.

Concept · Causal graph Forward information and backward credit Allowed dependencies in a simplified three-token causal model. A loss at position 3 can assign gradient credit to earlier activations; future inputs still cannot affect a prefix output.

### 8.4 Attention: routing is not credit assignment

One head at a fixed query position computes o=∑ⱼaⱼvⱼ with a=softmax(s), sⱼ=qᵀkⱼ/√d_h. Let g=∂L/∂o. Holding values fixed, ∂L/∂sⱼ=aⱼgᵀ(vⱼ−o). Derivation: ∂aᵢ/∂sⱼ=aᵢ(1[i=j]−aⱼ), so ∂o/∂sⱼ=aⱼ(vⱼ−o). Holding scores fixed, ∂L/∂vⱼ=aⱼg. The query gradient is ∑ⱼ(∂L/∂sⱼ)kⱼ/√d_h and each key gradient is (∂L/∂sⱼ)q/√d_h. Total parameter gradients also include the dependence of Q,K,V on the residual, output projection, other heads and downstream layers. These local derivatives are exact for unmasked scores in the isolated head. A masked score has no routing gradient under a hard mask.

Credit lab 02 · Attention Attention probability is not optimization credit Logit gap s₁−s₂ 2.00 Desired output y −1.00 Attention to source 1 — Head output — ∂L/∂s₁ — Exact two-source scalar head, values +1 and −1, squared loss ½(o−y)². Move the target while holding attention fixed. At a fixed attention distribution the gradients can reverse or vanish. Gradient bars use a signed zero baseline and a fixed scale of at least 0.5.

Optimization wants a routing change only if the value differs in a direction useful to the downstream objective. Large attention can coexist with tiny or adverse score credit. The [Transformer Circuits framework](https://transformer-circuits.pub/2021/framework/) distinguishes QK routing from OV writing; [Jain and Wallace (2019)](https://aclanthology.org/N19-1357/) provide empirical warnings against treating attention as a faithful explanation (their experiments are not a universal proof about all Transformers). A trained-head attention plot, local score gradient and activation patching answer distinct questions.

```python
import torch
s = torch.tensor([2., 0.], requires_grad=True)
v = torch.tensor([1., -1.])
a = s.softmax(0)
o = (a * v).sum()
target = -1.
loss = 0.5 * (o - target)**2
loss.backward()
expected = a.detach() * (o.detach() - target) * (v - o.detach())
torch.testing.assert_close(s.grad, expected)
```

### 8.5 Shared-depth credit: one parameter vector, many roles

Now Hₖ₊₁=Fθ(Hₖ,X), with terminal loss L(H_K). For fixed X and initial state independent of θ, let Jₖ=∂Fθ/∂Hₖ and Bₖ=∂Fθ/∂θ. Then δ_K=∂L/∂H_K, δₖ=Jₖᵀδₖ₊₁ and ∇θL=∑ₖ Bₖᵀδₖ₊₁. Denote each summand gₖ. If θ also parameterizes embeddings, readout or input injection, add their direct and indirect contributions; our diagnostic restricts θ to the shared core. Weight tying sums these contributions into a single gradient. The virtual applications need not agree: they see different states and different downstream Jacobians. This is backpropagation through recurrent depth, algebraically analogous to backpropagation through time but without receiving a new token at each depth step.

Credit lab 01 · From derivatives to recurrent credit Which virtual application contributes to the shared gradient? Shared weight w −0.80 Forward loops K 6 Backward horizon m 2 Full derivative — Truncated derivative — Signed-gradient coherence — Terminal state — Analytic toy: h₀=1, hₖ₊₁=whₖ+1, J=h_K. Each bar is hₖw^(K−1−k). Positive and negative contributions can cancel. Pale bars are excluded by the last-m-loop gradient. The vertical scale adapts; numbers under bars are signed values. No trained-model data.

A practical measurement is C=||∑gₖ||₂/∑||gₖ||₂, lying in [0,1] whenever the denominator is nonzero. Low C indicates vector cancellation; high C indicates alignment. Also measure the cosine matrix cos(gᵢ,gⱼ) and each projection gₖᵀg_full. The dot products sum to ||g_full||². A negative dot product is local disagreement with the summed direction, not proof that a loop is harmful. Different gradients can correctly serve different roles; noise, batch composition, normalization and parameterization affect these diagnostics. Never infer that separating weights or removing negative contributions will improve held-out loss without a controlled experiment.

### 8.6 Long-horizon credit: Jacobian products, truncation and memory

For terminal supervision, δₖ=JₖᵀJₖ₊₁ᵀ…J_K₋₁ᵀδ_K. In the scalar case this is a product of slopes. Pascanu et al.'s [On the difficulty of training recurrent neural networks](https://proceedings.mlr.press/v28/pascanu13.html) (2013) develops the vanishing/exploding-gradient perspective. A residual connection does not prevent either phenomenon; a stable state trajectory need not imply a well-conditioned backward map. Gradient clipping limits update magnitude but cannot restore a vanished signal or ensure a correct direction. Use per-loop state gradient norms, parameter-gradient norms and gradient alignment, preferably across multiple batches and checkpoints.

Truncation stops differentiation at H_K₋ₘ, while preserving the complete forward computation. For the fixed trajectory and terminal loss in our simple shared core, the truncated core gradient is ∑ from k=K−m to K−1 of gₖ. It is generally biased relative to full backpropagation; shortening the backward horizon is not the same as using fewer forward loops. [Geiping et al. (2025), §3.3](https://arxiv.org/html/2502.05171) use truncated backpropagation in large recurrent-depth model training. They show its practical feasibility in their architecture, not that truncation is always benign. Compare relative error ||g_m−g_full||/||g_full|| and cosine alignment on the same batch and weights before considering training modifications.

Activation checkpointing is different: it discards selected activations and recomputes them in backward, preserving the gradient mathematically given equivalent computation and randomness. See [Chen et al. (2016)](https://arxiv.org/abs/1604.06174). On a consumer GPU, checkpointing can trade FLOPs for activation memory without changing the objective. Truncation changes the gradient. Smaller microbatches with gradient accumulation can reduce memory while preserving the nominal effective batch, subject to stochastic/numerical differences.

### 8.7 Advanced credit mechanisms: objectives, sensitivity and equilibrium

Intermediate supervision. Adding L_total=∑ₖλₖℓ(Hₖ) changes the objective. The adjoint recursion becomes δₖ=λₖ∇ℓ(Hₖ)+Jₖᵀδₖ₊₁, with δ_K=λ_K∇ℓ(H_K). The additional losses shorten credit paths but can incentivize early answers instead of intermediate computation. Read [Deeply-Supervised Nets (2015)](https://proceedings.mlr.press/v38/lee15a.html). In our model, a shared head at intermediate states is a valid experiment, not a guaranteed improvement. Compare terminal-only, weighted auxiliary losses, and explicit intermediate-state supervision separately; reference algorithm labels are privileged training information.

Forward-mode recurrent sensitivity. If Sₖ=∂Hₖ/∂θ, then Sₖ₊₁=JₖSₖ+Bₖ with S₀=0 for a parameter-independent initial state. This is the forward-mode viewpoint underlying real-time recurrent learning (Williams and Zipser, 1989). It computes exact sensitivities but the full state-by-parameter matrix is expensive; for Nano, reverse mode is the practical baseline. This is distinct from causal activation analysis.

Implicit credit at equilibrium. If H*=Fθ(H*,X), the implicit function theorem gives (I−J*) dH*/dθ=B*. Solve (I−J*ᵀ)λ=∇_H L and compute ∇θL=B*ᵀλ plus any direct θ-dependence of L. The Jacobian must make I−J* invertible; a convergent Neumann expansion additionally needs appropriate spectral conditions. [Deep Equilibrium Models](https://arxiv.org/abs/1909.01377) (Bai et al., 2019) use implicit differentiation at a fixed point. This is not an interchangeable gradient for a finite-depth terminal loss, particularly on tasks requiring continued progress. A fixed point may be an incorrect or premature solution.

Beyond gradients. Local sensitivity, optimizer updates, loss attribution and causal interventions answer different questions. Use controlled perturbations or activation interchange on held-out examples to test whether a candidate state or circuit is necessary or sufficient for a specific behavior. A gradient can be small due to saturation even when a finite intervention matters. A high gradient does not by itself identify a human-interpretable algorithm. This chapter stays within supervised differentiable credit; RL temporal credit and zeroth-order optimization are related but separate research directions.

### 8.8 Measure credit on your own Nano checkpoint

The companion [credit.py](credit.py) runs a read-only gradient audit. It uses explicit independent copies of each virtual core at identical weights to recover per-application gradients without changing the forward function. Their sum must reproduce the gradient of the actual tied core. It also records gradient norms at each loop boundary and each token position, pairwise cosines and the exact last-m-loop gradient approximation for the chosen fixed terminal objective. It does not update a model. This diagnostic intentionally copies weights and saves activations; use tiny batches and short contexts, preferably CPU FP64 for the first check. The explicit unroll is not a production training strategy.

```python
curl -fL https://www.protimroy.com/pro-log/nano-looped-transformer/credit.py -o credit.py
python credit.py --out runs/credit-init --loops 6 --tokens 16
python credit.py --out runs/credit-final-token --loops 6 --tokens 16 --final-only
# After the pilot tied model is trained:
python credit.py --load runs/pilot-tied-s7/best.pt --data data.txt \
  --out runs/credit-trained --loops 4 --tokens 32
python credit.py --load runs/pilot-tied-s7/best.pt --data data.txt \
  --out runs/credit-trained-k8 --loops 8 --tokens 32
```

Expected first acceptance gate: scalar derivative and full-vs-summed shared-core gradient tests pass. The script writes credit.json, per_loop.csv and truncation.csv. The JSON includes the cosine matrix, token-by-loop state-gradient norms, checkpoint/data provenance and seed; it stores no source text. Repeat on multiple prespecified seed-selected validation windows; single-window values are teaching diagnostics, not statistical evidence. For initialization experiments without corpus input, the random tokens are a synthetic gradient smoke test. Use the same corpus window, loss and dtype for paired comparisons. Zero gradient vectors have undefined cosine (the matrix uses a denominator floor and flags zero-norm loops); exclude those entries from interpretation. No GPU runtime or training results are asserted.

### 8.9 Research protocol: credit assignment under controlled compute

| Experiment | Question | Evidence / gate |
| --- | --- | --- |
| CA00 · correctness | Do derivatives agree with hand calculations and explicit unroll? | Analytic scalar, softmax and core-gradient parity. |
| CA01 · gradient anatomy | Where does terminal credit reach in tied and untied models? | Matched checkpoints, token/loop norms; compare effective depth, not merely loop index. For untied models inspect each distinct block separately. |
| CA02 · shared-gradient conflict | Does cancellation systematically increase with depth or task phase? | Cosines and coherence across prespecified windows, seeds and checkpoints; compare early/late training. |
| CA03 · truncation | Can shorter backward horizons preserve useful gradients? | Fixed forward, same terminal objective, relative error/cosine; then controlled training versus full BPTT and checkpointing. Report validation BPB, wall time, VRAM and executed FLOPs. |
| CA04 · auxiliary objectives | Can intermediate losses improve trainability without encouraging premature completion? | Compare terminal-only against normalized auxiliary weights at matched compute and supervision; test extrapolation and intermediate-state validity. |
| CA05 · functional credit | Does gradient anatomy predict causal importance and recovery? | Held-out pointer/algorithm tasks with matched state interventions, placebo controls and multi-step continuation. No claim that correlation is causal. |

Prerequisite: finish the basic pilot before CA01 training comparisons. Use CA00 now, but do not tune a new optimizer or architecture on one gradient plot. Freeze configurations and sampling before confirmatory studies; report uncertainty across seeds and batches. If shortened backward horizons or intermediate losses do not improve quality at matched budgets, retain full BPTT. The intended research outcome is a map from computational depth and token position to useful training signal, not an assumption that shared gradients are defective.

Learning milestones: derive a scalar gradient without autograd; derive the score gradient of softmax attention; explain why causal masking does not block backward credit to earlier inputs; verify shared-gradient summation; distinguish state-gradient norms from parameter credit; predict the effect of truncation; derive the implicit adjoint and explain when it is inappropriate. Then examine your actual checkpoint.



## 9. Turn the tutorial into an experiment


Start with three models: 1×4 tied, 4×1 untied, 1×1 shallow. Keep data, context, width, seed list and optimizer settings aligned; tune learning rates separately and match tuning effort. The first comparison approximately matches executed depth, the second matches unique parameters. Record wall time, executed tokens, actual memory and estimated compute. Add a validation-controlled inference-depth sweep K=1,2,4,8,16 using the same checkpoint and batches. Do not select the best loop count on the held-out test set. Use at least three seeds for exploratory claims, and report all failed runs.


Next, instrument the loop with trace=True and compare intermediate readouts, normalized state displacement and perturbation recovery. A logit lens is only a diagnostic; its decoding success does not prove causal use. Add a separate pointer benchmark after the language-model smoke passes. The advanced audit's 16/32-layer reproduction is separate from this small educational baseline.




### 9.1 First measured experiments — R00 to R02

December 3, 2026 · RTX 3080. Canonical implementation: [nano-looped-transformers](https://github.com/protimroy/nano-looped-transformers). R00 passed; R01 single-seed pilot; R02 nine training runs and eighteen credit audits, fresh seeds 13/23/37, fixed recipe, 1,000 steps and 1,024,000 targets each, Tiny Shakespeare, BF16, 16 sampled validation batches. No held-out test access.

| Seed | Shallow | Tied | Untied |
|---|---:|---:|---:|
| 13 | 3.4349 | 3.4039 | 3.2800 |
| 23 | 3.3854 | 3.4096 | 3.2373 |
| 37 | 3.4150 | 3.3923 | 3.2289 |
| Mean ± SD | 3.4118 ± 0.0249 | 3.4019 ± 0.0088 | 3.2487 ± 0.0274 |

Tied saves 70.58% parameters versus untied, but mean BPB +4.72%. Tied versus shallow paired mean −0.00983 BPB (SD .02976), mixed signs. Training-only times 7.37/14.38/15.16 seconds; peak allocated MiB 27.32/40.92/48.81. No independent tuning or general superiority claim.

| Inference K | Mean BPB |
|---:|---:|
| 1 | 6.88439 |
| 2 | 3.93820 |
| 4 | 3.40193 |
| 8 | 3.78058 |
| 16 | 4.85043 |

K8/K16 worse than K4 in all seeds, +11.13%/+42.58% mean paired degradation. Overthinking-like loss degradation, not explicit reasoning or causal proof.

### 9.2 Measured credit assignment

| Diagnostic | K4 | K8 |
|---|---:|---:|
| Coherence | .65247 | .59748 |
| Last-two-loop relative error | .85105 | .94846 |
| Last-two-loop cosine | .55942 | .42460 |

Nine matched windows nested within three models; every K8 audit lower coherence and higher truncation error. Every virtual gradient had positive dot product with total. First norms exceed last in all 18. R00 geometry differs; no direct training-effect claim. Next R02-D read-only dynamics audit. [Full review](https://github.com/protimroy/nano-looped-transformers/blob/f92d8982a41473b913eb7da8bcf1728e3ee3b416/docs/r02-review.md) · [Immutable evidence](https://github.com/protimroy/nano-looped-transformers/tree/09e4033305cbb49641d6a8e6099f7dae913dd057/results/R02-replication-01).


### 9.3 Beyond the training horizon: apparent stability is not correctness

R02-D reused the three R02 tied checkpoints without training. Native validation BPB at K=4, 8, 16 was 3.4020, 3.7807, 4.8506. Adjacent-state cosine increased from 0.9705 at K=4 to 0.9990 at K=16 while hidden RMS grew from 0.5783 to 1.9156. A nearly parallel update is not a converged or valid computation. Final LayerNorm is approximately invariant to positive radial scaling, so RMS alone is not an identified cause.

| K | Native BPB | Freeze after K4 | Damping α=.25 |
| --- | --- | --- | --- |
| 4 | 3.4020 | 3.4020 | 3.4020 |
| 8 | 3.7807 | 3.4020 | 3.4278 |
| 16 | 4.8506 | 3.4020 | 3.6528 |

Damping removes approximately 82.7% of the excess K16 loss relative to freezing, but is worse than stopping at K4 at K8 and K16 in all three seeds. The freeze diagnostic still evaluates the proposed update, so it is not a measured compute-saving implementation. Matched reconstructed initialization versus trained models also shows lower gradient coherence and larger last-two-loop truncation error after training; the early-versus-late credit asymmetry exists even at initialization. No destructive gradient conflict was established. Reconstructed initializations were not verified against saved step-zero weights. Decision: no-go scalar damping as a better alternative to stopping under this recipe.


### 9.4 Learnability depends on the computational interface

R03 switches to exact algorithmic tasks: a random directed 16-node single cycle, serialized as source–destination pairs, start node, unary hop count and final query. The target is the requested successor after h transitions. A fixed 44-token context, vocabulary 256, width 128, four attention heads and full backpropagation through the unroll are used. All reported scores are validation diagnostics, not held-out test results. R03-A trained one-hop retrieval for 2,000 steps ×64 examples: shallow 33/512, tied and untied 36/512. Loss near ln(16) indicates an output-vocabulary solution, not successful retrieval.

| R03-A1 layout | Constant query | Repeated start query |
| --- | --- | --- |
| Shuffled pairs | 7.03% | 5.47% |
| Sorted pairs | 7.03% | 98.05% |

A fixed 64-example batch is memorized perfectly but generalizes at 31/512. Sorting source IDs makes lookup a positional address table, and repeating the start at the last position provides query identity immediately. Neither alone suffices in the single-seed factorial; the accuracy interaction is +92.58 percentage points. Failed arms allocate over 99.85% probability to nodes, near-uniform target probability. This is a representation diagnostic, not a proof of a particular circuit.

R03-A2 freezes the selected sorted/start representation and uses fresh seeds 103, 107, 109 and new validation graphs. Shallow and untied models reach 100% in all runs and both query-change/graph-change controls; tied reaches 100%, 100%, 92.58% native, with minimum counterfactual accuracy 92.19%. All 27 comparisons exceed the 90% gate. These are paired, correlated counterfactuals. The original shuffled lookup remains unsolved; no benefit from recurrence is established on one-hop retrieval.


### 9.5 A learned function is not automatically a learned composition

R03-B trains three architectures from scratch on alternating one- and two-hop batches (4,000 steps, 128,000 examples per trained hop; seed113). Every model learns one hop, none acquires two hops. The tied model's native one-hop accuracy collapses from 100% at K4 to 6.05% at K5. Higher depth is not automatically useful.

| R03-B native hop | Shallow | Tied | Untied | External rollout: all |
| --- | --- | --- | --- | --- |
| 1 | 100% | 100% | 100% | 100% |
| 2 | 6.84% | 5.86% | 7.23% | 100% |
| 3 | 5.86% | 6.25% | 5.08% | 100% |
| 4 | 8.59% | 8.40% | 7.42% | 100% |

R03-B1 freezes the three R03-B checkpoints and three post-hoc R03-A2 seed103 checkpoints. Repeated one-hop calls rewrite both start occurrences with the predicted node and retain the one-hop cue. All six checkpoints give 100% endpoint, all-prefix and teacher-forced accuracy through four hops, zero invalid outputs. The external controller supplies the recurrence and re-embeds a discrete state; no gold state is fed into the free rollout. These 12,288 transition instances are correlated. R03-B native parity passes; A2 training/B validation disjointness was not explicitly verified. Native tied K4 uses four block applications; external tied uses 4h and shallow uses h. Counts are not measured latency. Unseen hop cues confound native H3/H4 extrapolation.


### 9.6 Supervision changes acquisition and causal localization

R03-C compares two paired seeds (113,127) on the same tied 1×4 model, fresh validation graphs and 4,000 steps. On H2 inputs the intervention adds 0.5 × cross-entropy of the K2 query readout against the first successor to the K4 terminal cross-entropy; H1 is unchanged. No intermediate gold state enters the forward pass. Both midpoint models learn native H1/H2 and midpoint predictions perfectly; terminal-only seed127 reaches 88.48% H2 without a correct midpoint readout. Explicit midpoint supervision is not demonstrably necessary.

| Objective / seed | H2 native | H2 midpoint |
| --- | --- | --- |
| Terminal 113 | 31/512 | 0/512 |
| Terminal 127 | 453/512 | 0/512 |
| Midpoint 113 | 512/512 | 512/512 |
| Midpoint 127 | 512/512 | 512/512 |

Mean paired H2 gain: 52.73 percentage points. Extra target information/readout arithmetic and changed gradient scale make this an objective intervention, not information- or compute-matched superiority. H3 at K6 is only 12.50% and 14.06%, H4 at K8 only 2.93% and 6.64%. Fixed-horizon success does not establish extrapolation.

| R03-C1 K2 swap | Midpoint 113 | Midpoint 127 | Terminal 127 |
| --- | --- | --- | --- |
| Query only | 512/512 | 512/512 | 108/402 |
| Earlier start | 0/512 | 0/512 | 175/402 |
| Prefix only | 0/512 | 0/512 | 173/402 |
| Start + query | 512/512 | 512/512 | 399/402 |
| Full state | 512/512 | 512/512 | 402/402 |

Same-graph donor and recipient differ in start, first successor and terminal. Denominators are jointly native-correct pairs; terminal113 has only one and is not interpretable. Identity/full continuation and causal-prefix checks pass. Query-only interchange is sufficient to redirect both midpoint models. Terminal127 shows stronger joint dependence. Neither result establishes necessity or a unique semantic mediator: the whole residual can carry multiple features.


### 9.7 Correctly decoded states can be computationally incompatible

R03-C2 separates four competing outputs by constructing donor graph q and recipient graph p. With donor start c and donor first successor b=q(c), the desired hybrid continuation is p(b), distinct from donor terminal q(b), recomputation p(p(c)), and recipient original answer in the different-value mode. In same-value mode the semantic target equals the recipient answer. Swap only the K2 query residual, then apply the original block twice more.

| Cross-graph query interchange | Midpoint 113 | Midpoint 127 |
| --- | --- | --- |
| Same decoded value | 448/512 (87.50%) | 512/512 |
| Different decoded value | 461/512 (90.04%) | 512/512 |
| Different-value random norm control | 22/512 (4.30%) | 31/512 (6.05%) |
| Patched midpoint readout | 512/512 | 512/512 |

Both original and donor predictions are correct in all supervised pairs. Seed113 fails the preregistered 90% same-value gate; seed127 passes. Different-value seed113 outputs semantic461, donor46, recompute1, recipient0, other4. All 64 same-value failures follow the donor terminal. No gate revision. Norm-matched random perturbations do not reproduce semantic transfer. The terminal controls have zero semantic eligibility and cannot be compared conditionally on that criterion.

R03-C3 holds donor start and first successor fixed, changes its second successor by cycle conjugation, and compares a path-preserving graph perturbation matched for the number of changed successor entries. Recipient context and target stay fixed. Both checkpoints retain correct native and midpoint readouts in all 512 pairs per mode.

| Seed113 originally donor-copy subgroup | Same value (n=64) | Different value (n=46) |
| --- | --- | --- |
| Follow new terminal | 51 (79.69%) | 35 (76.09%) |
| Recover correct recipient continuation | 13 | 10 |
| Retain old donor terminal | 0 | 1 |
| Path-preserving control retains old terminal | 62 | 41 |

Across all examples, terminal change vs path-preserving control changes outputs 77/512 vs 5/512 (same value) and 61/512 vs 11/512 (different value). Seed127 is perfect across all conditions. The modes share recipients, so 86/110 is a descriptive aggregate, not independent trials. Matched edge counts do not match all graph properties. These outcomes demonstrate dependence on donor next-transition information in seed113 hybrids, not explicit terminal storage or unique mediation.

Formal lesson: D(H)=D(H′) does not imply D(Fp²(H))=D(Fp²(H′)). A correct readout is weaker than functional equivalence under continuation. Two checkpoints with identical architecture, objective, budget and native accuracy can differ in state compatibility. The result is bounded to these constrained interventions and two seeds, with donor training disjointness unverified. We close R03 with semantic gate HOLD. Robust reusable states, autonomous error recovery, beyond-horizon reasoning and architectural superiority remain unestablished.

**Run provenance.** Immutable artifacts (repository access may be required): [R02-D](https://github.com/protimroy/nano-looped-transformers/tree/e0d5df30a182b114ef99851d924ff59f27ff1c3a/results/R02-dynamics-01) · [R03-A](https://github.com/protimroy/nano-looped-transformers/tree/a20df8e1eafcc831532176db14cad54f016be2d7/results/R03-lookup-01) · [R03-A1](https://github.com/protimroy/nano-looped-transformers/tree/b0169b41e8b6e36452cd80e6e76b40e09deb886a/results/R03-lookup-diagnostic-01) · [R03-A2](https://github.com/protimroy/nano-looped-transformers/tree/cee8e9e6c24570c6e0de725edb305df5efa324cb/results/R03-structured-replication-01) · [R03-B](https://github.com/protimroy/nano-looped-transformers/tree/32ad28d08d17e8c28fdc27400f51bde49f0606ab/results/R03-composition-01) · [R03-B1](https://github.com/protimroy/nano-looped-transformers/tree/fa2ebe1e3fc3a7cd0163a7a1f8d6f5ee84ec41ab/results/R03-external-composition-01) · [R03-C](https://github.com/protimroy/nano-looped-transformers/tree/2669502eebc4c93f7684b22735722fce86e14d73/results/R03-midpoint-01) · [R03-C1](https://github.com/protimroy/nano-looped-transformers/tree/88b22f9eef8efc50a2d49c5e9669f407ae3fd99b/results/R03-midpoint-interchange-01) · [R03-C2](https://github.com/protimroy/nano-looped-transformers/tree/af0f6303c30779c703ee2f72cc38cb951606a4b2/results/R03-cross-graph-01) · [R03-C3](https://github.com/protimroy/nano-looped-transformers/tree/c47c5035031a24d84045eaa33e243b3c0a5f784d/results/R03-donor-terminal-01). RTX 3080, BF16 training, FP32 evaluation. No independent held-out test result is reported.

## 10. Experimental research thread

[Thinking in Loops](https://www.protimroy.com/pro-log/nano-looped-transformer/experiments/) — the complete R00–R03-C3 experimental record with measured charts, interactive sandboxes, causal analyses and reproducibility tutorials.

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
| H3: native repair is limited | Known-state perturbations; first error and sustained recovery curves; collision-free tasks | Sustained native recovery is reliably high under controlled errors, contradicting the hypothesized recovery deficit |
| H4: learned functional preservation helps | Compare with recall, progressive training, terminal stability, fixed damping, clipping and budget-matched gate | No held-out improvement over strongest tuned simple baseline |

R00 stays architecture verification. R01 is controlled reproduction. R02 must establish the chosen algorithm abstraction with interventions. R03 measures conditional degradation and recovery on both permutation traversal and a second family (e.g. finite-state composition or prefix sums). R04 tests causal restoration without gold-answer leakage. R05 is authorized only if the preceding effect is reproducible. At this stage the review supports a falsifiable direction, not the novelty of a proposed method. Further full-text audits of alternative transition design and actual implementation replication are outstanding. This earlier staged plan is superseded by the dated problem-first novelty gate below; the foundational tutorial and Thinking in Loops remain separate linked articles.


## 13. A problem-first literature and novelty audit

December 3, 2026 · targeted synthesis and research gate

### 13.1 Scope, evidence levels and research posture

Cutoff: December 3, 2026. This is a targeted novelty audit of reliable recurrent computation, not a systematic review or a claim of an unoccupied research area. It supplements the earlier foundational and mechanistic literature reviews. The closest primary-source abstracts were rechecked for this update; previous targeted method/appendix readings inform the analysis, but full protocol replication, citation chaining and a systematic search register remain outstanding. Papers marked screened must not be treated as fully reviewed.

Our completed R00–R03-C3 campaign is an independent educational and diagnostic study. It reproduces established phenomena and finds donor-context dependence in one of two supervised checkpoints. This is not a novel architecture, theory or proven new mechanism. The central distinction between represented information and functional computational status is already explicit in recent literature.

| Research axis | Question |
| --- | --- |
| Expressivity | Which abstract transitions can the architecture implement? |
| Learnability | Does optimization acquire them at matched resources? |
| State semantics | Does a decoded value support correct future transitions? |
| Dynamics | What drives valid progress, drift or premature convergence? |
| Recovery | Which errors can be corrected using available evidence? |
| Allocation | When is repair more efficient than replay, stopping or search? |

### 13.2 Closest prior art and novelty overlap

The most direct overlap is Liang et al.: their fixed-register and moving-frontier mechanisms expose the distinction between content and computational status. Their restoration experiments are already evidence that an appropriate direction can change usability without requiring a new model architecture. The two recurrence configurations are not an isolated one-factor intervention. Our same-value swaps and donor-terminal perturbations are narrower, not a superior or fundamentally new diagnostic.

Sesodia et al. use the same directed-permutation family at substantially greater effective depth. Their tying result depends on the training configuration; intermediate supervision or a changed learning rate can rescue untied models. R03 sorted/start lookup is an easier interface, and our 1×4 model cannot be treated as a direct replication of their 4×8 configuration. Jung et al. further constrain claims about representation and capacity. Liu et al. already propose learned latent-dynamics correction, so adding a gate or clip is not an adequate contribution.

BoD provides a different interpretation of repeated computation: a trajectory can generate diverse candidates rather than a monotonically improving serial computation. A faithful algorithmic transition is a useful contract for a diagnostic task, not a universal definition of intelligence. Hint-ReLIC and causal interchange training also directly anticipate context-invariant or semantically aligned state objectives.

The paper register below explicitly separates verified primary-source screening from complete method/code audits. Reported results are authors' claims, not our reproductions. Full-text and appendix checks, exact baselines and implementation feasibility must be recorded individually in LR00/LR01.

| Paper | Evidence status | Mechanism / relevance | Novelty implication |
| --- | --- | --- | --- |
| [Liang, Jin & Pan (2026), Beyond the Training Horizon](https://arxiv.org/abs/2609.33144) | Primary abstract rechecked; prior targeted appendix review | Matched and decoupled recurrence configurations learn distinct state-update mechanisms. Freshness and computational status affect causal transfer even when content is decodable. | Direct novelty threat to state-usability diagnosis and residual restoration. Reproduce donor/receiver phase factorial and restoration direction; test transfer beyond the conditions used to estimate it. Do not attribute differences solely to recurrence schedules. |
| [Sesodia et al. (2026), Inside the Loop (v2)](https://arxiv.org/abs/2610.24135v2) | Primary abstract rechecked; prior methods review | Permutation traversal, effective depth, tied vs untied training, intermediate supervision and activation intervention. Four unique layers × eight iterations succeed in all reported seeds under one recipe. | R03 is a smaller, differently serialized diagnostic, not a strict reproduction. Compare learning rates, initialization, phase conditioning and effective depth before attributing acquisition to tying. |
| [Jung et al. (2026), What Makes Recurrence Generalize Across Lengths?](https://arxiv.org/abs/2611.29171) | Primary abstract rechecked | Atomic operation encoding, positional representation and operator capacity affect reusable state tracking. Reports 35.1% exact match on lengths 20–40 after training at 2–10; larger fixed-depth comparisons at 0% in that setting. | Representation and recurrence-capacity effects are prior art; audit training budget, position scheme and evaluation lengths. |
| [Liu et al. (2026), Rectifying Latent Dynamics](https://arxiv.org/abs/2611.37814) | Primary abstract rechecked | Recurrence-conditioned update modulation, residual-direction rectification and clipping address overthinking. Authors report improvements across 18 language/vision-language benchmarks. | Direct competitor to magnitude/direction control. Reproduce strongest correction baseline and count all extra parameters, training and inference compute. Quality retention is not necessarily semantic recovery. |
| [Takashiro et al. (2026), Best-of-Depth (v2)](https://arxiv.org/abs/2611.04663) | Primary abstract rechecked | Minimizing prediction loss across depths treats recurrent trajectories as candidate sets. Solution coverage can improve without monotonic stepwise reasoning. | Distinguish search/coverage from faithful serial execution and charge candidate selection/verifier costs. |
| [Bevilacqua et al. (2023), Neural Algorithmic Reasoning with Causal Regularisation](https://proceedings.mlr.press/v202/bevilacqua23a.html) | Primary abstract rechecked | Hint-ReLIC creates algorithm-equivalent next-step contexts and regularizes invariant predictions; authors report OOD improvements on CLRS. | Direct competitor to semantic-invariance objectives. A context-consistency loss is not inherently novel. Compare at matched hint supervision and augmentation budget. |
| [Fan et al. (2025), Looped Transformers for Length Generalization](https://arxiv.org/abs/2409.15647) | Screened; full comparison pending | Algorithmic length generalization through recurrent depth. | Expressivity and learnability are different. Match task representation and compute. |
| [Bansal et al. (2022), End-to-end Algorithm Synthesis with Recurrent Networks](https://arxiv.org/abs/2202.05826) | Screened; full comparison pending | Input recall and progressive training for recurrent extrapolation. | Strong simple competitor to architectural repair; compare recovery versus input-enabled replay. |
| [Liu et al. (2022), Transformers Learn Shortcuts to Automata](https://arxiv.org/abs/2210.10749) | Screened; full comparison pending | Parallel shortcuts can implement task behavior without faithful serial traces. | Correct terminal answer does not prove prescribed transitions; test counterfactual states and multiple task families. |
| [Geiger et al. (2021), Causal Abstractions of Neural Networks](https://arxiv.org/abs/2106.02997) | Screened; full comparison pending | Interchange interventions assess alignment to abstract causal models. | Whole activation interchange is not proof of unique mediation. |
| [Geiger et al. (2022), Inducing Causal Structure for Interpretable Neural Networks](https://proceedings.mlr.press/v162/geiger22a.html) | Screened; full comparison pending | Train using interchange interventions. | Direct competitor to learning interchangeable latent state. |
| [Geiger et al. (2024), Finding Alignments Between Interpretable Causal Variables and Distributed Neural Representations](https://proceedings.mlr.press/v236/geiger24a.html) | Screened; full comparison pending | Distributed alignment search. | Compare targeted subspace intervention against whole-state swaps; avoid oracle leakage. |
| [Lamb et al. (2016), Professor Forcing](https://arxiv.org/abs/1610.09038) | Screened; full comparison pending | Aligns teacher-forced and free-running recurrent dynamics. | Trajectory regularization and exposure-bias treatments are established. |
| [Mordvintsev et al. (2020), Growing Neural Cellular Automata](https://distill.pub/2020/growing-ca/) | Screened; full comparison pending | Recurrent learned local dynamics with damage recovery. | Corruption training and learned regeneration are not new in themselves. |
| [Dijkstra (1974), Self-Stabilizing Systems](https://www.cs.utexas.edu/~EWD/transcriptions/EWD04xx/EWD426.html) | Screened; formal audit pending | Convergence to legitimate states under distributed transition rules. | Distinguish safety, closure, recovery, and cost; do not claim self-stabilization is a new idea. |
| [Kumar et al. (2025), Training Language Models to Self-Correct via Reinforcement Learning](https://arxiv.org/abs/2409.12917) | Screened; full comparison pending | Learned self-correction across output attempts. | Text-level repair differs from latent repair, but correction training is established. |
| [Veličković et al. (2022), CLRS Algorithmic Reasoning Benchmark](https://proceedings.mlr.press/v162/velickovic22a.html) | Screened; full comparison pending | Standard algorithmic tasks with intermediate hints. | Second task family, explicit trajectories, OOD sizes, hint budget. |
| [Mirjanić et al. (2024), Latent Space Representations of Neural Algorithmic Reasoners](https://proceedings.mlr.press/v231/mirjanic24a.html) | Screened; full comparison pending | Latent representations for neural algorithm execution. | Representation design is an existing research program. |
| [Engelmayer et al. (2024), Parallel Algorithms Align With Neural Execution](https://proceedings.mlr.press/v231/engelmayer24a.html) | Screened; full comparison pending | Algorithm choice can better match neural parallelism. | Serial transition assumptions are an experimental contract, not universally desirable. |
| [Fixed-Point Reasoners (2026)](https://arxiv.org/abs/2606.18206) | Screened; full comparison pending | Convergence-based reasoning/halting. | Fixed-point criteria must not confuse stability with correctness. |
| [Spherical Fixed-Point Reasoners (2026)](https://arxiv.org/abs/2610.25646) | Screened; full comparison pending | Bounded recurrent geometry. | Geometry constraints are prior art. |
| [Solve the Loop: Attractor Models for Language and Reasoning (2026)](https://arxiv.org/abs/2605.12466) | Screened; full comparison pending | Attractor-based latent refinement. | Compare equilibrium objectives before proposing a new stabilizer. |
| [Rewarding Latent Thought Trajectories (2026)](https://arxiv.org/abs/2602.10520) | Screened; full comparison pending | Trajectory-level reasoning credit. | A new reward over intermediate states is not inherently novel. |

### 13.3 What the experiments establish—and what they do not

| Local finding | Closest established concept | Decision |
| --- | --- | --- |
| R01/R02: parameter savings, no tied superiority, overrun degradation | Weight sharing; recurrent extrapolation/overthinking | Educational measurement |
| R02-D: damping worse than stopping; early/late credit unequal | Recurrent Jacobian products; latent-dynamics regulation | Negative baseline, not novel control mechanism |
| R03-A/A2: representation-sensitive retrieval | Algorithmic alignment and representation dependence | Diagnostic; no general architecture claim |
| R03-B/B1: external rollout succeeds | Discrete state interface and explicit algorithm execution | Not compute matched or latent composition |
| R03-C/C1: supervision and causal localization | Intermediate hints; permutation traversal; interchange | Known mechanisms in small model |
| R03-C2/C3: donor-specific next-transition dependence | Computational status, causal abstraction, context invariance | Specific preliminary observation; no novelty claim |

The C2 gate remains HOLD. Seed113 same-value transfer is 448/512; seed127 is 512/512. In C3, 51/64 and 35/46 originally copying cases follow the modified donor terminal across two conditions. The modes share recipients; only two seeds were trained; matched edge count does not match all graph properties. These results support sensitivity to donor context, not explicit storage of the terminal answer, a unique causal subspace, or autonomous recovery.

The next contribution must not be justified by repackaging a known gate, representation regularizer, corruption objective or residual correction. Demonstrate a limitation of the strongest relevant competitor within a specified task and resource contract before proposing a mechanism. A negative result can be valuable if it precisely identifies the limitation, explains why it occurs, and survives strong controls.

### 13.4 Recoverability: information loss is not computational failure

Distinguish three operational regimes, not mutually exclusive architectural categories: (I) correct semantic information survives but the neural state fails to support valid continuation; (II) the decoded value is wrong but accessible history or input is sufficient to reconstruct it; (III) the accessible observation does not uniquely determine the correct state. Regime I calls for functional repair; II may require replay or redundant evidence; III admits an information-theoretic limit. Test access to evidence separately from a particular model's ability to extract it.

`zₖ₊₁ = A_X(zₖ),    Hₖ₊₁ = Fθ(Hₖ,X).`

For permutation p, pᵐ is injective, so if z̃ₖ ≠ zₖ then pᵐ(z̃ₖ) ≠ pᵐ(zₖ) for every m ≥ 0. An exactly implemented ordinary transition cannot repair a wrong valid node by simply advancing. This elementary observation is not a novel theorem, but rules out a misleading explanation of recovery. An incorrect readout need not mean the true value has been erased; phase shifts and shortcut algorithms can also give apparent recovery.

`A* = E_O[max_z P(Z=z | O)].`

For exact-state recovery from observation O, the conditional mode gives the Bayes-optimal accuracy. With no additional information, randomness cannot improve on that bound. If O contains the full input, original query and correct computational phase, Z may be deterministic: A*=1, yet reconstructing Z can still be expensive. For a controlled finite distribution compute the oracle posterior by enumeration; do not confuse probe accuracy with this upper bound. A weaker next-answer criterion can be achievable even when exact intermediate state is ambiguous; assess both.

Define the available observation contract explicitly: current residual, accessible prefix tokens/attention context, phase, checkpoints or replay history, external feedback. No-gold recovery may still legitimately access the original problem. If two distinct correct states induce identical O, exact-state recovery cannot distinguish them. If all input remains accessible, this ambiguity construction may be impossible; then the question is resource-bounded reconstruction rather than information destruction.

Candidate research question: Under what information, memory and computation constraints can a learned recurrent system recover a valid computational trajectory more efficiently than recomputing it? This is a hypothesis-generating problem statement. Fault-tolerant computing, checkpointing/restart, redundant-state schemes, learned iterative algorithms and neural repair may already answer important parts of it. No novelty is asserted until those competitors are audited.

### 13.5 Diagnose repair without confusing it with progress

`Cₖ = 1[D(Hₖ)=zₖ]; aₖ = P(Cₖ₊₁=1 | Cₖ=1); bₖ = P(Cₖ₊₁=1 | Cₖ=0).`

Measure phase-aligned conditional preservation and recovery on trajectories with known abstract states. Report denominators, first-error time, time to recovery, sustained correctness for m additional valid transitions, terminal correctness and compute. If an event is rare, do not interpret tiny conditional groups. Readout correctness is an operational proxy, so use continuation/interchange tests where possible. A model that re-solves the problem may recover correctly but has not necessarily learned a cheaper repair operator.

`uₖ₊₁ = a uₖ + b(1−uₖ);  u* = b/(1−a+b) when |a−b| < 1.`

This two-state analytical model assumes constant conditional rates. With u₀=1, a=0.98, b=0, endpoint correctness at step64 is about 27.45%; b=0.10 yields about 83.34%. Endpoint correctness is not the probability of a completely correct trajectory. With time-varying rates use the measured aₖ,bₖ; conditioning on survival, phase or intervention may change them. The toy is not empirical evidence about Transformers.

**Interactive analytical sandbox:** vary a and b to compare endpoint correctness after 64 transitions with and without recovery. Available in HTML; no model training or measured neural data.

Use controlled, paired perturbations: same-value functional incompatibility, wrong-valid-node substitution, and evidence removal. Match intervention phase, magnitude, position, distributional plausibility and source/receiver context; include unperturbed controls, oracle state restoration, random-norm changes, full reset/replay and matched checkpoint rollback. Random noise is not a sufficient surrogate for semantically structured errors. Report all perturbed cases and eligible subsets; freeze corruption distributions before selection.

### 13.6 Structural insufficiency: the problem-first gate

Research rule: find a problem for which existing methods are structurally insufficient, rather than introduce another architectural variation and search retrospectively for a justification. A limitation must be stated relative to a precise information and computational contract. A baseline that fails with an untuned learning rate is not structurally insufficient.

| Competitor | What it can do | Limitation to investigate, not assume |
| --- | --- | --- |
| Ordinary correct transition | Advance a valid state | Injective map cannot merge different valid nodes at equal phase |
| Stopping/damping/clipping | Prevent or slow further drift | Cannot in general turn an already wrong state into a correct one by freezing; positive correction may still help |
| Input recall/progressive training | Reconstruct from accessible inputs; improve horizon robustness | May be competitive; cost of re-solving versus repair must be measured |
| Hint-ReLIC / interchange training | Encourage invariance or causal alignment | Test whether robustness transfers to held-out errors and resource limits |
| Residual rectification / learned correction | Modify dynamics and improve depth robustness | Compare semantic recovery and preservation at matched budgets; no assumed failure |
| Checkpoint/replay, redundancy | Recover using preserved state or restart | Strong systems baselines; charge memory, checkpoint creation and replay |
| Best-of-Depth / search + selection | Generate and select alternate candidates | Charge search, selection, verification and total compute; distinguish discovery from repair |

Proposed primary diagnostic: a repair-versus-recomputation frontier under controlled evidence access. Define task distribution, phase, allowed observations, maximum extra compute and persistent memory. Compare exact sustained recovery at equal compute, or minimum expected cost at a prespecified reliability target. Cost must include detection, state storage, extra forward passes, verifier calls, and amortized training where relevant. Report Pareto curves, not a single cherry-picked operating point.

A structural gap is established only when a relevant family is limited by a stated property (e.g., injectivity with no reset or lost information), or a strong tuned implementation fails reproducibly on a precisely specified contract with uncertainty and counterexamples documented. Empirical failure alone does not prove a whole family impossible. If the strongest existing method matches the frontier, stop or reframe rather than add complexity.

### 13.7 Literature register and research authorization

| Stage | Deliverable | Decision rule |
| --- | --- | --- |
| LR00 | Systematic literature and novelty audit | HOLD new training; record search queries, dates, inclusion/exclusion, duplicates, versions and evidence level |
| LR01 | Reproduce strongest relevant baselines | Match task, hints, information, memory, compute and tuning; investigate negative reproduction before claiming a gap |
| R04-A | Measure preservation/recovery on fixed checkpoints | Require phase-aligned sustained metrics, independent seeds, appropriate controls |
| R04-B | Control accessible evidence | Enumerate ambiguity/oracle upper bounds where tractable; compare input recall, state loss and phase |
| R04-C | Repair vs replay frontier | Oracle restoration as upper-bound diagnostic only; cost-match deployable baselines |
| R05 | Candidate differentiated mechanism | Authorized only by reproducible unmet need and literature comparison |

Paper register requirements: exact title/authors/date/venue/version/DOI and code; research question; equations and assumptions; training procedure, targets and resource cost; task/evaluation, baselines and seeds; causal vs observational evidence; limitations; overlap with each candidate claim; reproducibility on available hardware; concrete falsifiers. Search backward references and forward citations for the closest papers; include fault-tolerant computation, self-stabilization, reliable computation with noisy gates, coding redundancy, checkpointing/recomputation, neural error recovery, adaptive computation, neural algorithmic reasoning and causal abstraction. Keep full-text, appendix, code and replication statuses separate. Record negative searches rather than treating absence of a keyword hit as absence of prior art.

Preregister before any new run: candidate structural failure, strongest competitor, task and resource contract, hypotheses and rejection criteria, fresh independent seeds, held-out task instances and a second family. Choose budgets and smallest meaningful effects before observing data. No architecture changes, gating experiments or new training are authorized by this review. R03 remains closed with semantic-transfer gate HOLD. LR00 is the proposed next milestone, not a completed systematic audit.

