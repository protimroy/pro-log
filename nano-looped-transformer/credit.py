"""Credit assignment diagnostics for Nano. No optimizer step is performed.
Use a small CPU/FP64 run first; a checkpoint audit is optional.
"""
import argparse
import copy
import csv
import hashlib
import json
import math
from pathlib import Path

import torch
from torch.nn import functional as F
from nano import Nano


def flat(gs):
    return torch.cat([g.reshape(-1) for g in gs])


def objective(model, h, y, final_only):
    logits = model.logits(h)
    if final_only:
        return F.cross_entropy(logits[:, -1], y[:, -1])
    return F.cross_entropy(logits.flatten(0, 1), y.flatten())


def diagnose(model, x, y, loops, final_only=False):
    # Exact gradient of the tied finite-depth computation.
    h0 = model.emb(x) + model.pos(torch.arange(x.size(1), device=x.device))
    h = h0
    for _ in range(loops):
        for block in model.core:
            h = block(h)
    tied_loss = objective(model, h, y, final_only)
    tied = flat(torch.autograd.grad(tied_loss, tuple(model.core.parameters())))

    # Break sharing ONLY for measurement. Every copy starts at identical weights.
    copies = [copy.deepcopy(model.core) for _ in range(loops)]
    h = h0.detach().requires_grad_(True)
    states = [h]
    for core in copies:
        for block in core:
            h = block(h)
        states.append(h)
    loss = objective(model, h, y, final_only)
    params = [p for core in copies for p in core.parameters()]
    gs = torch.autograd.grad(loss, params + states)
    stride = len(list(model.core.parameters()))
    contributions = torch.stack([flat(gs[i*stride:(i+1)*stride]) for i in range(loops)])
    reconstructed = contributions.sum(0)
    state_grads = gs[len(params):]
    torch.testing.assert_close(tied_loss.detach(), loss.detach())
    torch.testing.assert_close(tied, reconstructed, rtol=3e-4, atol=1e-6)
    norms = contributions.norm(dim=1)
    total = tied.norm()
    eps = torch.finfo(tied.dtype).eps
    denom = norms.sum()
    coherence = (total/denom).item() if denom.item() > eps else None
    gram = contributions @ contributions.T
    cos = gram/(norms[:, None]*norms[None, :]).clamp_min(eps)
    rows, trunc = [], []
    for i, g in enumerate(contributions):
        rows.append({"loop": i+1, "virtual_gradient_norm": g.norm().item(),
                     "state_gradient_norm_before_loop": state_grads[i].norm().item(),
                     "state_gradient_norm_after_loop": state_grads[i+1].norm().item(),
                     "dot_with_full_gradient": (g @ tied).item()})
    for m in range(1, loops+1):
        tail = contributions[-m:].sum(0)
        # Valid for core parameters: fixed forward, terminal loss, detached boundary.
        trunc.append({"backward_loops": m, "relative_error": ((tail-tied).norm()/total).item()
                      if total.item()>eps else None,
                      "cosine": F.cosine_similarity(tail, tied, dim=0).item()
                      if tail.norm().item()>eps and total.item()>eps else None})
    return {"loss": tied_loss.item(), "full_core_grad_norm": total.item(),
            "sum_virtual_grad_norms": denom.item(), "coherence": coherence,
            "max_abs_reconstruction_error": (tied-reconstructed).abs().max().item(),
            "per_loop": rows, "truncation": trunc, "cosine_matrix": cos.detach().cpu().tolist(),
            "zero_norm_loop": [bool(v<=eps) for v in norms.detach().cpu().tolist()],
            "token_state_gradient_norms": [g.norm(dim=-1).mean(dim=0).detach().cpu().tolist()
                                           for g in state_grads]}


