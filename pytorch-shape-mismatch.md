---
title: "Fix PyTorch shape / dimension mismatch errors (mat1 and mat2 shapes cannot be multiplied, size of tensor a must match b, and more)"
description: "These are different errors with different fixes, but all are tensor shape / dimension mismatches. The numbers printed in each message tell you exactly whic"
---

# Fix PyTorch shape / dimension mismatch errors (mat1 and mat2 shapes cannot be multiplied, size of tensor a must match b, and more)

These are different errors with different fixes, but all are tensor shape / dimension mismatches. The numbers printed in each message tell you exactly which dimensions disagree. Below, each sub-cause has its specific fix plus a general method that works for any of them.

Each section below is one sub-cause with a fix, followed by the exact error messages it covers (so you can find your line verbatim).

## Matrix-multiply / Linear shape mismatch

A `nn.Linear` / `matmul` got an input whose last dim ≠ the layer's `in_features`. Read `mat1=(batch × in)`, `mat2=(in_features × out)`. **Fix:** make them agree — set `nn.Linear(in, out)` to the real flattened size, or reshape the input; after a conv stack compute it with `x = x.flatten(1); print(x.shape)`.

**Error messages this covers:**

- `RuntimeError: mat1 and mat2 shapes cannot be multiplied (3584x28 and 784x10)`
- `RuntimeError: size mismatch, m1: [672 x 224], m2: [672 x 224]`
- `RuntimeError: mat1 dim 1 must match mat2 dim 0`
- `RuntimeError: matrices expected, got 1D, 2D tensors*`
- `RuntimeError: size mismatch, m1: [1536 x 6], m2: [9216 x 4096]`
- `RuntimeError: size mismatch, m1: [32 x 60], m2: [30 x 1]`

## Element-wise / broadcast size mismatch

An element-wise / broadcast op got two tensors whose dimension differs and neither is 1. **Fix:** align shapes with `unsqueeze` / `expand` / `reshape`, or verify you're combining the intended tensors — broadcasting only stretches dims of size 1.

**Error messages this covers:**

- `RuntimeError: The size of tensor a (4) must match the size of tensor b (3) at non-singleton dimension 0`
- `RuntimeError: The expanded size of the tensor (64) must match the existing size (66) at non-singleton dimension 2. Target sizes: [256, 66, 64]. Tensor sizes: [256, 66]`
- `RuntimeError: invalid argument 0: Sizes of tensors must match except in dimension 0. Got 224 and 244 in dimension 2`
- `RuntimeError: output with shape [1, 224, 224] doesn't match the broadcast shape [3, 224, 224]`
- `RuntimeError: expand(torch.FloatTensor{[5]}, size=[]): the number of sizes provided (0) must be greater or equal to the number of dimensions in the tensor (1)`
- `RuntimeError: Sizes of tensors must match except in dimension 2. Got 128 and 64 (The offending index is 0)`

## Input vs target batch size mismatch

In a loss (`CrossEntropyLoss`/`NLLLoss`), the input's batch dim ≠ the target's. `CrossEntropyLoss` expects input `(N, C)` and target `(N,)`. **Fix:** make sure the batch dim survives your reshapes — a stray `view(-1)` often collapses batch into the class dim; print `input.shape, target.shape` before the loss.

**Error messages this covers:**

- `ValueError: Expected input batch_size (1) to match target batch_size (10).`
- `RuntimeError: 1only batches of spatial targets supported (3D tensors) but got targets of size: : [16, 1, 128, 128]`
- `RuntimeError: Assertion `THIndexTensor_(size)(target, 0) == batch_size' failed.`
- `RuntimeError: input_lengths must be of size batch_size`

## Target size must match input size (BCE/MSE)

`BCELoss`/`BCEWithLogitsLoss`/`MSELoss` require input and target to have the **same shape**. **Fix:** `target = target.unsqueeze(1)` (or `input = input.squeeze(1)`) so both match; don't rely on broadcasting here.

**Error messages this covers:**

- `ValueError: Target size (torch.Size([16])) must be the same as input size (torch.Size([16, 1]))`
- `ValueError: Expected target size (2, 13), got torch.Size([2])`
- `ValueError: Using a target size (torch.Size([16])) that is different to the input size (torch.Size([16, 2])) is deprecated. Please ensure they have the same size.`

