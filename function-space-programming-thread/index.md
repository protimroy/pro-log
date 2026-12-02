# Function Space Programming — Research Thread

Canonical URL: https://www.protimroy.com/pro-log/function-space-programming-thread/
Author/site attribution: Protim Roy

Rendered public text (figures and interactive behavior may be omitted):

#   Function Space Programming — Research Thread 

A linked research sequence from exact neural constructions to language-model function compilation.

Contents

 Research thread · Updated December 2, 2026

 Reopened research thread · December 2, 2026. The earlier training-replacement investigation and negative results remain preserved; the current phase investigates learned circuit synthesis and verification.

 Can we construct the functions a neural network would otherwise learn, install them into its architecture, and reduce the training required to acquire a capability?

 This thread records the original research question through increasingly demanding tests. It distinguishes three claims: a function can be constructed exactly; an externally proposed function can be compiled into a neural network; and doing so can improve generalization or end-to-end compute relative to training. The first two have bounded demonstrations. The third remains unresolved.

 The subsequent Mechanisms of Neural Computation (https://www.protimroy.com/pro-log/pro-log/mechanisms-of-neural-computation/) program shifts the emphasis toward learned versus constructed computation, causal equivalence, and representational organization. FSP remains a construction methodology within that program. The original training-replacement and speedrun phase was concluded; see the partial negative result (https://www.protimroy.com/pro-log/pro-log/function-space-programming-conclusion/) for the evidence and limits.

## Read the thread

-  

 Part I — From XOR to neural function injection (https://www.protimroy.com/pro-log/pro-log/function-space-programming/). Exact Boolean construction, MNIST fixed features, LLM-proposed edits, symbolic controls, and finite-domain Transformer compilation. The experiments demonstrate mechanisms, not GPT-scale language acquisition.

-  

 Part II — Sharing predictive functions: R12 and R13 (https://www.protimroy.com/pro-log/pro-log/function-space-programming-shared-functions/). A negative result for naive suffix sharing, followed by KL clustering and sparse residual corrections. Compression is substantial; the accuracy threshold is missed.

-  

 Part III — Function synthesis between sharing and compilation: R14–R18 (https://www.protimroy.com/pro-log/pro-log/function-space-programming-r14-r18/). Transformer function injection, assistant-authored MNIST hypotheses, teacher reconstruction, teacher-free rules, and control protocols. Results are not asserted without verified artifacts.

-  

 Part IV — Frozen functions before backpropagation (https://www.protimroy.com/pro-log/pro-log/function-space-programming-frozen-functions/). R19–R28: compiled MNIST features, teacher-representation PCA, 32-function synthesis and matched controls, spatial-placement search, and ten-seed AdamW initialization comparisons. The results do not yet demonstrate an LLM-specific advantage or end-to-end training-cost savings.

-  

 Part V — A partial negative result (https://www.protimroy.com/pro-log/pro-log/function-space-programming-conclusion/). Positive demonstrations, stronger controls, R29 and R32 evidence, unresolved cost claims, and the conclusion of the training-replacement investigation.

-  

 Part VI — Beyond Weight Editing: Discovering and Verifying Neural Computation (https://www.protimroy.com/pro-log/pro-log/function-space-programming-learned-replacement/). B-181 and CF01–CF04: two equivalent compositional mechanisms, catastrophic extrapolation, and the limits of property screening. No general training or compute advantage established.

## Reading guide

 The chapters are separate pages, not one continuously expanding article. Each page should stand alone with its question, experimental protocol, measured evidence, limitations, and links to adjacent chapters. A later experiment must not retroactively turn an earlier demonstration into evidence for a stronger claim.

 The sequence is inspired by the linked, cumulative research exposition of Distill's Circuits thread (https://distill.pub/2020/circuits/) and Transformer Circuits (https://transformer-circuits.pub/), rather than a chronological stream of disconnected posts.

## Evidence and status

 The research code (https://github.com/protimroy/function_space_programming) is the primary executable record. R12 and R13 measurements were supplied from a local workstation run; this editorial update did not independently rerun them. The reported CPU timings are not electrical-energy measurements.

 Latest: Part VI — Discovering and Verifying Neural Computation (https://www.protimroy.com/pro-log/pro-log/function-space-programming-learned-replacement/).

 Protim Roy (https://www.protimroy.com/) © 2026 · Built with Goku (https://github.com/sea-grass/goku)
