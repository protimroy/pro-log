"""Nano-Looped Transformer: educational byte-level causal LM.
Requires Python 3.10+ and PyTorch 2.x. No external dataset dependency.
Use a locally owned or openly licensed UTF-8 text file.
"""
import argparse
import copy
import math
from pathlib import Path

import torch
from torch import nn
from torch.nn import functional as F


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


def self_test():
    torch.manual_seed(7)
    m = Nano(d=32,heads=4,context=16,core_layers=2,loops=3).double()
    x = torch.randint(256,(2,12))
    tied, states = m(x,trace=True)
    h = m.emb(x)+m.pos(torch.arange(x.shape[1]))
    explicit = [copy.deepcopy(b) for _ in range(m.loops) for b in m.core]
    for block in explicit:
        h = block(h)
    untied = m.logits(h)
    torch.testing.assert_close(tied,untied)
    # Sum per-application gradients to recover a shared parameter gradient.
    tg = torch.autograd.grad(tied.square().mean(),tuple(m.core.parameters()))
    eg = torch.autograd.grad(untied.square().mean(),
                             tuple(p for b in explicit for p in b.parameters()))
    n = len(tg)
    for i,g in enumerate(tg):
        torch.testing.assert_close(g,sum(eg[i+j*n] for j in range(m.loops)))
    changed = x.clone()
    changed[:,6:] = (changed[:,6:]+1)%256
    with torch.no_grad():
        z2,s2 = m(changed,trace=True)
        torch.testing.assert_close(tied[:,:6],z2[:,:6])
        for a,b in zip(states,s2):
            torch.testing.assert_close(a[:,:6],b[:,:6])
    assert sum(p.numel() for p in m.parameters()) == (256+16)*32+2*(12*32*32+4*32)+2*32
    print("PASS: explicit unroll, shared gradients, causal prefix, parameter count")


def main():
    p=argparse.ArgumentParser()
    p.add_argument("--self-test",action="store_true")
    p.add_argument("--data",type=Path)
    p.add_argument("--steps",type=int,default=1000)
    p.add_argument("--d",type=int,default=128)
    p.add_argument("--heads",type=int,default=4)
    p.add_argument("--context",type=int,default=128)
    p.add_argument("--core-layers",type=int,default=1)
    p.add_argument("--loops",type=int,default=4)
    p.add_argument("--batch",type=int,default=8)
    p.add_argument("--seed",type=int,default=7)
    p.add_argument("--lr",type=float,default=3e-4)
    p.add_argument("--device",default="auto",choices=["auto","cpu","cuda"])
    p.add_argument("--checkpoint",type=Path)
    a=p.parse_args()
    if a.self_test:
        self_test()
        return
    if not a.data:
        p.error("Pass --data PATH or --self-test")
    if min(a.steps,a.d,a.heads,a.context,a.core_layers,a.loops,a.batch)<1:
        p.error("Positive integer settings required")
    torch.manual_seed(a.seed)
    device=torch.device(("cuda" if torch.cuda.is_available() else "cpu") if a.device=="auto" else a.device)
    data=torch.tensor(list(a.data.read_bytes()),dtype=torch.uint8)
    cut=int(.9*len(data))
    train,val=data[:cut],data[cut:]
    if min(len(train),len(val))<=a.context:
        p.error("Both train and validation segments must exceed context length")
    model=Nano(a.d,a.heads,a.context,a.core_layers,a.loops).to(device)
    opt=torch.optim.AdamW(model.parameters(),lr=a.lr,weight_decay=.01)
    rng=torch.Generator().manual_seed(a.seed+1)
    def batch(split,g):
        starts=torch.randint(len(split)-a.context,(a.batch,),generator=g)
        seq=split[starts[:,None]+torch.arange(a.context+1)].long().to(device)
        return seq[:,:-1],seq[:,1:]
    def loss(x,y,k):
        with torch.autocast(device_type=device.type,dtype=torch.bfloat16,
                           enabled=device.type=="cuda" and torch.cuda.is_bf16_supported()):
            return F.cross_entropy(model(x,k).flatten(0,1),y.flatten())
    @torch.no_grad()
    def evaluate(k):
        model.eval()
        g=torch.Generator().manual_seed(12345)
        out=sum(loss(*batch(val,g),k).item() for _ in range(16))/16
        model.train()
        return out
    print("device:",device,"parameters:",sum(p.numel() for p in model.parameters()))
    for step in range(1,a.steps+1):
        x,y=batch(train,rng)
        opt.zero_grad(set_to_none=True)
        l=loss(x,y,a.loops)
        l.backward()
        nn.utils.clip_grad_norm_(model.parameters(),1.0)
        opt.step()
        if step==1 or step%100==0 or step==a.steps:
            v=evaluate(a.loops)
            print(f"step={step} train_ce={l.item():.4f} val_ce={v:.4f} val_bpb={v/math.log(2):.4f}")
    for k in sorted({1,2,a.loops,2*a.loops,4*a.loops}):
        v=evaluate(k)
        print(f"loops={k} val_ce={v:.4f} val_bpb={v/math.log(2):.4f}")
    if device.type=="cuda":
        print("peak allocated GiB:",torch.cuda.max_memory_allocated()/2**30)
    if a.checkpoint:
        torch.save({"model":model.state_dict(),"config":vars(a)},a.checkpoint)


if __name__=="__main__":
    main()