## Invalid view / reshape

A `view`/`reshape` requested a shape whose product ≠ the number of elements, or the tensor isn't contiguous. **Fix:** use `-1` for the inferred dim (`x.view(batch, -1)`), recompute sizes, and use `.reshape(...)` (or `.contiguous().view(...)`) for non-contiguous tensors.

**Error messages this covers:**

- `RuntimeError: shape '[10, 30, 1]' is invalid for input of size 150`
- `RuntimeError: view size is not compatible with input tensor's size and stride (at least one dimension spans across two contiguous subspaces). Use .reshape(...) instead.`
- `ValueError: Cannot view a tensor with shape torch.Size([4, 12, 1024, 513]) and strides (6303744, 513, 6156, 1) as a tensor with shape (48, 4, 256, 513)!`
- `RuntimeError: invalid argument 2: view size is not compatible with input tensor's size and stride (at least one dimension spans across two contiguous subspaces). Call .contiguous()`

## Dimension out of range / too many indices

An op referenced a dim (or index) outside the tensor's actual rank. **Fix:** print `x.dim()` and `x.shape`; a 1-D tensor has only dim 0, so `dim=1` fails — add a batch/feature dim with `unsqueeze`, or fix the index.

**Error messages this covers:**

- `IndexError: Dimension out of range (expected to be in range of [-1, 0], but got 1)`
- `IndexError: too many indices for tensor of dimension 1`
- `RuntimeError: Trying to create tensor with negative dimension -4398046511104: [-4398046511104]`
- `RuntimeError: dimension out of range (expected to be in range of [-1, 0], but got 1)`
- `RuntimeError: index 13654 is out of bounds for dimension 0 with size 678`
- `RuntimeError: input must have 3 dimensions, got 2`
- `RuntimeError: 0D or 1D target tensor expected, multi-target not supported`
- `ValueError: Target and input must have the same number of elements. target nelement (3) != input nelement (6)`
- `IndexError: too many indices for array`

## Conv input channel / dimensionality mismatch

A conv/RNN/BatchNorm layer got the wrong channel count or rank. Conv2d wants `(N, C, H, W)` with `C` = the layer's `in_channels`. **Fix:** add the batch dim / fix `in_channels` to match your data; for RNNs match `input_size`/`hidden_size` to the layer definition.

**Error messages this covers:**

- `RuntimeError: Given groups=1, weight of size [64, 3, 7, 7], expected input[3, 1, 224, 224] to have 3 channels, but got 1 channels instead`
- `RuntimeError: Expected 4-dimensional input for 4-dimensional weight [64, 3, 3, 3], but got input of size [628, 500, 3] instead`
- `RuntimeError: Expected hidden size (2, 16L, 100), got (2L, 64L, 100L)`
- `RuntimeError: Expected 3D (unbatched) or 4D (batched) input to conv2d, but got input of size: [64, 2]`
- `ValueError: Expected more than 1 value per channel when training, got input size [1, 1024]`
- `RuntimeError: input.size(-1) must be equal to input_size. Expected 6, got 12`
- `RuntimeError: running_mean should contain 25 elements not 32`
- `RuntimeError: Given transposed=1, weight of size [512, 256, 4, 4], expected input[7, 4000, 1, 1] to have 512 channels, but got 4000 channels instead`

## Stack / cat size mismatch

`torch.stack` needs all tensors identical in shape; `torch.cat` needs them equal in every dim except the concatenation dim. **Fix:** pad/resize to a common shape before stacking, or use `cat` on the right dim.

**Error messages this covers:**

- `RuntimeError: stack expects each tensor to be equal size, but got [650] at entry 0 and [108] at entry 1`
- `RuntimeError: inconsistent tensor size`
- `ValueError: expected sequence of length 258 at dim 2 (got 5)`
- `RuntimeError: inconsistent tensor sizes at /pytorch/torch/lib/TH/generic /THTensorMath.c:2864`
- `RuntimeError: inconsistent tensor size, expected r_ [2 x 3], t [2 x 3] and src [2] to have the same number of elements, but got 6, 6 and 2 elements respectively`

## state_dict / checkpoint shape mismatch

