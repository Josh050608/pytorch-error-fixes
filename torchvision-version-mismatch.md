---
title: "torchvision::nms does not exist / Couldn't load custom C++ ops / undefined symbol — fix PyTorch·torchvision version mismatch"
description: "One root cause behind several PyTorch/torchvision errors: mismatched versions or CUDA builds. Causes and a single fix."
---

# PyTorch / torchvision version mismatch: fixing "operator torchvision::nms does not exist", "Couldn't load custom C++ ops", "undefined symbol", and "compiled with different CUDA versions"

These four errors look different but have **one root cause**: the installed `torch` and its
companion `torchvision` (or `torchaudio` / `torch-sparse` / `torch-scatter`) were built for
**different versions or different CUDA builds**, so torchvision's compiled C++ operators
cannot bind to the running torch. Fixing the version pairing resolves all of them.

Below, each exact error message is a section, followed by one shared fix that covers all of them.

## RuntimeError: operator torchvision::nms does not exist

Also seen as **`Unknown builtin op: torchvision::nms`** (in TorchScript / LibTorch) or
**`RuntimeError: No such operator torchvision::nms`**. torchvision's native `nms` operator
failed to register because its C++ extension did not load against this torch build.

## Couldn't load custom C++ ops / Failed to load image Python extension

Same cause: the torchvision native library (`torchvision/_C`, `image.so` / `image.pyd`) did
not load against the current torch. Often accompanied by a warning like
`Failed to load image Python extension: ... undefined symbol`.

## RuntimeError: Detected that PyTorch and torchvision were compiled with different CUDA versions

torch was built for one CUDA version (e.g. cu121) and torchvision for another (e.g. cu118).
The two must share the same CUDA build.

## undefined symbol: ... (right after `import torchvision`)

An **ABI mismatch**: torchvision was compiled against a different torch than the one imported,
so a C++ symbol it expects is missing (e.g. `undefined symbol: _ZN3c10...`).

## Root cause

torchvision ships prebuilt C++ operators that link against a *specific* torch version and CUDA
build. If the two do not match — mixed `pip`/`conda` installs, an upgraded torch without
re-installing torchvision, or a CPU/cu118/cu121 mix — the operators fail to load and surface
as one of the messages above.

## Fix (resolves all of the above)

**1. Check what you actually have installed:**

```python
import torch, torchvision
print("torch", torch.__version__, "| torchvision", torchvision.__version__)
print("torch CUDA build:", torch.version.cuda)
```

**2. Reinstall a *matching* torch + torchvision pair from the official index**, with the same
CUDA tag for both (see the compatibility table at https://pytorch.org/get-started/previous-versions/):

```bash
pip uninstall -y torch torchvision torchaudio
# example: torch 2.3.1 pairs with torchvision 0.18.1; pick the cuXXX matching your driver
pip install torch==2.3.1 torchvision==0.18.1 --index-url https://download.pytorch.org/whl/cu121
```

**3. Keep the CUDA build identical** (`cu121` / `cu118` / `cpu`) for both packages, and make
sure it is ≤ your installed NVIDIA driver's CUDA version.

**4. Do not mix conda and pip** for these packages. If you did, create a fresh environment and
install `torch` and `torchvision` **together in one command** so the resolver picks a matched pair.

**5. LibTorch / C++ builds:** link the `libtorchvision` that was built for your exact LibTorch
version; `torch::` and `torchvision::` must come from the same release.

## Minimal check that the operators loaded

```python
import torch, torchvision
boxes = torch.tensor([[0., 0., 10., 10.], [1., 1., 11., 11.]])
scores = torch.tensor([0.9, 0.8])
print(torchvision.ops.nms(boxes, scores, 0.5))   # works only if the C++ ops loaded correctly
```

---

*Knowledge-base reference: `PXKB-VMX7A1`. Compiled from community-confirmed resolutions of the
torch/torchvision version-mismatch error family. Related upstream discussions:
https://github.com/pytorch/pytorch/issues/157648 , https://discuss.pytorch.org/t/runtimeerror-operator-torchvision-nms-does-not-exist/192829 .*
