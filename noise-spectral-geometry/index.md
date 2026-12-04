# Spectral Geometry in Forward-Only Learning

Canonical URL: https://www.protimroy.com/pro-log/noise-spectral-geometry/
Author/site attribution: Protim Roy
Published: 2026-12-04

Rendered public text (figures and interactive behavior may be omitted):

#   Spectral Geometry in Forward-Only Learning 

A norm-controlled ANVIL II intervention, a failed fixed-map gate, and a reproducibility problem at the Boost–Cut transition.

Contents

###### A local improvement is not a better optimizer

 Noise (https://github.com/qlabs-eng/noise) studies language-model training without a backward pass. Forward measurements supply credit estimates; ANVIL II supplies momentum, matrix geometry and lane normalization. The two mechanisms are distinct. Can changing the spectral geometry of the optimizer improve learning without additional credit measurements?

 This note records a bounded positive result, a negative result and an unresolved engineering problem. It does not report a new leaderboard record.

## Spectral intervention

Figure 1. Where the intervention acts. Only the spectral transformation changes during the intervention; later credit and optimizer state evolve on the candidate's own trajectory. Conceptual diagram, not a measured result.

 Let \(M\) be the mixed momentum matrix supplied to the polar transformation. For the singular value decomposition \(M=U\Sigma V^T\), regularized polar uses

 \[ D_\lambda=U\,\mathrm{diag}\left(\frac{\sigma_i}{\sqrt{\sigma_i^2+\lambda^2}}\right)V^T. \]

 We fix \(\lambda=0.5\|M\|_F/\sqrt{\min(m,n)}\) and match the canonical pre-lane Frobenius norm. This retains more spectral magnitude information than an exact polar factor. Canonical ANVIL uses a polynomial approximation rather than exact orthogonalization, so exact polar is a separate control. The experiment does not establish novelty of the regularized matrix function, nor does it identify low singular values as noise.

Figure 2. Analytic spectral response before norm restoration and lane normalization. This is a comparison with exact polar, not the canonical ANVIL polynomial; it is not an empirical spectrum or evidence of noise suppression.

## A failed fixed-map screen

 R00 used the 2M development preset, context 2048, 256 training rows and a local RTX 3080. Canonical training alone advanced; candidates were one-step counterfactuals from persistent Cut states. The fixed regularized map gave three of four audit wins and median CE gain 0.002607, but failed the preregistered independent-seed gate. STOP_FIXED_MAPS was retained. The largest gains occurred at the first Cut update.

## R01: direction at matched displacement

 Four new seeds (2–5) and four checkpoints tested native regularization, realized per-matrix norm matching, a magnitude-only canonical control and a canonical repeat. For native displacements \(\Delta_R,\Delta_A\), the matched displacement is \(\Delta_R\|\Delta_A\|_F/\|\Delta_R\|_F\). Non-ANVIL parameters remain unchanged relative to the matched canonical branch.

Figure 3. Norm-matched one-step gains across four new model seeds (gray); median (accent). Lines connect sampled checkpoints, not continuous measurements. Positive values favor regularization. Source: R01 frozen decision artifact, commit 7044edc.

 | Cut step | Seed 2 | Seed 3 | Seed 4 | Seed 5 | Median

 | 10 | 0.005823 | 0.005377 | 0.008852 | 0.002471 | 0.005600

 | 16 | -0.000137 | 0.000429 | -0.000249 | 0.001265 | 0.000146

 | 24 | -0.001581 | -0.002078 | -0.000002 | -0.000542 | -0.001061

 | 32 | 0.000053 | 0.000104 | 0.000170 | 0.000089 | 0.000096

First-Cut wins4/4

Median gain0.005600 CE

Median additional one-step reduction13.48%

 All 16 canonical replays were bitwise identical; maximum realized norm relative error was 3.03 × 10⁻⁷. The magnitude-only median gain was 0.000043 CE, less than 1% of the native median gain. Both frozen R01 gates passed. The directional effect is local: no candidate advanced its own trajectory, and stage, momentum history, weights and learning-rate schedule co-vary. Four model seeds share a corpus; checkpoints are not independent replications.

## R02: reproducibility before persistence

 The next experiment fixes one-step and three-step native interventions before evaluation, then returns to canonical polar while retaining each arm's live momentum and lane-energy state. The final endpoint is step 32. A separate late-decay criterion prevents investing in a production kernel for a shrinking transient.

 The initial 32-row engineering smoke uncovered a numerical reproducibility issue. A tensor-level audit found matching handoffs and random generator states, and bitwise identical regularized polar inputs and outputs. The first canonical difference instead appeared in BF16 embedding gradients and Adam moments, changing one value-embedding weight by 0.0078125. The count of unequal tensors increased from 5 to 83 to 84 over the next smoke checkpoints, even though final canonical CE spread was only 6.56 × 10⁻⁷.

Figure 4. Measured divergence in canonical repeated controls. Count includes gradients, weights and optimizer tensors. Final held-out CE spread was only 6.56 × 10⁻⁷; parameter divergence and loss divergence are distinct. Source: R02 tensor audit, commit 3eca288.

 The upstream embedding-credit code accumulates repeated indices via index_add_ (https://github.com/qlabs-eng/noise/blob/7749eb125f40f634472fb59bb88022e4d8da429d/train/val/run.py#L373-L377). Floating-point accumulation order is a plausible source of the initial differences; a deterministic reduction experiment is required to establish causality. The audit provides no evidence of shared-state mutation or SVD nondeterminism for these comparisons.

 Both full R02 experiments are on hold. Smoke losses are not persistence evidence. Native rollout displacement is not norm matched, and lane-energy changes or downstream credit changes may contribute to any later benefit.

## Scope and next gate

 The scientific baseline is pinned to Noise revision 7749eb125f40f634472fb59bb88022e4d8da429d, predating the current 30M-token record implementations. The 2M local diagnostic is not an official benchmark. The next step is to verify deterministic credit accumulation and native/deterministic parity, then test whether a short fixed intervention yields a durable equal-token lead. If persistence fails, stop this direction; do not tune the regularizer or design an adaptive controller around the same data.

## Evidence and provenance

 R00 decision: research commit 044cd5b. R01 decision and four seed reports: 7044edc. R02 tensor audit: 3eca288. The plotted values and numerical table are transcribed from the frozen R01 decision; raw artifacts remain in the research repository. Public upstream: Noise (https://github.com/qlabs-eng/noise), ANVIL II implementation (https://github.com/KellerJordan/modded-nanogpt/pull/360). No claim of official speed, novel optimizer family or causal adaptive schedule is made.

 Protim Roy (https://www.protimroy.com/) © 2026 · Built with Goku (https://github.com/sea-grass/goku)