`load_state_dict` is loading a checkpoint into a model whose **architecture differs** (different `num_classes`, hidden size, layers). **Fix:** rebuild the model with the *same* config used at save time, then load; use `strict=False` only to deliberately skip a changed head.

**Error messages this covers:**

- `RuntimeError: storage has wrong size: expected 4254413747647032608 got 1024`

## Other variants of the same root cause

Rarer messages with the same underlying cause; the fixes above apply.

- `AssertionError: expected size 300==300, stride 27==1 at dim=1`
- `AssertionError: expected size 16==16, stride 1==1024 at dim=1; expected size 1024==1024, stride 16==1 at dim=2`
- `ValueError: Expected tensor to be a tensor image of size (C, H, W). Got tensor.size() = torch.Size([8, 8]).`
- `RuntimeError: invalid argument 2: size '[64 x 27]' is invalid for input with 0 elements`
- `CheckpointError: torch.utils.checkpoint: Recomputed values for the following tensors have different metadata than during the forward pass.`
- `RuntimeError: The shape of the 2D attn_mask is torch.Size([538, 3225]), but should be (3225, 3225).`
- `RuntimeError: Calculated padded input size per channel: (2 x 2). Kernel size: (4 x 4). Kernel size can't be greater than actual input size`
- `RuntimeError: shape mismatch: value tensor of shape [32] cannot be broadcast to indexing result of shape [31]`
- `RuntimeError: ArrayRef: invalid index Index = 1; Length = 1`
- `AssertionError: wrong number of dimensions`
- `ValueError: var is of incorrect size`
- `AssertionError: The values for attribute 'shape' do not match: torch.Size([2649]) != torch.Size([2638]).`
- `RuntimeError: Attempting to broadcast a dimension of length 1000 at -1! Mismatching argument at index 1 had torch.Size([4, 1000]); but expected shape should be broadcastable to [10`
- `ValueError: operands could not be broadcast together with shapes (50,50,512) (3,) (50,50,512)`
- `RuntimeError: start (8093) + length (1) exceeds dimension size (8093).`
- `ValueError: pic should be 2/3 dimensional. Got 1 dimensions.`
- `ValueError: could not broadcast input array from shape (128,3,64,64) into shape (128)`
- `RuntimeError: cannot reshape tensor of 0 elements into shape [0, -1] because the unspecified dimension size -1 can be any value and is ambiguous`
- `ValueError: Sum of input lengths does not equal the length of the input dataset! [0m`
- `RuntimeError: mul operands have incompatible sizes`
- `IndexError: slice() cannot be applied to a 0-dim tensor.`
- `RuntimeError: dimension specified as 0 but tensor has no dimensions`
- `RuntimeError: invalid argument 2: dimension 2 out of range of 1D tensor`
- `RuntimeError: setStorage: sizes [16, 255, 31], strides [15045, 59, 2], and storage offset 0 requiring a storage size of 240722 are out of bounds for storage with numel 240720`
- `TypeError: len() of a 0-d tensor`
- `IndexError: The shape of the mask [1, 1] at index 1 does not match the shape of the indexed tensor [1, 2] at index 1`
- `RuntimeError: max_pool1d() Invalid computed output size: -5`
- `RuntimeError: The input size 0, plus negative padding 0 and 0 resulted in a negative output size, which is invalid. Check dimension 0 of your input.`
- `RuntimeError: t() expects a 2D tensor, but self is 1D`
- `RuntimeError: invalid argument 2: number of dimensions must be nDimI + nDimV`
- `RuntimeError: invalid gradient at index 0 - expected shape [] but got [1]`
- `ValueError: axes don't match array`
- `RuntimeError: index out of range: Tried to access index 1026 out of table with 1025 rows.`
- `ValueError: cannot reshape array of size 10 into shape (6)`
- `RuntimeError: tensors must be 2-D`
- `RuntimeError: self must be a matrix`
- `AssertionError: Size mismatch between tensors`
- `ValueError: Unable to create tensor, you should probably activate truncation and/or padding with 'padding=True' 'truncation=True' to have batched tensors with the same length.`
- `RuntimeError: Function AddmmBackward returned an invalid gradient at index 1 - got [128, 400] but expected shape compatible with [128, 13024]`
- `RuntimeError: torch.cat(): Tensors must have same number of dimensions: got 1 and 2`
- `AssertionError: 4D tensors expect 4 values for padding`
- `ValueError: Expected numpy array with ndim `3` but got `4``
- `RuntimeError: Tensors must have same number of dimensions: got 2 and 1`
- `RuntimeError: number of dimensions must be sparse_dim (59697) + dense_dim (0), but got 3`
- `RuntimeError: split_with_sizes expects split_sizes to sum exactly to 1600 (input tensor's size at dimension 2), but got split_sizes=[1536, 256]`
- `RuntimeError: Function TBackward0 returned an invalid gradient at index 0 - got [10, 90] but expected shape compatible with [10, 100]`
- `RuntimeError: size mismatch (got input: [6422528], target: [802816])`
- `RuntimeError: invalid argument 1: expected 3D tensor, got 4D`
- `IndexError: dimension specified as -2 but tensor has no dimensions`
- `RuntimeError: dimension 0 out of range of 3D tensor`
- `RuntimeError: expected 3D tensor`
- `IndexError: Indexing a Tensor with a torch.LongTensor triggers index_select semantics, and thus we expect an empty tensor or a vector, but the indexing Tensor passed has 2 dimensio`
- `RuntimeError: Function torch::jit::(anonymous namespace)::DifferentiableGraphBackward returned an invalid gradient at index 0 - got [2, 3, 4, 5] but expected shape compatible with `
- `RuntimeError: 'lengths' argument should be a 1D CPU int64 tensor`
- `RuntimeError: [enforce fail] inputDims[i] == 1. 0 vs 1. Dimension 2 of input must be 1 instead of 0.`
- `RuntimeError: [enforce fail] A.sizes() == B.sizes(). [1, 512, 40, 40] vs []. Dimension mismatch - did you forget to set broadcast=1?`
- `RuntimeError: Cannot input a tensor of dimension other than 0 as a scalar argument`
- `RuntimeError: size of dimension does not match previous size, operand 1, dim 0`
- `RuntimeError: Placeholder buffer size (256) is not large enough to contain the Tensor storage of size 160000`
- `RuntimeError: Argument #6: Padding size should be less than the corresponding input dimension, but got: padding (0, 31) at dimension 1 of input 3`
- `RuntimeError: Function CloneBackward0 returned an invalid gradient at index 0 - got [5] but expected shape compatible with [0]`
- `RuntimeError: Function LinalgSolveExBackward0 returned an invalid gradient at index 0 - got [10, 1] but expected shape compatible with [10, 1, 1]`
- `RuntimeError: crow_indices and col_indices dimensionalities must be equal but got 2 and 1, respectively`
- `RuntimeError: expand: the requested shape has too few dimensions!`

