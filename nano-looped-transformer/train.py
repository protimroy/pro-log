"""Experiment runner for nano.py. Python 3.10+, PyTorch 2.x.
No external training framework. All run artifacts are local.
"""
import argparse
import csv
import hashlib
import json
import math
import time
from pathlib import Path

import torch
from torch.nn import functional as F
from nano import Nano


def save_json(path, obj):
    path.write_text(json.dumps(obj, indent=2, allow_nan=False) + "\n")


def split_bytes(path, context):
    raw = path.read_bytes()
    data = torch.frombuffer(bytearray(raw), dtype=torch.uint8).clone()
    a, b = int(.8 * len(data)), int(.9 * len(data))
    splits = {"train": data[:a], "val": data[a:b], "test": data[b:]}
    if min(map(len, splits.values())) <= context:
        raise ValueError("Each split must contain more than context bytes")
    return splits, hashlib.sha256(raw).hexdigest()


def batch(data, batch_size, context, rng, device):
    starts = torch.randint(len(data) - context, (batch_size,), generator=rng)
    window = data[starts[:, None] + torch.arange(context + 1)].long().to(device)
    return window[:, :-1], window[:, 1:]


def ce(model, x, y, loops, device, bf16):
    with torch.autocast(device_type=device.type, dtype=torch.bfloat16, enabled=bf16):
        logits = model(x, loops=loops)
        return F.cross_entropy(logits.flatten(0, 1), y.flatten())


@torch.inference_mode()
def evaluate(model, data, cfg, loops, device, bf16, seed):
    was_training = model.training
    model.eval()
    rng = torch.Generator().manual_seed(seed)
    losses = []
    for _ in range(cfg["eval_batches"]):
        x, y = batch(data, cfg["batch"], cfg["context"], rng, device)
        losses.append(ce(model, x, y, loops, device, bf16))
    result = torch.stack(losses).mean().item()
    model.train(was_training)
    if not math.isfinite(result):
        raise RuntimeError("Nonfinite evaluation loss")
    return result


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


def sync(device):
    if device.type == "cuda":
        torch.cuda.synchronize(device)


