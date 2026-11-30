---
slug: /function-space-programming-learned-replacement
title: "Beyond Weight Editing: Learned Function Replacement"
description: "A controlled test of executable function replacement in trained networks."
canonical_url: "https://www.protimroy.com/pro-log/function-space-programming-learned-replacement/"
allow_html: true
options_toc: true
template: article.html
---

Research protocol · November 30, 2026

The earlier [partial negative result](/pro-log/function-space-programming-conclusion/) remains intact. This investigation asks a narrower question: can an LLM author a function that improves computation already acquired through training?

## Hypothesis

A trained neuron computes f(x) = activation(w·x+b). Weight editing modifies its parameters; function replacement can alter the computational form while preserving the interface. The relevant endpoint is network-level held-out loss, not isolated neuron fidelity.

## Protocol

B-181 begins with a frozen MNIST MLP. The pilot compares assistant-authored activation replacements, random weight edits and random nonlinear functions, using equal candidate counts and development-only selection. It does not establish an LLM-specific advantage: independent editor generations, LLM weight editing, gradient controls and matched complexity remain required. The full protocol will report paired seeds, loss, accuracy, latency and compute, including editor costs.

## Status

Implementation prepared; no results yet. The pilot is not self-FSP. Progress to pretrained language models and recursive self-editing is contingent on evidence.

[Research code](https://github.com/protimroy/function_space_programming/tree/research/b-181-learned-function-replacement) · [Research thread](/pro-log/function-space-programming-thread/)