## Root cause

Every one of these comes from a tensor whose shape doesn't meet an operation's contract: `Linear` needs last dim = `in_features`; `CrossEntropyLoss` needs input `(N,C)` and target `(N,)`; `BCE/MSE` need input and target identical; `matmul` needs `(…,a,b) @ (…,b,c)`; `stack` needs identical shapes; `view` needs the product to match. Printing every tensor's `.shape` right before the failing line, and reading the numbers in the error, pinpoints which dimension is wrong.

---

*Knowledge-base reference: `PXKB-SHP9F2`. Compiled from community-confirmed resolutions across StackOverflow, the PyTorch forum, and GitHub issues. Sample discussions: https://discuss.pytorch.org/t/autoencoder-runtimeerror-shape-1-784-is-invalid-for-input-of-size-20/163980 , https://discuss.pytorch.org/t/dimension-mismatch-issue-in-b-spline-calculation-within-kanlinear-class/203461 , https://discuss.pytorch.org/t/how-to-test-single-image-for-a-model-trained-with-dataloader-loaded-dataset/91246 , https://discuss.pytorch.org/t/indexerror-dimension-out-of-range-error/100416 , https://discuss.pytorch.org/t/runtimeerror-mat1-and-mat2-shapes-cannot-be-multiplied-2775x20-and-2775x20-gat/178728 , https://discuss.pytorch.org/t/size-mismatch-error-is-the-same-as-the-size-i-have-specfied/83713 .*