def build(cfg, device):
    return Nano(d=cfg["d"], heads=cfg["heads"], context=cfg["context"],
                core_layers=cfg["core_layers"], loops=cfg["loops"]).to(device)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--data", type=Path, required=True)
    p.add_argument("--out", type=Path, required=True, help="New output directory")
    p.add_argument("--steps", type=int, default=1000)
    p.add_argument("--eval-every", type=int, default=100)
    p.add_argument("--eval-batches", type=int, default=16)
    p.add_argument("--d", type=int, default=128)
    p.add_argument("--heads", type=int, default=4)
    p.add_argument("--context", type=int, default=128)
    p.add_argument("--core-layers", type=int, default=1)
    p.add_argument("--loops", type=int, default=4)
    p.add_argument("--batch", type=int, default=8)
    p.add_argument("--accum", type=int, default=1)
    p.add_argument("--seed", type=int, default=7)
    p.add_argument("--lr", type=float, default=3e-4)
    p.add_argument("--device", choices=["auto", "cpu", "cuda"], default="auto")
    p.add_argument("--precision", choices=["auto", "fp32", "bf16"], default="auto")
    p.add_argument("--eval-loops", type=int, nargs="+")
    p.add_argument("--prompt", default="ROMEO:")
    p.add_argument("--sample-bytes", type=int, default=200)
    p.add_argument("--load", type=Path, help="Evaluate a trusted saved checkpoint; no training")
    p.add_argument("--test-loops", type=int, help="Requires --load; one prespecified held-out test depth")
    a = p.parse_args()
    if a.test_loops is not None and (not a.load or a.test_loops < 1):
        p.error("--test-loops must be positive and requires --load")
    if a.sample_bytes < 0 or (a.sample_bytes and not a.prompt):
        p.error("Invalid sampling settings")
    if min(a.steps, a.eval_every, a.eval_batches, a.d, a.heads, a.context,
           a.core_layers, a.loops, a.batch, a.accum) < 1 or a.d % a.heads or a.lr <= 0:
        p.error("Positive settings and d divisible by heads required")
    if a.eval_loops and min(a.eval_loops) < 1:
        p.error("All evaluation loop counts must be positive")
    device = torch.device(("cuda" if torch.cuda.is_available() else "cpu")
                          if a.device == "auto" else a.device)
    if device.type == "cuda" and not torch.cuda.is_available():
        p.error("CUDA requested but unavailable in the current PyTorch environment")
    supported = device.type == "cuda" and torch.cuda.is_bf16_supported()
    if a.precision == "bf16" and not supported:
        p.error("BF16 requires a supported CUDA device")
    bf16 = supported and a.precision != "fp32"
    cfg = {k: getattr(a, k) for k in ("d", "heads", "context", "core_layers", "loops",
            "batch", "accum", "seed", "lr", "steps", "eval_every", "eval_batches")}
    ckpt = None
    if a.load:
        ckpt = torch.load(a.load, map_location="cpu", weights_only=True)
        cfg = ckpt["config"]
    splits, digest = split_bytes(a.data, cfg["context"])
    if ckpt is not None and ckpt["data_sha256"] != digest:
        p.error("Checkpoint corpus hash does not match")
    torch.manual_seed(cfg["seed"])
    model = build(cfg, device)
    if ckpt is not None:
        model.load_state_dict(ckpt["model"])
    # Do not overwrite an experiment, even on accidental repeated commands.
    a.out.mkdir(parents=True, exist_ok=False)
    params = sum(p.numel() for p in model.parameters())
    nbytes = cfg["batch"] * cfg["context"] * cfg["accum"]
    d, t = cfg["d"], cfg["context"]
    approx_flops = cfg["core_layers"] * cfg["loops"] * (24*t*d*d + 4*t*t*d) + 2*t*256*d
    manifest = {
        "config": cfg, "data_sha256": digest, "split_bytes": {k: len(v) for k, v in splits.items()},
        "split_rule": "contiguous 80/10/10 bytes", "parameters": params,
        "effective_depth": cfg["core_layers"] * cfg["loops"],
        "bytes_per_optimizer_step": nbytes, "approx_forward_flops_per_sequence": approx_flops,
        "device": str(device), "gpu": torch.cuda.get_device_name(device) if device.type == "cuda" else None,
        "torch": str(torch.__version__), "cuda": torch.version.cuda,
        "autocast": "bf16" if bf16 else "fp32", "source_sha256": {
            name: hashlib.sha256((Path(__file__).parent / name).read_bytes()).hexdigest()
            for name in ("nano.py", "train.py")
        }, "validation_seed": 12345, "test_seed": 67890,
        "load": str(a.load) if a.load else None,
        "checkpoint_sha256": hashlib.sha256(a.load.read_bytes()).hexdigest() if a.load else None,
        "sample": {"prompt": a.prompt, "new_bytes": a.sample_bytes,
                   "seed": cfg["seed"]+1000, "temperature": .8, "top_k": 40},
    }
    save_json(a.out / "manifest.json", manifest)
    print(json.dumps(manifest, indent=2), flush=True)
    if a.load and a.test_loops is not None:
        loss = evaluate(model, splits["test"], cfg, a.test_loops, device, bf16, 67890)
        result = {"loops": a.test_loops, "test_ce": loss, "test_bpb": loss / math.log(2)}
        save_json(a.out / "test.json", result)
        print(result, flush=True)
        return

    if not a.load:
        opt = torch.optim.AdamW(model.parameters(), lr=cfg["lr"], weight_decay=.01)
        rng = torch.Generator().manual_seed(cfg["seed"]+1)
        train_seconds, best, best_step = 0., float("inf"), -1
        if device.type == "cuda":
            torch.cuda.reset_peak_memory_stats(device)
        fields = ["step", "train_bytes", "train_ce", "val_ce", "val_bpb",
                  "train_seconds", "bytes_per_second", "peak_allocated_mib"]
        with (a.out / "metrics.csv").open("w", newline="") as fp:
            writer = csv.DictWriter(fp, fieldnames=fields)
            writer.writeheader()
            def record(step, loss):
                nonlocal best, best_step
                val = evaluate(model, splits["val"], cfg, cfg["loops"], device, bf16, 12345)
                row = dict(step=step, train_bytes=step*nbytes, train_ce=loss, val_ce=val,
                           val_bpb=val/math.log(2), train_seconds=train_seconds,
                           bytes_per_second=step*nbytes/train_seconds if train_seconds else None,
                           peak_allocated_mib=torch.cuda.max_memory_allocated(device)/2**20
                           if device.type == "cuda" else None)
                writer.writerow(row); fp.flush()
                print(json.dumps(row, allow_nan=False), flush=True)
                if val < best:
                    best, best_step = val, step
                    torch.save({"model": model.state_dict(), "config": cfg,
                                "data_sha256": digest, "step": step, "val_ce": val},
                               a.out / "best.pt")
            record(0, None)
            sync(device)
            start = time.perf_counter()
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
        torch.save({"model": model.state_dict(), "config": cfg, "data_sha256": digest,
                    "step": cfg["steps"]}, a.out / "last.pt")
        ckpt = torch.load(a.out / "best.pt", map_location="cpu", weights_only=True)
        model.load_state_dict(ckpt["model"])
        save_json(a.out / "summary.json", {"best_step": best_step, "best_val_ce": best,
                  "train_seconds": train_seconds, "train_bytes": cfg["steps"]*nbytes,
                  "peak_allocated_mib": torch.cuda.max_memory_allocated(device)/2**20
                  if device.type == "cuda" else None})

    ks = sorted(set(a.eval_loops or ([1, 2, 4, 8, 16] if cfg["loops"] > 1 else [1])))
    if cfg["loops"] not in ks:
        ks = sorted(set(ks + [cfg["loops"]]))
    with (a.out / "depth.csv").open("w", newline="") as fp:
        writer = csv.DictWriter(fp, fieldnames=["loops", "effective_depth", "val_ce", "val_bpb"])
        writer.writeheader()
        for k in ks:
            v = evaluate(model, splits["val"], cfg, k, device, bf16, 12345)
            row = {"loops": k, "effective_depth": k*cfg["core_layers"],
                   "val_ce": v, "val_bpb": v/math.log(2)}
            writer.writerow(row); fp.flush()
            print(row, flush=True)
    if a.sample_bytes:
        text = sample(model, a.prompt, a.sample_bytes, cfg["loops"], device, cfg["seed"]+1000)
        (a.out / "sample.txt").write_text(text, encoding="utf-8")
        print(text, flush=True)


if __name__ == "__main__":
    main()
