---
title: "PyTorch shape/dimension mismatch errors — mat1 and mat2 shapes cannot be multiplied, size of tensor a must match b, and more"
description: "Diagnose and fix common PyTorch shape mismatch errors; each with its specific cause and fix plus a general method."
---

# Diagnosing PyTorch shape / dimension mismatch errors: "mat1 and mat2 shapes cannot be multiplied", "The size of tensor a must match the size of tensor b", "Expected input batch_size to match target", "Target size must be the same as input size", "shape is invalid for input of size", "size mismatch for ... copying a param"

These are **different errors with different fixes**, but all are dimension/shape mismatches.
This guide gives the specific cause and fix for each exact message, plus a general method that
works for any of them. The numbers printed in each error tell you exactly which dimensions disagree.

## RuntimeError: mat1 and mat2 shapes cannot be multiplied (32x512 and 256x10)

A `nn.Linear` layer (or `torch.matmul`) received an input whose last dimension does not equal
the layer's `in_features`. Read it as `mat1 = (batch × in)`, `mat2 = (in_features × out)`:
here `512 ≠ 256`. **Fix:** make them agree — set `nn.Linear(512, out)`, or flatten/reshape the
input so its last dim is `in_features`. After a conv stack this is usually a wrong flattened size;
compute it with `x = x.flatten(1); print(x.shape)` and set `in_features` to that.

## RuntimeError: The size of tensor a (X) must match the size of tensor b (Y) at non-singleton dimension D

An **element-wise / broadcasting** operation (`+`, `*`, `torch.where`, etc.) got two tensors whose
dimension `D` differs and neither is `1`. **Fix:** align the shapes with `unsqueeze` / `expand` /
`reshape`, or verify you are combining the intended tensors. Broadcasting only stretches dims of size 1.

## RuntimeError: Expected input batch_size (N) to match target batch_size (M)

In a loss such as `CrossEntropyLoss`/`NLLLoss`, the input's batch dimension differs from the target's.
`CrossEntropyLoss` expects **input `(N, C)`** and **target `(N,)`** (class indices). **Fix:** ensure the
batch dim survives your reshapes — a stray `view(-1)` often collapses batch into the class dim. Print
`input.shape, target.shape` right before the loss.

## ValueError: Target size (torch.Size([16])) must be the same as input size (torch.Size([16, 1]))

`BCELoss` / `BCEWithLogitsLoss` / `MSELoss` require input and target to have the **same shape**.
Here input is `(16, 1)` and target is `(16,)`. **Fix:** `target = target.unsqueeze(1)` (or
`input = input.squeeze(1)`) so both are `(16, 1)`.

## RuntimeError: shape '[...]' is invalid for input of size N

A `view` / `reshape` requested a shape whose product does not equal the number of elements.
**Fix:** use `-1` for the dimension you want inferred (e.g. `x.view(batch, -1)`), recompute the sizes,
and use `.reshape(...)` if the tensor is non-contiguous.

## RuntimeError: Error(s) in loading state_dict — size mismatch for <param>: copying a param with shape ... from checkpoint, the shape in current model is ...

`load_state_dict` is loading a checkpoint into a model whose **architecture differs** from the one
that was saved (e.g. a different `num_classes`, hidden size, or number of layers). **Fix:** rebuild the
model with the *same* configuration used at save time, then load. Use `strict=False` only if you
deliberately want to skip the mismatched layers (e.g. a new classification head).

## General method for any shape mismatch

1. **Print shapes right before the failing line:** `print(x.shape)` on each tensor involved.
2. **Read the numbers in the error** — they name the exact dimensions that disagree.
3. **Know each op's shape contract:** `Linear` → last dim = `in_features`; `CrossEntropyLoss` →
   input `(N, C)`, target `(N,)`; `BCE/MSE` → input and target identical; `matmul` →
   `(…, a, b) @ (…, b, c)`.

---

*Knowledge-base reference: `PXKB-SHP9F2`. A diagnostic guide to the PyTorch shape/dimension
mismatch error family. Related upstream discussions:
https://github.com/pytorch/pytorch/issues/65120 , https://github.com/pytorch/pytorch/issues/9446 .*