def scalar_test():
    w = torch.tensor(-.8, dtype=torch.float64, requires_grad=True)
    h = torch.ones((), dtype=w.dtype)
    states = [h]
    for _ in range(6):
        h = w*h + 1
        states.append(h)
    exact = torch.autograd.grad(h, w)[0]
    pieces = torch.stack([states[i].detach()*w.detach()**(5-i) for i in range(6)])
    torch.testing.assert_close(exact, pieces.sum())
    print("Scalar terminal derivative:", exact.item(), "virtual contributions:", pieces.tolist())


def save_csv(path, rows):
    with path.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out", type=Path, required=True)
    p.add_argument("--load", type=Path)
    p.add_argument("--data", type=Path, help="Same corpus as train.py; audit uses its validation split")
    p.add_argument("--device", choices=["cpu", "cuda"], default="cpu")
    p.add_argument("--loops", type=int, default=4)
    p.add_argument("--tokens", type=int, default=16)
    p.add_argument("--seed", type=int, default=17)
    p.add_argument("--final-only", action="store_true")
    a = p.parse_args()
    if not 1 <= a.loops <= 16 or a.tokens < 2:
        p.error("Use 1–16 loops and at least two tokens")
    if a.load and not a.data:
        p.error("Checkpoint audit requires its original data file")
    if a.device == "cuda" and not torch.cuda.is_available():
        p.error("CUDA not available")
    scalar_test()
    torch.manual_seed(a.seed)
    device = torch.device(a.device)
    if device.type == "cuda":
        torch.backends.cuda.matmul.allow_tf32 = False
    dtype = torch.float64 if device.type == "cpu" else torch.float32
    if a.load:
        ckpt = torch.load(a.load, map_location="cpu", weights_only=True)
        c = ckpt["config"]
        model = Nano(d=c["d"], heads=c["heads"], context=c["context"],
                     core_layers=c["core_layers"], loops=c["loops"])
        model.load_state_dict(ckpt["model"])
    else:
        model = Nano(d=32, heads=4, context=max(32,a.tokens), core_layers=1, loops=a.loops)
    model = model.to(device=device, dtype=dtype).eval()
    if a.tokens > model.context:
        p.error("Tokens exceed checkpoint context")
    digest = None
    start = None
    if a.data:
        raw = a.data.read_bytes()
        digest = hashlib.sha256(raw).hexdigest()
        if a.load and digest != ckpt["data_sha256"]:
            p.error("Corpus hash differs from checkpoint")
        val = raw[int(.8*len(raw)):int(.9*len(raw))]
        if len(val) <= a.tokens:
            p.error("Validation split too short")
        start = int(torch.randint(len(val)-a.tokens, (1,), generator=torch.Generator().manual_seed(a.seed)).item())
        ids = torch.tensor(list(val[start:start+a.tokens+1]), device=device)[None,:]
    else:
        ids = torch.randint(256, (1,a.tokens+1), device=device)
    result = diagnose(model, ids[:,:-1], ids[:,1:], a.loops, a.final_only)
    # Output only numerical diagnostics and provenance, not the source text.
    result["config"] = {"loops":a.loops, "tokens":a.tokens, "seed":a.seed,
                        "device":str(device), "dtype":str(dtype), "final_only":a.final_only,
                        "torch":str(torch.__version__), "data_sha256":digest,
                        "validation_start":start, "checkpoint_sha256":hashlib.sha256(a.load.read_bytes()).hexdigest()
                        if a.load else None}
    a.out.mkdir(parents=True, exist_ok=False)
    (a.out/"credit.json").write_text(json.dumps(result, indent=2, allow_nan=False)+"\n")
    save_csv(a.out/"per_loop.csv", result["per_loop"])
    save_csv(a.out/"truncation.csv", result["truncation"])
    print(json.dumps({k:result[k] for k in ("loss","full_core_grad_norm","coherence",
                                           "max_abs_reconstruction_error")}, indent=2))
    print("PASS: summed virtual gradients match shared core gradient")


if __name__ == "__main__":
    main()
